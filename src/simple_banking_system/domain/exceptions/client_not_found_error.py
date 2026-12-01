from .domain_error import DomainError


class ClientNotFoundError(DomainError):
    """Raised when client with specific id is not found"""

    pass
