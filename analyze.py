from datetime import datetime

failed = {}

with open("auth.log") as log:
    for line in log:
        if "Failed password" in line:
            ip = line.split(" from ")[1].split()[0]
            time = datetime.strptime("2026 " + line[:15], "%Y %b %d %H:%M:%S")
            failed.setdefault(ip, []).append(time)

for ip, times in failed.items():
    status = "ok"
    for first, third in zip(times, times[2:]):
        if (third - first).total_seconds() <= 60:
            status = "SUSPICIOUS"
    print(ip, len(times), status)

users = {}
with open("auth.log") as log:
    for line in log:
        if "Failed password" in line:
            user = line.split(" for ")[1].split(" from ")[0]
            users[user] = users.get(user, 0) + 1

print("--- usernames tried ---")
for user, total in users.items():
    print(user, total)
