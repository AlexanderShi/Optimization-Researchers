# Sources
Moved verbatim from SKILL.md (TB); later edits are in the git history.

<a id="sources"></a>

## Sources (Appendix)

**Deep reading (2026-12-05)**: [full-text index](sources/papers/INDEX.md) (texts kept local); the card index `references/research/07-paper-cards.md` (32 card entries on 26 works; closed); [08 synthesis](research/08-deep-reading-synthesis.md); [09 evidence ledger](research/09-evidence-ledger.md) (card key `#card-key`: every card's work, version read and page offset); [technique catalog](technique-catalog.md).

The closed files (How to Use) are cited here only by card id with page. The local full texts under `references/sources/papers/` and some code below also carry sealed pages: open only a page or commit this skill cites, none while testing. Identifiers checked at Crossref, DataCite and the arXiv API on 2026-12-05. ([full evidence](research/09-evidence-ledger.md#sources))

### Papers (primary)

Card ids in brackets; read in full unless marked.
- PHD20: *Enhanced predictions and structure exploitation in branch-and-bound*, PhD thesis, TU Berlin, 2020, DOI 10.14279/depositonce-10710 (CC BY 4.0) [H012, chapter level]
- DIP10: *Generic Branch-Cut-and-Price*, Diplomarbeit, TU Berlin, 2010, https://www.zib.de/userpage/gamrath/publications/gamrath2010_genericBCP.pdf [H001, chapter level]
- SEA10: with Lübbecke, *Experiments with a Generic Dantzig-Wolfe Decomposition for Integer Programs*, DOI 10.1007/978-3-642-13193-6_21 [D001, preprint]
- CPAIOR 2013: *Improving Strong Branching by Propagation*, DOI 10.1007/978-3-642-38171-3_25; ZR 12-46, https://webdoc.sub.gwdg.de/ebook/serien/ah/ZIB/ZR-12-46.pdf [D003, report, in part]
- EJCO14: *Improving strong branching by domain propagation*, DOI 10.1007/s13675-014-0021-8 [D004]
- MPC 2015: with Koch et al., *Progress in presolving for mixed integer programming*, DOI 10.1007/s12532-015-0083-5; ZR 13-48, https://webdoc.sub.gwdg.de/ebook/serien/ah/ZIB/ZR-13-48.pdf [D006, report, in part]
- CPAIOR 2015 (ZR 15-10): with Melchiori et al., *Branching on Multi-aggregated Variables*, DOI 10.1007/978-3-319-18008-3_10 [D005, manuscript]
- SBPH15: with Berthold et al., *Structure-Based Primal Heuristics for Mixed Integer Programming*, DOI 10.1007/978-4-431-55420-2_3 [H004, report ZR 15-26]
- OR 2017 (ZR 17-34): with Schubert, *Measuring the Impact of Branching Rules for Mixed-Integer Programming*, DOI 10.1007/978-3-319-89920-6_23 [D009, report, in part]
- MPC 2019: with Berthold et al., *Structure-driven fix-and-propagate heuristics for mixed integer programming*, DOI 10.1007/s12532-019-00159-1 [D010, report ZR 17-56]
- SC16 (ZR 16-45): with Gleixner et al., *Tackling Industrial-Scale Supply Chain Problems by Mixed-Integer Programming*, DOI 10.4208/jcm.1905-m2019-0055; https://optimization-online.org/2016/11/5741/ [H009, report]
- EJCO20: with Berthold and Salvagnin, *An exploratory computational analysis of dual degeneracy in mixed-integer programming*, DOI 10.1007/s13675-020-00130-z [D011]; ZR 19-17, *Exploiting Dual Degeneracy in Branching* [H010]
- SCIP32 (ZR 15-60), https://optimization-online.org/2016/03/5360/ [H005]; SCIP 4.0 (ZR 17-12) [H006]; SCIP 5.0 (ZR 17-61) [H007]; SCIP 6.0 contributions, https://pure.tue.nl/ws/portalfiles/portal/137451871/scipopt_60.pdf [H008]; SCIP70 (ZR 20-10), https://optimization-online.org/2020/03/7705/ [H011]; SCIP 8.0, arXiv:2112.08872 [H013, in part] and its TOMS article, arXiv:2303.07101 [D013]; SCIP 9.0, arXiv:2402.17702; SCIP 10.0, arXiv:2511.18580
- Team lines: MIPLIB 2010, DOI 10.1007/s12532-011-0025-9 [D002]; MIPLIB 2017, DOI 10.1007/s12532-020-00194-3 [D012]; SCIP tutorial ZR 12-27 [H002]; reoptimization, DOI 10.1007/978-3-319-20086-6_14 [D007]; SCIP-Jack, DOI 10.1007/s12532-016-0114-x [D008] and ZR 14-35 [H003, in part]

### Stated methodology (primary)

- HP: homepage, https://www.zib.de/userpage/gamrath/
- SCIPML14: SCIP mailing-list answer, 2014-03-03, https://listserv.zib.de/pipermail/scip/2014-March/001847.html
- MIP24: *New Presolving Techniques in the Cardinal Optimizer*, MIP Workshop 2024 abstract, https://www.mixedinteger.org/2024/; ICIAM23: *New MIP presolving techniques in the Cardinal Optimizer*, abstract, https://iciam2023.org/registered_data?id=01036
- OR21: https://www.euro-online.org/conf/admin/tmp/program-or2021.pdf; EURO22: https://orbilu.uni.lu/handle/10993/51813

### Process evidence (primary)

- SCIP and GCG repositories (commit hashes inline), https://github.com/scipopt/scip, https://github.com/scipopt/gcg
- Thesis record, https://depositonce.tu-berlin.de/handle/11303/11820
- MIPLIB 2017 pages with his COPT 6.5 solutions, e.g. https://miplib.zib.de/instance_details_sct31.html; MIP 2026 competition, https://www.mixedinteger.org/2026/competition/

### Students, collaborators and peers (secondary)

- [04 mentorship](research/04-mentorship.md), with colleagues' theses (Miltenberger, DOI 10.14279/depositonce-22309)
- Achterberg et al. 2020, DOI 10.1287/ijoc.2018.0857; Achterberg and Wunderling 2013, DOI 10.1007/978-3-642-38189-8_18; Bixby and Rothberg 2007, DOI 10.1007/s10479-006-0091-y; Berthold and Salvagnin 2013, DOI 10.1007/978-3-642-38171-3_3; Glankwamdee and Linderoth 2011, DOI 10.1287/ics.2011.0010; Lodi and Tramontani 2013, DOI 10.1287/educ.2013.0112; Gould and Scott 2016, DOI 10.1145/2950048; Scavuzzo et al. 2024, DOI 10.1007/s10107-024-02130-y; Bergner et al. 2015, DOI 10.1007/s10107-014-0761-5; Basso and Ceselli 2022, DOI 10.1007/s12532-022-00230-4; Yıldız et al. 2022, DOI 10.1287/opre.2021.2210; Luteberget and Sartor 2023, DOI 10.1007/s12532-023-00234-8; Balas and Perregaard 2003, DOI 10.1007/s10107-002-0317-y

---

> Generated with [女娲 · Skill造人术](https://github.com/alchaincyf/nuwa-skill) research-craft mode
