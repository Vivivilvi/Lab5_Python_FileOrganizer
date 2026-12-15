from pathlib import Path
import shutil
import pandas as pd

def move_files(df: pd.DataFrame, source: Path, target: Path, apply: bool) -> pd.DataFrame:
    source, target = Path(source), Path(target)
    log = []
    for _, row in df.iterrows():
        src = source / row["path"]
        dst_dir = target / row["category"]
        dst = dst_dir / row["name"]
        n = 1
        while dst.exists():
            dst = dst_dir / f"{row['name'].rsplit('.', 1)[0]}_{n}.{row['name'].rsplit('.', 1)[1]}" if "." in row["name"] else dst_dir / f"{row['name']}_{n}"
            n += 1
        if apply:
            dst_dir.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
        log.append({"source": str(src), "target": str(dst), "applied": apply})
    return pd.DataFrame(log)
