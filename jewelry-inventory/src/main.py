import functions


def prompt_positive_float(msg):
    while True:
        try:
            val = float(input(msg).strip())
            if val > 0:
                return val
            print("Value must be positive.")
        except ValueError:
            print("Invalid number.")


def main():
    inventory = []
    valid_types = {"ring", "bracelet", "necklace"}
    valid_categories = {"silver", "gold"}

    while True:
        functions.main_menu_handler()
        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            # Add new
            while True:
                t = input("Item type (ring/bracelet/necklace): ").strip().lower()
                if t in valid_types:
                    break
                print("Invalid type.")
            while True:
                c = input("Category (silver/gold): ").strip().lower()
                if c in valid_categories:
                    break
                print("Invalid category.")
            cost = prompt_positive_float("Cost price: ")
            inventory, new_item = functions.add_jewelry_item(
                inventory, t, c, cost)
            print(f"Added: {new_item}")

        elif choice == "2":
            items = functions.show_current_inventory(inventory)
            if not items:
                print("Inventory empty.")
            else:
                for i in items:
                    print(f"ID={i['id']} type={i['type']} cat={i['category']} "
                          f"cost={i['cost_price']} sell={i['selling_price']} status={i['status']}")

        elif choice == "3":
            item_id = input("Item ID to mark sold: ").strip()
            if not item_id.isdigit():
                print("Invalid ID.")
                continue
            sp = prompt_positive_float("Selling price: ")
            inventory, updated = functions.mark_item_sold(
                inventory, item_id, sp)
            if updated:
                print(f"Sold: {updated}")
            else:
                print("Not found or already sold.")

        elif choice == "4":
            try:
                item_id = int(input("Item ID to update: ").strip())
            except ValueError:
                print("Invalid ID.")
                continue
            print("Leave blank to keep current value.")
            new_type = input("New type: ").strip().lower() or None
            new_cat = input("New category: ").strip().lower() or None
            cp_in = input("New cost price: ").strip()
            sp_in = input("New selling price: ").strip()
            st = input("New status (available/sold): ").strip().lower() or None

            cp_val = float(cp_in) if cp_in else None
            sp_val = float(sp_in) if sp_in else None

            updated = functions.update_item(inventory, item_id, {
                "type": new_type,
                "category": new_cat,
                "cost_price": round(cp_val, 2) if cp_val is not None else None,
                "selling_price": round(sp_val, 2) if sp_val is not None else None,
                "status": st
            })
            if updated:
                print(f"Updated: {updated}")
            else:
                print("Item not found.")

        elif choice == "5":
            summary = functions.calculate_profit_summary(inventory)
            print("Summary:")
            for k, v in summary.items():
                if k != "profit_per_item":
                    print(f"  {k}: {v}")
            if summary["profit_per_item"]:
                print("Per sold item:")
                for p in summary["profit_per_item"]:
                    print(
                        f"  ID {p['id']} type={p['type']} profit={p['profit']}")

        elif choice == "6":
            print("Exit.")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
