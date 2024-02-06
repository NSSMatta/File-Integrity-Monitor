import hashlib
import os
import argparse
import sys

def calculate_hash(filepath):
    """Calculate SHA-256 hash of a file."""
    sha256_hash = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except FileNotFoundError:
        return None

def monitor_directory(directory, baseline_file):
    """Compare current file hashes against a saved baseline."""
    print(f"[*] Checking directory: {directory}")
    current_hashes = {}
    
    for root, _, files in os.walk(directory):
        for file in files:
            filepath = os.path.join(root, file)
            current_hashes[filepath] = calculate_hash(filepath)
            
    if not os.path.exists(baseline_file):
        print("[!] Baseline not found. Creating new baseline...")
        with open(baseline_file, "w") as f:
            for filepath, fhash in current_hashes.items():
                f.write(f"{filepath},{fhash}\n")
        print("[+] Baseline created successfully.")
        return
        
    print("[*] Comparing against existing baseline...")
    baseline_hashes = {}
    with open(baseline_file, "r") as f:
        for line in f.readlines():
            filepath, fhash = line.strip().split(",")
            baseline_hashes[filepath] = fhash
            
    # Check for modified or new files
    for filepath, current_hash in current_hashes.items():
        if filepath not in baseline_hashes:
            print(f"[+] NEW FILE: {filepath}")
        elif baseline_hashes[filepath] != current_hash:
            print(f"[!] MODIFIED: {filepath}")
            
    # Check for deleted files
    for filepath in baseline_hashes:
        if filepath not in current_hashes:
            print(f"[-] DELETED: {filepath}")
            
    print("[*] Scan complete.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Basic File Integrity Monitor")
    parser.add_argument("directory", help="Directory to monitor")
    parser.add_argument("-b", "--baseline", default="baseline.txt", help="Path to baseline file")
    args = parser.parse_args()
    
    if not os.path.isdir(args.directory):
        print("[-] Target must be a directory.")
        sys.exit(1)
        
    monitor_directory(args.directory, args.baseline)
