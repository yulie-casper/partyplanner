# === Stage 6: Генерация идентификаторов ===
# Project: PartyPlanner
import re
import string
import uuid
from datetime import datetime


PROJECT_PREFIX = "party"


def _generate_candidate(length: int = 8, alphabet: str = string.ascii_lowercase + string.digits) -> str:
    return "".join(string.ascii_uppercase + alphabet for _ in range(length))


def generate_unique_id(prefix: str = PROJECT_PREFIX, taken: set = None, retries: int = 100000) -> str:
    taken = taken or set()
    for _ in range(retries):
        candidate = f"{prefix}-{uuid.uuid4().hex[:8]}"
        if candidate not in taken:
            return candidate
    raise RuntimeError("Не удалось сгенерировать уникальный идентификатор после множества попыток")


def validate_id_format(id_str: str) -> bool:
    pattern = r"^party-[a-z0-9]{8}$"
    return bool(re.match(pattern, id_str))


def generate_guest_id(taken_ids: set = None) -> str:
    return generate_unique_id(prefix=PROJECT_PREFIX, taken=taken_ids)


def generate_menu_id(taken_ids: set = None) -> str:
    return generate_unique_id(prefix=f"{PROJECT_PREFIX}-menu", taken=taken_ids)


if __name__ == "__main__":
    ids = set()
    guest1 = generate_guest_id(ids)
    ids.add(guest1)
    guest2 = generate_guest_id(ids)
    print("Гость 1:", guest1)
    print("Гость 2:", guest2)
    print("Уникальны:", guest1 != guest2)
    print("Формат валиден:", validate_id_format(guest1))

    menu1 = generate_menu_id(ids)
    print("Блюдо:", menu1)

    collision_test = set()
    try:
        colliding = generate_unique_id(prefix="party", taken=collision_test)
        print("Коллизия:", colliding)
    except RuntimeError as e:
        print("Ожидаемое исключение не возникло")

    used = {"party-aaaaaaaa"}
    unique = generate_unique_id(prefix="party", taken=used)
    print("Избежал коллизии:", unique != "party-aaaaaaaa")
