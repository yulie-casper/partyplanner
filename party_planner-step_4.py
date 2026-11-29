# === Stage 4: Редактирование записей ===
# Project: PartyPlanner
import re


def is_valid_phone(phone):
    if phone is None:
        return False
    if not re.fullmatch(r"\+?\d{6,15}", phone.strip()):
        return False
    return True


ALLOWED_GUEST_FIELDS = {"name", "restrictions", "confirmed", "phone"}


def edit_guest(guests, guest_id, changes):
    if not isinstance(changes, dict):
        raise ValueError("Изменения должны быть словарём")

    allowed = set(changes.keys()) & ALLOWED_GUEST_FIELDS
    unknown = set(changes.keys()) - ALLOWED_GUEST_FIELDS

    if unknown:
        raise ValueError(
            "Запрещённые поля: " + ", ".join(sorted(unknown))
        )

    if allowed is None:
        raise ValueError("Нельзя изменить ни одно поле")

    for key in allowed:
        if key == "phone":
            if not is_valid_phone(changes[key]):
                raise ValueError(
                    "Неверный формат телефона: " + repr(changes[key])
                )
        elif key == "name":
            if not changes[key].strip():
                raise ValueError("Имя не может быть пустым")
            changes[key] = changes[key].strip()
        elif key == "confirmed":
            changes[key] = bool(changes[key])

    for guest in guests:
        if guest.get("id") == guest_id:
            for key, value in changes.items():
                guest[key] = value
            return guest

    raise ValueError("Гость с id=" + str(guest_id) + " не найден")


def edit_guest_cli(guests):
    print("Редактирование гостя")
    guest_id = input("Введите id гостя: ").strip()
    try:
        guest_id = int(guest_id)
    except ValueError:
        print("Id должен быть числом")
        return None

    name = input("Имя (Enter для без изменений): ").strip()
    if name != "":
        try:
            name = name.title()
        except Exception:
            print("Имя с пробелами не поддерживается")
            name = ""

    restrictions = input(
        "Ограничения (Enter для без изменений): "
    ).strip().lower()

    confirmed = input(
        "Подтверждён (y/n, Enter = без изменений): "
    ).strip()
    if confirmed not in ("", "y", "n"):
        print("Неверный выбор подтверждения")
        return None
    if confirmed == "":
        confirmed = None
    elif confirmed == "y":
        confirmed = True
    else:
        confirmed = False

    phone = input("Телефон (Enter для без изменений): ").strip()

    changes = {}
    if name != "":
        changes["name"] = name
    if restrictions != "":
        changes["restrictions"] = restrictions
    if confirmed is not None:
        changes["confirmed"] = confirmed
    if phone != "":
        changes["phone"] = phone

    if changes == {}:
        print("Ничего не изменено")
