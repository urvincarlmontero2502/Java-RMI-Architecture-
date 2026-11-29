# Python RMI Lab (Pyro5)

A Python translation of the `JAVA_RMI_IV` project (Java RMI) using
[Pyro5](https://pyro5.readthedocs.io/) (Python Remote Objects).

## Structure

```
PYTHON_RMI_LAB/
├── product.py        # Product.java            -> remote interface (abstract class)
├── server.py         # Server.java + ProductImpl.java + ServerImpl.java
├── client.py         # Client.java
└── requirements.txt
```

## Java RMI -> Pyro5 mapping

| Java RMI                                   | Pyro5                                        |
|--------------------------------------------|----------------------------------------------|
| `interface Product extends Remote`         | `Product(ABC)` in `product.py`               |
| `ProductImpl implements Product`           | `ProductImpl(Product)` + `@expose`           |
| `UnicastRemoteObject.exportObject(p, 0)`   | `daemon.register(obj)`                       |
| `rmiregistry` on port 9000                 | `python -m Pyro5.nameserver -p 9000`         |
| `registry.bind("laptop", stub)`            | `ns.register("laptop", uri)`                 |
| `registry.lookup("laptop")`                | `Proxy(ns.lookup("laptop"))`                 |
| `RemoteException`                          | `Pyro5.errors.PyroError` subclasses          |

Note: the original Java server bound the mobile phone under the name `"ram"`;
here it is registered as `"mobile"`.

## Requirements

- Python 3.8+

```bash
pip install -r requirements.txt
```

## How to run

Open **three terminals** in the project folder, in this order.

**Terminal 1: name server (replaces `rmiregistry`)**
```bash
python -m Pyro5.nameserver -n 127.0.0.1 -p 9000
```

**Terminal 2: server**
```bash
python server.py
```

**Terminal 3: client**
```bash
python client.py
```

## Expected output

Client:
```
Name: Laptop
Description: Lenovo laptop
Price: 800000.0
```

Server:
```
Server is booting....
Registered 'laptop' -> PYRO:obj_...@127.0.0.1:...
Registered 'mobile' -> ...
Registered 'bag' -> ...
Registered 'charger' -> ...
Server is ready. Waiting for client requests (Ctrl+C to stop)...
```

## Troubleshooting

- `NamingError` / connection refused: start the name server (Terminal 1) first.
- Port 9000 already in use: change `NS_PORT` in `server.py` and `client.py`
  and use the same `-p` value for the name server.
