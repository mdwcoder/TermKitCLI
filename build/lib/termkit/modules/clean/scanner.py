from pathlib import Path
from typing import List

# Common junk patterns
JUNK_PATTERNS = [
    "*.tmp",
    "*.temp",
    "*.log",
    "__pycache__",
    ".DS_Store",
    "Thumbs.db",
    "*~" # Backup files
]

def scan_directory(path: Path) -> List[Path]:
    """Scans a directory for common junk files."""
    junk_files = []
    
    if not path.exists():
        return []
    
    # Simple recursive glob for now. 
    # Can ideally use 'rg' or 'fd' if installed, but pure python for portability.
    for pattern in JUNK_PATTERNS:
        # glob is not recursive by default unless we use ** and recursive=True
        # but common patterns are usually flat filenames. 
        # Let's support recursive scan for 2 levels deep to be safe yet performant
        
        # Current dir
        junk_files.extend(list(path.glob(pattern)))
        
        # One level deep
        junk_files.extend(list(path.glob(f"*/{pattern}")))
        
        # Special case for directories like __pycache__
        if pattern == "__pycache__":
             junk_files.extend(list(path.glob(f"**/{pattern}")))

    # Deduplicate
    return list(set(junk_files))
