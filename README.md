# LogSentry

A small Python tool that reads a login log and extracts the timestamp,
username, IP address and status of each login attempt.

## Legal notice

Scanning or attacking systems you do not own or have written
permission to test is illegal. This project uses only generated
sample logs with made-up users and private IPs (192.168.1.x).

## What it does

- Reads `sample_auth.log` line by line
- Extracts timestamp, username, IP and status with a regex
- Stores each parsed line as a dictionary in a list
- Prints a summary: total, successful and failed logins
- Skips and counts lines that do not match, instead of crashing

## How to run

```
python logsentry.py
```

## Example output

```
===== SUMMARY =====
Total lines: 56
Successful logins: 25
Failed logins: 30
Skipped lines: 1
```

## Files

- `logsentry.py`: the parser
- `sample_auth.log`: generated sample data
- `make_log.py`: script that generated the sample data