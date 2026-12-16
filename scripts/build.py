"""Build the release files from the setup prompt in README.md.

    python3 scripts/build.py            # writes dist/
    python3 scripts/build.py notes v0.4.0   # prints the CHANGELOG section of that version

The prompt is the fenced block between the lines <!-- prompt:start --> and <!-- prompt:end --> of README.md.
dist/ gets, for every prompt in SKILLS:
  prompts/<name>.txt   the text to paste into the assistant
  <name>.skill.zip     the same text as a skill (a folder with SKILL.md) for Claude
and prompts.zip with all the .txt files.
"""
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"

SKILLS = {
    "email-setup": "Set up the user's AI email assistant: read the last 30 days of their mailbox without changing anything, propose the tags and who on their team gets which mail, ask the hour of their morning brief, and write their own run prompt to schedule every hour. Use when the user wants to set up, customise or change their email assistant, its tags or its forwarding routes.",
}

SKILL_PREFACE = (
    "Before you start, replace every field in square brackets in the instructions below "
    "with the user's own data: take what you already know about them and ask for the rest "
    "in one message. Then follow the instructions.\n\n"
)


def prompt_text(path: Path) -> str:
    """The text of the fenced block between the prompt markers of the README."""
    match = re.search(r"<!-- prompt:start -->\n```[^\n]*\n(.*?)\n```\n<!-- prompt:end -->",
                      path.read_text(encoding="utf-8"), re.S)
    if not match:
        sys.exit(f"{path}: no prompt found between the prompt:start and prompt:end markers")
    return match.group(1).strip() + "\n"


def build():
    shutil.rmtree(DIST, ignore_errors=True)
    (DIST / "prompts").mkdir(parents=True)
    for name, description in SKILLS.items():
        text = prompt_text(ROOT / "README.md")
        (DIST / "prompts" / f"{name}.txt").write_text(text, encoding="utf-8")
        skill = f"---\nname: {name}\ndescription: {description}\n---\n\n{SKILL_PREFACE}{text}"
        with zipfile.ZipFile(DIST / f"{name}.skill.zip", "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr(f"{name}/SKILL.md", skill)
    with zipfile.ZipFile(DIST / "prompts.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted((DIST / "prompts").glob("*.txt")):
            z.write(f, f"prompts/{f.name}")
    print("\n".join(sorted(p.relative_to(ROOT).as_posix() for p in DIST.rglob("*") if p.is_file())))


def notes(version: str):
    text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    match = re.search(rf"^## {re.escape(version.lstrip('v'))}\b.*?\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not match:
        sys.exit(f"CHANGELOG.md has no section for {version}")
    print(match.group(1).strip())


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "notes":
        notes(sys.argv[2])
    else:
        build()
