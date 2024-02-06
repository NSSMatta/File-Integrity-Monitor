# Basic File Integrity Monitor

A simple, Python-based script that monitors a directory for file changes, creations, and deletions by calculating and comparing SHA-256 hashes.

## Description
This script first creates a baseline of file hashes for a given directory. Subsequent runs compare the current hashes of the files against the saved baseline to detect if any unauthorized changes (modifications, additions, or deletions) have occurred.

## Usage
Run the script with Python 3:
```bash
python fim.py /path/to/monitor
```
