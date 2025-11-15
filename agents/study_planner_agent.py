from tools.timetable_tool import build_schedule
import re

class StudyPlannerAgent:
    def __init__(self):
        pass

    def generate_plan(self, query: str) -> str:
        # Very simple parser to detect subjects and days/hours from the query.
        # Expected examples:
        # "Create a 7-day study plan for Python, DBMS, AI with 2 hours daily"
        days = 7
        hours = 2
        subjects = ['Python', 'DBMS', 'AI']
        m = re.search(r'(\d+)\s*[-]?day', query, re.IGNORECASE)
        if m:
            days = int(m.group(1))
        m2 = re.search(r'(\d+)\s*hour', query, re.IGNORECASE)
        if m2:
            hours = int(m2.group(1))
        # Attempt to find subjects
        if 'for' in query.lower():
            parts = query.split('for',1)[1]
            # split up to 'with' if present
            parts = parts.split('with',1)[0]
            subjects = [s.strip().capitalize() for s in parts.replace('and',',').split(',') if s.strip()]
        schedule = build_schedule(subjects, days, hours)
        return schedule
