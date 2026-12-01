from uuid import UUID, uuid4
from decimal import Decimal
from ..exceptions import (
    NegativeBalanceError,
    InsufficientFundsError,
    InvalidClientNameError,
    InvalidAmountError,
)
from .transaction import Transaction
from .transaction_type import TransactionType


class Client:
    def __init__(
        self,
        name: str,
        balance: Decimal = Decimal("0.00"),
        client_id: UUID | None = None,
    ) -> None:
        self.name = name
        self.id = client_id or uuid4()
        if balance < Decimal("0"):
            raise NegativeBalanceError("Balance cannot be negative")
        self._balance = balance
        self._transactions: list[Transaction] = []

    @property
    def balance(self) -> Decimal:
        return self._balance

    @property
    def name(self) -> str:
        return self._name

    @property
    def transactions(self) -> list[Transaction]:
        return self._transactions

    @name.setter
    def name(self, value: str) -> None:
        if value is None:
            raise InvalidClientNameError("Client name cannot be None")
        if not isinstance(value, str):
            raise InvalidClientNameError("Client name must be a string")
        if not value.strip():
            raise InvalidClientNameError("Client name cannot be empty")
        self._name = value

    def deposit(self, amount: Decimal) -> None:
        if amount <= Decimal("0"):
            raise InvalidAmountError("The deposit amount must be a positive value")
        self._balance += amount
        self._transactions.append(
            Transaction(
                client_name=self.name,
                transaction_type=TransactionType.DEPOSIT,
                amount=amount,
            )
        )

    def withdraw(self, amount: Decimal) -> None:
        if amount <= Decimal("0"):
            raise InvalidAmountError("The payout amount must have a positive value")
        if amount > self._balance:
            raise InsufficientFundsError()
        self._balance -= amount
        self._transactions.append(
            Transaction(
                client_name=self.name,
                transaction_type=TransactionType.WITHDRAWAL,
                amount=amount,
            )
        )

    def generate_statement(self) -> str:
        lines = [f"Statement for {self.name}"]
        transaction: Transaction
        for transaction in self._transactions:
            lines.append(
                f"{transaction.transaction_type.value} | "
                f"{transaction.amount} | "
                f"{transaction.created_at}"
            )
        return "\n".join(lines)

    def __str__(self) -> str:
        return f"{self.name} ({self.balance} PLN)"

    def __repr__(self) -> str:
        return f"Client(id={self.id!r}, name={self.name!r}, balance={self.balance!r})"
