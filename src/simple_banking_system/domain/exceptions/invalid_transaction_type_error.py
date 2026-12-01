from .domain_error import DomainError


class InvalidTransactionTypeError(DomainError):
    """Raised when transaction type is not correct"""

    def __init__(self) -> None:
        super().__init__("Transaction type is not correct")
