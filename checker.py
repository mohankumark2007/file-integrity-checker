"""File Integrity Checker: detect changed, missing or new files using SHA-256."""
import hashlib
import json
import sys
from pathlib import Path

MANIFEST = "manifest.json"


def hash_file(path):
    """Return the SHA-256 fingerprint of a file, reading it in 1 MB chunks."""
    sha = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(1024 * 1024):
            sha.update(chunk)
    return sha.hexdigest()


def scan(folder):
    """Fingerprint every file inside the folder."""
    return {
        p.relative_to(folder).as_posix(): hash_file(p)
        for p in sorted(folder.rglob("*"))
        if p.is_file() and p.name not in (MANIFEST, ".DS_Store")
    }


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("save", "check"):
        sys.exit("Usage: python3 checker.py save|check <folder>")

    command, folder = sys.argv[1], Path(sys.argv[2])
    if not folder.is_dir():
        sys.exit(f"Not a folder: {folder}")

    manifest = folder / MANIFEST
    if command == "save":
        files = scan(folder)
        manifest.write_text(json.dumps(files, indent=2))
        print(f"Saved fingerprints of {len(files)} files.")
        return

    if not manifest.exists():
        sys.exit("No manifest found. Run 'save' first.")

    old, new = json.loads(manifest.read_text()), scan(folder)
    changed = [f for f in old if f in new and old[f] != new[f]]
    missing = [f for f in old if f not in new]
    added = [f for f in new if f not in old]

    for label, names in (("CHANGED", changed), ("MISSING", missing), ("NEW", added)):
        for name in names:
            print(f"{label}: {name}")

    if not (changed or missing or added):
        print("All files are intact.")
    else:
        print(f"{len(changed)} changed, {len(missing)} missing, {len(added)} new.")
        sys.exit(1)


if __name__ == "__main__":
    main()
