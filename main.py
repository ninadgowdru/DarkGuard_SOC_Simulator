# Main Entrypoint for ThreatHawk
import os
import json
import datetime
from gui.dashboard import start_dashboard

LOG_FOLDER = "logs"
LOG_FILE = os.path.join(LOG_FOLDER, "threathawk_events.log")

def create_test_log():
    os.makedirs(LOG_FOLDER, exist_ok=True)
    if not os.path.isfile(LOG_FILE) or os.path.getsize(LOG_FILE) == 0:
        event = {
            "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
            "module": "ai_classifier",
            "data": {
                "severity": "malicious",
                "username": "admin",
                "ip": "192.168.1.100",
                "reasons": ["Suspicious login attempt"]
            }
        }
        with open(LOG_FILE, "w") as f:
            f.write(json.dumps(event) + "\n")
        print(f"[+] Created test log event at {LOG_FILE}")

if __name__ == "__main__":
    create_test_log()
    start_dashboard()

