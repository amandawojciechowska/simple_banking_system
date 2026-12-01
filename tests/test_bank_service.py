from decimal import Decimal
from uuid import uuid4

import pytest

from simple_banking_system.domain.entities import Client
from simple_banking_system.domain.services import BankService
from simple_banking_system.domain.exceptions import ClientNotFoundError


CLIENT_NAME = "Ferdynand"
INITIAL_BALANCE = Decimal("200.00")


@pytest.fixture
def bank_service():
    return BankService({})


@pytest.fixture
def client():
    return Client(
        name=CLIENT_NAME,
        balance=INITIAL_BALANCE,
    )


def test_should_add_client(bank_service):
    # Arrange & Act
    client = bank_service.add_client(CLIENT_NAME, INITIAL_BALANCE)

    # Assert
    assert isinstance(client, Client)
    assert client.name == CLIENT_NAME
    assert client.balance == INITIAL_BALANCE
    assert bank_service.client_exists(client.id) is True


def test_should_get_client_by_id(bank_service):
    # Arrange
    client = bank_service.add_client(
        CLIENT_NAME,
        INITIAL_BALANCE,
    )

    # Act
    result = bank_service.get_client(client.id)

    # Assert
    assert result == client


def test_should_raise_exception_when_client_not_found(
    bank_service,
):
    # Arrange
    invalid_client_id = uuid4()

    # Act & Assert
    with pytest.raises(ClientNotFoundError):
        bank_service.get_client(invalid_client_id)


def test_should_remove_client(bank_service):
    # Arrange
    client = bank_service.add_client(
        CLIENT_NAME,
        INITIAL_BALANCE,
    )

    # Act
    bank_service.remove_client(client.id)

    # Assert
    assert bank_service.client_exists(client.id) is False


def test_should_raise_exception_when_removing_non_existing_client(
    bank_service,
):
    # Arrange
    invalid_client_id = uuid4()

    # Act & Assert
    with pytest.raises(ClientNotFoundError):
        bank_service.remove_client(invalid_client_id)


def test_should_return_all_clients(bank_service):
    # Arrange
    client_1 = bank_service.add_client(
        "Janusz",
        Decimal("100.00"),
    )

    client_2 = bank_service.add_client(
        "Grażyna",
        Decimal("200.00"),
    )

    # Act
    clients = bank_service.get_all_clients()

    # Assert
    assert len(clients) == 2
    assert client_1 in clients
    assert client_2 in clients


def test_should_return_empty_list_when_no_clients_exist(
    bank_service,
):
    # Act
    clients = bank_service.get_all_clients()

    # Assert
    assert clients == []


def test_should_return_true_when_client_exists(
    bank_service,
):
    # Arrange
    client = bank_service.add_client(
        CLIENT_NAME,
        INITIAL_BALANCE,
    )

    # Act & Assert
    assert bank_service.client_exists(client.id) is True


def test_should_return_false_when_client_does_not_exist(
    bank_service,
):
    # Arrange
    invalid_client_id = uuid4()

    # Act & Assert
    assert bank_service.client_exists(invalid_client_id) is False


def test_should_return_balances_for_all_clients(
    bank_service,
):
    # Arrange
    bank_service.add_client(
        "Janusz",
        Decimal("100.00"),
    )

    bank_service.add_client(
        "Grażyna",
        Decimal("200.00"),
    )

    # Act
    balances = bank_service.get_all_client_balances()

    # Assert
    assert balances == {"Janusz": Decimal("100.00"), "Grażyna": Decimal("200.00")}


def test_should_return_empty_balances_when_no_clients_exist(
    bank_service,
):
    # Act
    balances = bank_service.get_all_client_balances()

    # Assert
    assert balances == {}
