from pathlib import Path
import json

SYSTEM_FILES = {".DS_Store", "Thumbs.db", "desktop.ini"}
DEFAULT_EXT_MAP = {
    "Documents": [".pdf", ".docx", ".txt", ".md"],
    "Images": [".jpg", ".png", ".jpeg", ".gif"],
    "Media": [".mp3", ".mp4", ".avi"],
    "Archives": [".zip", ".rar", ".7z"],
    "Projects": [".py", ".js", ".html"],
}

def load_extensions_map(config_path: Path) -> dict:
    if config_path.exists():
        with config_path.open(encoding="utf-8") as f:
            return json.load(f)
    return DEFAULT_EXT_MAP
