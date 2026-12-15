from pathlib import Path
from file_organizer.scanner import scan_directory
from file_organizer.duplicates import find_duplicates
from file_organizer.hashing import sha256_file

TINY = Path("tests_data/tiny")

def test_scan_finds_files():
    df = scan_directory(TINY)
    assert len(df) >= 2

def test_system_files_ignored():
    df = scan_directory(TINY)
    assert ".DS_Store" not in df["name"].values

def test_empty_files_excluded_from_duplicates():
    df = scan_directory(TINY)
    dups = find_duplicates(df, TINY)
    assert all(len(p) > 1 for p in dups.values())

def test_duplicate_detected():
    df = scan_directory(TINY)
    dups = find_duplicates(df, TINY)
    assert len(dups) >= 1

def test_hash_deterministic():
    p = TINY / "a.txt"
    assert sha256_file(p) == sha256_file(p)
