# DarkGuard SOC Simulator

[![GitHub license](https://img.shields.io/github/license/ninadgowdru/DarkGuard_SOC_Simulator)](https://github.com/ninadgowdru/DarkGuard_SOC_Simulator/blob/main/LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/ninadgowdru/DarkGuard_SOC_Simulator?style=flat)](https://github.com/ninadgowdru/DarkGuard_SOC_Simulator/stargazers)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
[![Docker](https://img.shields.io/badge/docker-%23007ACC.svg?logo=docker&logoColor=white)](https://www.docker.com/)

---

## 📖 Overview

**DarkGuard** is a sophisticated, AI‑powered **Security Operations Center (SOC) simulator**. It ingests live or synthetic network logs, classifies threats with machine‑learning models, enriches alerts with MITRE ATT&CK & CVE intelligence, and visualises incidents in an interactive dashboard. Ideal for security analysts, educators, and developers who want a realistic SOC environment without the overhead of a production deployment.

---

## ✨ Key Features

- **AI‑driven threat classification** – ML models rank alerts as *benign*, *suspicious* or *malicious*.
- **Real‑time log ingestion** – Supports Suricata, Syslog, PCAP and custom sources.
- **Threat‑intel enrichment** – Automatic mapping to MITRE ATT&CK techniques and CVE details.
- **Modular architecture** – Plug‑in style modules for traffic analysis, endpoint monitoring, etc.
- **Interactive Streamlit dashboard** – Filter, search, and visualise events instantly.
- **Alerting** – Email and Telegram notifications for high‑severity incidents.
- **Dockerised deployment** – One‑command container setup for reproducible environments.

---

## 🏗️ Architecture

```plaintext
+---------------------+      +---------------------------+
| Network Log Sources | --->| Log Parser & Normalizer   |
| (Suricata, Syslog) |      +---------------------------+
+---------------------+               |
                                      v
                           +---------------------------+
                           | AI Threat Classification |
                           +---------------------------+
                                      |
                                      v
                           +---------------------------+
                           | Central Event Store       |
                           +---------------------------+
                                      |
                                      v
                           +---------------------------+
                           | Real‑Time Dashboard UI    |
                           +---------------------------+
```

---

## 📦 Installation & Setup

### Prerequisites

- **Python 3.8+**
- **Git**
- **Docker & Docker‑Compose** (optional, for containerised run)

### Local (Python) Installation

```bash
# Clone the repository
git clone https://github.com/ninadgowdru/DarkGuard_SOC_Simulator.git
cd DarkGuard_SOC_Simulator/DarkGuard_SOC_Simulator

# Install Python dependencies
pip install -r requirements.txt

# (Optional) Create a .env file for alerts/email configuration
cp .env.example .env
# Edit .env as needed
```

### Docker Deployment (recommended)

```bash
# Build and start all services
docker-compose up --build -d
```

The dashboard will be reachable at `http://localhost:8501`.

---

## 🚀 Quick Start

```bash
# Simulate threat traffic
python simulate_threats.py

# Launch the dashboard
python main.py   # or open http://localhost:8501 if using Docker
```

---

## 📚 Usage Guide

- **Dashboard** – Browse alerts, filter by module, severity, or IP address.
- **Alert configuration** – Edit `config/alerts.yaml` to customise email/Telegram rules.
- **Extending parsers** – Add new log‑format parsers under `parsers/`.
- **Training your own model** – Place custom ML models in `models/` and update `core/incident_response.py`.

---

## 🧩 Modules Overview

| Module                | Description                                            |
|-----------------------|--------------------------------------------------------|
| AI Classifier         | ML‑based threat scoring                               |
| Network Analyzer      | Packet parsing & anomaly detection                    |
| Threat‑Intel Parser   | MITRE ATT&CK & CVE enrichment                         |
| Alert Manager         | Email/Telegram notifications                           |
| Dashboard UI          | Streamlit front‑end for real‑time visualisation        |
| Log Collector         | Centralised log aggregation from multiple sources      |

---

## 🤝 Contributing

Contributions are welcome! Follow these steps:

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature/YourFeature`.
3. Implement your changes and ensure they adhere to **PEP 8**.
4. Add unit tests where applicable.
5. Commit with a clear message and push: `git push origin feature/YourFeature`.
6. Open a Pull Request describing the enhancement.

---

## 📄 License

Distributed under the **MIT License**. See the `LICENSE` file for details.

---

## 📞 Contact

**Ninad Gowda** – [ninadgowda777@gmail.com](mailto:ninadgowda777@gmail.com)  
GitHub: <https://github.com/ninadgowdru>

---

*Empowering defenders with AI‑driven SOC simulation.*
