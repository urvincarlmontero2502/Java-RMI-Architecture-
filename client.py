"""
client.py  --  equivalent of Client.java.

registry.lookup("laptop")  ->  Pyro5.api.Proxy("PYRONAME:laptop")
"""
import Pyro5.api
import Pyro5.errors

HOST = "127.0.0.1"
NS_PORT = 9000


def main():
    try:
        ns = Pyro5.api.locate_ns(host=HOST, port=NS_PORT)   # LocateRegistry.getRegistry
        laptop = Pyro5.api.Proxy(ns.lookup("laptop"))        # registry.lookup("laptop")

        name = laptop.get_name()
        description = laptop.get_description()
        price = laptop.get_price()

        print("Name:", name)
        print("Description:", description)
        print("Price:", price)
    except Pyro5.errors.NamingError as e:
        print("Could not find the object in the name server:", e)
    except Exception as e:
        print("Exception in client side:", e)


if __name__ == "__main__":
    main()
