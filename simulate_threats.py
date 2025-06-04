import os
import json
import time
import random
import datetime

LOG_FOLDER = "logs"
LOG_FILE = os.path.join(LOG_FOLDER, "threathawk_events.log")
os.makedirs(LOG_FOLDER, exist_ok=True)

severities = ["benign", "suspicious", "malicious"]
users = ["alice", "bob", "charlie", "admin"]
ips = ["192.168.1.101", "10.0.0.15", "172.16.5.4", "203.0.113.7"]
reasons_pool = {
    "benign": ["Normal user login", "Routine scan"],
    "suspicious": ["Multiple failed logins", "Unusual IP access"],
    "malicious": ["SQL injection detected", "Brute force attack", "Malware upload attempt"]
}

def generate_event():
    severity = random.choices(severities, weights=[60, 25, 15])[0]  # weighted chance
    username = random.choice(users)
    ip = random.choice(ips)
    reasons = random.sample(reasons_pool[severity], k=1)
    event = {
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        "module": "ai_classifier",
        "data": {
            "severity": severity,
            "username": username,
            "ip": ip,
            "reasons": reasons
        }
    }
    return event

def append_event(event):
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(event) + "\n")

if __name__ == "__main__":
    print(f"Simulating threat events to {LOG_FILE} ... Press Ctrl+C to stop.")
    while True:
        ev = generate_event()
        append_event(ev)
        print(f"Appended event: {ev['data']['severity']} from {ev['data']['ip']}")
        time.sleep(random.randint(5, 10))  # wait 5-10 seconds before next event

