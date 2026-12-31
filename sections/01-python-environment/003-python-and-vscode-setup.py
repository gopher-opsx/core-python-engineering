import os
import platform
import shutil
import sys
from pathlib import Path


def inspect_operating_system() -> None:
    print("\n--- OPERATING SYSTEM ---")

    print(f"System: {platform.system()}")
    print(f"Release: {platform.release()}")
    print(f"Architecture: {platform.machine()}")
    print(f"Platform: {platform.platform()}")


def inspect_python_runtime() -> None:
    print("\n--- PYTHON RUNTIME ---")

    print(f"Implementation: {sys.implementation.name}")
    print(f"Version: {platform.python_version()}")
    print(f"Executable: {sys.executable}")
    print(f"Base prefix: {sys.base_prefix}")
    print(f"Current prefix: {sys.prefix}")


def inspect_virtual_environment() -> None:
    print("\n--- VIRTUAL ENVIRONMENT ---")

    is_virtual_environment = sys.prefix != sys.base_prefix

    environment_path = Path(sys.prefix)

    configuration_file = environment_path / "pyvenv.cfg"

    print(f"Running in virtual environment: {is_virtual_environment}")
    print(f"Environment path: {environment_path}")
    print(f"Configuration file exists: {configuration_file.is_file()}")

    if configuration_file.is_file():
        print("\nEnvironment configuration:")
        print(configuration_file.read_text(encoding="utf-8"))


def inspect_executable_discovery() -> None:
    print("\n--- EXECUTABLE DISCOVERY ---")

    commands = ["python", "python3", "uv", "git", "code"]

    for command in commands:
        executable = shutil.which(command)

        print(f"{command:10} -> {executable or 'Not found on PATH'}")


def inspect_path() -> None:
    print("\n--- SYSTEM PATH ---")

    path_value = os.environ.get("PATH", "")

    path_entries = [entry for entry in path_value.split(os.pathsep) if entry]

    print(f"Total PATH entries: {len(path_entries)}")

    for index, entry in enumerate(path_entries[:5], start=1):
        print(f"{index}. {entry}")


def inspect_project() -> None:
    print("\n--- PROJECT ENVIRONMENT ---")

    working_directory = Path.cwd()

    source_file = Path(__file__).resolve()

    project_file = working_directory / "pyproject.toml"

    print(f"Working directory: {working_directory}")
    print(f"Source file: {source_file}")
    print(f"Project configuration exists: {project_file.is_file()}")


def main() -> None:
    inspect_operating_system()

    inspect_python_runtime()

    inspect_virtual_environment()

    inspect_executable_discovery()

    inspect_path()

    inspect_project()


if __name__ == "__main__":
    main()
