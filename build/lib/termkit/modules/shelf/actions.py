import shutil
import os
from pathlib import Path
from typing import List
from termkit.core.action import Action
from termkit.core.registry import ActionRegistry
from termkit.core.errors import ActionError

SHELF_DIR = Path.home() / ".termkit" / "shelf"

def _get_shelf_path(filename: str, action_id: str) -> Path:
    return SHELF_DIR / f"{action_id}_{filename}"

@ActionRegistry.register("shelf.put")
def handle_shelf_put(action: Action, dry_run: bool):
    """Moves files to shelf."""
    files: List[str] = action.payload["files"]
    
    if not dry_run:
        SHELF_DIR.mkdir(parents=True, exist_ok=True)
    
    for file_path in files:
        src = Path(file_path).absolute()
        if not src.exists():
            raise ActionError(f"File not found: {src}")
        
        dest = _get_shelf_path(src.name, action.id)
        print(f"Shelving {src} -> {dest}")
        
        if not dry_run:
            shutil.move(str(src), str(dest))

@ActionRegistry.register_inverse("shelf.put")
def handle_shelf_put_undo(action: Action, dry_run: bool):
    """Restores files from shelf (Undo shelf.put)."""
    files: List[str] = action.payload["files"]
    
    for file_path in files:
        original_path = Path(file_path).absolute()
        shelf_path = _get_shelf_path(original_path.name, action.id)
        
        if not shelf_path.exists() and not dry_run:
             raise ActionError(f"Shelf file not found: {shelf_path}")
             
        print(f"Restoring from shelf {shelf_path} -> {original_path}")
        if not dry_run:
            shutil.move(str(shelf_path), str(original_path))
