import json
from pathlib import Path


def write_json(data: dict, output_path: str) -> None:
    """Write extracted skills and roles to a JSON file."""
    Path(output_path).write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"  JSON saved: {output_path}")
