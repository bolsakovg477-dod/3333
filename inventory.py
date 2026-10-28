class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self, sku: str, name: str, stock: int = 0, minimum: int = 0) -> None:
        key = sku.strip().upper()
        self.items[key] = {"name": name, "stock": stock, "minimum": minimum}
    def restock(self, sku: str, quantity: int) -> int:
        key = sku.strip().upper()

        if key not in self.items:
            raise KeyError(f"Товар не найден: {sku}")

        if quantity <= 0:
            raise ValueError("Количество должно быть больше нуля")

        self.items[key]["stock"] += quantity
        return self.items[key]["stock"]

    def issue(self, sku: str, quantity: int) -> int:
        key = sku.strip().upper()

        if key not in self.items:
            raise KeyError(f"Товар не найден: {sku}")

        # Проверяем тип данных
        if type(quantity) is not int:
            raise ValueError("Количество должно быть целым числом")

        # Проверяем допустимость количества
        if quantity <= 0:
            raise ValueError("Количество должно быть больше нуля")

        # Проверяем остаток
        if self.items[key]["stock"] < quantity:
            raise ValueError("Недостаточно товара на складе")

        self.items[key]["stock"] -= quantity
        return self.items[key]["stock"]
    def reorder_list(self) -> list[str]:
        return [sku for sku, item in self.items.items() if item["stock"] < item["minimum"]]
    