# === Stage 5: Связанная сущность ===
# Project: PartyPlanner
class Dish:
    def __init__(self, name, quantity, unit):
        self.name = name
        self.quantity = quantity
        self.unit = unit

    def __repr__(self):
        return f"Dish({self.name}, {self.quantity} {self.unit})"


def add_dish_to_guest(guests, dish_name, quantity, unit, guest_id):
    for guest in guests:
        if guest.id == guest_id:
            guest.dishes.append(Dish(dish_name, quantity, unit))
            return True
    return False


def add_dish_to_all_confirmed_guests(guests, dish_name, quantity, unit):
    for guest in guests:
        if guest.confirmed:
            guest.dishes.append(Dish(dish_name, quantity, unit))
    return True


def get_guest_dishes(guests, guest_id):
    for guest in guests:
        if guest.id == guest_id:
            return guest.dishes
    return []


if __name__ == "__main__":
    guests = [
        __import__("party_guest").Guest(id=1, name="Alice", confirmed=True),
        __import__("party_guest").Guest(id=2, name="Bob", confirmed=False),
    ]

    add_dish_to_guest(guests, "Pizza", 5, "pcs", 1)
    add_dish_to_all_confirmed_guests(guests, "Salad", 3, "pcs")

    print(get_guest_dishes(guests, 1))
