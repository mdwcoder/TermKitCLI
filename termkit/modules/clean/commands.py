import typer
from pathlib import Path
from typing import List
from rich.table import Table
from termkit.ui.console import console
from termkit.core.action import Action
from termkit.core.executor import ActionExecutor
from termkit.storage.db import DEFAULT_DB_PATH
from .scanner import scan_directory

app = typer.Typer(help="Clean up junk files.")

@app.command("scan")
def clean_scan(
    path: Path = typer.Argument(Path("."), help="Path to scan"),
):
    """Scan directory for junk files."""
    files = scan_directory(path)
    
    if not files:
        console.print("[green]No junk files found.[/green]")
        return
        
    table = Table(title=f"Junk Found in {path}")
    table.add_column("File", style="yellow")
    table.add_column("Size", style="dim")
    
    total_size = 0
    for f in files:
        if f.is_file():
            size = f.stat().st_size
            total_size += size
            table.add_row(f.name, f"{size} b")
        elif f.is_dir():
             table.add_row(f.name, "DIR")
    
    console.print(table)
    console.print(f"[bold]Total Junk Size:[/bold] {total_size} bytes")
    console.print("[dim]Run 'termkitcli clean apply' to trash these files.[/dim]")

@app.command("apply")
def clean_apply(
    path: Path = typer.Argument(Path("."), help="Path to clean"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Simulate"),
    db_path: Path = typer.Option(DEFAULT_DB_PATH, "--db-path")
):
    """Move junk files to trash."""
    # Re-scan to be safe
    files = scan_directory(path)
    
    if not files:
        console.print("Nothing to clean.")
        return

    # Filter out directories for now as shutil.move handles them but trash logic might be simpler strictly with files
    # Actually trash.put handles files/dirs fine.
    
    file_strs = [str(f.absolute()) for f in files]
    
    console.print(f"Identify {len(files)} junk items.")
    
    # Reuse trash module!
    # We construct a trash.put action.
    
    action = Action(
        type="trash.put",
        module="trash",
        payload={"files": file_strs}
    )
    
    executor = ActionExecutor(db_path)
    try:
        executor.execute(action, dry_run=dry_run)
        console.print(f"[green]Cleaned up {len(files)} items (moved to Trash).[/green]")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")
