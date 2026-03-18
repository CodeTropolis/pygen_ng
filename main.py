
import os
from pathlib import Path
from typing import Optional


def find_dir(dir: str) -> Path | None:
    home = Path.home()
    directory = home / dir
    return directory if directory.exists() else None


def write_file(dir_path: Path, file_name: str, content: str) -> None:
    file_path = dir_path / file_name
    with open(file_path, 'w') as f:
        f.write(content)


def setupProjectLocation():
    enter_directory = input("Enter the name of the directory to find: ")
    working_dir = find_dir(enter_directory)
    if working_dir:
        print(f"{enter_directory} found at {working_dir}")
        enter_project_folder = input("Enter the name of the project folder: ")
        # Step 1: Build the path
        project_path = working_dir / enter_project_folder
        # Step 2: Create the directory
        project_path.mkdir(exist_ok=True)
        # Step 3 Name the file i.e. README.md
        file_name = input("Enter the file name and extension: ")
        # Step 4 Use the path
        write_file(project_path, file_name, "Test content...")
        print(f"{file_name} created at {project_path}")
    else:
        print(f"{enter_directory} not found.")


def main():
    setupProjectLocation()


if __name__ == "__main__":
    main()
