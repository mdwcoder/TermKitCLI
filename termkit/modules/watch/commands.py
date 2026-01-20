import typer
import time
import subprocess
from rich.console import Console
from rich.live import Live
from rich.panel import Panel

app = typer.Typer(help="Watch command execution.")
console = Console()

@app.command()
def run(
    command: str = typer.Argument(..., help="Command to watch"),
    every: int = typer.Option(2, "--every", help="Interval in seconds"),
    only_change: bool = typer.Option(False, "--only-change", help="Only show output if it changes")
):
    """
    Run a command periodically and show output.
    """
    last_output = ""
    
    try:
        # We use a loop. A more advanced version might use rich 'Live' display
        # but for now a simple printing loop is safer for "only-change".
        while True:
            try:
                result = subprocess.run(
                    command, 
                    shell=True, 
                    capture_output=True, 
                    text=True,
                    check=False
                )
                current_output = result.stdout + result.stderr
            except Exception as e:
                current_output = f"Error executing command: {e}"

            timestamp = time.strftime("%H:%M:%S")
            
            if only_change:
                if current_output != last_output:
                     from termkit.ui.diff import print_diff
                     print_diff(last_output, current_output, title=f"Watch Update: {command} @ {timestamp}")
                     last_output = current_output
            else:
                 console.clear() 
                 console.print(Panel(current_output, title=f"Watch: {command} @ {timestamp}"))

            time.sleep(every)

    except KeyboardInterrupt:
        console.print("\n[yellow]Watch stopped.[/yellow]")
