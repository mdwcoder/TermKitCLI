import typer
from typing import List
from pathlib import Path
from termkit.core.action import Action
from termkit.core.executor import ActionExecutor
from termkit.ui.console import console
from termkit.storage.db import DEFAULT_DB_PATH
import termkit.modules.shelf.actions

app = typer.Typer(help="Temporary storage shelf.")

@app.command("put")
def shelf_put(
    files: List[Path] = typer.Argument(..., help="Files to put on shelf"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Simulate"),
    db_path: Path = typer.Option(DEFAULT_DB_PATH, "--db-path")
):
    """Move files to the shelf."""
    file_strs = [str(f.absolute()) for f in files]
    
    action = Action(
        type="shelf.put",
        module="shelf",
        payload={"files": file_strs}
    )
    
    executor = ActionExecutor(db_path)
    try:
        executor.execute(action, dry_run=dry_run)
        console.print(f"[green]Shelved {len(files)} files.[/green]")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")

@app.command("list")
def shelf_list():
    """List items on shelf."""
    shelf_dir = Path.home() / ".termkit" / "shelf"
    if not shelf_dir.exists():
        console.print("Shelf is empty.")
        return

    for item in shelf_dir.iterdir():
        console.print(f"{item.name} ({item.stat().st_size} bytes)")
