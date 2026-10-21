class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self, sku: str, name: str, stock: int = 0, minimum: int = 0) -> None:
        key = sku.strip().upper()
        self.items[key] = {"name": name, "stock": stock, "minimum": minimum}

    def restock(self, sku: str, quantity: int) -> int:
        self.items[sku]["stock"] += quantity
        return self.items[sku]["stock"]

    def issue(self, sku: str, quantity: int) -> int:
        item = self.items[sku]
        if quantity > item["stock"]:
            raise ValueError("not enough stock")
        item["stock"] -= quantity
        return item["stock"]

    def reorder_list(self) -> list[str]:
        return [sku for sku, item in self.items.items() if item["stock"] < item["minimum"]]
    