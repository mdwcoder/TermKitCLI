from typing import Callable, Dict, Optional, Any
from .action import Action
from .errors import ActionError

# Handlers take an Action object and perform the operation (or reverse it)
ActionHandler = Callable[[Action, bool], None] # action, dry_run

class ActionRegistry:
    _handlers: Dict[str, ActionHandler] = {}
    _inverse_handlers: Dict[str, ActionHandler] = {}

    @classmethod
    def register(cls, action_type: str):
        """Decorator to register an action handler."""
        def decorator(func: ActionHandler):
            cls._handlers[action_type] = func
            return func
        return decorator

    @classmethod
    def register_inverse(cls, action_type: str):
        """Decorator to register an inverse action handler."""
        def decorator(func: ActionHandler):
            cls._inverse_handlers[action_type] = func
            return func
        return decorator

    @classmethod
    def get_handler(cls, action_type: str) -> Optional[ActionHandler]:
        return cls._handlers.get(action_type)

    @classmethod
    def get_inverse_handler(cls, action_type: str) -> Optional[ActionHandler]:
        return cls._inverse_handlers.get(action_type)

    @classmethod
    def execute(cls, action: Action, dry_run: bool = False):
        handler = cls.get_handler(action.type)
        if not handler:
            raise ActionError(f"No handler registered for action type: {action.type}")
        handler(action, dry_run)

    @classmethod
    def execute_inverse(cls, action: Action, dry_run: bool = False):
        handler = cls.get_inverse_handler(action.type)
        if not handler:
            raise ActionError(f"No inverse handler registered for action type: {action.type}")
        handler(action, dry_run)
