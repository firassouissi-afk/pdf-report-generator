"""Generate a PDF report from a small JSON document."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from jinja2 import Environment, select_autoescape
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

TEMPLATE = "<h1>{{ title }}</h1>{% for section in sections %}<h2>{{ section.heading }}</h2><p>{{ section.body }}</p>{% endfor %}"


def load_report(path: Path) -> dict[str, Any]:
    """Load and validate report JSON."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("title"), str):
        raise ValueError("JSON must contain a string title.")
    if not isinstance(data.get("sections"), list):
        raise ValueError("JSON must contain a sections list.")
    for section in data["sections"]:
        if not isinstance(section, dict) or not all(
            isinstance(section.get(key), str) for key in ("heading", "body")
        ):
            raise ValueError("Each section requires string heading and body values.")
    return data


def render_html(data: dict[str, Any]) -> str:
    """Render report data with HTML escaping enabled."""
    environment = Environment(autoescape=select_autoescape(default=True))
    return environment.from_string(TEMPLATE).render(**data)


def generate_pdf(data: dict[str, Any], output: Path) -> None:
    """Render report sections to a PDF file."""
    styles = getSampleStyleSheet()
    story = [Paragraph(data["title"], styles["Title"]), Spacer(1, 16)]
    for section in data["sections"]:
        story.extend(
            [
                Paragraph(section["heading"], styles["Heading2"]),
                Paragraph(section["body"], styles["BodyText"]),
                Spacer(1, 10),
            ]
        )
    SimpleDocTemplate(str(output), pagesize=A4).build(story)


def main() -> None:
    """Run the PDF generator CLI."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        generate_pdf(load_report(args.input), args.output)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))
    print(f"Created {args.output}")


if __name__ == "__main__":
    main()
