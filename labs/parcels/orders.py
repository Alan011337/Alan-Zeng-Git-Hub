"""A fictional, single-reader bookshop. Every order is for one copy."""

from dataclasses import dataclass

BOOK = "A Field Guide to Tides"


@dataclass(frozen=True)
class Order:
    number: int
    title: str


class Bookshop:
    """Single-threaded, in-memory model of a shop that honors request keys."""

    def __init__(self):
        self._orders: dict[str, Order] = {}

    def lookup(self, key: str) -> Order | None:
        return self._orders.get(key)

    def buy(self, key: str, title: str) -> Order:
        if not key.strip() or not title.strip():
            raise ValueError("Both the request key and book title are required.")
        previous = self.lookup(key)
        if previous is not None:
            if previous.title != title:
                raise ValueError("That key already belongs to a different request.")
            return previous

        order = Order(number=401 + len(self._orders), title=title)
        self._orders[key] = order
        return order

    def receipts(self) -> tuple[Order, ...]:
        return tuple(self._orders.values())


def first_attempt(shop: Bookshop, *, lost: str) -> None:
    """Hide the same information from the client in both failure scenarios."""
    if lost == "reply":
        shop.buy("A17", BOOK)
    elif lost != "request":
        raise ValueError("Choose 'reply' or 'request'.")
    raise TimeoutError("No confirmation received.")


def run_case(lost: str, action: str) -> Bookshop:
    """Reset the shop for each branch. The reader has authorized one copy."""
    shop = Bookshop()
    try:
        first_attempt(shop, lost=lost)
    except TimeoutError:
        if action == "look up A17":
            shop.lookup("A17")  # Read only. The demonstration stops here.
        elif action == "retry A17":
            shop.buy("A17", BOOK)
        elif action == "retry A18":
            # Deliberate mistake: the shop sees a new purchase.
            shop.buy("A18", BOOK)
        else:
            raise ValueError("Unknown action.")
    return shop


if __name__ == "__main__":
    print(f"One copy of {BOOK}. The client saw a timeout in every case.")
    for lost in ("reply", "request"):
        print(f"\nLost {lost}")
        for action in ("look up A17", "retry A17", "retry A18"):
            shop = run_case(lost, action)
            ids = ", ".join(f"#{r.number}" for r in shop.receipts()) or "none"
            print(f"  {action:<12}  shop orders: {ids}")
