class EpisodicMemory:
    def __init__(self):
        self.events: List[str] = []

    def add(self, event: str):
        self.events.append(event)

    def get_memory(self, k: int = 5):
        return self.events[-k:]