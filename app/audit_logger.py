import json
from datetime import datetime, timezone


def log_event(event_type: str, log_file="audit.log"):
    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": event_type
    }

    with open(log_file, "a", encoding="utf-8") as file:
        file.write(json.dumps(event) + "\n")