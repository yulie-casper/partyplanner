# === Stage 8: Сортировка записей ===
# Project: PartyPlanner
import datetime


class Guest:
    def __init__(self, name, diet, confirmed, phone):
        self.name = name
        self.diet = diet
        self.confirmed = confirmed
        self.phone = phone
        self.created_at = datetime.datetime.now()

    def __repr__(self):
        return f"Guest(name={self.name!r}, diet={self.diet!r}, confirmed={self.confirmed}, phone={self.phone!r}, created_at={self.created_at!r})"


def sort_guests_by_name(guests, ascending):
    return sorted(guests, key=lambda guest: guest.name, reverse=not ascending)


def sort_guests_by_created(guests, ascending):
    return sorted(guests, key=lambda guest: guest.created_at, reverse=not ascending)


def sort_guests(guests, field, ascending):
    if field == "name":
        return sort_guests_by_name(guests, ascending)
    if field == "created_at":
        return sort_guests_by_created(guests, ascending)
    raise ValueError(f"Неподдерживаемое поле для сортировки гостей: {field!r}")


if __name__ == "__main__":
    sample_guests = [
        Guest("Иван Иванов", "без глютена", True, "+79001112233"),
        Guest("Мария Смирнова", "веган", False, "+79004445566"),
        Guest("Алексей Петров", "без лактозы", True, "+79007778899"),
        Guest("Ольга Кузнецова", "без орехов", True, "+79001234567"),
    ]

    print("Первоначальный список:")
    for guest in sample_guests:
        print(guest)

    print("\nСортировка по имени (по возрастанию):")
    for guest in sort_guests(sample_guests, "name", ascending=True):
        print(guest)

    print("\nСортировка по имени (по убыванию):")
    for guest in sort_guests(sample_guests, "name", ascending=False):
        print(guest)

    print("\nСортировка по дате создания (по возрастанию):")
    for guest in sort_guests(sample_guests, "created_at", ascending=True):
        print(guest)

    print("\nСортировка по дате создания (по убыванию):")
    for guest in sort_guests(sample_guests, "created_at", ascending=False):
        print(guest)
