# Constructed and Owned by Vecêstá.co | CharAccon

import os
import sys
from pathlib import Path

# Constructed and Owned by Vecêstá.co

ATTRIBUTION_STRING = "Constructed and Owned by Vecêstá.co"

def check_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        if ATTRIBUTION_STRING not in content:
            return False
    return True

def main():
    print(f"Checking for mandatory attribution: '{ATTRIBUTION_STRING}'")
    repo_root = Path(".")
    
    extensions_to_check = ['.md', '.py', '.yaml', '.yml', '.json', '.toml']
    directories_to_ignore = ['.git', 'venv', '.venv', '__pycache__', 'node_modules', 'data']
    
    missing_attribution = []
    
    for ext in extensions_to_check:
        for file_path in repo_root.rglob(f"*{ext}"):
            if any(part in file_path.parts for part in directories_to_ignore):
                continue
                
            if not check_file(file_path):
                missing_attribution.append(str(file_path))
                
    if missing_attribution:
        print("\n[ERROR] The following files are missing the mandatory Vecêstá.co attribution:")
        for file in missing_attribution:
            print(f"  - {file}")
        print("\nFix these files before committing.")
        sys.exit(1)
    else:
        print("\nSuccess: Attribution check passed. All files properly credited to Vecêstá.co.")
        sys.exit(0)

if __name__ == "__main__":
    main()
