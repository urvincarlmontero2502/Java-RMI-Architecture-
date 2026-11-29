"""
server.py  --  equivalent of Server.java + ProductImpl.java + ServerImpl.java.

Java RMI                               Pyro5
-----------------------------------    --------------------------------------
ProductImpl implements Product         ProductImpl(Product) + @expose
UnicastRemoteObject.exportObject(..)   daemon.register(obj)
LocateRegistry.getRegistry(host,9000)  Pyro5.api.locate_ns(host, 9000)
registry.bind("laptop", stub)          ns.register("laptop", uri)
"""
import Pyro5.api
from Pyro5.api import expose

from product import Product

HOST = "127.0.0.1"
NS_PORT = 9000          # same port the Java registry used


# ---- ProductImpl.java -------------------------------------------------------
@expose                                   # makes every public method remotely callable
class ProductImpl(Product):
    def __init__(self, name: str, description: str, price: float):
        self._name = name
        self._description = description
        self._price = price

    def get_name(self) -> str:
        return self._name

    def get_description(self) -> str:
        return self._description

    def get_price(self) -> float:
        return self._price


# ---- Server.java ------------------------------------------------------------
def main():
    print("Server is booting....")

    # Create the product objects (p1..p4 in Server.java)
    products = {
        "laptop":  ProductImpl("Laptop",  "Lenovo laptop", 800000.0),
        "mobile":  ProductImpl("Mobile",  "MI 9 mobile",   24000.0),
        "bag":     ProductImpl("Bag",     "Branded bag",   800.0),
        "charger": ProductImpl("Charger", "MI Charger",    230.0),
    }

    # "exportObject": the daemon listens for remote calls
    daemon = Pyro5.api.Daemon(host=HOST)

    # "getRegistry": locate the running name server
    ns = Pyro5.api.locate_ns(host=HOST, port=NS_PORT)

    # "bind": register each object with the daemon, then publish it by name
    for name, obj in products.items():
        uri = daemon.register(obj)
        ns.register(name, uri)
        print(f"Registered '{name}' -> {uri}")

    print("Server is ready. Waiting for client requests (Ctrl+C to stop)...")
    try:
        daemon.requestLoop()
    except KeyboardInterrupt:
        print("\nServer shutting down.")
    finally:
        for name in products:
            try:
                ns.remove(name)
            except Exception:
                pass
        daemon.close()


if __name__ == "__main__":
    main()
