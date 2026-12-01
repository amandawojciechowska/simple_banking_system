from dataclasses import dataclass, field
from uuid import UUID, uuid4
from decimal import Decimal
from datetime import datetime
from .transaction_type import TransactionType
from ..exceptions.invalid_transaction_amount_error import InvalidTransactionAmountError
from ..exceptions.invalid_transaction_type_error import InvalidTransactionTypeError
from ..exceptions.invalid_client_name_error import InvalidClientNameError


@dataclass
class Transaction:
    client_name: str
    transaction_type: TransactionType
    amount: Decimal

    id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        self._validate_client_name()
        self._validate_transaction_type()
        self._validate_amount()

    def _validate_client_name(self) -> None:
        if not self.client_name or not self.client_name.strip():
            raise InvalidClientNameError()

    def _validate_transaction_type(self) -> None:
        if not isinstance(self.transaction_type, TransactionType):
            raise InvalidTransactionTypeError()

    def _validate_amount(self) -> None:
        if self.amount <= Decimal("0"):
            raise InvalidTransactionAmountError()
