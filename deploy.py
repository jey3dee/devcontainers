import os
import shutil
import subprocess
from pathlib import Path
from typing import Dict, List


def get_git_config(key: str) -> str:
    """Retrieve a global configuration value from Git.

    Args:
        key (str): The git configuration key to look up (e.g., 'user.name').

    Returns:
        str: The configuration value if found, otherwise an empty string.
    """
    try:
        result = subprocess.run(
            ["git", "config", "--global", key],
            capture_output=True,
            text=True,
            check=True,
        )
        return result.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""


def get_container_blueprints(base_dir: str = "./containers") -> List[Path]:
    """Locate all directories containing a pyproject.toml template file.

    Args:
        base_dir (str): The root directory to scan for blueprint configurations.
            Defaults to "./containers".

    Returns:
        List[Path]: A sorted list of Path objects pointing to valid blueprint roots.
    """
    base_path = Path(base_dir)
    if not base_path.exists():
        print(f"Error: Base directory '{base_dir}' does not exist.")
        return []

    blueprints = [
        p.parent
        for p in base_path.rglob("pyproject.toml")
        if p.parent.is_dir()
    ]
    return sorted(blueprints)


def interactive_selection(blueprints: List[Path], base_dir: str = "./containers") -> Path:
    """Display available blueprints and prompt the user to select one.

    Args:
        blueprints (List[Path]): A list of Path objects representing available setups.
        base_dir (str): The base directory path used to strip prefixes for display.
            Defaults to "./containers".

    Returns:
        Path: The Path object of the selected blueprint configuration.
    """
    base_path = Path(base_dir)
    print("\n--- Discovered Container Blueprints ---")
    for idx, path in enumerate(blueprints, 1):
        display_name = path.relative_to(base_path)
        print(f"[{idx}] {display_name}")

    while True:
        try:
            choice = int(input("\nSelect a container blueprint (number): ").strip() or "1")
            if 1 <= choice <= len(blueprints):
                return blueprints[choice - 1]
            print(f"Please enter a number between 1 and {len(blueprints)}.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def copy_blueprint_files(source_dir: Path, target_dir: Path) -> None:
    """Recursively copy blueprint files to the target directory.

    Excludes version control and internal history caches from duplication.

    Args:
        source_dir (Path): The source blueprint folder path.
        target_dir (Path): The destination directory folder path.
    """
    print(f"\nCopying files to '{target_dir.resolve()}'...")

    for item in source_dir.rglob("*"):
        relative_path = item.relative_to(source_dir)
        dest_item = target_dir / relative_path

        if item.is_dir():
            dest_item.mkdir(parents=True, exist_ok=True)
        elif item.is_file():
            dest_item.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, dest_item)


def replace_parameters_in_target(target_dir: Path, params: Dict[str, str]) -> None:
    """Perform in-place string replacement for placeholder templates within text files.

    Args:
        target_dir (Path): The destination directory containing copied files.
        params (Dict[str, str]): A mapping dictionary of placeholders to replacement strings.
    """
    print("\nCustomizing configuration parameters...")

    for item in target_dir.rglob("*"):
        if item.is_file():
            try:
                content = item.read_text(encoding="utf-8")
                updated_content = content
                for placeholder, value in params.items():
                    updated_content = updated_content.replace(placeholder, value)

                if updated_content != content:
                    item.write_text(updated_content, encoding="utf-8")
                    print(f" -> Updated placeholders in: {item.relative_to(target_dir)}")
            except (UnicodeDecodeError, PermissionError):
                continue


def main() -> None:
    """Orchestrate the interactive project setup process."""
    default_project_name = "My new project"
    default_description = "My latest project."
    default_author = get_git_config("user.name")
    default_email = get_git_config("user.email")

    blueprints = get_container_blueprints()
    if not blueprints:
        print("No container setups found containing a pyproject.toml.")
        return

    selected_source = interactive_selection(blueprints)

    print("\n--- Project Customization Parameters ---")
    project_name = input(f"Enter <PROJECT_NAME> [{default_project_name}]: ").strip() or default_project_name
    description = input(f"Enter <DESCRIPTION> [{default_description}]: ").strip() or default_description

    author_prompt = f"Enter <AUTHOR> [{default_author}]: " if default_author else "Enter <AUTHOR>: "
    author = input(author_prompt).strip() or default_author

    email_prompt = f"Enter <EMAIL> [{default_email}]: " if default_email else "Enter <EMAIL>: "
    email = input(email_prompt).strip() or default_email

    sanitized_target_name = project_name.lower().replace(" ", "-")
    default_target_path = f"./{sanitized_target_name}"
    target_input = input(f"\nEnter the target directory path [{default_target_path}]: ").strip() or default_target_path
    target_dir = Path(target_input)

    copy_blueprint_files(selected_source, target_dir)

    project_name_snake = project_name.lower().replace(" ", "_").replace("-", "_")

    params = {
        "<PROJECT_NAME>": project_name,
        "<PROJECT_NAME_SNAKE>": project_name_snake,
        "<DESCRIPTION>": description,
        "<AUTHOR>": author,
        "<EMAIL>": email,
    }

    replace_parameters_in_target(target_dir, params)
    print("\n🚀 Initialization completed successfully.")


if __name__ == "__main__":
    main()

