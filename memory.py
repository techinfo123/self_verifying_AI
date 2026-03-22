import json
from datetime import datetime

MEMORY_FILE = "agent_memory.json"

def log_decision(task, language, failures, risk, decision):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "task": task,
        "language": language,
        "failures": failures,
        "risk": risk,
        "decision": decision
    }

    try:
        with open(MEMORY_FILE, "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = []

    data.append(entry)

    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=2)
