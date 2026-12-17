# Michael Perregaard · Targeted bibliography and version map

Checked 12 December 2026. The filename follows the team's convention. No Google Scholar profile or citation totals were used. The [DBLP person record](https://dblp.org/pid/53/4274) was queried via [DBLP SPARQL](https://sparql.dblp.org/sparql) for publications attributed to that person. The returned 13 records have 13 distinct DOIs. Each DOI resolved to a publisher redirect, and its Crossref title matched after normalization. This is a check of record identity. No claim of comprehensive coverage follows.

The [register](works.json) adds a sole-author 1997 manuscript and a paged ICMS presentation. The resulting 15 rows count artifacts. The deck, conference paper and journal article in the parallelization family cannot be counted as three experiments. No extra publication row was created for a manuscript or report used to read a journal or proceedings title.

| Records | Version used | Reading and pagination |
|---|---|---|
| D001 | [IPPS manuscript](https://static.aminer.org/pdf/PDF/000/408/330/joining_forces_in_solving_large_scale_quadratic_assignment_problems_in.pdf) | File pp. 5–10 for the interface, trials and proposed verification. Proceedings ending page from Crossref. Related [DIKU record 96/23](https://di.ku.dk/english/research/technical_reports/). |
| D002, D004 | Published records | Publisher abstracts. D004 joined words split for readability. |
| D003 | [August 1996 author upload](https://www.researchgate.net/publication/2581790_On_the_Applicability_of_Lower_Bounds_for_Solving_Rectilinear_Quadratic_Assignment_Problems_in_Parallel) | Partial. D003 TR cites the numbered manuscript pages 1–19. The [DIKU catalog](https://di.ku.dk/english/research/technical_reports/) lists 96/24. Use the manuscript date on page 1, not the hosting site's date. |
| D005 | [ZRAM manuscript](https://www.cs.unb.ca/~bremner/software/zram/jpdc_qap.pdf) | Full. The [project archive](https://nsl.cs.unb.ca/~bremner/software/zram/) connects the 14-page file to the journal record. Compare D001 Table 1 with D005 Table I before counting experiments. |
| D006 | [Published article](https://www.iro.umontreal.ca/~gendron/Pisa/References/BB/Clausen99.pdf) | Full, file and article pp. 1–17 agree. |
| D007 | IPCO 2001 | Abstract only. |
| D008 | [Carnegie Mellon revision dated April 2000](https://citeseerx.ist.psu.edu/document?doi=6501b6ca2d455de86fb2c51a33b6b1b0d03606a1&repid=rep1&type=pdf#page=1) | Selected sections of 34 numbered pages, cited as D008 TR. The 2002 journal pages 129–154 do not apply. |
| D009 | [Egon Balas's public upload of the article](https://www.researchgate.net/publication/220588838_A_precise_correspondence_between_lift-and-project_cuts_simple_disjunctive_cuts_and_mixed_integer_gomory_cuts_for_0-1_programming) | Selected sections of 25 article pages. Add 220 to the file page to locate the journal page. |
| D010 | [RUTCOR 2–2007](https://rutcor.rutgers.edu/2007.html), [indexed report](https://www.academia.edu/49329219/Solving_Hard_Mixed_Integer_Programming_Problems_with_Xpress_MP_A_MIPLIB_2003_Case_Study) | Partial. D010 TR cites printed pages 1–22 following the front matter. The cover, identifier, five authors and title match the January 2007 report. The direct report PDF link did not yield a usable copy. The 2009 journal article itself remains abstract-only. |
| D011, D013 | ICMS 2016 chapter and journal issue 2018, online 2017 | Abstract and metadata respectively. Different venues, same title and authors. The duplicate-title warning was checked against the distinct DOIs. |
| D012 | [ZIB-Report 17-42](https://optimization-online.org/wp-content/uploads/2017/07/6131.pdf) | Full, file pages 1–8. Subtract two for the printed number on file pages 3–8. Cited as D012 TR. The 2018 proceedings pagination does not apply. |
| R001 | [Sole-author report](https://citeseerx.ist.psu.edu/document?doi=ac09c9e6035a53969d3d3c3bc7070910bde68c0e&repid=rep1&type=pdf#page=1) | Selected sections of 24 numbered pages, dated 12 December 1997. |
| R002 | [Organizer's session archive](https://github.com/ambros-gleixner/ICMS2016) | Full public deck, 27 slides counting successive builds. Timo Berthold presented. The deck and publication credits differ. Treat all numbers as historical team reports. |

## Access and verification

- D001, D005, D006, D012 TR and R002 were read from public PDFs. Local text extraction was supplemented by rendered checks of the selected D006 numeric tables and R002 task and delay tables.
- R001 and D008 TR were available through public web-indexed CiteSeerX text with sequential end folios. D009 was read in the publicly indexed author upload, separated by article page headers. The corresponding local PDF requests did not yield usable files. The local page texts for these three are derived from the indexed text. They are not independent copies. Follow [the selected sections](../../research/cards/cuts.md) and leave damaged expressions unresolved.
- D003 TR and D010 TR were checked against successive printed folios in indexed copies. D003 has split words and damaged mathematical symbols. D010 has flattened tables. Restrict claims to readable passages and unambiguous cells in the [follow-up cards](../../research/cards/s2-01.md).
- Quotation matching checks a local text layer and the recorded page. A matching snippet does not independently verify an interpretation or reproduce a timing. The [index](../papers/INDEX.md) and [cards](../../research/07-paper-cards.md) preserve these distinctions. PDFs and extracted page text are excluded from distribution.
- CMU program entries, a historical team listing, the workshop program and peer context belong to the [resource tracker](../RESOURCES.md). They do not increase the counts above.
