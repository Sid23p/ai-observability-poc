import time
import random
import math
import threading
import torch
import numpy as np
from prometheus_client import start_http_server, Gauge, Counter, Histogram

# --- 1. DEFINE METRICS (The Language of SRE) ---
REQUEST_LATENCY = Gauge('payment_api_latency_seconds', 'Latency of payment requests')
ACTIVE_SESSIONS = Gauge('payment_api_active_sessions', 'Number of active user sessions')
ERROR_COUNT = Counter('payment_api_errors_total', 'Total failed payment requests')
ANOMALY_SCORE = Gauge('ai_anomaly_probability', 'Probability score from anomaly detection model')

# --- 2. THE "AI" MODEL ---
def simple_ai_detector(latency_value):
    # Convert input to tensor
    input_tensor = torch.tensor([latency_value], dtype=torch.float32)
    
    # Fake "Model": Sigmoid logic
    threshold = 0.8
    weight = 5.0
    bias = -4.0
    
    z = weight * (input_tensor - threshold)
    probability = torch.sigmoid(z)
    
    return probability.item()

# --- 3. THE SIMULATION ---
def run_service():
    # Start Prometheus Exporter on port 8000
    start_http_server(8000)
    print("[-] EXPORTER RUNNING: http://localhost:8000/metrics")
    print("[-] SERVICE SIMULATION STARTED...")

    t = 0
    while True:
        try:
            # A. SIMULATE TRAFFIC
            base_latency = 0.25 + 0.15 * math.sin(t * 0.1)
            noise = random.uniform(-0.05, 0.05)
            current_latency = base_latency + noise
            
            # B. INJECT ANOMALY
            if random.random() > 0.90:
                print(f"[!] ANOMALY INJECTED at t={t}")
                current_latency += random.uniform(0.6, 1.2)
                ERROR_COUNT.inc()

            # C. RUN AI DETECTION
            risk_score = simple_ai_detector(current_latency)

            # D. UPDATE METRICS
            REQUEST_LATENCY.set(current_latency)
            ANOMALY_SCORE.set(risk_score)
            ACTIVE_SESSIONS.set(100 + 50 * math.cos(t * 0.05) + random.randint(-10, 10))

            status = "CRITICAL" if risk_score > 0.8 else "NORMAL"
            print(f"t={t} | Latency: {current_latency:.2f}s | AI Score: {risk_score:.2f} [{status}]")

            time.sleep(1)
            t += 1

        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    run_service()