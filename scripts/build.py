"""Build the release files from prompts/.

    python3 scripts/build.py            # writes dist/
    python3 scripts/build.py notes v0.4.0   # prints the CHANGELOG section of that version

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
    """The text between the first and the last ``` line of a prompt file."""
    lines = path.read_text(encoding="utf-8").splitlines()
    fences = [i for i, line in enumerate(lines) if line.startswith("```")]
    if len(fences) < 2:
        sys.exit(f"{path}: no fenced prompt found")
    return "\n".join(lines[fences[0] + 1:fences[-1]]).strip() + "\n"


def build():
    shutil.rmtree(DIST, ignore_errors=True)
    (DIST / "prompts").mkdir(parents=True)
    for name, description in SKILLS.items():
        text = prompt_text(ROOT / "prompts" / f"{name}.md")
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
