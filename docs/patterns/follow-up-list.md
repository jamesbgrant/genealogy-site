# Follow-up list

One master list, two outputs, one source of data:

- Person items: `follow_up` [string] on each person in `src/data/people.json` (shown on their page).
- General items (not about one person): `general` in `src/data/follow-up.json`.
- `/follow-up` page (`src/pages/follow-up.astro`) builds the list from both at build time, grouped by person, sorted by maiden surname then id.
- Word copy for James: `python3 scripts/follow-up-docx.py "/mnt/project-files/follow-up/Follow up.docx"` (needs python-docx). Rerun after any `follow_up` or `general` change; the page updates itself on deploy.

Don't keep a separate hand-written list: that's what went stale before.
