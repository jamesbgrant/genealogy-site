# Person fields (`src/data/people.json`)

## Life status (split 2026-12-11)

`life-status` used to hold "Alive", "Unknown", a death date or a bare year. It is now two fields on every record:

- `living`: `"Alive"`, `"Deceased"` or `"Unknown"`.
- `date_of_death`: free text, same style as `date_of_birth` (e.g. `"23rd June 1978"`, `1967`). Empty when not known.

`src/lib/people.js` (`isLiving`, `lifeYears`) and the person page read these. A record with `living: "Deceased"` and no date shows "Deceased".

## Optional detail fields

Added only to records that have something to say (like `sources`), so most records don't carry them. All are free text unless noted. The person page leaves out anything blank.

| Field | Shown | Example |
|---|---|---|
| `time_of_death` | Died card, after place | `"21:00"` |
| `marriage_place` | Under spouse, after date | `"St Joseph's Chapel, Cardowan"` |
| `marriage_officiant`, `marriage_witnesses` | Additional records | `"Fr Patrick J. Diamond"` |
| `burial_date`, `burial_plot` | Burial card | `"Lair 356, section D/E, title deed 510"` |
| `baptism_place`, `baptism_officiant` | Baptism card (`baptism` stays the date) | `"St Joseph's, Cardowan"` |
| `birth_registration`, `marriage_registration`, `death_registration` | Additional records | `"Chryston (561), 1978, entry 97"` |
| `also_known_as` | Additional records; also searched on the home page | `"Sister Bridie; Bridget Byrne"` |
| `religion` | Additional records | `"Roman Catholic"` |
| `residences` (array) | Residences list | `[{ "year": "1911", "address": "Dunlavin Lower, Co Wicklow", "source": "1911 census" }]` |
| `mother_name`, `father_name` | Relations, as plain unlinked text, only when `mother`/`father` is blank | `"Mary Docherty"` |
| `follow_up` (array of text) | "To follow up" list, after residences | `["Check the Tithe Applotment Books for Tober"]` |

`marriage_*` fields live on both spouses' records (the data has no separate marriage table).

## Parents without a record

`mother`/`father` hold person ids. When a parent is known only by name (from a certificate) and has no record of their own, leave the id blank and put the name in `mother_name`/`father_name`; the page shows it as plain text instead of "Unknown". If a record is made later, set the id and drop the name field (the id wins anyway).
