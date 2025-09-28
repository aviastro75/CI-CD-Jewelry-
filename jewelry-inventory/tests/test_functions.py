import sys
import os
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import functions  # noqa: E402


@pytest.fixture
def empty_inventory():
    return []


def test_generate_next_id_empty(empty_inventory):
    assert functions.generate_next_id(empty_inventory) == 1


def test_generate_next_id_with_items():
    inv = [
        {"id": 1, "type": "ring", "category": "gold", "cost_price": 10},
        {"id": 5, "type": "bracelet", "category": "silver", "cost_price": 15},
    ]
    assert functions.generate_next_id(inv) == 6


def test_add_jewelry_item(empty_inventory):
    inv, item = functions.add_jewelry_item(
        empty_inventory, "ring", "gold", 123.456)
    assert len(inv) == 1
    assert item["id"] == 1
    assert item["cost_price"] == 123.46
    assert item["status"] == "available"
    assert item["selling_price"] is None


def test_mark_item_sold_success():
    inv = []
    inv, item = functions.add_jewelry_item(inv, "ring", "gold", 50)
    inv, sold = functions.mark_item_sold(inv, item["id"], 90)
    assert sold["status"] == "sold"
    assert sold["selling_price"] == 90.0


def test_mark_item_sold_fail():
    inv = []
    inv, _ = functions.add_jewelry_item(inv, "ring", "gold", 50)
    inv, sold = functions.mark_item_sold(inv, 999, 90)
    assert sold is None


def test_calculate_profit_summary():
    inv = []
    inv, a = functions.add_jewelry_item(inv, "ring", "gold", 100)
    inv, b = functions.add_jewelry_item(inv, "bracelet", "silver", 60)
    inv, _ = functions.mark_item_sold(inv, a["id"], 150)
    summary = functions.calculate_profit_summary(inv)
    assert summary["total_cost_all"] == 160
    assert summary["total_cost_sold"] == 100
    assert summary["total_cost_available"] == 60
    assert summary["total_revenue"] == 150
    assert summary["total_profit"] == 50
    assert len(summary["profit_per_item"]) == 1
    assert summary["profit_per_item"][0]["profit"] == 50


def test_update_item():
    inv = []
    inv, item = functions.add_jewelry_item(inv, "ring", "gold", 40)
    updated = functions.update_item(
        inv, item["id"], {"category": "silver", "cost_price": 55})
    assert updated["category"] == "silver"
    assert updated["cost_price"] == 55


def test_update_item_not_found():
    inv = []
    res = functions.update_item(inv, 10, {"type": "necklace"})
    assert res is None


def test_show_current_inventory():
    inv = []
    inv, _ = functions.add_jewelry_item(inv, "ring", "gold", 10)
    inv, _ = functions.add_jewelry_item(inv, "bracelet", "silver", 20)
    out = functions.show_current_inventory(inv)
    assert len(out) == 2
    assert out[0]["id"] == 1
