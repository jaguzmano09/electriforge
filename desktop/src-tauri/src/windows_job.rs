//! Windows-only experimental worker lifetime management.
use std::mem::{size_of, zeroed};
use std::os::windows::io::AsRawHandle;
use std::os::windows::process::CommandExt;
use std::process::{Child, Command};
use std::ptr::null;
use windows_sys::Win32::Foundation::{CloseHandle, HANDLE, INVALID_HANDLE_VALUE};
use windows_sys::Win32::System::Diagnostics::ToolHelp::{
    CreateToolhelp32Snapshot, Thread32First, Thread32Next, THREADENTRY32, TH32CS_SNAPTHREAD,
};
use windows_sys::Win32::System::JobObjects::{
    AssignProcessToJobObject, CreateJobObjectW, SetInformationJobObject,
    JobObjectExtendedLimitInformation, JOBOBJECT_EXTENDED_LIMIT_INFORMATION,
    JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE,
};
use windows_sys::Win32::System::Threading::{OpenThread, ResumeThread, THREAD_SUSPEND_RESUME};

const CREATE_SUSPENDED: u32 = 0x00000004;

pub struct Job(HANDLE);

impl Drop for Job {
    fn drop(&mut self) { unsafe { CloseHandle(self.0); } }
}

fn error(context: &str) -> String {
    format!("{context}: {}", std::io::Error::last_os_error())
}

pub fn launch(command: &mut Command) -> Result<(Child, Job), String> {
    // SAFETY: handles are checked and owned by RAII wrappers; structures have the Win32 layout.
    unsafe {
        let raw_job = CreateJobObjectW(null(), null());
        if raw_job.is_null() { return Err(error("Unable to create worker job")); }
        let job = Job(raw_job);
        let mut limits: JOBOBJECT_EXTENDED_LIMIT_INFORMATION = zeroed();
        limits.BasicLimitInformation.LimitFlags = JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE;
        if SetInformationJobObject(job.0, JobObjectExtendedLimitInformation,
            &limits as *const _ as _, size_of::<JOBOBJECT_EXTENDED_LIMIT_INFORMATION>() as u32) == 0 {
            return Err(error("Unable to configure worker job"));
        }
        command.creation_flags(CREATE_SUSPENDED);
        let mut child = command.spawn().map_err(|e| format!("Unable to start worker: {e}"))?;
        let result = (|| {
            if AssignProcessToJobObject(job.0, child.as_raw_handle() as HANDLE) == 0 {
                return Err(error("Unable to contain worker"));
            }
            let snapshot = CreateToolhelp32Snapshot(TH32CS_SNAPTHREAD, 0);
            if snapshot == INVALID_HANDLE_VALUE { return Err(error("Unable to inspect worker thread")); }
            let snapshot = Job(snapshot);
            let mut entry: THREADENTRY32 = zeroed();
            entry.dwSize = size_of::<THREADENTRY32>() as u32;
            let mut found = Thread32First(snapshot.0, &mut entry);
            let mut thread_id = None;
            while found != 0 {
                if entry.th32OwnerProcessID == child.id() {
                    if thread_id.replace(entry.th32ThreadID).is_some() {
                        return Err("Unexpected worker thread count".into());
                    }
                }
                found = Thread32Next(snapshot.0, &mut entry);
            }
            let thread_id = thread_id.ok_or("Worker thread unavailable")?;
            let thread = OpenThread(THREAD_SUSPEND_RESUME, 0, thread_id);
            if thread.is_null() { return Err(error("Unable to open worker thread")); }
            let thread = Job(thread);
            if ResumeThread(thread.0) != 1 { return Err(error("Unable to resume worker")); }
            Ok(())
        })();
        if let Err(err) = result {
            let _ = child.kill();
            let _ = child.wait();
            return Err(err);
        }
        Ok((child, job))
    }
}
