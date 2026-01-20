import difflib
from rich.console import Console
from rich.syntax import Syntax
from rich.panel import Panel

console = Console()

def get_diff_text(old: str, new: str) -> str:
    """Generates a colored diff string."""
    diff_lines = list(difflib.unified_diff(
        old.splitlines(),
        new.splitlines(),
        fromfile='Previous',
        tofile='Current',
        lineterm=''
    ))
    
    if not diff_lines:
        return "No Changes"

    # Colorize manually or return as text to be highlighted?
    # Rich doesn't have a 'diff' lexer natively supported easily without pygments
    # But usually 'diff' works with Syntax if available.
    return "\n".join(diff_lines)

def print_diff(old: str, new: str, title: str = "Diff"):
    """Prints a styled diff to the console."""
    diff_text = get_diff_text(old, new)
    
    # Use 'diff' lexer for highlighting
    syntax = Syntax(diff_text, "diff", theme="monokai", line_numbers=False)
    console.print(Panel(syntax, title=title))
