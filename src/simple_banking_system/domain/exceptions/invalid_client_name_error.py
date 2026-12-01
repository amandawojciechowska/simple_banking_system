from .domain_error import DomainError


class InvalidClientNameError(DomainError):
    """Raised when client name is not correct."""

    pass
