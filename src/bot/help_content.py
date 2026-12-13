"""Text content for the /help command.

Keeping the command list in one place means a future rename or new command
only needs one edit, and tests can check that /help stays in sync with the
commands the bot actually registers.
"""

from dataclasses import dataclass

HELP_HEADER = (
    "## Employmentinator Help\n"
    "-# Search job boards, review matches, and revisit past searches."
)


@dataclass(frozen=True)
class HelpEntry:
    """One slash command shown in /help."""

    name: str
    usage: str
    summary: str
    example: str | None = None
    note: str | None = None


HELP_ENTRIES = (
    HelpEntry(
        name="search",
        usage="/search <query>",
        summary="Search job boards using plain English.",
        example="/search remote python developer in Florida, $70k+",
        note="Results are paged 15 at a time. Use the dropdown to review a job directly.",
    ),
    HelpEntry(
        name="review",
        usage="/review <number>",
        summary="Get an AI review of a job from your latest search.",
        example="/review 2",
    ),
    HelpEntry(
        name="resume_review",
        usage="/resume_review <number> <resume text>",
        summary="Compare your resume to a saved job. Sent privately.",
        example="/resume_review 2 <paste your resume>",
    ),
    HelpEntry(
        name="history",
        usage="/history",
        summary="Browse your last 5 searches and reopen their results.",
    ),
    HelpEntry(
        name="help",
        usage="/help",
        summary="Show this help menu.",
    ),
)


def format_help_text(entries=HELP_ENTRIES) -> str:
    """Turn the command metadata into the body of the help card."""
    blocks = []
    for entry in entries:
        lines = [f"**{entry.usage}**", entry.summary]
        if entry.example:
            lines.append(f"-# Example: {entry.example}")
        if entry.note:
            lines.append(f"-# {entry.note}")
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks)
