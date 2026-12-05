import re

PATTERN = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) LOGIN "
    r"user=(?P<username>\w+) "
    r"ip=(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) "
    r"status=(?P<status>SUCCESS|FAILED)$"
)

entries = []
total_lines = 0
skipped = 0

with open("sample_auth.log", "r") as f:
    for line in f:
        total_lines += 1
        line = line.rstrip("\n")
        print(line)
        match = PATTERN.match(line)
        if match is None:
            skipped += 1
            continue
        entries.append(match.groupdict())

successes = 0
failures = 0
for e in entries:
    if e["status"] == "SUCCESS":
        successes += 1
    else:
        failures += 1

print("\n===== SUMMARY =====")
print("Total lines:", total_lines)
print("Successful logins:", successes)
print("Failed logins:", failures)
print("Skipped lines:", skipped)