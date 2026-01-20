import typer
from typing import List, Optional
from pathlib import Path
from termkit.core.action import Action
from termkit.core.executor import ActionExecutor
from termkit.ui.console import console
from termkit.storage.db import DEFAULT_DB_PATH
# Import actions to register them
import termkit.modules.trash.actions

app = typer.Typer(help="Manage trash.")

@app.command("put")
def trash_put(
    files: List[Path] = typer.Argument(..., help="Files to trash"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Simulate"),
    db_path: Path = typer.Option(DEFAULT_DB_PATH, "--db-path")
):
    """Move files to the trash."""
    file_strs = [str(f.absolute()) for f in files]
    
    action = Action(
        type="trash.put",
        module="trash",
        payload={"files": file_strs}
    )
    
    executor = ActionExecutor(db_path)
    try:
        executor.execute(action, dry_run=dry_run)
        console.print(f"[green]Trashed {len(files)} files.[/green]")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")

@app.command("list")
def trash_list():
    """List files in trash."""
    trash_dir = Path.home() / ".termkit" / "trash"
    if not trash_dir.exists():
        console.print("Trash is empty.")
        return

    for item in trash_dir.iterdir():
        console.print(f"{item.name} ({item.stat().st_size} bytes)")

@app.command("restore")
def trash_restore(
    ctx: typer.Context,
    action_id: str = typer.Argument(..., help="ID of the trash action to undo")
):
    """Restore files by undoing the trash action."""
    # This is effectively an alias for 'undo <ID>' but specific to trash items?
    # Or should it list trashed items and let you pick?
    # For now, let's defer to the global undo for reversing actions, 
    # but maybe we can implement a specific 'restore by file name' later.
    console.print("[yellow]Use 'termkitcli undo' to restore recent trash actions.[/yellow]")
