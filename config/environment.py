import json
import os
import platform
import subprocess
from importlib.metadata import PackageNotFoundError, version


def _get_package_version(package_name):
    try:
        return version(package_name)
    except PackageNotFoundError:
        return None


def _get_openssl_version():
    try:
        result = subprocess.run(
            ["openssl", "version"],
            capture_output=True,
            text=True,
            check=True,
        )
        return result.stdout.strip()
    except (subprocess.SubprocessError, FileNotFoundError):
        return None


def _get_selection_label(input_selection):
    labels = {
        "all": "Toate fișierele",
        "1mb": "Fișier 1 MB",
        "4mb": "Fișier 4 MB",
        "16mb": "Fișier 16 MB",
        "32mb": "Fișier 32 MB",
        "64mb": "Fișier 64 MB",
        "128mb": "Fișier 128 MB",
    }
    return labels.get(input_selection, input_selection)


def collect_environment_metadata(input_selection, input_files, repeats, warmup_runs):
    metadata = {
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "platform_system": platform.system(),
        "platform_release": platform.release(),
        "platform_version": platform.version(),
        "machine_arch": platform.machine(),
        "processor": platform.processor(),
        "cpu_count": os.cpu_count(),
        "openssl_version": _get_openssl_version(),
        "package_versions": {
            "cryptography": _get_package_version("cryptography"),
            "pycryptodome": _get_package_version("pycryptodome"),
            "pynacl": _get_package_version("PyNaCl"),
        },
        "benchmark_config": {
            "input_selection": input_selection,
            "input_selection_label": _get_selection_label(input_selection),
            "input_files": [
                {
                    "name": input_file.name,
                    "size_bytes": input_file.stat().st_size,
                }
                for input_file in input_files
            ],
            "repeats": repeats,
            "warmup_runs": warmup_runs,
            "library_order_strategy": "deterministic_rotation",
        },
    }

    return json.dumps(metadata, ensure_ascii=False, indent=2)