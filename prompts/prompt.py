"""
Prompt templates for ProjectForge AI.
Kept separate from services/ai_service.py so the wording can be tuned
without touching the API-calling logic.
"""


def build_prompt(languages, interest, difficulty, time):
    """
    Build the user-facing prompt sent to the Groq model.

    languages:  list[str]  e.g. ["Java", "Python", "SQL"]
    interest:   str        e.g. "AI"
    difficulty: str        e.g. "Intermediate"
    time:       str        e.g. "7 Days"
    """
    languages_str = ", ".join(languages) if languages else "no specific languages listed"

    return f"""You are an expert software mentor helping a Computer Science
student choose and plan a portfolio project.

Known programming languages/skills: {languages_str}
Interest area: {interest}
Preferred difficulty: {difficulty}
Time available to build it: {time}

Design ONE specific, realistic software project that fits the student's
skills, interest, difficulty level, and time budget. Favor tools the
student already knows, and make sure it's genuinely finishable in the
time given.

Respond with ONLY a valid JSON object (no markdown fences, no commentary)
matching exactly this shape:

{{
  "name": "Project Name",
  "description": "2-3 sentence description of what the project does and why it's a good fit",
  "tech_stack": ["Tech 1", "Tech 2", "Tech 3"],
  "features": ["Feature 1", "Feature 2", "Feature 3", "Feature 4"],
  "folder_structure": ["frontend/", "backend/", "backend/routes/", "requirements.txt", "README.md"],
  "roadmap": ["Step 1: ...", "Step 2: ...", "Step 3: ..."],
  "github_readme": "A complete, ready-to-paste GitHub README in Markdown: title, description, features, tech stack, setup instructions, folder structure.",
  "resume_description": "1-2 punchy resume bullet sentences starting with an action verb, mentioning the tech stack and impact."
}}"""


SYSTEM_PROMPT = (
    "You are a precise assistant that only responds with valid JSON. "
    "Never include markdown code fences or any text outside the JSON object."
)
