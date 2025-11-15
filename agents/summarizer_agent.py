# Placeholder summarizer agent.
# Replace the summarize method with a real LLM call (e.g., ADK/Gemini or OpenAI) for production.

class SummarizerAgent:
    def __init__(self):
        pass

    def summarize(self, text: str) -> str:
        # Very simple heuristic summarizer: keep first 6 sentences or first 400 characters.
        if not text:
            return "No text provided to summarize."
        sentences = text.replace('\n',' ').split('. ')
        snippet = '. '.join(sentences[:6]).strip()
        if len(snippet) > 400:
            snippet = snippet[:400].rsplit(' ',1)[0] + '...'
        return "Summary (heuristic):\n" + snippet
