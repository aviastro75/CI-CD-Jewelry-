"""
Jewelry Shop Inventory Management - Core Functions
"""


def main_menu_handler():
    print("\nMain Menu")
    print("1) Add New Item")
    print("2) Show current inventory")
    print("3) Mark Item as Sold")
    print("4) Update item")
    print("5) Calculate profit summary")
    print("6) Quit")


def generate_next_id(inventory):
    if not inventory:
        return 1
    return max(item['id'] for item in inventory) + 1


def add_jewelry_item(inventory, item_type, category, cost_price):
    new_item = {
        "id": generate_next_id(inventory),
        "type": item_type.strip().lower(),
        "category": category.strip().lower(),
        "cost_price": round(float(cost_price), 2),
        "selling_price": None,
        "status": "available"
    }
    inventory.append(new_item)
    return inventory, new_item


def mark_item_sold(inventory, item_id, selling_price):
    if not str(item_id).isdigit():
        return inventory, None
    item_id = int(item_id)
    for item in inventory:
        if item['id'] == item_id and item['status'] == "available":
            item['status'] = "sold"
            item['selling_price'] = round(float(selling_price), 2)
            return inventory, item
    return inventory, None


def calculate_profit_summary(inventory):
    total_cost_all = sum(i['cost_price'] for i in inventory)
    total_cost_available = sum(i['cost_price']
                               for i in inventory if i['status'] == 'available')
    sold_items = [i for i in inventory if i['status'] ==
                  'sold' and i.get('selling_price') is not None]
    total_cost_sold = sum(i['cost_price'] for i in sold_items)
    total_revenue = sum(i['selling_price'] for i in sold_items)
    total_profit = total_revenue - total_cost_sold

    profit_per_item = [{
        "id": i['id'],
        "type": i['type'],
        "profit": round(i['selling_price'] - i['cost_price'], 2)
    } for i in sold_items]

    return {
        "total_cost_all": round(total_cost_all, 2),
        "total_cost_available": round(total_cost_available, 2),
        "total_cost_sold": round(total_cost_sold, 2),
        "total_revenue": round(total_revenue, 2),
        "total_profit": round(total_profit, 2),
        "profit_per_item": profit_per_item
    }


def update_item(inventory, item_id, updated_data):
    for item in inventory:
        if item['id'] == item_id:
            for k, v in updated_data.items():
                if v is not None:
                    item[k] = v
            return item
    return None


def show_current_inventory(inventory):
    return [dict(item) for item in inventory]
