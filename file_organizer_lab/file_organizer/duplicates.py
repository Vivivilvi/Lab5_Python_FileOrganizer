from pathlib import Path
import pandas as pd
from .hashing import sha256_file

def find_duplicates(df: pd.DataFrame, root: Path) -> dict:
    root = Path(root)
    result = {}
    candidates = df[df["size_bytes"] > 0].groupby("size_bytes")
    for size, group in candidates:
        if len(group) < 2:
            continue
        by_hash = {}
        for _, row in group.iterrows():
            h = sha256_file(root / row["path"])
            by_hash.setdefault(h, []).append(row["path"])
        for h, paths in by_hash.items():
            if len(paths) > 1:
                result[h] = paths
    return result

def lost_space(dups: dict, root: Path) -> int:
    total = 0
    for paths in dups.values():
        size = (Path(root) / paths[0]).stat().st_size
        total += size * (len(paths) - 1)
    return total
