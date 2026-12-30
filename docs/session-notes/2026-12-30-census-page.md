# 2026-12-30 Census households page

- New `/census` page listing every census household found so far, grouped by family (Kinney, Cole, McCusker, Byrne, Grant, McCairney).
- Content lives in `src/data/census.json`: each household has year, country, address, head, `members` (person ids, so names and links follow people.json), optional `also` (people not on the site), `note` and `sources` [{label,url}].
- Households were gathered from people.json residences, census sources and notes. The 1901 Heathfield Square (Robertson) entry has no linked image, only the Kinney folder notes.
- Nav gains "Census"; seo.json gains `census`.
- When a new census record is added to someone's page, add or update the household in census.json too.
