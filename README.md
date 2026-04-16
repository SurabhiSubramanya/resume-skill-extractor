# Resume Skill Extractor

A Python CLI tool that reads a PDF resume, extracts grouped skills, and recommends relevant tech job roles — powered by the Claude API.

## Features

- Extracts skills from a PDF resume grouped by category:
  - Programming Languages
  - Frameworks & Libraries
  - Cloud & Infrastructure
  - Databases
  - Tools & DevOps
  - Soft Skills
- Recommends 5–8 tech job roles the resume is a strong fit for, with rationale
- Outputs results as a **JSON file** and/or a **formatted PDF report**

## Requirements

- Python 3.8+
- An [Anthropic API key](https://console.anthropic.com/)

## Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/SurabhiSubramanya/resume-skill-extractor.git
   cd resume-skill-extractor
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your API key:**
   ```bash
   cp .env.example .env
   # Edit .env and add your Anthropic API key
   ```

## Usage

```bash
# Output both JSON and PDF report (default)
python main.py resume.pdf

# Output JSON only
python main.py resume.pdf --json-only

# Output PDF report only
python main.py resume.pdf --pdf-only
```

Results are saved in the same directory as the input PDF:
- `<resume_name>_skills.json`
- `<resume_name>_report.pdf`

## Output Examples

**JSON (`resume_skills.json`):**
```json
{
  "skills": {
    "Programming Languages": ["Python", "Go"],
    "Cloud & Infrastructure": ["Kubernetes", "AWS"]
  },
  "recommended_roles": [
    {
      "role": "DevOps Engineer",
      "reason": "Strong Kubernetes and CI/CD pipeline experience"
    }
  ]
}
```

**PDF Report:** A formatted document with a grouped skills table and recommended roles with rationale.

## Project Structure

```
resume-skill-extractor/
├── main.py              # CLI entry point
├── extractor.py         # Claude API integration
├── pdf_reader.py        # PDF text extraction
├── output/
│   ├── json_writer.py   # JSON output
│   └── pdf_writer.py    # PDF report generation
├── requirements.txt
├── .env.example
└── README.md
```

## Security

Never commit your `.env` file. It is excluded via `.gitignore`. Use `.env.example` as a template.
