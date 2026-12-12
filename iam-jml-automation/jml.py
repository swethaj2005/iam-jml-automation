import csv
from datetime import datetime


def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


# Which access each job role should have
roles = {}

for row in read_csv("roles.csv"):
    roles.setdefault(row["role"], set()).add(row["access"])


access = {}
audit = []


def log(ticket, user, action, detail):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    audit.append([now, ticket, user, action, detail])
    print(ticket, user, action, detail)


for request in read_csv("hr_events.csv"):

    ticket = request["ticket"]
    event = request["event"]
    user = request["user_id"]
    role = request["role"]

    current = access.get(user, set())

    # Check approval
    if not request["approved_by"]:
        log(ticket, user, "REJECTED", "no approval")
        continue

    # Check event type
    if event not in ("joiner", "mover", "leaver"):
        log(ticket, user, "REJECTED", "unknown event")
        continue

    # Check role
    if event != "leaver" and role not in roles:
        log(ticket, user, "REJECTED", "unknown role")
        continue

    # Check existing access
    if event == "joiner" and current:
        log(ticket, user, "REJECTED", "user already has access")
        continue

    if event != "joiner" and not current:
        log(ticket, user, "REJECTED", "user has no active access")
        continue

    # Determine required access
    target = set() if event == "leaver" else roles[role]

    # Remove unnecessary access
    for item in sorted(current - target):
        log(ticket, user, "REVOKE", item)

    # Grant required access
    for item in sorted(target - current):
        log(ticket, user, "GRANT", item)

    access[user] = set(target)


# Save current access
write_csv(
    "current_access.csv",
    ["user_id", "access"],
    [[u, a] for u in sorted(access) for a in sorted(access[u])]
)

# Save audit log
write_csv(
    "audit_log.csv",
    ["time", "ticket", "user_id", "action", "detail"],
    audit
)