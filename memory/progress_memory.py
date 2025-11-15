class ProgressMemory:
    def __init__(self):
        self.data = []

    def add(self, entry: str):
        self.data.append(entry)

    def get_summary(self) -> str:
        if not self.data:
            return "No progress recorded yet."
        lines = ['Progress summary:'] + [f'- {x}' for x in self.data]
        return "\n".join(lines)
