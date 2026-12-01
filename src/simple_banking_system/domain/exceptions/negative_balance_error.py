from .domain_error import DomainError


class NegativeBalanceError(DomainError):
    """Raised when balance is negative."""

    pass
