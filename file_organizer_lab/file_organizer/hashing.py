from pathlib import Path
import hashlib

def sha256_file(path: Path, chunk_size: int = 65536) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            h.update(chunk)
    return h.hexdigest()
