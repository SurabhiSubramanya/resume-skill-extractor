import json
import anthropic

SYSTEM_PROMPT = """You are an expert technical recruiter and career advisor.
Analyze the provided resume text and respond ONLY with valid JSON — no markdown, no explanation."""

USER_PROMPT_TEMPLATE = """Analyze this resume and extract the following:

1. Skills grouped into these categories (only include categories that apply):
   - "Programming Languages"
   - "Frameworks & Libraries"
   - "Cloud & Infrastructure"
   - "Databases"
   - "Tools & DevOps"
   - "Soft Skills"

2. 5–8 recommended tech job roles this person is a strong fit for, each with a one-line reason.

Return ONLY a JSON object in this exact format:
{{
  "skills": {{
    "Programming Languages": ["Python", "Go"],
    "Cloud & Infrastructure": ["Kubernetes", "AWS"]
  }},
  "recommended_roles": [
    {{"role": "DevOps Engineer", "reason": "Strong Kubernetes and CI/CD pipeline experience"}},
    {{"role": "Backend Engineer", "reason": "Proficient in Python and distributed systems"}}
  ]
}}

Resume text:
---
{resume_text}
---"""


def extract_skills_and_roles(resume_text: str) -> dict:
    """Send resume text to Claude and return structured skills + job role data."""
    client = anthropic.Anthropic()

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2048,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": USER_PROMPT_TEMPLATE.format(resume_text=resume_text)}
        ],
    )

    raw = message.content[0].text.strip()

    # Strip markdown code fences if Claude wraps the JSON
    if raw.startswith("```"):
        lines = raw.splitlines()
        raw = "\n".join(lines[1:-1] if lines[-1].strip() == "```" else lines[1:])

    try:
        return json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(f"Claude returned invalid JSON: {e}\n\nRaw response:\n{raw}")
