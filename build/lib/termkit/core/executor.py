import json
from .action import Action
from .registry import ActionRegistry
from .errors import ActionError
from ..storage.db import get_db_connection, init_db
from pathlib import Path

class ActionExecutor:
    def __init__(self, db_path: Path):
        self.db_path = db_path
        # Ensure DB exists
        init_db(self.db_path)

    def execute(self, action: Action, dry_run: bool = False):
        """Executes an action and records it if successful and not dry-run."""
        
        # 1. Execute via registry
        try:
            ActionRegistry.execute(action, dry_run=dry_run)
        except Exception as e:
            raise ActionError(f"Execution failed for {action.type}: {str(e)}") from e

        # 2. Record if not dry_run and action is reversible
        if not dry_run and action.reversible:
            self._record_action(action)

    def _record_action(self, action: Action):
        with get_db_connection(self.db_path) as conn:
            conn.execute(
                "INSERT INTO actions (id, type, module, payload, reversible, status, timestamp) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    action.id,
                    action.type,
                    action.module,
                    json.dumps(action.payload),
                    1 if action.reversible else 0,
                    action.status,
                    action.timestamp
                )
            )
            conn.commit()
