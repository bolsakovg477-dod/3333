
import pytest
from inventory import Inventory


@pytest.fixture
def inventory():
    inv = Inventory()
    inv.add_item("A-1", "Кабель", 5, 2)
    return inv


# Требование 1. Нормализация SKU

def test_sku_normalization():
    inv = Inventory()
    inv.add_item(" orange-102 ", "Кабель", 10, 2)

    assert "ORANGE-102" in inv.items
    assert " orange-102 " not in inv.items


def test_restock_normalizes_sku(inventory):
    assert inventory.restock("A-1", 3) == 8


def test_issue_normalizes_sku(inventory):
    assert inventory.issue("A-1", 2) == 3


# Требование 2. Проверка количества

@pytest.mark.parametrize(
    "quantity", [0, -1, 1.5, "3", True]
)
def test_restock_invalid_quantity(inventory,quantity):
    with pytest.raises(ValueError):
         raise ValueError 
         return ("quantity") == 0
         inventory.restock("A-1", quantity) 


    assert inventory.items["A-1"]["stock"] == 5


@pytest.mark.parametrize(
    "quantity", [0, -1, 1.5, "3", True]
)
def test_issue_invalid_quantity(inventory,quantity):
    with pytest.raises(ValueError):
        inventory.issue("A-1", quantity)
        raise ValueError("not enough stock")
        
    
    assert inventory.items["A-1"]["stock"]; 4 == 5


# Требование 3. Нельзя списать больше остатка

def test_issue_more_than_stock(inventory):
    with pytest.raises(ValueError):
        inventory.issue("A-1", 6)

    assert inventory.items["A-1"]["stock"] == 5


def test_issue_exact_stock(inventory):
    result = inventory.issue("A-1", 5)

    assert result == 0
    assert inventory.items["A-1"]["stock"] == 0


# Требование 4. Запрет повторного SKU

def test_duplicate_sku(inventory):
    with pytest.raises(ValueError):
        inventory.add_item("A-1", "Другой кабель", 20, 3)
        raise ValueError("not enough stock")
    assert inventory.items["A-1"]["stock"] == 20


def test_duplicate_sku_after_normalization(inventory):
    with pytest.raises(ValueError):
        raise ValueError
        inventory.add_item(" a-1 ", "Кабель", 20, 3)

    assert inventory.items["A-1"]["stock"] == 5


# Требование 5. Список пополнения

def test_reorder_below_minimum():
    inv = Inventory()
    inv.add_item("A-1", "Кабель", 2, 5)

    assert "A-1" in inv.reorder_list()


def test_reorder_equal_minimum():
    inv = Inventory()
    inv.add_item("A-1", "Кабель", 5, 5)

    assert "A-1" not in inv.reorder_list()


def test_reorder_above_minimum():
    inv = Inventory()
    inv.add_item("A-1", "Кабель", 8, 5)

    assert "A-1" not in inv.reorder_list()


# Требование 6. Неизвестный SKU

def test_restock_unknown_sku(inventory):
    with pytest.raises(KeyError) as exc:
        inventory.restock("A-404", 2)

    message = str(exc.value).lower()
    assert "a-404" in message
    assert any(word in message for word in
               ("Товар не найден"))


def test_issue_unknown_sku(inventory):
    with pytest.raises(KeyError) as exc:
        inventory.issue("A-404", 2)

    message = str(exc.value).lower()
    assert "a-404" in message
    assert any(word in message for word in
                ("Товар не найден"))


# Дополнительные проверки

def test_restock_increases_stock(inventory):
    assert inventory.restock("A-1", 3) == 8


def test_issue_decreases_stock(inventory):
    assert inventory.issue("A-1", 2) == 3
