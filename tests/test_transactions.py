from decimal import Decimal
from datetime import datetime
from uuid import UUID
from simple_banking_system.domain.entities import TransactionType, Client, Transaction
from simple_banking_system.domain.exceptions import (
    InvalidTransactionTypeError,
    InvalidTransactionAmountError,
    InvalidClientNameError,
)
import pytest

TRANSACTION_TYPE_DEPOSIT = TransactionType.DEPOSIT
TRANSACTION_TYPE_WITHDRAWAL = TransactionType.WITHDRAWAL
WITHDRAWAL_AMOUNT = Decimal("100.00")
DEPOSIT_AMOUNT = Decimal("300.00")
INITIAL_BALANCE = Decimal("800.00")
CLIENT_NAME = "Grażyna"


@pytest.fixture
def client():
    return Client(
        CLIENT_NAME,
        INITIAL_BALANCE,
    )


def test_should_create_transaction():
    # Arrange & Act
    transaction = Transaction(
        client_name=CLIENT_NAME,
        transaction_type=TransactionType.DEPOSIT,
        amount=DEPOSIT_AMOUNT,
    )

    # Assert
    assert transaction.client_name == CLIENT_NAME
    assert transaction.transaction_type == TransactionType.DEPOSIT
    assert transaction.amount == DEPOSIT_AMOUNT
    assert isinstance(transaction.id, UUID)
    assert isinstance(transaction.created_at, datetime)


@pytest.mark.parametrize(
    "invalid_transaction_type",
    [
        "NONE",
        None,
        123,
    ],
    ids=[
        "string",
        "none",
        "integer",
    ],
)
def test_should_raise_exception_when_transaction_type_is_invalid(
    invalid_transaction_type,
):
    # Arrange
    expected_message = "Transaction type is not correct"

    # Act & Assert
    with pytest.raises(InvalidTransactionTypeError, match=expected_message):
        Transaction(
            client_name=CLIENT_NAME,
            transaction_type=invalid_transaction_type,
            amount=Decimal("100.00"),
        )


@pytest.mark.parametrize(
    "invalid_amount",
    [
        Decimal("0"),
        Decimal("-1"),
        Decimal("-100"),
    ],
    ids=[
        "amount-zero",
        "amount-minus-one",
        "amount-minus-one-hundred",
    ],
)
def test_should_raise_exception_when_transaction_amount_is_invalid(
    invalid_amount,
):
    # Arrange
    expected_message = "Transaction amount must be grater than 0"

    # Act & Assert
    with pytest.raises(InvalidTransactionAmountError, match=expected_message):
        Transaction(
            client_name=CLIENT_NAME,
            transaction_type=TransactionType.DEPOSIT,
            amount=invalid_amount,
        )


@pytest.mark.parametrize(
    "invalid_name",
    ["", " ", "   "],
    ids=[
        "empty-string",
        "single-space",
        "multiple-spaces",
    ],
)
def test_should_raise_exception_when_client_name_is_empty(invalid_name):
    # Act & Assert
    with pytest.raises(InvalidClientNameError, match="Client name cannot be empty"):
        Client(name=invalid_name, balance=Decimal("100.00"))


def test_should_raise_exception_when_client_name_is_not_string():
    # Arrange
    invalid_name = 123
    expected_message = "Client name must be a string"

    # Act & Assert
    with pytest.raises(InvalidClientNameError, match=expected_message):
        Client(name=invalid_name, balance=Decimal("100.00"))


def test_should_raise_exception_when_client_name_is_none():
    # Arrange
    expected_message = "Client name cannot be None"

    # Act & Assert
    with pytest.raises(InvalidClientNameError, match=expected_message):
        Client(name=None, balance=Decimal("100.00"))
