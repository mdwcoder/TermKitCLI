import typer
from pathlib import Path
from termkit.storage.db import get_db_connection, DEFAULT_DB_PATH
from termkit.ui.console import console
from rich.table import Table
from datetime import datetime

app = typer.Typer(help="View action history.")

@app.command("list")
def history_list(
    db_path: Path = typer.Option(DEFAULT_DB_PATH, "--db-path")
):
    """Show global action history."""
    if not db_path.exists():
         console.print("No history found.")
         return

    table = Table(title="Action History")
    table.add_column("ID", style="dim", no_wrap=True)
    table.add_column("Type", style="cyan")
    table.add_column("Status", style="magenta")
    table.add_column("Time", style="green")

    with get_db_connection(db_path) as conn:
        rows = conn.execute("SELECT * FROM actions ORDER BY timestamp DESC LIMIT 20").fetchall()
        
        for row in rows:
            dt = datetime.fromtimestamp(row["timestamp"])
            table.add_row(
                row["id"][:8],
                row["type"],
                row["status"],
                dt.strftime("%Y-%m-%d %H:%M:%S")
            )
    
    console.print(table)
