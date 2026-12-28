"""Isolated Windows job-list capability probe; no project data or inherited handles."""

import ctypes
import json
import subprocess
import sys
from ctypes import wintypes

k = ctypes.WinDLL("kernel32", use_last_error=True)
HANDLE = wintypes.HANDLE


class StartupInfo(ctypes.Structure):
    _fields_ = [
        ("cb", wintypes.DWORD),
        ("reserved", wintypes.LPWSTR),
        ("desktop", wintypes.LPWSTR),
        ("title", wintypes.LPWSTR),
        *[
            (name, wintypes.DWORD)
            for name in ("x", "y", "xsize", "ysize", "xcount", "ycount", "fill", "flags")
        ],
        ("show", wintypes.WORD),
        ("reserved2", wintypes.WORD),
        ("reserved_ptr", ctypes.c_void_p),
        ("stdin", HANDLE),
        ("stdout", HANDLE),
        ("stderr", HANDLE),
    ]


class StartupInfoEx(ctypes.Structure):
    _fields_ = [("startup", StartupInfo), ("attributes", ctypes.c_void_p)]


class ProcessInfo(ctypes.Structure):
    _fields_ = [
        ("process", HANDLE),
        ("thread", HANDLE),
        ("pid", wintypes.DWORD),
        ("tid", wintypes.DWORD),
    ]


k.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
k.CreateJobObjectW.restype = HANDLE
k.InitializeProcThreadAttributeList.argtypes = [
    ctypes.c_void_p,
    wintypes.DWORD,
    wintypes.DWORD,
    ctypes.POINTER(ctypes.c_size_t),
]
k.UpdateProcThreadAttribute.argtypes = [
    ctypes.c_void_p,
    wintypes.DWORD,
    ctypes.c_size_t,
    ctypes.c_void_p,
    ctypes.c_size_t,
    ctypes.c_void_p,
    ctypes.c_void_p,
]
k.DeleteProcThreadAttributeList.argtypes = [ctypes.c_void_p]
k.CreateProcessW.argtypes = [
    wintypes.LPCWSTR,
    wintypes.LPWSTR,
    ctypes.c_void_p,
    ctypes.c_void_p,
    wintypes.BOOL,
    wintypes.DWORD,
    ctypes.c_void_p,
    wintypes.LPCWSTR,
    ctypes.POINTER(StartupInfoEx),
    ctypes.POINTER(ProcessInfo),
]
k.IsProcessInJob.argtypes = [HANDLE, HANDLE, ctypes.POINTER(wintypes.BOOL)]
k.TerminateJobObject.argtypes = [HANDLE, wintypes.UINT]
k.TerminateProcess.argtypes = [HANDLE, wintypes.UINT]
k.WaitForSingleObject.argtypes = [HANDLE, wintypes.DWORD]
k.CloseHandle.argtypes = [HANDLE]


def checked(value: int) -> None:
    if not value:
        raise ctypes.WinError(ctypes.get_last_error())


def create_with_jobs(jobs: list[int]) -> tuple[bool, int, ProcessInfo]:
    length = ctypes.c_size_t()
    k.InitializeProcThreadAttributeList(None, 1, 0, ctypes.byref(length))
    buffer = ctypes.create_string_buffer(length.value)
    checked(k.InitializeProcThreadAttributeList(buffer, 1, 0, ctypes.byref(length)))
    try:
        handles = (HANDLE * len(jobs))(*jobs)
        checked(
            k.UpdateProcThreadAttribute(
                buffer, 0, 0x0002000D, handles, ctypes.sizeof(handles), None, None
            )
        )
        info = StartupInfoEx()
        info.startup.cb = ctypes.sizeof(info)
        info.attributes = ctypes.cast(buffer, ctypes.c_void_p)
        process = ProcessInfo()
        command = ctypes.create_unicode_buffer(
            subprocess.list2cmdline([sys.executable, "-c", "import time; time.sleep(60)"])
        )
        ok = bool(
            k.CreateProcessW(
                sys.executable,
                command,
                None,
                None,
                False,
                0x00080000 | 0x08000000,
                None,
                None,
                ctypes.byref(info),
                ctypes.byref(process),
            )
        )
        return ok, ctypes.get_last_error() if not ok else 0, process
    finally:
        k.DeleteProcThreadAttributeList(buffer)


def main() -> None:
    outer, inner = k.CreateJobObjectW(None, None), k.CreateJobObjectW(None, None)
    if not outer or not inner:
        raise ctypes.WinError(ctypes.get_last_error())
    process = None
    try:
        ok, error, process = create_with_jobs([outer, inner])
        if not ok:
            raise OSError(error, "nested job-list process creation failed")
        memberships = []
        for job in (outer, inner):
            member = wintypes.BOOL()
            checked(k.IsProcessInJob(process.process, job, ctypes.byref(member)))
            memberships.append(bool(member.value))
        assert memberships == [True, True]
        checked(k.TerminateJobObject(inner, 9))
        assert k.WaitForSingleObject(process.process, 5000) == 0
        print(
            json.dumps(
                {
                    "case": "two_nested_jobs",
                    "pid": process.pid,
                    "memberships": memberships,
                    "terminated_after_inner_job": True,
                }
            )
        )
        k.CloseHandle(process.thread)
        k.CloseHandle(process.process)
        process = None
        closed_job = k.CreateJobObjectW(None, None)
        checked(closed_job)
        checked(k.CloseHandle(closed_job))
        ok, error, unexpected = create_with_jobs([closed_job])
        if ok:
            k.TerminateProcess(unexpected.process, 9)
            k.CloseHandle(unexpected.thread)
            k.CloseHandle(unexpected.process)
            raise RuntimeError("invalid job handle unexpectedly accepted")
        print(
            json.dumps(
                {"case": "closed_job_handle", "create_succeeded": ok, "windows_error": error}
            )
        )
    finally:
        if process is not None:
            k.TerminateJobObject(inner, 9)
            k.CloseHandle(process.thread)
            k.CloseHandle(process.process)
        k.CloseHandle(inner)
        k.CloseHandle(outer)


if __name__ == "__main__":
    main()
