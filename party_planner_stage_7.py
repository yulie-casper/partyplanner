# === Stage 7: Фильтрация записей ===
# Project: PartyPlanner
from datetime import date


def filter_guests_by_restriction(guests, restriction):
    if restriction is None:
        return guests
    return [g for g in guests if g.get("ограничения") == restriction]


def filter_guests_by_date_range(guests, start, end):
    if start is None and end is None:
        return guests
    if start is not None:
        start = date.fromisoformat(start)
    if end is not None:
        end = date.fromisoformat(end)
    filtered = []
    for g in guests:
        reg_date = g.get("дата_регистрации")
        if reg_date is None:
            continue
        d = date.fromisoformat(reg_date)
        if start is not None and d < start:
            continue
        if end is not None and d > end:
            continue
        filtered.append(g)
    return filtered


def filter_guests_by_restriction_and_date(guests, restriction, start, end):
    by_restriction = filter_guests_by_restriction(guests, restriction)
    by_date = filter_guests_by_date_range(by_restriction, start, end)
    return by_date


def restrict_by_restriction(guests, allowed_restrictions):
    if allowed_restrictions is None:
        return guests
    allowed = set(allowed_restrictions)
    return [g for g in guests if g.get("ограничения") in allowed]


def restrict_by_date_range(guests, start, end):
    filtered = []
    for g in guests:
        reg_date = g.get("дата_регистрации")
        if reg_date is None:
            continue
        d = date.fromisoformat(reg_date)
        if start is not None and d < date.fromisoformat(start):
            continue
        if end is not None and d > date.fromisoformat(end):
            continue
        filtered.append(g)
    return filtered
