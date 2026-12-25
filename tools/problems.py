"""Create problem folders and keep the progress table in the README up to date.

    python tools/problems.py new 1 "Two Sum" --difficulty Easy --topic "Hash Map"
    python tools/problems.py new 595 "Big Countries" --difficulty Easy --topic "SQL" --sql
    python tools/problems.py update
    python tools/problems.py update --check

A problem counts as solved as soon as "Solved on:" in its file holds a date (yyyy-mm-dd).
"""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START, END = "<!-- progress:start -->", "<!-- progress:end -->"
DIFFICULTIES = ("Easy", "Medium", "Hard")

PYTHON_FILE = '''"""
{number}. {title} ({difficulty})
https://leetcode.com/problems/{slug}/

Topic: {topic}
{plan}Approach:
Time:
Space:
Solved on:
"""


class Solution:
    pass


if __name__ == "__main__":
    # own examples and edge cases, for example: assert Solution().method(...) == ...
    pass
'''

SQL_FILE = """-- {number}. {title} ({difficulty})
-- https://leetcode.com/problems/{slug}/
--
-- Topic: {topic}
-- {plan}Approach:
-- Solved on:
"""

HEAD = re.compile(r"^(?:-- )?(\d+)\. (.+) \((Easy|Medium|Hard)\)$", re.M)
LINK = re.compile(r"^(?:-- )?(https://leetcode\.com/problems/[a-z0-9-]+/)$", re.M)
TOPIC = re.compile(r"^(?:-- )?Topic: *(.*)$", re.M)
PLAN = re.compile(r"^(?:-- )?Study plan: *(.+), no\. (\d+)$", re.M)
SOLVED = re.compile(r"^(?:-- )?Solved on: *(\d{4}-\d{2}-\d{2})\b", re.M)


def slug_of(title: str) -> str:
    """'Implement Trie (Prefix Tree)' -> 'implement-trie-prefix-tree'"""
    return re.sub(r"[^a-z0-9]+", "-", title.lower().replace("'", "")).strip("-")


def create(number: int, title: str, difficulty: str, topic: str = "", *, sql: bool = False,
           slug: str | None = None, plan: str = "") -> Path:
    """Create '<Title>/<title>.py' (or .sql) from the template; an existing file is never touched."""
    slug = slug or slug_of(title)
    folder = ROOT / re.sub(r'[<>:"/\\|?*]', "", title)
    file = folder / (slug.replace("-", "_") + (".sql" if sql else ".py"))
    if file.exists():
        raise SystemExit(f"already there: {file.relative_to(ROOT)}")
    folder.mkdir(exist_ok=True)
    text = (SQL_FILE if sql else PYTHON_FILE).format(
        number=number, title=title, difficulty=difficulty, slug=slug, topic=topic,
        plan=f"Study plan: {plan}\n{'-- ' if sql else ''}" if plan else "",
    )
    file.write_text(re.sub(r" +$", "", text, flags=re.M), encoding="utf-8", newline="\n")
    return file


def read_problems() -> list[dict]:
    """All problems of the repository: study plans first and in their order, then by LeetCode number."""
    found: dict[int, dict] = {}
    for file in sorted(ROOT.glob("*/*")):
        if file.suffix not in (".py", ".sql") or file.parent.name == "tools":
            continue
        text = file.read_text(encoding="utf-8")
        head, link, topic, plan, solved = (p.search(text) for p in (HEAD, LINK, TOPIC, PLAN, SOLVED))
        if not head or not link:
            continue
        number = int(head[1])
        entry = found.setdefault(
            number,
            {"number": number, "title": head[2], "difficulty": head[3], "link": link[1],
             "folder": file.parent.name, "topic": topic[1].strip() if topic else "", "solved": "",
             "order": (plan[1], int(plan[2])) if plan else ("~", number)},
        )
        if solved and (not entry["solved"] or solved[1] < entry["solved"]):
            entry["solved"] = solved[1]
    return sorted(found.values(), key=lambda p: p["order"])


def progress(problems: list[dict]) -> str:
    """The Markdown block between the two markers of the README."""
    solved = [p for p in problems if p["solved"]]
    parts = [
        f"{level} {sum(p['difficulty'] == level for p in solved)}/{sum(p['difficulty'] == level for p in problems)}"
        for level in DIFFICULTIES
    ]
    lines = [f"**Solved: {len(solved)} of {len(problems)}** ({', '.join(parts)})", "",
             "| No. | Problem | Difficulty | Topic | Solved on |", "|---:|---|---|---|---|"]
    for p in problems:
        folder = p["folder"].replace(" ", "%20").replace("(", "%28").replace(")", "%29")
        lines.append(f"| [{p['number']}]({p['link']}) | [{p['title']}]({folder}) | {p['difficulty']} "
                     f"| {p['topic']} | {p['solved'] or '–'} |")
    return "\n".join(lines)


def update(check: bool = False) -> int:
    text = README.read_text(encoding="utf-8")
    before, rest = text.split(START, 1)
    after = rest.split(END, 1)[1]
    new = f"{before}{START}\n{progress(read_problems())}\n{END}{after}"
    if new == text:
        print("README is up to date")
        return 0
    if check:
        print("README is not up to date: run python tools/problems.py update")
        return 1
    README.write_text(new, encoding="utf-8", newline="\n")
    print("README updated")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    new = commands.add_parser("new", help="create the folder and file of a problem")
    new.add_argument("number", type=int)
    new.add_argument("title")
    new.add_argument("--difficulty", choices=DIFFICULTIES, required=True)
    new.add_argument("--topic", default="")
    new.add_argument("--slug", help="last part of the LeetCode address, if it differs from the title")
    new.add_argument("--plan", default="", help='study plan and position, for example "LeetCode 75, no. 1"')
    new.add_argument("--sql", action="store_true", help="create a .sql file instead of a Python file")
    refresh = commands.add_parser("update", help="rewrite the progress table in the README")
    refresh.add_argument("--check", action="store_true", help="only check, change nothing")
    args = parser.parse_args()
    if args.command == "new":
        file = create(args.number, args.title, args.difficulty, args.topic, sql=args.sql, slug=args.slug, plan=args.plan)
        print(f"created: {file.relative_to(ROOT)}")
        return update()
    return update(args.check)


if __name__ == "__main__":
    sys.exit(main())
