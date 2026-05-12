"""File I/O utilities shared across all sub-agents."""
import json
from pathlib import Path


def save_markdown(content: str, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"  Đã lưu: {path.relative_to(path.parent.parent)}")


def save_json(data: dict | list, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"  Đã lưu: {path.relative_to(path.parent.parent)}")


def load_json(path: Path) -> dict | list:
    if path.exists():
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def load_file(path: Path) -> str:
    if path.exists():
        return path.read_text(encoding="utf-8")
    return ""


def list_files(directory: Path, pattern: str = "*.md") -> list[Path]:
    if directory.exists():
        return sorted(directory.glob(pattern))
    return []
