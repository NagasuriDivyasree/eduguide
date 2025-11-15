from .summarizer_agent import SummarizerAgent
from .study_planner_agent import StudyPlannerAgent
from .resource_finder_agent import ResourceFinderAgent
from .progress_tracker_agent import ProgressTrackerAgent

class ControllerAgent:
    def __init__(self):
        self.summarizer = SummarizerAgent()
        self.planner = StudyPlannerAgent()
        self.resources = ResourceFinderAgent()
        self.progress = ProgressTrackerAgent()

    def handle(self, query: str) -> str:
        q = query.lower()
        if 'summarize' in q or 'summary' in q:
            # expected format: "summarize: <text>"
            parts = query.split(':', 1)
            text = parts[1].strip() if len(parts) > 1 else query
            return self.summarizer.summarize(text)

        if 'plan' in q or 'timetable' in q or 'study plan' in q:
            return self.planner.generate_plan(query)

        if 'resource' in q or 'material' in q or 'find' in q:
            return self.resources.search(query)

        if 'progress' in q or 'completed' in q or 'status' in q:
            return self.progress.show_progress()

        return ("I can help with: summarizing notes (use 'summarize: <text>'), "
                "creating study plans (include 'plan' or 'timetable'), finding resources (include 'find' or 'resource'), "
                "and showing progress (include 'progress').")
