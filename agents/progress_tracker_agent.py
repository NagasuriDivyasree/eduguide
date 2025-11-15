from memory.progress_memory import ProgressMemory

class ProgressTrackerAgent:
    def __init__(self):
        self.memory = ProgressMemory()

    def show_progress(self) -> str:
        return self.memory.get_summary()

    def add_progress(self, topic: str) -> str:
        self.memory.add(topic)
        return f"Added progress: {topic}"
