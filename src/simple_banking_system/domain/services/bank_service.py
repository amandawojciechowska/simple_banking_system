from uuid import UUID
from decimal import Decimal
from ..entities import Client
from ..exceptions import ClientNotFoundError


class BankService:
    def __init__(self, clients: dict[UUID, Client] | None = None) -> None:
        self._clients = clients or {}

    def add_client(self, name: str, balance: Decimal) -> Client:
        client = Client(name=name, balance=balance)
        self._clients[client.id] = client
        return client

    def get_client(self, client_id: UUID) -> Client:
        client = self._clients.get(client_id)

        if client is None:
            raise ClientNotFoundError(
                f"Client with specific id = {client_id} not found"
            )

        return client

    def remove_client(self, client_id: UUID) -> None:
        client = self._clients.pop(client_id, None)

        if client is None:
            raise ClientNotFoundError(
                f"Client with specific id = {client_id} not found"
            )

    def get_all_clients(self) -> list[Client]:
        return list(self._clients.values())

    def client_exists(self, client_id: UUID) -> bool:
        return client_id in self._clients

    def get_all_client_balances(self) -> dict[str, Decimal]:
        return {client.name: client.balance for client in self._clients.values()}
