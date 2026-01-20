class TermKitError(Exception):
    """Base class for all TermKitCLI exceptions."""
    pass

class ActionError(TermKitError):
    """Raised when an action fails."""
    pass

class StorageError(TermKitError):
    """Raised when a storage operation fails."""
    pass

class ValidationError(TermKitError):
    """Raised when input validation fails."""
    pass
