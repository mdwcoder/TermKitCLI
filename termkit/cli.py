import typer
from typing import Optional
from pathlib import Path
from termkit.storage.db import DEFAULT_DB_PATH
from termkit.ui.console import console

app = typer.Typer(help="TermKitCLI: Safe, reversible terminal actions.")

@app.callback()
def main(
    dry_run: bool = typer.Option(False, "--dry-run", help="Simulate actions without making changes."),
    db_path: Path = typer.Option(DEFAULT_DB_PATH, "--db-path", help="Path to the actions database.")
):
    """
    TermKitCLI - The safe action engine.
    """
    pass

def safe_execution_wrapper():
    """Wrapper to handle known errors globally."""
    from termkit.core.errors import TermKitError
    try:
        app()
    except TermKitError as e:
        console.print(f"[bold red]TermKit Error:[/bold red] {e}")
        raise typer.Exit(code=1)
    except Exception as e:
        console.print(f"[bold red]Unexpected Error:[/bold red] {e}")
        # In debug mode we might want stack trace, but for now just print
        raise typer.Exit(code=1)

if __name__ == "__main__":
    safe_execution_wrapper()
from termkit.modules.trash import commands as trash_commands
from termkit.modules.shelf import commands as shelf_commands
from termkit.modules.history import commands as history_commands
from termkit.modules.watch import commands as watch_commands
from termkit.modules.clean import commands as clean_commands
from termkit.modules.undo_redo import undo, redo

app.add_typer(trash_commands.app, name="trash")
app.add_typer(shelf_commands.app, name="shelf")
app.add_typer(history_commands.app, name="history")
app.add_typer(watch_commands.app, name="watch")
app.add_typer(clean_commands.app, name="clean")

app.command("undo")(undo)
app.command("redo")(redo)

@app.command()
def info():
    """Show system info."""
    console.print("[bold green]TermKitCLI System Ready[/bold green]")
    console.print(f"DB Path: {DEFAULT_DB_PATH}")

if __name__ == "__main__":
    app()
