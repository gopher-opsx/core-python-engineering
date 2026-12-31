import subprocess
import sys
import tomllib
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def load_toml(file_path: Path) -> dict[str, Any]:
    with file_path.open("rb") as file:
        return tomllib.load(file)


def inspect_project_configuration() -> None:
    print("\n--- PROJECT CONFIGURATION ---")

    project_file = PROJECT_ROOT / "pyproject.toml"

    configuration = load_toml(project_file)

    project = configuration.get("project", {})

    print(f"Project name: {project.get('name')}")
    print(f"Project version: {project.get('version')}")
    print(f"Required Python: {project.get('requires-python')}")

    dependencies = project.get("dependencies", [])

    print(f"Runtime dependencies: {dependencies}")

    dependency_groups = configuration.get("dependency-groups", {})

    print(f"Dependency groups: {dependency_groups}")


def inspect_python_version() -> None:
    print("\n--- PYTHON VERSION MANAGEMENT ---")

    version_file = PROJECT_ROOT / ".python-version"

    if version_file.is_file():
        requested_version = version_file.read_text(encoding="utf-8").strip()

        print(f"Requested Python: {requested_version}")
    else:
        print("No .python-version file found")

    actual_version = sys.version.split()[0]

    print(f"Running Python: {actual_version}")
    print(f"Python executable: {sys.executable}")


def inspect_lock_file() -> None:
    print("\n--- DEPENDENCY LOCK FILE ---")

    lock_file = PROJECT_ROOT / "uv.lock"

    if not lock_file.is_file():
        print("Lock file not found")
        return

    lock_data = load_toml(lock_file)

    print(f"Lock format version: {lock_data.get('version')}")
    print(f"Python requirement: {lock_data.get('requires-python')}")

    packages = lock_data.get("package", [])

    print(f"Total package records: {len(packages)}")

    for package in packages:
        name = package.get("name", "unknown")
        version = package.get("version", "unknown")

        print(f"  {name} == {version}")


def inspect_virtual_environment() -> None:
    print("\n--- PROJECT VIRTUAL ENVIRONMENT ---")

    environment_path = PROJECT_ROOT / ".venv"

    print(f"Environment path: {environment_path}")
    print(f"Environment exists: {environment_path.is_dir()}")
    print(f"Active environment: {sys.prefix}")
    print(f"Base Python: {sys.base_prefix}")

    is_virtual_environment = sys.prefix != sys.base_prefix

    print(f"Virtual environment active: {is_virtual_environment}")


def inspect_uv() -> None:
    print("\n--- UV COMMAND EXECUTION ---")

    command = ["uv", "--version"]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True,
            timeout=10,
            cwd=PROJECT_ROOT,
        )

        print(f"Command: {' '.join(command)}")
        print(f"Exit code: {result.returncode}")
        print(f"Output: {result.stdout.strip()}")

    except FileNotFoundError:
        print("uv executable was not found")

    except subprocess.CalledProcessError as error:
        print(f"uv failed with exit code: {error.returncode}")
        print(error.stderr)

    except subprocess.TimeoutExpired:
        print("uv command timed out")


def main() -> None:
    print("UV PROJECT INSPECTION")
    print(f"Project root: {PROJECT_ROOT}")

    inspect_project_configuration()

    inspect_python_version()

    inspect_lock_file()

    inspect_virtual_environment()

    inspect_uv()


if __name__ == "__main__":
    main()
