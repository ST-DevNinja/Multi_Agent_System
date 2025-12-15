import json
from datetime import datetime

class AgentLogger:
    def __init__(self):
        self.logs = []
        
    def log(self, agent: str, action: str, data: dict):
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "agent": agent,
            "action": action,
            "data": data
        }
        self.logs.append(log_entry)
        print(f"[{agent}] {action}: {json.dumps(data, indent=2)[:100]}...")
        
    def get_trace(self):
        return self.logs