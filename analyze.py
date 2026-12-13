from collections import Counter

failed = Counter()

with open("auth.log") as log:
    for line in log:
        if "Failed password" in line:
            ip = line.split(" from ")[1].split()[0]
            failed[ip] += 1

for ip, total in failed.most_common():
    status = "SUSPICIOUS" if total >= 3 else "ok"
    print(ip, total, status)
