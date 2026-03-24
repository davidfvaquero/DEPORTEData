from pathlib import Path


def list_raw_files(raw_dir: Path) -> list[Path]:
    raw_dir.mkdir(parents=True, exist_ok=True)
    return sorted(path for path in raw_dir.iterdir() if path.is_file())

