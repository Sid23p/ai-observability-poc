# AI-Driven Observability Pipeline (PoC)

## 🚀 Project Overview
This project demonstrates a predictive monitoring architecture designed to detect service anomalies before they result in failure. It simulates a high-traffic payment service and uses a lightweight AI model to calculate real-time failure probabilities.

## 🛠 Tech Stack
* **Engine:** Python 3.14 (Traffic Simulation)
* **Inference:** PyTorch (Sigmoid Activation for Risk Scoring)
* **Metrics:** Prometheus (Custom Exporter)
* **Visualization:** Grafana (Real-time Dashboards)

## ⚙️ Architecture
1.  **Generator:** Simulates sine-wave traffic patterns with randomized Gaussian noise.
2.  **Injector:** Randomly injects latency spikes (Chaos Engineering).
3.  **Detector:** PyTorch model analyzes latency in real-time -> outputs `Anomaly_Score (0-1)`.
4.  **Observer:** Prometheus scrapes metrics; Grafana alerts when `Risk > 0.8`.

## ⚡️ Quick Start
1.  Install dependencies: `pip install -r requirements.txt`
2.  Run the monitor: `python rebel_monitor.py`
3.  Start Prometheus: `prometheus --config.file=prometheus.yml`
