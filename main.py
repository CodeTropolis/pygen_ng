# Keep __init__.py (empty for now. future-proofing)
# Use explicit imports for now (clarity)
from utils.check_tool import check_tool
from utils.run_command import run_command
from utils.file_utils import find_dir, write_file
from utils.spinner import Spinner


def setupProject():
    check_tool("node")
    check_tool("npm")
    check_tool("ionic")

    spinner = Spinner()

    enter_directory = input("Enter the name of the directory to find: ")
    working_dir = find_dir(enter_directory)

    if not working_dir:
        print(f"{enter_directory} not found.")
        return

    print(f"{enter_directory} found at {working_dir}")

    project_name = input("Enter the project name: ").strip()
    template = input(
        "Enter Ionic template (blank, tabs, sidemenu) [tabs]: ").strip() or "tabs"

    spinner.start()

    run_command(
        [
            "ionic",
            "start",
            project_name,
            template,
            "--type=angular",
            "--no-interactive"
        ], cwd=working_dir
    )

    spinner.stop()

    project_path = working_dir / project_name
    print(f"Angular Ionic project created at {project_path}")


def main():
    setupProject()


if __name__ == "__main__":
    main()
