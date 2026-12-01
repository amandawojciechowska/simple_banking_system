from .domain_error import DomainError


class InvalidAmountError(DomainError):
    """Raised when amount is not correct."""

    pass
