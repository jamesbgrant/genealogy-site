# 2026-12-30 Census households page

- New `/census` page listing every census household found so far, grouped by family (Kinney, Cole, McCusker, Byrne, Grant, McCairney).
- Content lives in `src/data/census.json`: each household has year, country, address, head, `members` (person ids, so names and links follow people.json), optional `also` (people not on the site), `note` and `sources` [{label,url}].
- Households were gathered from people.json residences, census sources and notes. The 1901 Heathfield Square (Robertson) entry has no linked image, only the Kinney folder notes.
- Nav gains "Census"; seo.json gains `census`.
- When a new census record is added to someone's page, add or update the household in census.json too.
- Later: added James's scanned typed census notes (1881/1891 Kinney, 1891/1901 McCusker, 1901 Cole in full, 20 Heathfield Square with four Robertson children). Households gain an optional `details` map (person id -> age/role/occupation text). Households of people not on the site (Long, Heathfield Cottages, 33 Crow Row, High Row) are listed by name only; James's X marks meant "not on the site yet". People.json: 1901 Low Row residences for the Cole children, John #49 brick carrier (1901), 20 Heathfield Square for #121/#231.
- Later: added Andrew #285, James #286, John #287 and Helen May #288 Robertson, children of #231/#121 from the 1901 census (James asked). Id 284 is skipped because open PR 57 uses it.
