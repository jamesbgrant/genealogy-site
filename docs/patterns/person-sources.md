# Person sources (`people.json` -> `sources`)

Optional array on any person record:

```json
"sources": [
  { "label": "1864 marriage, Naas civil register", "url": "https://..." }
]
```

- Rendered as a "Sources" list at the bottom of `/people/<slug>`; the section is omitted when the array is missing or empty.
- Only `http(s)` URLs become links. A label with no URL (or a non-web URL) shows as plain text, so a citation without a link is still allowed.
- Most records have no `sources` key at all; add it only when there is something to list (keeps the 226-record diff small).
- Put links here, not in `notes`. Notes stay readable prose; a plain-text citation in notes (e.g. "civil marriage register, Naas Union, 1864, entry 5") is fine.
- Irish 1901/1911 census links: the old `census.nationalarchives.ie/pages/...` addresses no longer load. Use `https://nationalarchives.ie/collections/search-the-census/census-record/#id=<record id>`, normally the head of household's record (its "View household record" tab shows everyone). Record ids come from `https://api-census.nationalarchives.ie/census/query?census_year=...&county=...&townland__icontains=...` (field `id`; `image_group` is the old URL's last number).
