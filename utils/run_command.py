import subprocess

from utils.spinner import Spinner


def run_command(command: list[str], cwd=None):
    try:
        subprocess.run(command, check=True, cwd=cwd)
    except subprocess.CalledProcessError as e:
        Spinner.stop()
        print(f"Command failed: {e}")
        raise SystemExit(1)
    except FileNotFoundError:
        Spinner.stop()
        print(f"Command not found: {command[0]}")
        raise SystemExit(1)
