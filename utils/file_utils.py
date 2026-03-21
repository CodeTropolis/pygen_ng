
from pathlib import Path


def find_dir(dir: str) -> Path | None:
    home = Path.home()
    directory = home / dir
    return directory if directory.exists() else None


def write_file(dir_path: Path, file_name: str, content: str) -> None:
    file_path = dir_path / file_name
    with open(file_path, 'w') as f:
        f.write(content)
