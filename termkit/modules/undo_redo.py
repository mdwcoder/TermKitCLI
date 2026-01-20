import typer
from pathlib import Path
from termkit.core.undo import UndoEngine
from termkit.ui.console import console
from termkit.storage.db import DEFAULT_DB_PATH
# Import modules to ensure handlers are registered
import termkit.modules.trash.actions
import termkit.modules.shelf.actions

app = typer.Typer(help="Undo/Redo actions.")

@app.command()
def undo(
    db_path: Path = typer.Option(DEFAULT_DB_PATH, "--db-path")
):
    """Undo the last action."""
    engine = UndoEngine(db_path)
    try:
        action = engine.undo_last()
        console.print(f"[green]Undid action:[/green] {action.type} ({action.id[:8]})")
    except Exception as e:
        console.print(f"[red]Undo failed: {e}[/red]")

@app.command()
def redo(
    db_path: Path = typer.Option(DEFAULT_DB_PATH, "--db-path")
):
    """Redo the last undone action."""
    engine = UndoEngine(db_path)
    try:
        action = engine.redo_last()
        console.print(f"[green]Redid action:[/green] {action.type} ({action.id[:8]})")
    except Exception as e:
        console.print(f"[red]Redo failed: {e}[/red]")
