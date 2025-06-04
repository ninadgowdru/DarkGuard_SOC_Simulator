import subprocess
import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

REPORTS_DIR = "reports"
os.makedirs(REPORTS_DIR, exist_ok=True)

def block_ip(ip):
    try:
        subprocess.run(["sudo", "iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"])
        print(f"[✋] IP Blocked: {ip}")
        return True
    except Exception as e:
        print(f"[!] Failed to block IP {ip}: {e}")
        return False

def generate_pdf_report(event):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = os.path.join(REPORTS_DIR, f"incident_{timestamp}.pdf")

    c = canvas.Canvas(filename, pagesize=A4)
    c.setFont("Helvetica", 14)
    c.drawString(50, 800, "🛡️ ThreatHawk Incident Report")
    c.setFont("Helvetica", 11)

    y = 760
    for key, value in event.items():
        line = f"{key.upper()}: {value if not isinstance(value, list) else ', '.join(value)}"
        c.drawString(50, y, line)
        y -= 20

    c.save()
    print(f"[✓] PDF Report generated: {filename}")
    return filename

def handle_incident(event):
    print("[⚙️] Incident Response Triggered")

    if event["severity"] == "malicious":
        ip = event["ip"]
        success = block_ip(ip)

        # Always generate report
        pdf = generate_pdf_report(event)

        return {
            "ip_blocked": success,
            "report_path": pdf
        }
    return {"ip_blocked": False, "report_path": None}