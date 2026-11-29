"""
product.py  --  equivalent of Product.java (the remote interface).

In Java RMI the interface `Product extends Remote` declares the methods a
client may call remotely. Pyro5 has no separate interface file, so we declare
the contract here as an abstract base class. The server implements it
(ProductImpl in server.py) and the client uses it as documentation of what the
remote proxy supports.
"""
from abc import ABC, abstractmethod


class Product(ABC):
    """Remote interface: the three behaviours a client can invoke."""

    @abstractmethod
    def get_name(self) -> str: ...

    @abstractmethod
    def get_description(self) -> str: ...

    @abstractmethod
    def get_price(self) -> float: ...
