from collections import deque
from datetime import datetime


class EventSystem:

    def __init__(self):

        self.events = deque(maxlen=1000)

    def emit(self, event_type, payload):

        event = {
            "type": event_type,
            "payload": payload,
            "timestamp": datetime.utcnow().isoformat()
        }

        self.events.append(event)

    def get_recent_events(self):

        return list(self.events)

    def clear(self):

        self.events.clear()