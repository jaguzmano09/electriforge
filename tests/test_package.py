from importlib import import_module
from pathlib import Path

import electriforge


def test_m0_package_namespaces_import() -> None:
    assert electriforge.__version__ == "0.1.0.dev0"

    for module_name in (
        "electriforge.domain",
        "electriforge.application",
        "electriforge.adapters",
    ):
        module = import_module(module_name)
        assert module.__file__ is not None
        assert Path(module.__file__).is_file()
