import sys
import json
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QTableWidget,
    QTableWidgetItem, QHBoxLayout, QHeaderView, QPushButton
)
from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QFont, QColor

LOG_PATH = "logs/threathawk_events.log"

class ThreatDashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ThreatHawk SOC Dashboard")
        self.setGeometry(300, 100, 1000, 600)
        self.setStyleSheet("background-color: #121212; color: white;")

        layout = QVBoxLayout()

        self.title = QLabel("🔐 ThreatHawk: SOC Dashboard")
        self.title.setFont(QFont("Arial", 18))
        self.title.setStyleSheet("color: #00ffcc;")
        layout.addWidget(self.title)

        self.status = QLabel("Status: Running")
        layout.addWidget(self.status)

        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["Time", "Module", "Severity", "User", "IP", "Reasons"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.table)

        # Refresh button
        btn_layout = QHBoxLayout()
        self.refresh_btn = QPushButton("Refresh Now")
        self.refresh_btn.clicked.connect(self.load_logs)
        btn_layout.addWidget(self.refresh_btn)
        layout.addLayout(btn_layout)

        self.setLayout(layout)

        # Auto refresh every 10 seconds
        self.timer = QTimer()
        self.timer.timeout.connect(self.load_logs)
        self.timer.start(10000)

        self.load_logs()

    def load_logs(self):
        self.table.setRowCount(0)
        if not os.path.exists(LOG_PATH):
            return

        with open(LOG_PATH, "r") as f:
            lines = f.readlines()[-100:]

        for line in lines:
            try:
                log = json.loads(line.strip())
                data = log["data"]
                if "severity" in data:
                    row_pos = self.table.rowCount()
                    self.table.insertRow(row_pos)

                    self.table.setItem(row_pos, 0, QTableWidgetItem(log["timestamp"]))
                    self.table.setItem(row_pos, 1, QTableWidgetItem(log["module"]))
                    self.table.setItem(row_pos, 2, QTableWidgetItem(data["severity"]))
                    self.table.setItem(row_pos, 3, QTableWidgetItem(data["username"]))
                    self.table.setItem(row_pos, 4, QTableWidgetItem(data["ip"]))
                    self.table.setItem(row_pos, 5, QTableWidgetItem(", ".join(data["reasons"])))

                    # Color by severity
                    if data["severity"] == "malicious":
                        self.table.item(row_pos, 2).setBackground(QColor("#ff4c4c"))
                    elif data["severity"] == "suspicious":
                        self.table.item(row_pos, 2).setBackground(QColor("#ffa500"))
                    else:
                        self.table.item(row_pos, 2).setBackground(QColor("#90ee90"))

            except Exception as e:
                print("Failed to parse log:", e)

def start_dashboard():
    app = QApplication(sys.argv)
    window = ThreatDashboard()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    start_dashboard()