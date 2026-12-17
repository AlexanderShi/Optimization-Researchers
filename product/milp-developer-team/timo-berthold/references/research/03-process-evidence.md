# What survives an implementation check

## Read the branch that does no work

The [SCIP 10.0.2 file documentation](https://www.scipopt.org/doc-10.0.2/html/heur__rens_8c.php) gives authorship and constants. A static [source trace](../rens-budget.md) checks those constants, casts, early exits, minimum allowance, resource gate and candidate translation against the exact tagged file. It separates the modern callback from two historical experiments [H001 p. 41] [H002 pp. 112, 123–124]. The callback references a work field whose accumulation cannot be established from the file alone. Measure it across calls under a controlled configuration. No execution of this SCIP version is claimed.

## Read the rows that the prose compresses

- RENS. Recounted the three post-cut pages by the last column and time-limit flag under the page 116 convention. The 159 rows divide into 80 optimal roundings, 15 feasible at limit, 63 proven absent, and one unknown. Table B.13 has the same 159 instance names, though Table 7.2 says 160 [H002 pp. 113, 116–119, 123–124, 275–277, 295–297].
- Propagation. Each appendix Table 4 row carries three heuristic/overall time pairs. Counting the 164 matching rows and their nonmissing objectives reproduces 85, 60 and 96 [R002 pp. 13, 16–17, 24–27]. A new implementation should log continuous completion separately.
- CHAP. Counted nonmissing objective values for each five-minute solver shown in Table 3. These confirm the table's 47 and 44, independently of the virtual comparison in the commentary. The table captions use different reference descriptions [D002 pp. 9–10, 12]. Request event logs and the exact scoring convention before attempting to reproduce the integral.

## Check the counterfactual

Deleting a plugin changes future eligible LPs and incumbents. The diploma thesis tracks the source of improvements and compares both single and group removals [H001 pp. 77–83]. The doctoral thesis reports prior solutions changing even the fixings that define the next relaxation [H002 p. 124]. A frozen-state replay and a full-solver rerun answer different questions.

## Sources

[SCIP 10.0.2 reference](https://www.scipopt.org/doc-10.0.2/html/heur__rens_8c.php) · [Pinned code](https://github.com/scipopt/scip/blob/b8eaf989f9168f966a471b2039ffb75d925d5202/src/scip/heur_rens.c) · [Tagged code](https://github.com/scipopt/scip/blob/v10.0.2/src/scip/heur_rens.c) · [H001](https://www.zib.de/userpage/groetschel/students/Diplom-Berthold.pdf) · [H002](https://www.zib.de/userpage/berthold/Berthold2014.pdf) · [R002](https://webdoc.sub.gwdg.de/ebook/serien/ah/ZIB/ZR-13-03.pdf) · [D002](https://arxiv.org/pdf/2605.05086v1)
