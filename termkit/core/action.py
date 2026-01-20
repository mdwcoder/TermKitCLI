from dataclasses import dataclass, field, asdict
import json
import uuid
import time
from typing import Any, Dict

@dataclass
class Action:
    type: str
    module: str
    payload: Dict[str, Any]
    reversible: bool = True
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    status: str = "DONE"  # DONE, UNDONE
    timestamp: float = field(default_factory=time.time)

    def to_json(self) -> str:
        return json.dumps(asdict(self))

    @classmethod
    def from_db_row(cls, row: dict) -> 'Action':
        return cls(
            id=row['id'],
            type=row['type'],
            module=row['module'],
            payload=json.loads(row['payload']),
            reversible=bool(row['reversible']),
            status=row['status'],
            timestamp=row['timestamp']
        )
