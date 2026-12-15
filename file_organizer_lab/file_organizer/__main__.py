import argparse
from pathlib import Path
from .scanner import scan_directory
from .duplicates import find_duplicates, lost_space
from .mover import move_files
from .reports import category_summary, save_reports

def main():
    parser = argparse.ArgumentParser(prog="file_organizer")
    sub = parser.add_subparsers(dest="command", required=True)

    p_scan = sub.add_parser("scan")
    p_scan.add_argument("--source", required=True)

    p_dup = sub.add_parser("duplicates")
    p_dup.add_argument("--source", required=True)

    p_org = sub.add_parser("organize")
    p_org.add_argument("--source", required=True)
    p_org.add_argument("--target", required=True)
    p_org.add_argument("--dry-run", action="store_true", default=True)
    p_org.add_argument("--apply", action="store_true")

    args = parser.parse_args()
    source = Path(args.source)

    if args.command == "scan":
        df = scan_directory(source)
        print(category_summary(df))
    elif args.command == "duplicates":
        df = scan_directory(source)
        dups = find_duplicates(df, source)
        print("Групи дублікатів:", dups)
        print("Втрачено байт:", lost_space(dups, source))
    elif args.command == "organize":
        df = scan_directory(source)
        apply = args.apply and not args.dry_run
        log = move_files(df, source, Path(args.target), apply=apply)
        out = Path("output")
        out.mkdir(exist_ok=True)
        log.to_csv(out / "moves_log.csv", index=False)
        print("Режим:", "APPLY" if apply else "DRY-RUN")
        print(log.head())

if __name__ == "__main__":
    main()
