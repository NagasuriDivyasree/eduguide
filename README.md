# EduGuide: AI Study Planner & Notes Organizer

## Overview
EduGuide is a multi-agent AI system that helps students plan studies, summarize notes, find learning resources, and track weekly progress.

This repository contains:
- A minimal, local-friendly skeleton of the multi-agent system (pure Python).
- A Kaggle Notebook (`EduGuide_demo.ipynb`) demonstrating the Controller Agent usage.
- Documentation and instructions to extend the project with ADK/Gemini or other LLMs.

**Important:** This skeleton uses placeholder LLM calls (no API keys included). Replace placeholders with real ADK/LLM calls before production use.

## Quick start (local)
```bash
python -m venv venv
source venv/bin/activate   # or venv\Scripts\activate on Windows
pip install -r requirements.txt
python main.py
```

## Project structure
- agents/*: agent modules (Controller, Summarizer, Planner, Resource Finder, Progress Tracker)
- tools/*: helper tools
- memory/*: simple memory backend
- notebooks/*: Kaggle notebook demo

## What to replace before using with real LLMs
- In `agents/summarizer_agent.py`, replace the summarize() placeholder with ADK/Gemini or another LLM call.
- In `agents/resource_finder_agent.py`, replace the search() placeholder with the ADK search tool or web.run calls.

## License
MIT
