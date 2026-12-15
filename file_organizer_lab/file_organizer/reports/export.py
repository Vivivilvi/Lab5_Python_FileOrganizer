from pathlib import Path
import json
import pandas as pd

def save_reports(df: pd.DataFrame, dups: dict, lost: int, out_dir: Path):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_dir / "summary.csv", index=False)
    report = {
        "total_files": len(df),
        "duplicates_groups": len(dups),
        "lost_space_bytes": lost,
        "duplicates": dups,
    }
    with (out_dir / "summary.json").open("w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
