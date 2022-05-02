"""Helpers that turn a generated idea into markdown."""

from typing import Dict


def format_summary(project: Dict[str, object]) -> str:
    """Return a markdown representation of the generator output."""
    roadmap = project.get("roadmap", [])
    roadmap_lines = "\n".join(f"- {bullet}" for bullet in roadmap)
    return (
        f"# {project['title']}\n"
        f"**Flavor:** {project['flavor']}  \n"
        f"**Stack:** {project['stack']}  \n"
        f"**Problem:** {project['problem']}  \n\n"
        f"{project['description']}\n\n"
        f"## Hook\n{project['hook']}\n\n"
        f"## Roadmap\n{roadmap_lines}\n"
    )
