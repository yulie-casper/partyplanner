# === Stage 9: Текстовый поиск ===
# Project: PartyPlanner
class GuestSearch:
    def __init__(self, guests):
        self.guests = list(guests)

    def search(self, query):
        query = query.strip().lower()
        if not query:
            return self.guests

        def highlight(name, query):
            if query not in name.lower():
                return name
            parts = name.lower().split(query)
            result = []
            for part in parts:
                result.append(part)
                if part:
                    result.append(query.upper())
            return "".join(result)

        matches = []
        for guest in self.guests:
            name = guest.get("name", "")
            if query in name.lower():
                guest["name"] = highlight(name, query)
                matches.append(guest)
        return matches
