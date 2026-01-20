from pathlib import Path
from .registry import ActionRegistry
from .action import Action
from .errors import ActionError
from ..storage.db import get_db_connection

class UndoEngine:
    def __init__(self, db_path: Path):
        self.db_path = db_path

    def undo_last(self) -> Action:
        """Undoes the last DONE action."""
        with get_db_connection(self.db_path) as conn:
            # Find last DONE action
            row = conn.execute(
                "SELECT * FROM actions WHERE status = 'DONE' AND reversible = 1 ORDER BY timestamp DESC LIMIT 1"
            ).fetchone()
            
            if not row:
                raise ActionError("No actions to undo.")
            
            action = Action.from_db_row(row)
            
            # Execute inverse
            try:
                ActionRegistry.execute_inverse(action)
            except Exception as e:
                 raise ActionError(f"Undo failed for {action.type}: {str(e)}") from e
            
            # Mark as UNDONE
            conn.execute("UPDATE actions SET status = 'UNDONE' WHERE id = ?", (action.id,))
            conn.commit()
            
            return action

    def redo_last(self) -> Action:
        """Redoes the last UNDONE action (most recent first)."""
        # Note: Redo logic usually implies re-doing the most recently undone action.
        # We need to find the most recent 'UNDONE' action.
        
        with get_db_connection(self.db_path) as conn:
            row = conn.execute(
                "SELECT * FROM actions WHERE status = 'UNDONE' ORDER BY timestamp DESC LIMIT 1"
            ).fetchone()

            if not row:
                raise ActionError("No actions to redo.")

            action = Action.from_db_row(row)

            # Execute forward
            try:
                ActionRegistry.execute(action)
            except Exception as e:
                raise ActionError(f"Redo failed for {action.type}: {str(e)}") from e

            # Mark as DONE
            conn.execute("UPDATE actions SET status = 'DONE' WHERE id = ?", (action.id,))
            conn.commit()

            return action
