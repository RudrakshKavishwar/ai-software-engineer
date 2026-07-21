class GarbageNotFoundError(Exception):
    """Raised when garbage item is not found in database."""
    pass

class GarbageCreationError(Exception):
    """Raised when failed to create garbage item."""
    pass

class GarbageUpdateError(Exception):
    """Raised when failed to update garbage item."""
    pass

class GarbageDeletionError(Exception):
    """Raised when failed to delete garbage item."""
    pass

class DatabaseConnectionError(Exception):
    """Raised when database connection fails."""
    pass

class InvalidGarbageDataError(Exception):
    """Raised when garbage data is invalid."""
    pass

class GarbageAlreadyExistsError(Exception):
    """Raised when garbage item already exists."""
    pass