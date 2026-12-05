import random
from datetime import datetime, timedelta

users = ["alice", "bob", "carol", "dave", "erin", "admin"]
ips = [f"192.168.1.{n}" for n in (10, 15, 23, 42, 77, 200)]
t = datetime(2026, 12, 1, 8, 0, 0)

with open("sample_auth.log", "w") as f:
    for _ in range(55):
        t += timedelta(seconds=random.randint(5, 240))
        user = random.choice(users)
        ip = random.choice(ips)
        status = random.choice(["SUCCESS", "FAILED"])
        f.write(f"{t:%Y-%m-%d %H:%M:%S} LOGIN user={user} ip={ip} status={status}\n")

    # one broken line on purpose, to test error handling later
    f.write("this line is broken on purpose\n")