import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

from pdf_reader import extract_text
from extractor import extract_skills_and_roles
from output.json_writer import write_json
from output.pdf_writer import write_pdf

load_dotenv()


def main():
    parser = argparse.ArgumentParser(
        description="Extract skills and recommend job roles from a PDF resume."
    )
    parser.add_argument("resume", help="Path to the resume PDF file")
    output_group = parser.add_mutually_exclusive_group()
    output_group.add_argument(
        "--json-only", action="store_true", help="Output JSON only"
    )
    output_group.add_argument(
        "--pdf-only", action="store_true", help="Output PDF report only"
    )
    args = parser.parse_args()

    if not os.getenv("ANTHROPIC_API_KEY"):
        print("Error: ANTHROPIC_API_KEY is not set. Add it to a .env file or export it.", file=sys.stderr)
        sys.exit(1)

    resume_path = Path(args.resume)
    if not resume_path.exists():
        print(f"Error: File not found: {resume_path}", file=sys.stderr)
        sys.exit(1)
    if resume_path.suffix.lower() != ".pdf":
        print(f"Error: Expected a .pdf file, got: {resume_path.suffix}", file=sys.stderr)
        sys.exit(1)

    stem = resume_path.stem
    out_dir = resume_path.parent

    print(f"Reading resume: {resume_path}")
    resume_text = extract_text(str(resume_path))

    if not resume_text.strip():
        print("Error: Could not extract any text from the PDF. It may be image-only.", file=sys.stderr)
        sys.exit(1)

    print("Analyzing with Claude...")
    data = extract_skills_and_roles(resume_text)

    print("Writing output...")
    if not args.pdf_only:
        write_json(data, str(out_dir / f"{stem}_skills.json"))
    if not args.json_only:
        write_pdf(data, str(out_dir / f"{stem}_report.pdf"))

    print("Done.")


if __name__ == "__main__":
    main()
