# Placeholder resource finder: returns canned suggestions.
# Replace with real Google Search tool integration when using ADK.

class ResourceFinderAgent:
    def __init__(self):
        pass

    def search(self, query: str) -> str:
        # crude parsing: look for topic after 'for' or 'about'
        topic = None
        q = query.lower()
        if 'for' in q:
            topic = query.split('for',1)[1].strip()
        elif 'about' in q:
            topic = query.split('about',1)[1].strip()
        else:
            topic = query
        topic = topic.strip().strip('.')
        suggestions = [
            f"Official tutorial for {topic} (search online)",
            f"Top video walkthrough for {topic}",
            f"Comprehensive PDF/notes for {topic}"
        ]
        return "Resource suggestions for '{}':\n- ".format(topic) + "\n- ".join(suggestions)
