cat > README.md <<'EOF'
# File Integrity Checker

A small Python tool that tells you whether files in a folder were changed, deleted or added.
Useful for checking that video footage copied to a drive is not corrupted.

## Usage

    python3 checker.py save  path/to/folder   # record fingerprints
    python3 checker.py check path/to/folder   # compare later

Needs Python 3.8 or newer. No extra libraries.

## How it works

Each file is passed through SHA-256, which produces a fixed-length fingerprint.
Changing even one byte gives a different fingerprint.

## Limitation

The manifest is stored in the same folder, so someone who can edit your files can also edit it.
It catches accidental corruption. To detect deliberate tampering, keep a copy of the manifest elsewhere.
EOF
git add README.md
git commit -m "Document usage and limitations"
git push