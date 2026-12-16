"""Write the master follow-up list as a Word file.

Reads the same data as the /follow-up page (src/data/follow-up.json for the
general items, people.json follow_up lists for the rest), so the .docx and the
site can't disagree. Rerun after any follow_up change:

    python3 scripts/follow-up-docx.py "/mnt/project-files/follow-up/Follow up.docx"
"""
import datetime
import json
import pathlib
import sys

from docx import Document
from docx.shared import Pt

SITE = "https://genealogy-site.pages.dev"
root = pathlib.Path(__file__).resolve().parent.parent
page = json.loads((root / "src/data/follow-up.json").read_text(encoding="utf-8"))
people = json.loads((root / "src/data/people.json").read_text(encoding="utf-8"))


def text(v):
    return str(v if v is not None else "").strip()


def name(p):
    return " ".join(x for x in (text(p.get("first_name")), text(p.get("married_name")) or text(p.get("last_name"))) if x)


general = [t for t in map(text, page.get("general", [])) if t]
by_person = sorted(
    (
        (p, [t for t in map(text, p.get("follow_up") or []) if t])
        for p in people
        if isinstance(p.get("follow_up"), list)
    ),
    key=lambda e: (text(e[0].get("last_name")), e[0]["id"]),
)
by_person = [e for e in by_person if e[1]]

doc = Document()
doc.styles["Normal"].font.name = "Calibri"
doc.styles["Normal"].font.size = Pt(11)
doc.add_heading(page["hero"]["heading"], level=0)
doc.add_paragraph(
    f"Updated {datetime.date.today():%-d %B %Y}. Also on the site at {SITE}/follow-up, "
    "where each person's name links to their page."
)

doc.add_heading(page.get("general_heading", "General"), level=1)
for t in general:
    doc.add_paragraph(t, style="List Number")

doc.add_heading(page.get("people_heading", "By person"), level=1)
for p, items in by_person:
    doc.add_heading(f"{name(p)} #{p['id']}", level=2)
    for t in items:
        doc.add_paragraph(t, style="List Bullet")

out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "Follow up.docx")
out.parent.mkdir(parents=True, exist_ok=True)
doc.save(out)
print(f"{out}: {len(general)} general, {sum(len(i) for _, i in by_person)} items for {len(by_person)} people")
