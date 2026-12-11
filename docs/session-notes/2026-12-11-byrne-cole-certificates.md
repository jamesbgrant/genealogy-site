# 2026-12-11 Byrne/Cole certificates and new person fields

- Reviewed James's "James Byrne Mary Cole" folder (JJB 1904 birth, 1928 marriage, JJB 1978 death, Mary 1990 death, Helen 1930 birth, 1911 census, Bedlay and Dalbeth lair deeds, Sr Bridie death notice link).
- Updated #20, #50, #17, #117, #45, #52, #37, #169, #28, #30, #13 with the facts and plain-text sources.
- Split `life-status` into `living` + `date_of_death`; added optional fields (see docs/patterns/person-fields.md).
- Bedlay lair 356 deed "last interment" reads like 24 June 1948 but is most likely 1978 (James Joseph, first burial per James). Council cemeteries office (01698 506300) holds the lair register. #13 Bridie and #14 Bridget may be the same person (Sr Bridie); not merged.
- Built on PR 17's branch (claude/project-thread-omev69), so this PR includes its commit.
