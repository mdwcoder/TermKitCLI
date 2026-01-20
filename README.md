# TermKitCLI

> **The "Swiss-Army Knife" for your terminal.**  
> Safe, reversible, and productive CLI workflows.

TermKitCLI replaces dangerous shell commands with smart, reversible actions backed by a persistent history engine.

## Features

- **🛡️ Safety First**: Every destructive action is reversible.
- **↩️ Undo/Redo**: Mistakenly deleted a file? Just `termkitcli undo`.
- **🗑️ Smart Trash**: Don't `rm`, use `trash` to safely archive files.
- **📦 Shelf**: Temporarily clear your workspace with `shelf`, restore later.
- **🧹 Clean**: Scan and remove junk files (`.tmp`, `.log`, `__pycache__`) safely.
- **👀 Watch**: Monitor command output with live diffs.

## Installation

The recommended way to install TermKitCLI is using the included installer script. It automatically detects if `pipx` is available (for isolated installation) or sets up a local virtual environment.

```bash
# Clone the repository
git clone https://github.com/yourusername/termkitcli.git
cd termkitcli

# Run the installer
./init.sh

# Verify installation
termkitcli --help
```

## Usage

### Trash (Safe Delete)
Move files to a managed trash directory instead of permanently deleting them.
```bash
termkitcli trash put file.txt
termkitcli trash list
# Undo the last action to restore
termkitcli undo
```

### Shelf (Temporary Storage)
Need to clear your desk but not ready to trash files? Shelf them.
```bash
termkitcli shelf put *.png
termkitcli shelf list
# Restore items when ready
termkitcli undo
```

### Clean (Junk Removal)
Scan your project for temporary files and safely trash them.
```bash
termkitcli clean scan .
termkitcli clean apply .
```

### Watch (Monitoring)
Run a command periodically and see what changes.
```bash
termkitcli watch "ls -la" --every 2 --only-change
```

### Global Commands
```bash
termkitcli history   # View action log
termkitcli undo      # Undo last action
termkitcli redo      # Redo last undone action
```

## Architecture

TermKitCLI uses a **Command Pattern** architecture where every operation is an atomic `Action` stored in a local SQLite database (`~/.termkit/actions.db`). This ensures that the state of your filesystem can always be rolled back.

## License

MIT
