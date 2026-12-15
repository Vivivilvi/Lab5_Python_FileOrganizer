from pathlib import Path
import pandas as pd
from .config import SYSTEM_FILES, load_extensions_map

def classify(ext: str, ext_map: dict) -> str:
    ext = ext.lower()
    for category, exts in ext_map.items():
        if ext in [e.lower() for e in exts]:
            return category
    return "Other"

def scan_directory(root: Path, ext_map: dict | None = None) -> pd.DataFrame:
    root = Path(root)
    if not root.exists():
        raise FileNotFoundError(f"Папка не знайдена: {root}")
    ext_map = ext_map or load_extensions_map(root / "config" / "extensions_map.json")
    rows = []
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        if p.name in SYSTEM_FILES:
            continue
        ext = p.suffix.lower()
        rows.append({
            "path": str(p.relative_to(root)),
            "name": p.name,
            "extension": ext,
            "category": classify(ext, ext_map),
            "size_bytes": p.stat().st_size,
            "modified": pd.to_datetime(p.stat().st_mtime, unit="s"),
        })
    return pd.DataFrame(rows)
