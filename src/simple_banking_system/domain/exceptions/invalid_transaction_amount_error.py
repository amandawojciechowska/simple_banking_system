from .domain_error import DomainError


class InvalidTransactionAmountError(DomainError):
    """Raised when transaction amount is invalid."""

    def __init__(self) -> None:
        super().__init__("Transaction amount must be grater than 0")
