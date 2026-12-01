from simple_banking_system.domain.entities import Client, TransactionType, Transaction
from simple_banking_system.domain.exceptions import (
    InvalidClientNameError,
    NegativeBalanceError,
    InvalidAmountError,
    InsufficientFundsError,
)
from decimal import Decimal
from uuid import UUID
from datetime import datetime
import pytest

CLIENT_NAME = "Janusz"
INITIAL_BALANCE = Decimal("100.00")
TRANSACTION_TYPE_DEPOSIT = TransactionType.DEPOSIT
TRANSACTION_TYPE_WITHDRAWAL = TransactionType.WITHDRAWAL
WITHDRAWAL_AMOUNT = Decimal("100.00")
DEPOSIT_AMOUNT = Decimal("300.00")


@pytest.fixture
def client():
    return Client(
        CLIENT_NAME,
        INITIAL_BALANCE,
    )


def test_should_create_client(client):
    # Arrange, Act & Assert
    assert isinstance(client.id, UUID)
    assert client.name == CLIENT_NAME
    assert client.balance == INITIAL_BALANCE
    assert len(client.transactions) == 0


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


def test_should_create_client_with_zero_balance():
    # Arrange & Act
    client = Client(
        name=CLIENT_NAME,
        balance=Decimal("0.00"),
    )

    # Assert
    assert client.balance == Decimal("0.00")


def test_should_raise_exception_when_balance_is_negative_value():
    # Arrange
    invalid_balance = Decimal("-100.00")

    # Act & Assert
    with pytest.raises(NegativeBalanceError, match="Balance cannot be negative"):
        Client(name=CLIENT_NAME, balance=invalid_balance)


def test_should_deposit_money(client):
    # Arrange
    deposit = Decimal("300.00")

    # Act
    client.deposit(deposit)

    # Assert
    assert client.balance == Decimal("400.00")
    assert len(client.transactions) == 1
    transaction = client.transactions[0]
    assert isinstance(transaction.id, UUID)
    assert transaction.amount == Decimal("300.00")
    assert transaction.transaction_type == TransactionType.DEPOSIT


@pytest.mark.parametrize(
    "invalid_deposit",
    [
        Decimal("0.00"),
        Decimal("-100.00"),
    ],
    ids=[
        "deposit=0.00",
        "deposit=-100.00",
    ],
)
def test_should_raise_exception_when_deposit_amount_is_invalid(client, invalid_deposit):
    # Arrange
    expected_message = "The deposit amount must be a positive value"

    # Act & Assert
    with pytest.raises(InvalidAmountError, match=expected_message):
        client.deposit(invalid_deposit)


def test_should_withdraw_money():
    # Arrange
    balance = Decimal("500.00")
    withdrawal = Decimal("300.00")
    client = Client(name=CLIENT_NAME, balance=balance)

    # Act
    client.withdraw(withdrawal)

    # Assert
    assert client.balance == Decimal("200.00")
    assert len(client.transactions) == 1
    transaction = client.transactions[0]
    assert isinstance(transaction.id, UUID)
    assert transaction.amount == Decimal("300.00")
    assert transaction.transaction_type == TransactionType.WITHDRAWAL


@pytest.mark.parametrize(
    "invalid_withdrawal",
    [
        Decimal("0.00"),
        Decimal("-100.00"),
    ],
    ids=[
        "withdrawal=0.00",
        "withdrawal=-100.00",
    ],
)
def test_should_raise_exception_when_withdrawal_amount_is_invalid(
    client, invalid_withdrawal
):
    # Arrange
    expected_message = "The payout amount must have a positive value"

    # Act & Assert
    with pytest.raises(InvalidAmountError, match=expected_message):
        client.withdraw(invalid_withdrawal)


def test_should_raise_exception_when_there_is_not_enough_money_in_the_account(client):
    # Arrange
    withdrawal = Decimal("300.00")
    expected_message = "Insufficient funds"

    # Act & Assert
    with pytest.raises(InsufficientFundsError, match=expected_message):
        client.withdraw(withdrawal)


def test_should_store_transaction_history(client):
    # Arrange & Act
    client.deposit(Decimal("50.00"))
    client.withdraw(Decimal("20.00"))
    client.withdraw(Decimal("20.00"))

    # Assert
    assert client.balance == Decimal("110.00")
    assert len(client.transactions) == 3
    assert client.transactions[0].transaction_type == TransactionType.DEPOSIT
    assert client.transactions[1].transaction_type == TransactionType.WITHDRAWAL
    assert client.transactions[2].transaction_type == TransactionType.WITHDRAWAL


def test_should_generate_statement(client):
    # Arrange
    client.deposit(Decimal("100.00"))
    client.withdraw(Decimal("50.00"))

    # Act
    statement = client.generate_statement()

    # Assert
    assert isinstance(statement, str)
    assert f"Statement for {CLIENT_NAME}" in statement
    assert "Deposit" in statement
    assert "Withdrawal" in statement
    assert "100.00" in statement
    assert "50.00" in statement


def test_should_add_deposit_transaction(client):
    # Arrange & Act
    client.deposit(DEPOSIT_AMOUNT)

    # Assert
    assert len(client.transactions) == 1

    transaction = client.transactions[0]

    assert isinstance(transaction, Transaction)
    assert isinstance(transaction.id, UUID)
    assert isinstance(transaction.created_at, datetime)
    assert transaction.amount == DEPOSIT_AMOUNT
    assert transaction.transaction_type == TRANSACTION_TYPE_DEPOSIT
    assert client.name == CLIENT_NAME
    assert client.balance == INITIAL_BALANCE + DEPOSIT_AMOUNT


def test_should_add_withdrawal_transaction(client):
    # Arrange & Act
    client.withdraw(WITHDRAWAL_AMOUNT)

    # Assert
    assert len(client.transactions) == 1

    transaction = client.transactions[0]

    assert isinstance(transaction, Transaction)
    assert isinstance(transaction.id, UUID)
    assert isinstance(transaction.created_at, datetime)
    assert transaction.amount == WITHDRAWAL_AMOUNT
    assert transaction.transaction_type == TRANSACTION_TYPE_WITHDRAWAL
    assert client.name == CLIENT_NAME
    assert client.balance == INITIAL_BALANCE - WITHDRAWAL_AMOUNT


def test_should_create_multiple_transactions_with_valid_data(client):
    # Arrange & Act
    client.deposit(DEPOSIT_AMOUNT)
    client.withdraw(WITHDRAWAL_AMOUNT)
    client.withdraw(WITHDRAWAL_AMOUNT)

    # Assert
    assert len(client.transactions) == 3

    assert all(
        isinstance(transaction, Transaction) for transaction in client.transactions
    )
    assert all(isinstance(transaction.id, UUID) for transaction in client.transactions)
    assert all(
        isinstance(transaction.created_at, datetime)
        for transaction in client.transactions
    )
    assert len({transaction.id for transaction in client.transactions}) == 3

    assert client.transactions[0].transaction_type == TransactionType.DEPOSIT
    assert client.transactions[1].transaction_type == TransactionType.WITHDRAWAL
    assert client.transactions[2].transaction_type == TransactionType.WITHDRAWAL

    assert client.name == CLIENT_NAME
    assert client.balance == INITIAL_BALANCE + (
        DEPOSIT_AMOUNT - (WITHDRAWAL_AMOUNT * 2)
    )
