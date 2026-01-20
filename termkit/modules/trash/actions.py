import shutil
import os
from pathlib import Path
from typing import List, Dict, Any
from termkit.core.action import Action
from termkit.core.registry import ActionRegistry
from termkit.core.errors import ActionError

TRASH_DIR = Path.home() / ".termkit" / "trash"

def _get_trash_path(filename: str, action_id: str) -> Path:
    """Generates a unique path in trash for a file."""
    return TRASH_DIR / f"{action_id}_{filename}"

@ActionRegistry.register("trash.put")
def handle_trash_put(action: Action, dry_run: bool):
    """Moves files to trash."""
    files: List[str] = action.payload["files"]
    
    if not dry_run:
        TRASH_DIR.mkdir(parents=True, exist_ok=True)

    for file_path in files:
        src = Path(file_path).absolute()
        if not src.exists():
            # In a real transaction we might rollback, but here we just error
            raise ActionError(f"File not found: {src}")
        
        dest = _get_trash_path(src.name, action.id)
        
        print(f"Trashing {src} -> {dest}")
        if not dry_run:
            shutil.move(str(src), str(dest))

@ActionRegistry.register_inverse("trash.put")
def handle_trash_put_undo(action: Action, dry_run: bool):
    """Restores files from trash (Undo trash.put)."""
    files: List[str] = action.payload["files"]
    
    for file_path in files:
        original_path = Path(file_path).absolute()
        # Reconstruct trash path
        trash_path = _get_trash_path(original_path.name, action.id)
        
        if not trash_path.exists() and not dry_run:
             raise ActionError(f"Trash file not found: {trash_path}")

        print(f"Restoring {trash_path} -> {original_path}")
        if not dry_run:
            if original_path.exists():
                raise ActionError(f"Cannot restore, target exists: {original_path}")
            shutil.move(str(trash_path), str(original_path))


@ActionRegistry.register("trash.restore")
def handle_trash_restore(action: Action, dry_run: bool):
    """Restores a specific item from trash (Forward action)."""
    # This might be tricky because we need to know the original source.
    # Usually 'restore' is just undoing a delete?
    # BUT, the user might want to explicitly 'restore' an old item.
    # If the user says 'restore ID', we are effectively UNDOING that action ID.
    # So 'trash.restore' might actually just be a wrapper around the undo logic 
    # OR it's a specific move from trash back to CWD?
    
    # Let's define 'trash restore' as moving a file currently in trash to a specified location.
    # Payload: source_trash_path, dest_path
    
    src = Path(action.payload["trash_path"])
    dest = Path(action.payload["dest_path"])
    
    print(f"Manually restoring {src} -> {dest}")
    if not dry_run:
        if not src.exists():
             raise ActionError(f"File not found in trash: {src}")
        shutil.move(str(src), str(dest))

@ActionRegistry.register_inverse("trash.restore")
def handle_trash_restore_undo(action: Action, dry_run: bool):
    """Undoes a manual restore (Moves back to trash)."""
    src = Path(action.payload["trash_path"])
    dest = Path(action.payload["dest_path"])
    
    print(f"Undoing restore {dest} -> {src}")
    if not dry_run:
        shutil.move(str(dest), str(src))
