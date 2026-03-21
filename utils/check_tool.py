import os
import subprocess


def check_tool(tool: str):
    env = os.environ.copy()

    try:
        subprocess.run(
            [tool, "--version"],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            env=env
        )
    except Exception:
        print(f"{tool} is not installed or not available in PATH.")
        exit(1)
