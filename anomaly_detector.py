import torch
import torch.nn as nn

class ObservabilityModel(nn.Module):
    def __init__(self):
        super(ObservabilityModel, self).__init__()
        # Input: [Latency, TimeOfDay, CPU_Usage]
        self.layer1 = nn.Linear(3, 10) 
        self.relu = nn.ReLU()
        self.layer2 = nn.Linear(10, 1)
        self.sigmoid = nn.Sigmoid() 

    def forward(self, x):
        x = self.relu(self.layer1(x))
        x = self.sigmoid(self.layer2(x))
        return x

def check_for_alert(model, live_metrics):
    model.eval()
    with torch.no_grad():
        probability = model(live_metrics)
    
    if probability.item() > 0.8:
        return "CRITICAL: High Probability of Failure"
    return "HEALTHY"