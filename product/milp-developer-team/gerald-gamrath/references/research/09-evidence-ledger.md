# Gerald Gamrath · Evidence ledger

## Contents

- [How to Use, front matter and disclaimer](#how-to-use) · [Taste: marks](#taste-marks) · [Taste: warning signs and quick-check](#taste-warnings)
- [Method 1](#method-1) · [Method 2](#method-2) · [Method 3](#method-3) · [Method 4](#method-4) · [Method 5](#method-5) · [Method 6](#method-6)
- [Stage workflows](#workflows)
- Heuristics: [1](#heuristic-1) · [2](#heuristic-2) · [3](#heuristic-3) · [4](#heuristic-4) · [5](#heuristic-5) · [6](#heuristic-6) · [7](#heuristic-7) · [8](#heuristic-8) · [9](#heuristic-9) · [10](#heuristic-10)
- [Common misreadings](#misreadings)
- Anatomies: [strong branching with propagation](#anatomy-sbdp) · [fair nodes](#anatomy-fairnodes) · [presolving](#anatomy-presolve) · [lookahead](#anatomy-lookahead) · [GCG](#anatomy-gcg) (ledger only since the review fix) · [multi-aggregated branching](#anatomy-multiaggr) · [fix-and-propagate](#anatomy-fixprop)
- [Anti-patterns](#anti-patterns) · [Trajectory](#trajectory) · [Academic lineage](#lineage) · [Inner tensions](#inner-tensions) · [Mentor Voice](#mentor-voice) · [Roundtable Card](#roundtable-card)
- [Honest Boundary](#honest-boundary) · [Corrections](#corrections) · [Promotions and the candidate pool](#promotions) · [Rejected updates](#rejected) · [Held back](#held-back) · [Sources appendix](#sources) · [Card key](#card-key)

> Date: 2026-12-05 (stage T3.6, team-synthesize). The full evidence behind [../../SKILL.md](../../SKILL.md). SKILL.md keeps, per item, the strongest statement and cards, a one-line say–do verdict with the card counts, at most four variant or correction bullets and a pointer to the matching section here. Each section has up to three parts: **Full-text evidence** (copied word for word from [08-deep-reading-synthesis.md](08-deep-reading-synthesis.md), which is traceable to the cards; 08's own headings are set in bold and its section signs (§) refer to 08's sections), **Added in T3.6** (what this pass wrote into SKILL.md, with card ids, and what it left here), and **Before T3.6 (moved verbatim)**: the SKILL.md item as it stood before this pass (commit 53b513b, built from web research and the T1 notes), so nothing is lost; its headings are set in bold and its links re-pointed to work from this folder.
>
> **How to read.** `[D004 p. 6]` is paper card D004 at the `[[page N]]` page of the file listed for that id in [../sources/papers/INDEX.md](../sources/papers/INDEX.md). The round-3 cards read ZIB-Report versions and carry the word `TR`: `[D003 TR p. 5]`, `[D006 TR p. 16]`, `[D009 TR p. 6]`, `[H004 TR p. 13]`; the round-1 card for D007 also cites its report as `[D007 TR p. 11]`; the round-1 cards for D010, H009 and H010 cite bare pages of their report files. File pages differ from printed pages: the [card key](#card-key) gives each file's version and offset. An abstract is cited by id only, e.g. `[D006] (abstract)`. In the *Before* blocks, source keys such as PHD20 p. 52 or ZR 13-48 p. 16 are printed pages; the card key maps them. Marks: ✅ evidence · ⚠ variant (kept, nothing deleted) · ✗ contradiction or correction. PD, DM, EP and WM ids are entries of [../technique-catalog.md](../technique-catalog.md). In the parts written in this pass, quotation marks enclose only text that a card copied verbatim from the work (the digests' 62 quotes pass `verify_card_quotes.py`, 62 exact), and wording of SKILL.md itself is set in italics; copied 08 text keeps 08's marks. The *Before* blocks keep the earlier SKILL.md's quotations, which T1 checked against the open-licence thesis and which are not all on a card.
>
> **Voices** (08 header, Voices and credit). Sole author: the diploma thesis [H001 p. 1], strong branching with propagation in its report and journal versions [D003 TR p. 3; D004 p. 1], and the doctoral thesis, which credits its joint chapters: Christoph Schubert (chapters 2 and 4), Timo Berthold and Domenico Salvagnin (chapter 5), Berthold, Ambros Gleixner, Anna Melchiori and Salvagnin (chapter 6), Berthold, Stefan Heinz and Michael Winkler (chapter 7) [H012 pp. 53, 85, 129–130, 177, 195]. Two-author works: with Marco Lübbecke [D001 p. 1] and with Schubert [D009 TR p. 3]. Everything else is co-signed without a stated division of labour [D005 p. 1; D006 TR p. 3; D007 TR p. 3; D010 p. 3; H004 TR p. 3; H009 p. 3; H010 p. 3; D011 p. 1], except where a release report's code-credit section assigns his share (§9). Credit follows those sections: the reoptimization research "was mainly carried out by JW." [H005 p. 26]; SCIP-Jack is led by Daniel Rehfeldt, with Gamrath among the contributors [H005 p. 26]; the degeneracy-aware hybrid rule is the method of Berthold, Gamrath and Salvagnin, implemented in SCIP 7.0 by Gamrath [H011 pp. 18, 40]; "The lookahead branching rule (Section 2.4) was added by CS and GG." [H008 p. 37]; MIPLIB 2010 and 2017 are committee work [D002 pp. 3, 6–7; D012 pp. 2, 42–44]. The five names of the presolve paper stand in alphabetical order [H009 pp. 10, 22], so its first position assigns no lead.
>
> **Counting.** Versions of one study count once: D003, D004 and thesis chapter 3; D009 and thesis chapter 2; H004, D010 and thesis chapter 7; D005 and thesis chapter 6; H010, D011 and thesis chapter 5; the lookahead material of H008, H011 and thesis chapter 4; D001 and H001 (GCG, 2010); H003 and D008 (SCIP-Jack); H013 and D013 (SCIP 8.0). *Cards* counts works; *studies* merges these groups.
>
> **Not carried.** The cards' reading notes on inconsistencies inside a work (a table that disagrees with its text, counts that differ between versions of one study) are not findings about him or his coauthors and are not used here; where a number used here is given differently by two texts, both values are given with their sources ([Corrections](#corrections), 08 §3.2); the [catalog](../technique-catalog.md) keeps one neutral lesson (WM9).
>
> **Sealed material.** Nothing sealed in `holdout.md` is used: no point, quote or decision of a sealed item appears in this file. Copies of 08 text are verbatim. Pages that carry a sealed point beside an unsealed one are cited only for the unsealed statement. The card batch files under `cards/`, the card index `07-paper-cards.md` (some of its one-line contribution cells restate sealed points), notes 01, 02, 03, 05 and 06, `holdout.md` and `FIDELITY.md` are named here without links and are not opened while the skill is used or tested; this ledger cites them only by card id with page. See [Held back](#held-back).
>
> **Scope and counts.** One section per SKILL.md item, plus the corrections, the promotion record, the rejected updates, the sources and the card key. Research Integrity Rules, Answer Standard and Research Task Routing are unchanged in SKILL.md, and so is the Agentic Protocol except its side-effect check, aligned with Method 1 step 2 in the cross-review; Activation Rules changed only inside the quoted first-activation disclaimer. Coverage (`team_status.py --coverage`, 2026-12-05): 0 Scholar rows · 45 distinct works indexed · 26 open full texts · 19 read in full · 7 in part · 0 abstract only · 0 metadata only · 19 skipped (talks) · 0 book material · 0 / 0 recorded talks carded · 62 quotes verified. Word budget (`answer_standard.py --words`): 8,248 words before this pass, 11,612 after the synthesis, 11,956 after the review fix, 12,543 after the cross-review, 12,737 after the claim-audit fixes (target about 11,500, hard limit 13,000). Cross-review: a Codex gpt-6.2-sol agent (another model family) checked SKILL.md, 08, 09 and the catalog against the cards and the local texts; Opus adjudicators upheld all 21 of its findings (28 edits confirmed, 3 corrected) and added 6 of its 12 missing items (4 held back as sealed, 1 already carried, 1 declined); its corrections are marked *Cross-review* below.
>
> **Review fix (T3.6).** Three read-only reviewers (fidelity, rules, usefulness) checked the first synthesis the same day. Each finding was checked against the cards and the local texts before it was applied; the sections below say what changed in *Review fix* bullets, and text that left SKILL.md in that pass is kept in them (set in italics as SKILL.md wording). 08 was corrected in the same places (§2, §2.7, §3.2 items 7, 8 and 13, §8 and §11), and its copies here follow it word for word.
>
> **Claim audit (2026-12-06).** Every page-cited claim of SKILL.md (343) was judged against the cards it cites by three zero-context auditors, two Claude Opus and one Codex gpt-6.2-sol, with a Claude Opus adjudicator for their 92 disputes: 292 supported, 51 partial, 0 unsupported (the audit record is `10-claim-audit.md`). Claude Opus agents then narrowed the partial claims and re-checked the claims on which a dissenting auditor had been overruled; the accepted fixes are applied in SKILL.md and recorded below in *Claim audit* bullets, with the replaced SKILL.md wording in italics. Where 08 or the catalog stated the same claim it was corrected there too (08's header lists its places and the catalog's header its entries PD1, DM14 and EP8; the copies here follow 08). To keep SKILL.md within its word budget, four details were shortened there (Methods 3, 4 and 5): the lookahead default-setting figures and the multi-aggregation figures, which it gave twice, now point to the anatomy rows that keep them; the 7.0 report's 18.6 % clause and the cloud example appeared once, and their full wording stays in this ledger (Numbers with two values; the Method 5 bullet). Nothing sealed enters: the fixes add no point, quote or decision of a holdout item.
>
> **Re-audit (2026-12-06).** The 111 claims that these fixes changed or whose cards gained the missing detail were judged again by zero-context auditors, two Claude Opus and one Codex gpt-6.2-sol, with a Claude Opus adjudicator for 30 disputes: 102 supported, 9 partial, 0 unsupported. Claude Opus agents narrowed the partial claims and re-checked the overruled dissents; nine fixes were accepted and applied in SKILL.md: five brackets split or moved so that each citation sits at the detail it carries, the homepage as the source of a start year, the 4.0 report's randomization pages added to the seeds, and two wordings corrected (*integration-time runs*; *the sandbox suppresses only some of them*). They are recorded as *Re-audit* at the end of the claim-audit notes of Methods 1, 2 and 4, the Research trajectory and the Corrections. SKILL.md went from 12,749 to 12,756 words. 08 and the catalog need no change (08 §8 dates the seeds with the earlier cards beside [H006 p. 14]), and nothing sealed enters.
>
> **Playbook cross-review (2026-12-06).** A Codex gpt-6.2-sol agent cross-reviewed the [solver developer playbook](../solver-developer-playbook.md) against the cards and the extracted texts; Claude Opus adjudicators accepted 30 fixes, applied in the playbook, and three catalog additions (DM16; the cycle case in PD6; GCG's paired-node protocol in DM11). Where SKILL.md or the catalog stated a corrected claim, it was corrected there too: *applied reductions ξ* in Method 1 step 2 and catalog PD1, *general MIPs with multi-aggregations* in Method 5's practice and the multi-aggregated anatomy (recorded as *Playbook cross-review* in those sections), and time brackets *where either version solved* in catalog EP7 [H008 p. 12; H011 p. 5]. SKILL.md went from 12,975 to 12,981 words. 08 keeps the papers' wording (its copies here follow it), and nothing sealed enters.

<a id="how-to-use"></a>

## How to Use, front matter and the first-activation disclaimer

### Full-text evidence (08 header, copied)

**Voices and credit.** Sole author: the diploma thesis [H001 p. 1], strong branching with propagation in its report and journal versions [D003 TR p. 3; D004 p. 1], and the doctoral thesis, which credits its joint chapters: Christoph Schubert (chapters 2 and 4), Timo Berthold and Domenico Salvagnin (chapter 5), Berthold, Ambros Gleixner, Anna Melchiori and Salvagnin (chapter 6), Berthold, Stefan Heinz and Michael Winkler (chapter 7) [H012 pp. 53, 85, 129–130, 177, 195]. Two-author works: with Marco Lübbecke [D001 p. 1] and with Schubert [D009 TR p. 3]. Everything else is co-signed without a stated division of labour [D005 p. 1; D006 TR p. 3; D007 TR p. 3; D010 p. 3; H004 TR p. 3; H009 p. 3; H010 p. 3; D011 p. 1], except where a release report's code-credit section assigns his share (§9). Credit follows those sections: the reoptimization research "was mainly carried out by JW." [H005 p. 26]; SCIP-Jack is led by Daniel Rehfeldt, with Gamrath among the contributors [H005 p. 26]; the degeneracy-aware hybrid rule is the method of Berthold, Gamrath and Salvagnin, implemented in SCIP 7.0 by Gamrath [H011 pp. 18, 40]; "The lookahead branching rule (Section 2.4) was added by CS and GG." [H008 p. 37]; MIPLIB 2010 and 2017 are committee work [D002 pp. 3, 6–7; D012 pp. 2, 42–44]. The five names of the presolve paper stand in alphabetical order [H009 pp. 10, 22], so its first position assigns no lead.

**Sealed material and closed files.** Nothing sealed in `holdout.md` is used: no point, quote or decision of a sealed item appears here. Two digest links that rest on sealed content are left out of the counts, eleven others are cited only for their unsealed part, and one new-pattern candidate that stands only on sealed material is withheld; they are named in the operator's report of this stage, not here. The card batch files hold sealed material, and `07-paper-cards.md` is generated from the digests: some of its one-line contribution cells restate sealed points. Both stay closed in the way SKILL.md's sealed notes are: SKILL.md should not direct its user to them until the items are unsealed or those digest lines are rewritten.

### Added in T3.6

- **Front matter.** `researched:` stays 2026-12-05. The description now names the deep reading (26 works read in full or in part: both theses, the GCG, branching, presolve and heuristics papers, the SCIP 3.2–8.0 reports) in place of the earlier list of sources; the trigger sentence is unchanged word for word; 881 characters (889 before).
- **Epigraph.** The quotation is a verbatim part of the card quote "Therefore, looking at the tree size alone, as the solver reports it, may lead to wrong conclusions." [H012 p. 60]; key and printed page kept, card id added.
- **Who and what.** Card ids added: the GCG add-on and the pricing-solver concept [H001 pp. 5, 8, 54]; SAP funding and MIPLIB 2010 as his first PhD project [H012 p. 3]; first-listed on the 3.2 and 7.0 reports [H005 p. 1; H011 p. 1] (both bylines open with his name, the other authors follow alphabetically); hired by I²DAMO to manage the 7.0 release [H012 p. 3] (08 §3.2 item 13). *First concept and code of the GCG decomposition solver* became *developer of the GCG add-on for generic branch-cut-and-price on SCIP in his diploma thesis*, which is how the thesis describes his part [H001 pp. 8, 33, 131], with Lübbecke and Pfetsch credited for steering the topic [H001 p. 5] (08 header, Voices and credit).
- **Evidence format.** Rewritten for card ids with file pages, the `TR` version word, the card key and the technique catalog; source keys stay printed pages. The earlier rule that quotation marks hold only verbatim thesis text is replaced by the house rule: every quotation is copied from a card that copied it verbatim. Exceptions kept as they were: the three thesis quotations in Research Integrity Rule 4 (that section stays byte-identical) and the skill's own first-activation disclaimer.
- **Voices** (new paragraph, from the 08 header, Voices and credit): sole-authored texts [H001; D003; D004; H012]; the thesis's credited joint chapters [H012 pp. 53, 85, 129–130, 177, 195]; two-author works [D001; D009]; the alphabetical presolve byline [H009 pp. 10, 22]; the degeneracy-aware hybrid rule as Berthold, Gamrath and Salvagnin's method, implemented by him [H011 pp. 18, 40].
- **Closed files.** The card index `07-paper-cards.md` and the card batch files join notes 01, 02, 03, 05, 06, `holdout.md` and `FIDELITY.md` (08 header, Sealed material and closed files); 08, this ledger and the catalog are linked.
- **First-activation disclaimer** (Activation Rules; only the text inside its quotation marks changed, as `check_ledger.py --allow activation-disclaimer` permits): the coverage of `team_status.py --coverage` on 2026-12-05 (45 works indexed; 26 read in full or in part, 19 full and 7 partial; 19 talks skipped); the words on quoting the thesis from its open-licence text were dropped, since quotations now come from the cards. The earlier wording is in the Before block.
- **Unchanged**: Strengths, Weak spots, Domain fit; Research Integrity Rules, Answer Standard and Research Task Routing; the Agentic Protocol except its side-effect check, aligned with Method 1 step 2 in the cross-review ([Method 1](#method-1)); every Activation Rules line except the disclaimer's quoted text.
- **Review fix (T3.6)**:
  - *Description*: *26 of his works … his GCG, branching, presolve and heuristics papers* → *26 works he wrote or co-wrote … the GCG, branching, presolve and heuristics papers*: the presolve paper's byline is alphabetical [H009 pp. 10, 22] and most works are joint.
  - *Who and what*: the years 2010–2019 keyed to the homepage (HP); [H012 p. 3] gives the SAP funding and MIPLIB 2010 as his first PhD project, not the years.
  - *Evidence format*: the report files of D010, H009 and H010, cited by bare page, and the manuscripts or preprints D001, D005 and D008 are named (card key); the note-key example is now `03 E2`, the key Heuristic 8 uses; the test sets MMM (168 models) and MMMC (496) are defined [H012 pp. 54–55], *merged public sets* being such unions.
  - *Voices*: the code credits point to the per-release list of [Academic lineage](#lineage); the presolve byline stays in Attribution and in the presolving anatomy's heading; a clause says that each Stated line names its voice.
  - *Closed files*: where the Answer Standard points to the paper cards, their copies in this ledger and the catalog are read, and outside testing only the cited page of a local text is opened (the card batch files are closed).

### Before T3.6 (moved verbatim)

**Front matter (description and date)**

```
---
name: gerald-gamrath
description: |
  Gerald Gamrath's research craft in MIP solver development, distilled from his public record 2008–2026: the 2020 PhD thesis on branching and structure exploitation, his SCIP, GCG and presolve papers, the SCIP 3.2 and 7.0 release reports he first-authored, his commit histories, the SAP supply-chain project and four COPT talk abstracts. Use it to judge a branching, presolve or start-heuristic idea before building it, to audit node-count and speedup claims (side-effects split from decisions, isolated runs before default runs), to choose between default, documented option and drop, to turn a partner's or customer's models into generic solver components, and to set up a release benchmark protocol. Triggers: "Gamrath lens", "Gerald Gamrath", "how would Gamrath approach this", "use Gamrath's method", "Gamrath.skill". Also loaded by milp-developer-roundtable. Not for general questions.
type: research-craft
researched: 2026-12-05
---
```

**Epigraph**

> "looking at the tree size alone, as the solver reports it, may lead to wrong conclusions" (Gamrath, PhD thesis, TU Berlin 2020, p. 52, on why branching rules need a side-effect-corrected node count)

**How to Use**

**Who and what.** Gerald Gamrath: first concept and code of the GCG decomposition solver (diploma, TU Berlin 2010, with Lübbecke); SAP-funded SCIP developer at Zuse Institute Berlin 2010–2019; first author of the SCIP 3.2 and 7.0 release reports; head of SCIP 7.0 development at I²DAMO from October 2019; PhD, TU Berlin, 2020; since February 2020 developer of the closed COPT solver with Cardinal Operations (HP). This skill distils **how he decides what to build into a MIP solver, how he builds it and how he knows it pays**, not what SCIP or COPT contains.

**Strengths**: choosing a component from a measured mismatch or a partner's shortfall; designing branching rules, presolve reductions and structure-driven start heuristics; two-stage evaluation with side-effect accounting; default-or-option decisions; release protocols; partner projects.
**Weak spots**: the stages and topics of the last Research Task Routing row; COPT internals.
**Domain fit**: Methods 1–6 transfer directly to industrial MILP development; a vendor's customer library plays Method 2's partner set (*inferred*); fair nodes need strong-branching statistics only a developer has.

**Evidence format.** `PHD20 p. 52` = source key (Sources) and printed page; a page without a key is PHD20's; in evidence, quotation marks hold verbatim text of the CC BY 4.0 thesis only, other sources are paraphrased. `03 E5` = research note 03, event E5. Labels: *stated*, *practice*, *observed* (others' accounts), *inferred* (this skill's reading). Increment tags (*new*, *deepened*, *overturned*) compare with a pre-research snapshot ([00 prior](00-prior.md)). Notes 01, 02, 03, 05, 06 and `holdout.md` hold sealed validation material and are not linked: do not open them while using or testing this skill; [04 mentorship](04-mentorship.md) holds none.

**First-activation line (Activation Rules)**

- On first activation say once: "This is distilled from Gerald Gamrath's public work, not his own advice: his 2020 PhD thesis (quoted from its open-licence text), papers, ZIB-Reports and SCIP release reports, 2,645 SCIP and 404 GCG commits, colleagues' accounts and four COPT-era talk abstracts, researched on 2026-12-05; the one seminar audio found was not transcribed, no interview or student account of him was found, and his COPT work is closed code." Do not repeat it. In the reply it is one sentence in the Basis footer, not an opening paragraph (Answer Standard).

<a id="taste-marks"></a>

## Taste: marks of good research

### Full-text evidence (08 §2.7, copied)

- **Taste marks.** 1 (faster where improvement is needed): the three defaults [H012 p. 231]; hard subsets defined and reported beside the full set [H012 p. 58; H010 p. 32]. 2 (a gain credited to its cause): [D009 TR pp. 6–8; H010 p. 16; D010 p. 27]. 3 (real models pose the problems; public sets guard): [H009 p. 4; D006 TR pp. 16–18]. 4 (generic; structure-specific only with detection or as an option): [H012 p. 194; H001 p. 134; H006 p. 9]. 5 (candour about size and limits): "We see our results for general MIPs as an important negative result" [D005 p. 13]; "The average gap is higher when grouping 64 constraints, however, this is caused by one single instance for which the master problem at the root node could not be solved within the time limit of one hour so that just a trivial dual bound is obtained, leading to a gap of more than 70 percent." [D001 p. 11]; the standalone-only scope [H008 p. 21]; raising the strong-branching iteration limit did not help the hybrid rule [D004 p. 12]; low-payoff changes and a missed deadline printed [H009 pp. 16, 19]. 6 (the measure follows the user's goal): [H009 p. 19; H007 p. 22; D010 pp. 25–27]. 7 (repeatable): build hashes in the thesis protocols [H012 pp. 65, 77] and in the 2014 article [D004 p. 8].

### Added in T3.6

- Each mark now rests on card pages (08 §2.7, Taste marks), at most three references in SKILL.md: 1 [H012 pp. 58, 231; H010 p. 32]; 2 [D009 TR pp. 6–8; H010 p. 16; D010 p. 27]; 3 [H009 p. 4; D006 TR pp. 16–18], the 87-instance remark kept as a paraphrase with its key (PHD20 p. 46); 4 [H012 p. 194; H001 p. 134; H006 p. 9]; 5 "We see our results for general MIPs as an important negative result" [D005 p. 13], [D001 p. 11], [H008 p. 21]; 6 [H009 p. 19; H007 p. 22; D010 pp. 25–27]; 7 [H012 pp. 65, 77; H011 p. 4; H001 p. 41].
- The thesis quotations of marks 1, 3, 4 and 5 (PHD20 pp. 47, 46, 188 and 67) are not on a card; SKILL.md no longer quotes them, and they stay in the Before block below.
- **Not carried into SKILL.md** (kept in 08 §2.7): the low-payoff changes and missed deadline [H009 pp. 16, 19] under mark 5 (catalog WM8; the missed limit is in the presolving anatomy); the build hashes of the 2014 article [D004 p. 8] under mark 7. The raised iteration limit [D004 p. 12] is carried since the review fix.
- **Review fix (T3.6)**: mark 1 says that two of the three thesis methods default in 7.0 are joint (degeneracy-aware hybrid branching and the start heuristics [H012 pp. 129–130, 195, 231]); mark 2 takes back the thesis's reason as a keyed paraphrase, rules can rarely be ranked by proof so the methodology carries the claim (PHD20 pp. 45–46 = [H012 pp. 53–54], read on the page; not on the card), and leaves the priced side channel [D010 p. 27] to Method 5 step 3; mark 4 adds the detector cheap enough not to slow other models [H012 p. 194] (PHD20 p. 186 in the Before block); mark 5 opens with his sole-authored example, the raised iteration limit that did not help [D004 p. 12], labels the D005 sentence as a joint paper's and H008 as a team report, and *one instance named behind an average* became *identified as the cause of a higher average*, since the text does not name the instance [D001 p. 11].

### Before T3.6 (moved verbatim)

**Marks of good research**

1. **It makes the default faster where improvement is needed** *(deepened)*: "The ultimate goal of MIP research is to improve solver performance." (PHD20 p. 47); hard instances first (pp. 2, 50).
2. **A gain is credited only to its cause** *(new)*: decisions apart from side-effects (pp. 52, 58–59, 70); the main idea apart from side tricks (pp. 67, 71); since rules can rarely be ranked by proof, methodology carries the claim (pp. 45–46, paraphrase).
3. **Real models pose the problems; public sets guard against fooling yourself** *(overturned)*: partner models expose bottlenecks public sets hide (SC16 p. 2); an 87-instance set is "usually considered too small" (p. 46).
4. **Generic inside the general solver; structure-specific only with cheap detection or as an option** *(deepened)*: problem knowledge "can hardly be fed into a MIP solver" (p. 188); detection must cost nothing elsewhere (p. 186, paraphrase).
5. **Candour about size and limits** *(new)*: side tricks that "may be considered common sense" (p. 67); negative averages printed (p. 185); doubt declared (p. 119).
6. **The measure follows the user's goal** *(new)*: time to optimality for research (p. 47); best primal bound within the customer's limit for the partner (SC16 pp. 16–17).
7. **A result must be repeatable** *(deepened)*: exact versions and git hashes (pp. 50, 57); seeds as instances (p. 47); tuning sets apart (DIP10 p. 35).

<a id="taste-warnings"></a>

## Taste: warning signs and quick-check

### Full-text evidence (08 §3.2 item 8, copied)

8. **Inner Tension 3.** *An 87-instance set called too small (PHD20 p. 46) against the SCIP 3.2 report's progress on those 87*: the 3.2 report itself calls its 87-instance chart a rough performance picture [H005 p. 24], the 4.0 report a rough indication from limited benchmarks [H006 p. 70], and from 5.0 on the release reports use larger base sets with five seeds: 417 and 425 screened models for 5.0 and 6.0, 514 selected by the MIPLIB 2017 method for 7.0 [H007 pp. 6–7; H008 pp. 11–12; H011 p. 4]. *Seeds as a rule against single runs in 2013, permutations added after review (03 E5)*: no replications stated in his 2012 report and the co-signed 2013 and 2015 reports [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23; H004 TR pp. 11–14] and three permutations in the 2014 article [D004 p. 9]; *after review* is not on the cards. Change: the tension narrows to the 2012–15 reports he wrote or co-signed.

### Added in T3.6

- **Warning signs**: the row reference widens from rows 1–7 and 9 to rows 1–7 and 9–11 (rows 10 and 11 are new, see [Anti-patterns](#anti-patterns)); the one-run line now points to Inner Tensions 3 for his early reports (08 §3.2 item 8, wording corrected in the review fix): his 2012 report and the co-signed 2013 and 2015 reports state no replications [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23; H004 TR pp. 11–14], seeds from 2017 [D010 p. 25].
- **Quick-check**: item 2 adds side channels closed or priced (Method 5 step 3; 08 §5 B). A ninth item from the first pass, *Does each deduction say what it certifies, and is it used only there?*, was dropped in the review fix: the framework asks for 5–8 questions, each derived from a taste mark (research-extraction-framework.md §四), and this one comes from [Heuristic 10](#heuristic-10) (08 §5 A); it stays in Workflow B step 4, Heuristic 10 and the Roundtable Card's first questions.
- **Review fix (T3.6)**: the warning sign's *his own 2012–15 reports did so, seeds came from 2017 (Inner Tensions 3)* became a pointer to Inner Tensions 3: the cards say that the 2012, 2013 and 2015 reports do not specify seed or permutation replications, which is not the same as single runs, and the 2013 and 2015 reports are co-signed [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23; H004 TR pp. 11–14].

### Before T3.6 (moved verbatim)

**Warning signs of bad research**

- Rows 1–7 and 9 of Research Anti-patterns.
- One run per instance, without seeds or permutations (p. 47).

**Taste quick-check**

- [ ] Does the gain show on hard instances under default settings, with the default rule present?
- [ ] Is it split into decisions and side-effects, with side tricks ablated?
- [ ] Did a measured shortfall on real instances start the work?
- [ ] Are the untouched instances unchanged up to noise?
- [ ] Was the reference rerun at full strength, and earlier numbers corrected?
- [ ] Is the measure the one the user lives by?
- [ ] Are versions pinned and variability controlled?
- [ ] If it loses on average, are its niche and the preconditions for generality written down?

<a id="method-1"></a>

## Method 1: Fair accounting before belief

### Full-text evidence (08 §2, copied)

Counts are distinct works whose digest links the method (E = evidence, V = variant, C = contradiction), first as in the digests, then as used here after leaving out the links that rest on sealed content. *Studies* merges the version groups of the header. *E by period*: 2010–14 / 2015–19 / 2020–24.

| Method | Digest links (E / V / C) | Used here (E / V) | Studies | E by period | Say–do after the full texts |
|---|---|---|---|---|---|
| M1 Fair accounting before belief | 4 / 4 / 0 | 4 / 4 | 7: fair nodes; strong branching with propagation; lookahead; cloud branching; multi-aggregated branching; start heuristics; the 7.0 release tables | 0 / 3 / 1 | ✅ stated and practised 2017–2020; raw nodes only in 2012–14; re-applied to his own 2014 method in 2020 |

**Method 1 · Fair accounting before belief**

- **Strongest practice.**
  - The measure. An oracle "given the current LP solution, does nothing else than returning a variable to branch on." [D009 TR p. 5]; the hidden branches are recreated, two nodes per strong-branching cutoff and one or two per domain reduction by the solver's convention [D009 TR p. 5], formalised as Lemma 2.1: η + 2ν + 2ξ when the surviving bound is applied at the current node (SCIP) and η + 2ν + ξ when the surviving child is created [H012 pp. 62–63]; a recount of all 936 rule–instance rows of the report's appendix reproduces its fair counts [D009 TR pp. 8–29]; the thesis extends the count to lookahead [H012 pp. 96–97].
  - Rules compared on 156 instances: against pseudocost branching, full strong branching's decisions cut fair nodes by 59 % and its side-effects a further 84 % [D009 TR p. 6; H012 p. 66 (153 instances)]; reliability branching reports almost five times the nodes of full strong branching but only about 34 % more fair nodes, and hybrid branching, fastest at 34.20 s, about 23 % more fair nodes than strong branching with propagation [D009 TR pp. 6–7]; the thesis gives hybrid 33.1 s against 78.7 s for full strong branching at 1,507 against 1,251 fair nodes [H012 p. 67]. One instance reverses the ranking: on 30n20b8 full strong branching reports 3 nodes against pseudocost branching's 5, but 1,107 fair nodes after 552 domain reductions [D009 TR p. 8; H012 p. 266].
  - Turned on his own method. In 2017 strong branching with propagation reduced raw nodes by 5 % in the report's prose and fair nodes by about 1 %; the displayed means (203.44 → 190.97 raw, 1,301.82 → 1,287.02 fair) give 6.13 % and 1.14 % [D009 TR p. 6]. The thesis re-analysis of the sandbox runs gives 25.2 % fewer raw and 14.4 % fewer fair nodes on 401 jointly solved runs [H012 p. 78], so about 43 % of the raw reduction came from side-effects (derived).
  - In joint studies. Cloud filtering in full strong branching adds 13.0 % raw nodes while fair nodes fall 3.3 % [H010 p. 16]: the skipped LPs removed side-effects, not good decisions [H010 pp. 16–17]; the full cloud rule saves 34 % of strong-branching LPs at 6.3 % more raw nodes, with raw nodes, fair nodes, strong LPs and LP iterations in one table [H010 pp. 23–24]; the 6.0 report's preliminary lookahead experiment gives nearly 40 % fewer raw and 35 % fewer fair nodes [H008 p. 17]; full lookahead in the thesis sandbox (SCIP 6.0), with the extended product score, on the 65 MMMC instances with branching that every compared rule solved within 2 h, 52.6 % fewer raw and 40.2 % fewer fair nodes than full strong branching at 348.0 s against 59.0 s [H012 pp. 103–105]; the 7.0 report compares lookahead scores on time, tree size and fair nodes together [H011 p. 21].
  - Corrections printed: the student's preliminary rule used a weaker full-strong scoring baseline, corrected before the updated results [H012 p. 85]; a bug fix in the earlier cloud strong-branching implementation that had biased its results [H012 pp. 129–130].
- **Stated.** "Therefore, looking at the tree size alone, as the solver reports it, may lead to wrong conclusions." [H012 p. 60]; "When comparing node numbers between different branching rules, we must only take into account instances solved to optimality within the time limit by all of the rules." [D009 TR p. 4]; "We propose a new measure for the quality of a branching rule that distinguishes tree size reductions obtained by better branching decisions from those obtained by such side-effects." [D009] (abstract); the thought experiment of a rule that solves both child sub-problems itself and records a one-node tree [D009 TR pp. 3–4; H012 p. 60].
- **Say–do update.** ✅ unchanged, now dated: the 2012 report and the 2014 article count raw nodes and say the counts include pruning and tightening effects [D003 TR pp. 6–7; D004 pp. 5–8, 9–13]; the measure appears in 2017 [D009 TR pp. 3–7]; the joint 2019 study uses it, credited to Gamrath and Schubert [H010 pp. 17, 40]; the 2020 thesis applies it to his own 2014 method [H012 pp. 69, 78].
- **Variants.** (a) A decision-level measure without fair nodes: how often the new candidates win the selection (39 % of branching choices on the scheduling instances, the first at the root in 85 % of them) and how large the best ordinary variable's gain is (22 % of the chosen disjunction's gain) [D005 p. 11]. (b) A start heuristic's side channel: on hard pairs where the heuristics find no solution, solve time still falls 3.1 %, and a rerun with the heuristics' conflict generation switched off loses about one third of the solve-time gain [D010 p. 27; H012 pp. 227–228]; side-effects are priced by a rerun, not counted. (c) The 7.0 release table also shows node means on subsets that include time-outs, beside a both-solved row [H011 pp. 5–6]; the both-solved row is the one his rule licenses.
- **Proposed text.**
  - Practice: add the rule comparison (59 % and 84 %; reliability almost five times the raw nodes but about 34 % more fair nodes) [D009 TR pp. 6–7] and the 30n20b8 reversal [D009 TR p. 8]; give the 2017 figure for his own method with both values (*5 % fewer nodes in the text, 6.13 % from the table means; about 1 % and 1.14 % fewer fair nodes*) [D009 TR p. 6]; add the joint cloud result [H010 p. 16].
  - Step 3: *Report fair nodes beside nodes, time and solved counts, and list the instances on which raw and fair counts rank the rules differently* [D009 TR pp. 8–29]. Claim audit (2026-12-06): the side-effect share is on [D009 TR p. 6], solved counts are the thesis protocol's [H012 pp. 56–58] (the report keeps only jointly solved instances), and listing the rank reversals is this skill's addition to the report's per-instance appendix.
  - Limitations: replace *strong-branching-type side-effects only* with *counting covers strong branching and lookahead* [H012 pp. 62–63, 96–97] and *for a start heuristic, the side channel (conflicts from failed calls) is priced by a rerun with it switched off* [D010 p. 27].
  - Keys: the ZR 17-34 page (§3.3).

### Added in T3.6

- **Evidence condensed** to the house format. Stated → "When comparing node numbers between different branching rules, we must only take into account instances solved to optimality within the time limit by all of the rules." [D009 TR p. 4] (the thesis sentence of [H012 p. 60] is the epigraph). Practice → the rule comparison (59 % and 84 %; reliability almost five times the raw nodes but about 34 % more fair nodes) [D009 TR pp. 6–7]; his own 2014 method re-analysed, 25.2 % raw against 14.4 % fair [H012 pp. 69, 78]; the printed corrections [H012 pp. 85, 129–130] (08 §2, proposed text).
- **Say–do**: ✅ with the counts of the 08 §2 table (8 cards: 4 evidence, 4 variants; 7 studies) and the dating of 08's say–do update (raw nodes in 2012–14 [D003 TR pp. 6–7; D004 pp. 9–13]).
- **Variant bullets**: ✗ the 2017 figure on [D009 TR p. 6] with both values (08 §3.2 item 1); ⚠ the decision-level measure [D005 p. 11]; ⚠ the start heuristics' side channel priced by a rerun [D010 p. 27; H012 pp. 227–228]; ⚠ the 7.0 release table's node rows [H011 pp. 5–6] (08 §2 variants a–c).
- **Steps**: step 1 cites [D009 TR pp. 4–6] and catalog EP3; step 2 cites Lemma 2.1 [H012 pp. 62–63], the scoring LPs as effort outside the tree [H012 pp. 63–64] and the lookahead extension [H012 pp. 96–97] (PD1); step 3 adds the instances on which raw and fair counts rank the rules differently, with 30n20b8 [D009 TR pp. 8–29] (08 §2, proposed step 3); step 4 now cites the 2014 sandbox ablation, about 1 % of time and nodes [D004 p. 10], in place of the thesis figure (about 2 % time, 1 % nodes, PHD20 p. 71, kept in the Before block; the card for H012 does not record that page); step 5 cites [H012 pp. 78, 85] and catalog WM4.
- **Limitations** (08 §3.2 item 2): *strong-branching-type side-effects only* → counting covers strong branching and lookahead [H012 pp. 62–63, 96–97]; other side channels are priced by reruns [D010 p. 27]; the sandbox suppresses only some side-effects [H012 pp. 62–65] replaces the thesis quotation on p. 57, which is not on a card. (The side-channel clause was narrowed in the claim audit, below.)
- **Not carried into SKILL.md** (kept in the 08 text above): the oracle quotation [D009 TR p. 5] (used in the fair-node anatomy); the 936-row recount [D009 TR pp. 8–29] beyond step 3; the hybrid rule's 34.20 s and 23 % [D009 TR pp. 6–7] and the thesis's 33.1 against 78.7 s [H012 p. 67]; the joint cloud results [H010 pp. 16, 23–24] (in the fair-node anatomy and Method 3); the 6.0 and thesis lookahead figures [H008 p. 17; H012 pp. 104–105] (Method 3); the 7.0 comparison of lookahead scores [H011 p. 21].
- **Earlier keys → cards**: PHD20 p. 52 = [H012 p. 60]; p. 49 = [H012 p. 57]; pp. 54–55 = [H012 pp. 62–63]; pp. 57–58 = [H012 pp. 65–66]; p. 70 = [H012 p. 78]; p. 77 = [H012 p. 85]; p. 122 = [H012 p. 130]; p. 222 = [H012 p. 230]; ZR 17-34 p. 4 → the figures are on [D009 TR p. 6] (printed p. 5 of the July 2017 copy; 08 §3.3).
- **Review fix (T3.6)**:
  - *Stated* labelled *joint with Schubert* (a two-author paper [D009 TR p. 3]); the sole-authored thesis sentence of [H012 p. 60] stays the epigraph.
  - *Say–do*: the clause on the SCIP code header that still points to the student's numbers ([04 C3](04-mentorship.md)), dropped in the first pass although no card contradicts it, is back; the counts are split (4 evidence, 4 variants; one study, the 7.0 release tables, is a team report).
  - *Step 2* spells out the lookahead count of the text: a cutoff adds 2, 4 or 6 nodes when the LPs of both, one or neither of the two children are infeasible, an LP-feasible child being proven by a pair of infeasible grandchildren; a bound change adds 2 when it comes from an infeasible child LP and 4 when grandchild information is needed [H012 pp. 96–97] (the card records the cutoff counts and the 4-node case; the rest was read on the page) (catalog PD1). Cross-review: step 2 now defines ν (both trial children infeasible) and ξ (exactly one trial child infeasible) and states Lemma 2.1's condition, a rule with no other side-effects [H012 pp. 61–63]; other reductions, such as interval-hull bounds from two feasible trial children, are counted only with a stated oracle subtree or switched off in the sandbox run, as his fair-node comparison of strong branching with propagation did [H012 p. 77]; each lookahead event is counted by how its infeasibility is proven [H012 pp. 96–97]; the Agentic Protocol's side-effect check follows. The Before block keeps the earlier step 2 verbatim.
  - Moved here from SKILL.md's variant bullets (the side channel stays in Method 5 step 3 and the Limitations; the other two do not change a step): the 2017 figure with both values, 5 % fewer raw and about 1 % fewer fair nodes in the text and 6.13 % and 1.14 % from the table means on [D009 TR p. 6] (printed p. 5); *⚠ A decision-level measure without fair nodes: how often new candidates win (39 %) and the best ordinary variable's share of the chosen gain (22 %) [D005 p. 11].*; *⚠ A start heuristic's side channel priced by a rerun: with its conflict generation off, about one third of the solve-time gain is lost [D010 p. 27; H012 pp. 227–228].*
- **Claim audit (2026-12-06)**: *Practice*: the year of *his own 2014 method* is cited where the thesis says chapter 3 rests on his sole-authored 2014 article [H012 pp. 69, 78]. *Step 2*: the rule for reductions outside Lemma 2.1 is labelled this skill's (*count them only with a stated oracle subtree (this skill's rule)*): the thesis defines fair nodes by an imitating oracle and builds its tree for super-strong branching [H012 pp. 60, 63], but gives none for interval-hull bounds; the improvement switched off in the fair-node runs is cited where it is defined [H012 pp. 76–77]. *Step 3* cites each part where it is held: *Report fair nodes beside nodes, time and solved counts, with the side-effect share, and list the instances on which raw and fair counts rank the rules differently (30n20b8: 3 raw, 1,107 fair nodes) [D009 TR pp. 8–29].* → the side-effect share [D009 TR p. 6] (over the 156 instances all rules solved: against pseudocost branching, full strong branching's decisions cut fair nodes by 59 % and its side-effects by a further 84 %), solved counts [H012 pp. 56–58] (the report keeps only jointly solved instances and gives none), and the listing of rank reversals as this skill's addition to the report's per-instance appendix [D009 TR pp. 8–29]. *Step 5*: *(best scoring, fixed code, current build) ... [H012 p. 85]* → *(best scoring, fixed code; current build: this skill's addition) ... [H012 pp. 85, 129–130]*: the fixed code is the implementation that removed the bug behind the earlier cloud results (pp. 129–130); no page or card asks for the current build. *Limitations*: *other side channels are priced by reruns, not counted [D010 p. 27]* → *other side channels are not counted; the start heuristics' conflicts were priced by a rerun [D010 p. 27]*: the page prices that one channel (a rerun with conflict-constraint creation off lost about a third of the solving-time gain); the Corrections line keeps the advice with this case ([Corrections](#corrections)). Re-audit (2026-12-06): [H012 pp. 62–63, 96–97] moved behind *other side channels are not counted*, the clause it carries (Lemma 2.1 assumes a rule with no side-effects but the two of strong branching, p. 62, and the fair number adds nodes for those alone, p. 63; pp. 96–97 extend the count to lookahead), so [D010 p. 27] now carries only the rerun.
- **Playbook cross-review (2026-12-06)**: *Step 2*: *reductions ξ* → *applied reductions ξ*: Lemma 2.1 counts the domain reductions the rule applies [H012 pp. 62–63], and reliability and hybrid branching collect reductions before applying them [H012 p. 76], so a count of trial outcomes can differ (the playbook's fair-node entry, cross-review fix 7; catalog PD1).

### Before T3.6 (moved verbatim)

Six methods validated in Phase 2 (recurrence, say–do, executability, exclusivity; Methods 4–6 with a caveat), ordered by exclusivity.

**Method 1: Fair accounting before belief *(new)***
**One line**: Before a branching gain counts, split it into better decisions and side-effects (the fair node number), rerun the reference at full strength, and print the correction when an earlier number does not survive.
**Evidence**:
- Stated: raw tree size can mislead (PHD20 p. 52); "tree size should not be compared among instances where some versions timed out" (p. 49); each side-effect is charged the nodes needed to prove it (p. 222). It grew from a "super-strong branching" thought experiment (pp. 51–52) and was developed with his master's student Christoph Schubert (p. 45).
- Practice: against pseudocost branching, full strong branching's decisions cut the tree by 59 %, its side-effects by a further 84 % (pp. 57–58). On his own method, 5 % fewer nodes became about 1 % fewer fair nodes (ZR 17-34 p. 4); in the 2020 re-analysis about 43 % of its node reduction was side-effects (p. 70). Printed corrections: his student's weaker reference (p. 77); a bug that biased co-authors' 2013 experiments (p. 122).
- Say–do: ✅ stated + practised 2017–2020; a SCIP code header still cites the student's numbers ([04 C3](04-mentorship.md)).
**Steps**:
1. Sandbox: optimum as cutoff, heuristics off, no conflict analysis for strong-branching children; keep only instances every variant solved (pp. 49, 56–58).
2. Take nodes η, strong-branching cutoffs ν and reductions ξ: fair nodes = η + 2ν + 2ξ when reductions are applied at the current node (SCIP), η + 2ν + ξ when only the feasible child is created (Lemma 2.1, pp. 54–55); strong-branching LPs are not nodes.
3. Report fair nodes beside nodes, time and solved counts, with the side-effect share.
4. Ablate side tricks and say how small they are (together about 2 % time, 1 % nodes, p. 71).
5. Before reusing an earlier number, rerun its reference at full strength (best scoring, fixed code, current build), print the correction with its cause, and apply new measures to your own claims.
**Applies to stage**: judging results; auditing claims.
**Different from standard practice**: beyond raw nodes and time, a side-effect-corrected count, turned on his own, his student's and his co-authors' numbers.
**Limitations**: strong-branching-type side-effects only; needs ν and ξ; a sandbox measure, not time; side-effects "can arguably never be completely avoided" (p. 57). Machine-learning authors use it against strong-branching imitation (Scavuzzo et al. 2024, DOI 10.1007/s10107-024-02130-y; observed).

<a id="method-2"></a>

## Method 2: A partner's models pick the problem; the remedy stays generic

### Full-text evidence (08 §2, copied)

Counts are distinct works whose digest links the method (E = evidence, V = variant, C = contradiction), first as in the digests, then as used here after leaving out the links that rest on sealed content. *Studies* merges the version groups of the header. *E by period*: 2010–14 / 2015–19 / 2020–24.

| Method | Digest links (E / V / C) | Used here (E / V) | Studies | E by period | Say–do after the full texts |
|---|---|---|---|---|---|
| M2 A partner's models pick the problem; the remedy stays generic | 3 / 1 / 0 | 2 / 1 | 2 (presolve; the SAP account), one partner line; variant MIPLIB 2017 | 0 / 2 / 0 | ✅ 2010–2016; the partner-set gains are measured as a bundle |

**Method 2 · A partner's models pick the problem; the remedy stays generic**

- **Strongest practice.**
  - The partner's set and measure: "SAP provided a benchmark set of small, medium, and large MIP instances derived from various SNP real-world scenarios." [H009 p. 4]; models up to 30 million variables and constraints [H009 p. 6]; customers expect about four hours in batch mode and a few minutes interactively [H009 p. 8]; the primary measure is the best primal bound at the customer's limit, read in quality classes (proven optimal, gap below 1 %, below 10 %, other feasible, none) and as primal-gap trajectories on time normalised by each instance's limit [H009 pp. 19, 21, 29]; per-instance limits from 30 to 7,200 s [H009 p. 29].
  - A generic remedy through a proxy: binaries with no constraint-derived upper restriction stand for production start-ups in an extension of Berthold and Hendel's shift-and-propagate, enabled by default in SCIP [H009 p. 13]; structure the planners' splitting does not see becomes visible to the MIP engine only after presolve [H009 pp. 8, 21].
  - Presolve first on the partner set, then on public sets: the reductions were developed with supply-chain models as the first target, and the paper asks how much traction they keep in a mature general presolver [D006 TR pp. 3–4, 16, 18–19]. On 41 supply-chain models shifted time fell from 1,000.8 to 527.0 s and solves rose from 15 to 17 [D006 TR pp. 18, 24]; on the 168 MMM models 334.9 → 317.1 s, with the 129 models whose reductions did not change at 346.4 against 346.6 s and the 39 with additional reductions at 299.4 → 235.9 s (21 %) [D006 TR p. 18]; "Restarts were disabled to prevent further calls of presolvers during the solving process, thereby ensuring an unbiased comparison of the methods." [D006 TR p. 16]; "For the MIPLIB instances we obtain a speedup of 20 % on affected instances while not degrading the performance on the remaining problems." [D006] (abstract).
  - Release over release on the partner set: five SCIP releases from 1.2.0 to 3.1.0 compared by the partner's measure; from 2.1.0 customized settings reduce costly probing with few reductions; one LP of more than five million variables and constraints still missed its limit in the last release [H009 pp. 19–20].
  - Low-payoff work printed: Devex beat steepest edge through cheaper iterations on the partner workload, and long-step ratio testing gave little aggregate benefit [H009 p. 16].
- **Stated.** Real scenarios expose bottlenecks that public sets miss [H009 p. 4] (paraphrase); the abstract's 20 % on affected MIPLIB instances without degrading the rest [D006] (abstract).
- **Say–do update.** ✅ unchanged for 2010–2016. The full texts settle SKILL.md's *inferred* limitation: the presolve paper switches its three techniques on as a group and reports their reductions separately, so its time figures are a combined effect [D006 TR pp. 16–18, 23–24], and the SAP release comparison bundles code and settings changes [H009 pp. 19–21].
- **Variants.** The MIPLIB 2017 committee starts from a public library and separates the general-purpose benchmark from the application-specific classes and criteria needed for solver choice [D012 pp. 2–3] (committee work; the public set's role in Method 2 step 4). The do-no-harm guard also appears outside the partner context: the two 2015 start heuristics cost 0.04 s, 0.30 % of presolve-plus-root time, on the 186 models they did not affect [H004 TR pp. 13–14].
- **Proposed text.**
  - Limitations: replace *gains attributed without per-technique ablation (03 E3, inferred)* with *the partner-set gains are measured as a bundle: the three presolve techniques switched together, the releases compared with code and settings changed together* [D006 TR pp. 16–18, 23–24; H009 pp. 19–21].
  - Step 1: add *the deadline-quality classes and the primal gap over normalised time* [H009 pp. 19, 21, 29].
  - Step 4: add *report the driver models, the affected public instances and the untouched public instances together, and the cost on instances the component does not affect* [D006 TR pp. 16–18; H004 TR pp. 13–14].

### Added in T3.6

- **Evidence condensed.** Stated (team texts) → "For the MIPLIB instances we obtain a speedup of 20 % on affected instances while not degrading the performance on the remaining problems." [D006] (abstract), with the paraphrase of [H009 p. 4]. Practice → SAP funding [H012 p. 3] and scenario models [H009 p. 4]; the partner's measure and limits [H009 pp. 19, 21, 29]; the start-up proxy, written as the project's (the card reports it as the project authors' extension) [H009 p. 13]; the presolve guard runs [D006 TR pp. 16, 18, 24]; the release-over-release comparison [H009 pp. 19–20]. The COPT sentence (MIP24) moved from Practice to the say–do line.
- **Say–do**: ✅ with the counts used here (3 cards: 2 evidence, 1 variant; 2 studies). The digest's H006 → Method 2 evidence link is not counted: it rests on sealed content ([Held back](#held-back)).
- **Variant bullets**: ✗ the bundle (08 §3.2 item 3) [D006 TR pp. 16–18, 23–24; H009 pp. 19–21]; ⚠ the guard outside a partner [H004 TR pp. 13–14]; ⚠ MIPLIB 2017 as committee work [D012 pp. 2–3] (08 §2 variants).
- **Steps** (08 §2 proposed text): step 1 adds the deadline-quality classes and the primal gap over normalised time [H009 pp. 8, 19, 21, 29] (EP9); step 2 cites the reduced probing [H009 p. 20]; step 3 the proxy [H009 p. 13] (DM9); step 4 adds the report of driver, affected and untouched instances and the cost on unaffected ones [D006 TR pp. 16–18; H004 TR pp. 13–14] (EP5); step 5 [H009 pp. 19–20].
- **Limitations**: *gains attributed without per-technique ablation (03 E3, inferred)* → measured as a bundle [D006 TR pp. 16–18; H009 pp. 19–21] (08 §3.2 item 3); the MMM figure now from the card (334.9 → 317.1 s [D006 TR p. 18]).
- **Not carried into SKILL.md**: the 30-million-variable models and the batch and interactive time targets [H009 pp. 6, 8] beyond step 1; the 15 → 17 solves [D006 TR pp. 18, 24]; the low-payoff Devex and long-step results [H009 p. 16] (in the presolve anatomy).
- **Earlier keys → cards**: SC16 p. 2 → [H009 p. 4]; SC16 p. 11 = [H009 p. 13]; SC16 pp. 16–17 = [H009 pp. 18–19]; SC16 pp. 16–18 → [H009 pp. 19–20]; ZR 13-48 pp. 14–16 → [D006 TR pp. 16, 18] (printed = file − 2); ZR 13-48 p. 16 = [D006 TR p. 18]; PHD20 p. i = [H012 p. 3].
- **Review fix (T3.6)**: Practice links the report's 21 % on the affected MMM models [D006 TR p. 18] with the abstract's 20 % in the Stated line [D006] (abstract), as numbers with two values must be given; step 4 now says that the paper activates the new presolvers conservatively, compared with the others, without giving a rule [D006 TR p. 16] (this skill's reading: the exhaustive tier, Heuristic 2), reports each reduction's count apart from the bundled time [D006 TR pp. 16–18, 23–24], and adds reruns with one reduction off at a time as this skill's addition, not his practice (usefulness review, presolve test). The ✗ bundle bullet left SKILL.md, since the Limitations and the Corrections list carry it: *✗ Correction, now card-supported: the partner-set gains are a measured bundle (three presolvers switched together; releases with code and settings changed together) [D006 TR pp. 16–18, 23–24; H009 pp. 19–21].*
- **Claim audit (2026-12-06)**: *Step 4* cites each part where it is held: *report the driver models, the affected and the untouched public instances together, and the cost on instances the component does not touch; ... [D006 TR pp. 16–18; H004 TR pp. 13–14]* → the joint report [D006 TR pp. 16–18] (Table 1, p. 18: 41 supply-chain models beside 129 untouched and 39 affected MMM models), the cost on untouched instances [D006 TR p. 18; H004 TR pp. 13–14] (the two 2015 start heuristics: 0.04 s on average on the 186 models they did not affect, 0.30 % of presolve-plus-root time), restarts off and the conservative activation [D006 TR pp. 16–18]; H004 holds nothing on noise, restarts or activation. *Step 5*: *Keep partner-only settings in the partner's branch* → *as the partner's customised parameters*: from SCIP 2.1.0 the SAP runs used customised SCIP parameters, while 1.2.0 and 2.0.0 ran at default settings [H009 pp. 19–20]; no card or page mentions a branch, and no card checks the SAP release tags (Workflow E step 3 follows). *Limitations*: *needs a partner and funding* now cites both (SAP as partner and funder [H009 p. 4; H012 p. 3]); D006 and H009 hold the partner and the bundle, not the funding. Re-audit (2026-12-06): each citation now sits at its detail, *SAP as partner [H009 p. 4] and funder [H012 p. 3]*: p. 4 has SAP starting the cooperation in 2010 and supplying the scenario benchmark set, with no word on funding; the thesis acknowledgements thank SAP for funding his ZIB position (p. 3).

### Before T3.6 (moved verbatim)

**Method 2: A partner's models pick the problem; the remedy stays generic *(overturned)***
**One line**: Take the bottleneck from a partner's real models, write the remedy as a general component (through a proxy any MIP shows), show it harmless where it finds nothing, and judge progress by the partner's measure.
**Evidence**:
- Stated (team texts, paraphrase): partner models expose bottlenecks public sets hide (SC16 p. 2); presolvers developed on supply-chain instances first, then evaluated on general sets (ZR 13-48 p. 16); a customer feature generalised through a proxy (binaries no constraint bounds from above, standing for start-ups) became a general default (SC16 p. 11); the measure is the best primal bound within each instance's tight limit (SC16 pp. 16–17); in 2024 instance examples again prompted each COPT reduction (MIP24).
- Practice: SAP funded his position ("for funding my position at ZIB", PHD20 p. i); SAP release tags 2011–2016; tolerances changed at SAP's request (SCIP 62743b1498). Guard runs (ZR 13-48 pp. 14–16): SAP set 1000.8 s → 527.0 s; on MMM the 129 untouched instances stayed within noise, the 39 affected ran 21 % faster; restarts off. Five releases tracked by best primal bound at 30–7,200 s limits, probing reduced (SC16 pp. 16–18).
- Say–do: ✅ stated + practised 2010–2016; the COPT continuation is stated only; "generic" beside SAP-specific settings stays a tension.
**Steps**:
1. Take the partner's models and use (batch or interactive, limits) and set the yardstick from it: best primal bound within each limit, time-normalised primal integral, tight limits as goals.
2. Locate the shortfall: huge redundant models, structure appearing only after other reductions, components that cost much and find little.
3. Write the remedy as a general component; replace partner semantics by a proxy any MIP shows.
4. Guard: split a general public set into acted-on and untouched instances; the untouched must stay within noise; freeze re-entry paths (restarts off); activate expensive parts conservatively.
5. Keep partner-only settings in the partner's branch; track the partner's measure release over release.
**Applies to stage**: problem choice; evaluation; industrial cooperation.
**Different from standard practice**: the partner first, then a transfer shown harmless, instead of public benchmarks first.
**Limitations**: needs a partner and funding; gains attributed without per-technique ablation (03 E3, *inferred*); small general-MIP gains (MMM 335 s → 317 s); Gurobi found its own dominated-columns reduction, for which it cites his 2015 paper, marginal (Achterberg et al. 2020, DOI 10.1287/ijoc.2018.0857; observed).

<a id="method-3"></a>

## Method 3: Show the ceiling with the full-cost version, then cut it to the affordable part

### Full-text evidence (08 §2, copied)

Counts are distinct works whose digest links the method (E = evidence, V = variant, C = contradiction), first as in the digests, then as used here after leaving out the links that rest on sealed content. *Studies* merges the version groups of the header. *E by period*: 2010–14 / 2015–19 / 2020–24.

| Method | Digest links (E / V / C) | Used here (E / V) | Studies | E by period | Say–do after the full texts |
|---|---|---|---|---|---|
| M3 Show the ceiling with the full-cost version, then cut it | 4 / 3 / 0 | 4 / 2 | 2 lines: lookahead (with Schubert), clouds and degeneracy (with Berthold and Salvagnin); variants: presolving levels, GCG's strong-branching hierarchy | 0 / 2 / 2 | ✅ 2017–2020; both lines joint |

**Method 3 · Show the ceiling with the full-cost version, then cut it to the affordable part**

- **Strongest practice.**
  - Lookahead (with Schubert). The full rule's potential in the sandbox (SCIP 6.0), with the extended product score, on the 65 MMMC instances with branching that every compared rule solved within 2 h (52.6 % fewer raw and 40.2 % fewer fair nodes than full strong branching) at 348.0 against 59.0 s [H012 pp. 103–105]; the cost cut by ranking candidates with strong-branching scores and looking deeper only for the best few, reusing scores [H008 p. 17; H012 p. 107]; evaluations reused within a call when both branch orders impose the same bounds, saving 5.5 % of time [H012 pp. 108–109, 113]; a candidate filter that raised fair nodes by 13.4 % [H012 p. 114]; in 7.0, cached grandchild results, screening after the child evaluations and reliable pseudocosts [H011 p. 21]; abbreviated lookahead on MMMC with more than 20 % smaller trees at almost 20 % more time, the comparator left implicit [H011 p. 21]; full lookahead called computationally prohibitive, routine use inside hybrid branching viewed sceptically, selective triggering and learned imitation proposed [H012 pp. 126–127, 232].
  - Clouds and degeneracy (with Berthold and Salvagnin). OBBT-style intervals at the medium level of detail as the ceiling, a level that gives all the information needed to assess cloud branching's full potential [H010 p. 27], then cheaper samplers: at the same level random sampling uses 3.9 LPs per call for a 24.2 % candidate reduction, OBBT 125 LPs for 26.2 % [H010 p. 30] (the highest level, exact intervals for all integer variables, is not in that table); the fuller activity-based tightening dropped: "a reduced domain alone provides no benefit to the cloud sampling procedure." [H010 p. 29; H012 p. 163]; full strong cloud branching solves 35 more pairs and saves 19 % time and 38.5 % of strong LPs on hard pairs [H010 p. 33] (thesis: 12.4 % oneopt and 18.4 % hard time [H012 p. 168]); for hybrid branching the sampling costs more than it saves, so only cheap basis statistics enter the default rule: they reweight the scores and skip strong branching at highly degenerate nodes [H010 pp. 34–36; H012 pp. 170–171, 174]; shipped below the root in 7.0 [H011 p. 18].
- **Stated.** The quote of [H010 p. 29] above; full lookahead prohibitive [H012 p. 126] (paraphrase).
- **Say–do update.** ✅ unchanged; both lines are joint work [H008 p. 37; H011 p. 40; H012 pp. 85, 129–130].
- **Variants.** The presolving levels escalate from cheap to expensive work only when the yield falls short [H005 p. 6], credited to him [H005 p. 26]: effort tiering without a full-cost ceiling, which belongs to Hh2 (§2.7). GCG's strong-branching hierarchy (a cheap score, then child LPs without pricing, then priced child LPs for the finalists) is Oliver Gaul's code [H013 pp. 72, 83]: a team analogue, not his evidence.
- **Proposed text.**
  - Practice: add the sampling figures and the dropped tightening [H010 pp. 29–30].
  - Limitations: *the memory-limited and massively parallel niche is proposed in 2014, 2018 and 2020 without an experiment* [D004 pp. 13–14; H008 pp. 16–17; H012 pp. 83, 126].

### Added in T3.6

- **Evidence condensed.** Stated → "a reduced domain alone provides no benefit to the cloud sampling procedure." [H010 p. 29], with the paraphrase that full lookahead is computationally prohibitive [H012 p. 126]. The thesis quotations of the earlier Stated line (PHD20 pp. 49, 77, 119, 121) are not on a card and stay in the Before block. Practice → the full lookahead's potential [H012 pp. 104–105]; the cost cuts [H008 p. 17; H012 pp. 107–109, 113–114; H011 p. 21], with the 7.0 trade-off figures and the comparator the report leaves implicit [H011 p. 21]; the sampling comparison [H010 p. 30]; the cheap statistics in the default rule [H010 pp. 34–36] (08 §2, proposed text).
- **Say–do**: ✅ with the counts used here (6 cards: 4 evidence, 2 variants). The digest's D011 → Method 3 variant link is not counted: it rests on sealed content ([Held back](#held-back)). Both lines are joint work [H008 p. 37; H012 pp. 85, 129–130].
- **Variant bullets**: ⚠ presolving levels as effort tiers without a ceiling [H005 pp. 6, 26]; ⚠ GCG's strong-branching hierarchy as Gaul's code [H013 pp. 72, 83]; ✗ the memory and parallel niche proposed without an experiment [D004 pp. 13–14; H008 pp. 16–17; H012 pp. 83, 126] (08 §3.2 item 4).
- **Steps**: step 1 [H012 pp. 104–105; H010 pp. 27, 30]; step 3 [H012 pp. 107–109; H011 p. 21; H010 p. 29] (DM8); step 4 [H010 pp. 34–36] (DM7); step 5 [H012 pp. 126–127, 232; H011 p. 21].
- **Limitations**: the expensive versions lose on sequential time [H011 p. 21; H012 pp. 126–127]; *the parallel niche is argued, not measured (p. 118)* → the parallel and memory niche is proposed, not measured [D004 pp. 13–14; H012 p. 126].
- **Not carried into SKILL.md**: the 6.0 preliminary experiment (nearly 40 % fewer raw and 35 % fewer fair nodes) [H008 p. 17]; full strong cloud branching's 35 more pairs and 19 % hard time [H010 p. 33] and the thesis's 12.4 % and 18.4 % [H012 p. 168]; the abbreviated variant's figures keyed PHD20 p. 118, which stay in the Before block (the conclusion's figures, PHD20 p. 223, are carried since the review fix).
- **Earlier keys → cards** (thesis: printed = file − 8): PHD20 p. 222 = [H012 p. 230]; p. 155 = [H012 p. 163], with the report's sentence [H010 p. 29]; p. 166 = [H012 p. 174]; ZR 20-10 p. 18 = [H011 p. 18]; SCIP70 p. 21 = [H011 p. 21]. The thesis statements keyed PHD20 pp. 49, 77, 101, 118, 119, 121, 158 and 223 are not recorded on the card; they stay in the Before block.
- **Review fix (T3.6)**: *Stated* is now the thesis's principle, node counts show a rule's potential even with a first prototype that need not be efficient (PHD20 p. 49 = [H012 p. 57], read on the page; not on the card), with the prohibitive full version [H012 p. 126]; the joint sentence of [H010 p. 29] moved to Practice, labelled, where it backs step 3 (it did not state the method). Practice adds the thesis's comparator for the abbreviated rule and the pseudocost result: under default settings, against full strong branching, 21 % smaller trees at 19 % more time, and with pseudocosts more than 13 % less time and 4 % smaller trees (PHD20 p. 223 = [H012 p. 231], read on the page; the card records the three defaults there). Cross-review: each figure now names its subset as the card gives it, trees on all-solved instances and time on oneopt (20.8 %, 18.8 %, 13.6 % and 3.9 % [H012 pp. 123–124]). Moved here from SKILL.md's variant bullets (Gaul's code is a team analogue; the niche stays in the Limitations and the Honest Boundary): *⚠ GCG's strong-branching hierarchy is Oliver Gaul's code: a team analogue, not his evidence [H013 pp. 72, 83].*; *✗ Correction: the memory-limited and massively parallel niche is proposed in 2014, 2018 and 2020 without an experiment [D004 pp. 13–14; H008 pp. 16–17; H012 pp. 83, 126].*
- **Claim audit (2026-12-06)**: *Practice*: the sampling comparison names its level for both arms: *OBBT-style intervals at 125 LPs per call for a 26.2 % candidate reduction against medium random sampling at 3.9 LPs* → *at medium detail, OBBT-style intervals ... against random sampling at 3.9 LPs* [H010 p. 30]: Table 7 has only the medium and fast levels; the highest level, exact intervals for all integer variables, is described on p. 27 but not tabled, and the medium OBBT level gives all the information needed to assess cloud branching's full potential (p. 27), so the ceiling framing holds; 08 §2 and its copy above say the same now. *Step 5*: *keep the full version as reference and for niches* → *... and the cut-down version for niches*: the thesis calls full lookahead impractical and gives the abbreviated rule its uses, a small tree under strict memory limits or in massively parallel runs and a rule for learned imitation [H012 pp. 126–127]; the 7.0 report says the same of its default abbreviated setting [H011 p. 21]. For the word budget, the Practice line's default-setting figures, which the lookahead anatomy's Reception row keeps, became a pointer: *under default settings, against full strong branching, the abbreviated rule gave 21 % smaller trees on all-solved instances at 19 % more time on oneopt, and with pseudocosts more than 13 % less oneopt time and 4 % smaller all-solved trees (PHD20 p. 223; subsets [H012 pp. 123–124]);* → *the abbreviated rule trades time for smaller trees and its pseudocost variant saves both (PHD20 p. 223; figures in the lookahead anatomy)*.

### Before T3.6 (moved verbatim)

**Method 3: Show the ceiling with the full-cost version, then cut it to the affordable part *(new)***
**One line**: Build the expensive full-information version first, measure its potential in fair nodes, then cut it down or replace it with a cheap signal, and ship the part the solver can afford.
**Evidence**:
- Stated: full lookahead's "computational overhead, however, is prohibitive" (PHD20 p. 77); its potential shows "when applied carefully" (p. 119); node counts measure potential "even with a first prototype" (p. 49); a cloud's cost "often outweighs the benefits" (p. 121).
- Practice: full lookahead 40 % fewer fair nodes than full strong branching (p. 222); abbreviated 20.8 % fewer nodes but 18.8 % slower (p. 118); a pseudocost-ranked variant over 13 % faster (p. 223); a failed filter (p. 101). Clouds: complete intervals first, then cheaper samplers (p. 158); fuller bound tightening dropped for "the simple approach" (p. 155); in the default hybrid rule a cheap degeneracy signal replaced clouds, reweighting scores and skipping strong branching at highly degenerate nodes (p. 166; ZR 20-10 p. 18).
- Say–do: ✅ stated + practised 2017–2020.
**Steps**:
1. Prototype the full-information version in the solver (all candidates and grandchildren; complete intervals).
2. Measure its potential in fair nodes (Method 1) before any speed work; stop if it is small or its cost cannot be cut.
3. Cut each cost driver: fewer candidates evaluated deeper, reuse, cheap history (pseudocosts), cheaper sampling; keep the simple variant when an elaborate one does not pay.
4. If still too slow for the default rule, carry only a cheap indicator into it.
5. Decide with Method 4; keep the full version as reference and for niches (very small trees, tight memory, massively parallel runs, a teacher for learned rules; p. 118; SCIP70 p. 21).
**Applies to stage**: idea to design.
**Different from standard practice**: the ceiling is paid for before the cheap version is designed.
**Limitations**: needs cluster time; nodes, not time (Rothberg and Achterberg would ask for time shares first, *inferred*); expensive versions mostly lost on sequential time; the parallel niche is argued, not measured (p. 118).

<a id="method-4"></a>

## Method 4: Default by evidence, option by niche

### Full-text evidence (08 §2, copied)

Counts are distinct works whose digest links the method (E = evidence, V = variant, C = contradiction), first as in the digests, then as used here after leaving out the links that rest on sealed content. *Studies* merges the version groups of the header. *E by period*: 2010–14 / 2015–19 / 2020–24.

| Method | Digest links (E / V / C) | Used here (E / V) | Studies | E by period | Say–do after the full texts |
|---|---|---|---|---|---|
| M4 Default by evidence, option by niche | 7 / 5 / 0 | 7 / 5 | 8: strong branching with propagation; multi-aggregated branching; start heuristics; cycle detection and Locks; degeneracy-aware hybrid; lookahead; GCG 2010; PaPILO in SoPlex (team) | 1 / 4 / 2 | ✅ 2010–2020 |

**Method 4 · Default by evidence, option by niche**

- **Strongest practice.**
  - Strong branching with propagation: "Therefore, the new method is used by default in SCIP 3.1." [D004 p. 14], after a smaller gain under the default hybrid rule, 326.1 → 313.1 s (4 %) over all 168 MMM instances, and about 3 % less time and 7 % fewer nodes on the 118 common solves [D004 pp. 12–13]; in the thesis 5.8 % less oneopt time and 9.8 % less hard time in chapter 3, given as 11 % in chapter 8 [H012 pp. 82, 230].
  - Multi-aggregated branching, against the full strong branching it extends (no run against the default hybrid rule) [D005 pp. 8–9]: the scheduling win in the default environment (126 → 135 of 263 solved; 17 % less time and 37 % fewer nodes on 122 common solves) [D005 p. 11] against the general-set loss (26 % more time and 6 % more nodes on 49 common solves) [D005 p. 12]: "We see our results for general MIPs as an important negative result" [D005 p. 13]; in SCIP since 3.2 for the classes where it pays [H005 p. 10; H012 p. 194], with the preconditions for broader use named: cheap detection of useful substitutions, propagation and conflict support for general disjunctions, cheaper LP row updates [H012 p. 194].
  - Components he wrote for 4.0 [H006 p. 74]: cycle detection in the variable-bound graph ships off because on standard MIP benchmarks it found only redundant bounds, and adding clique-derived arcs would make the search too costly [H006 p. 9]; Locks ships on, solving 72 against 70 of the 87 MIPLIB 2010 benchmark instances and running 3.7 % faster [H006 pp. 25–26].
  - 5.0 [H007 p. 37]: "The clique table analysis is enabled by default in SCIP 5.0." [H007 p. 10], after 1.8 % overall and 5.7 % on [100,7200] in the team's integration test [H007 p. 10]; "The updated clique and variable bounds heuristic are both enabled by default in SCIP 5.0." [H007 p. 22] with mean time unchanged but four more solves, 3 % lower primal integral and 11 % less time to the first solution (COR@L subset: 4 % less time, 10 % lower primal integral) [H007 p. 22]; the conservative, objective-free variable-bound variant ranked last on every criterion but solution count and was left out of the default [D010 p. 20]; on hard pairs the three heuristics cut first-solution time by 21.2 %, primal integral by 13.8 % and solve time by 8.3 % [D010 pp. 26–27].
  - Degeneracy-aware hybrid branching: on by default below the root, while standard hybrid branching keeps the root for its bound changes that can trigger a restart; 18.6 % faster on the roughly 30 % of internal observations it affected at integration [H011 p. 18]; "Degeneracy-aware hybrid branching is enabled by default in SCIP 7.0." [H011 p. 18].
  - The thesis's three defaults in 7.0 with their releases of inclusion (3.1, 5.0, 7.0) [H012 pp. 83–84, 174, 228, 231].
  - Already in 2010: a whole-tree Farkas-pricing gain motivates a default change for the next GCG release, while class-dependent reduced-cost results keep the general cap and get separate root and non-root controls [H001 pp. 116, 120–123]; whether decomposition can be detected and selected profitably for enough general MIPs is left open [H001 p. 134].
  - Scope stated with the result: "Hence, this improvement only impacts performance when using SoPlex as a standalone LP solver." [H008 p. 21], for the aggregation presolver credited to Miltenberger and him [H008 p. 37].
- **Stated.** The quotes of [D004 p. 14] and [D005 p. 13] above.
- **Say–do update.** ✅; the record now reaches back to 2010 [H001 pp. 116, 120–123] and includes components of his that ship switched off [H006 p. 9].
- **Variants.** (a) A start heuristic made default on its own measures (primal integral, time to the first solution, solved count) while mean time is flat, with 4 % less time on the test set's COR@L-derived instances [H007 p. 22]; the joint paper reads the same measures, with solve time 2.4 % lower overall [D010 pp. 26–27]. (b) GCG 2010: branch-and-cut remains the path without a block description, gains are reported on structured classes and broad activation is left for later [D001 pp. 5, 9–11]. (c) The multi-aggregation paper announces availability in the next release on the strength of the class win; its later default status is not in the paper [D005 pp. 12–13]. (d) Team: PaPILO ships as an option in SoPlex 6.0 while the previous presolver stays default [D013 p. 13]; the 8.0 tables report hard and affected subsets and differential time-outs [D013 pp. 4–5].
- **Numbers with two values.** The degeneracy-aware rule on the same 521 affected of 1,693 both-solved pairs: 19.4 % less time (113.0 → 91.1 s), which the report's conclusion states as a 24.1 % speedup, in the 2019 report [H010 pp. 36–37]; 15.3 % in the thesis [H012 p. 173]. The 7.0 report's 18.6 % is a separately reported speedup from integration-time runs on the roughly 30 % of its MIP test set affected; it gives no times, so its overlap with these pairs and its reduction equivalent are unconfirmed [H011 p. 18]. The hard-time gain of strong branching with propagation: 9.8 % [H012 p. 82] and 11 % [H012 p. 230].
- **Proposed text.**
  - Practice: add cycle detection (off) and Locks (on) [H006 pp. 9, 25–26, 74], the 5.0 defaults [H007 pp. 10, 22] and the 2010 GCG default change [H001 p. 116].
  - Step 2: *for a primal heuristic read the primal integral, the time to the first solution and the solved count; a default can rest on them when mean time is flat* [H007 p. 22; D010 pp. 26–27]. Claim audit (2026-12-06): the measures rest on both cards; the flat-time default is one case, the 5.0 release [H007 p. 22], so SKILL.md labels it as this skill's reading.
  - Step 3: support *scoped by what the old rule still contributes (below the root only, when root side-effects matter)* with [H011 p. 18], and add the earlier forms: separate root and non-root pricing controls [H001 pp. 119–121] and lookahead confined to the upper tree in the 6.0 experiment [H008 p. 17].
  - Say–do: the release question (§3.2 item 6).

### Added in T3.6

- **Evidence condensed.** Stated → "We see our results for general MIPs as an important negative result" [D005 p. 13], for a rule shipped for the classes where it pays [H005 p. 10; H012 p. 194]. Practice → "Therefore, the new method is used by default in SCIP 3.1." [D004 p. 14] after 4 % under hybrid branching [D004 pp. 12–13]; the multi-aggregation class win and general loss [D005 pp. 11–12]; his 4.0 components, cycle detection off and Locks on, with their credit page [H006 pp. 9, 25–26, 74]; his 5.0 code, the clique-table analysis and the reworked start heuristics [H007 pp. 10, 22, 37]; degeneracy-aware hybrid branching below the root, written as the joint method with his implementation [H011 pp. 18, 40] (08 §2, proposed text; 08 header, Voices and credit).
- **Say–do**: ✅ with the counts used here (12 cards: 7 evidence, 5 variants; 8 studies); the record now reaches back to 2010 [H001 pp. 116, 120–123].
- **Variant bullets**: ✗ the degeneracy-aware rule's two values on the same pairs and the 7.0 report's separately reported figure, whose set and times it does not give [H010 pp. 36–37; H012 p. 173; H011 p. 18] (08 §2, Numbers with two values; §3.2 item 5); ✗ the start heuristics' default release [D010 p. 27; H007 p. 22; H012 p. 228] (08 §3.2 item 6); ⚠ GCG 2010 [H001 pp. 116, 120–123].
- **Steps**: step 1 [D004 pp. 9–13; H010 p. 32]; step 2 adds the primal measures for heuristics [H007 p. 22; D010 pp. 26–27] (08 §5 D; EP7, EP8); step 3 cites the root regime [H011 p. 18] and the separate root and non-root controls [H001 pp. 119–121] (08 §5 C; DM14); step 4 [D005 pp. 12–13; H012 p. 194] (WM3). Cross-review: step 2 defines hard as the oneopt instances on which some version needed at least 100 s [H012 p. 58; H010 p. 32], since a time-out records the full limit and would otherwise count; the Before block keeps the earlier step 2 verbatim.
- **Limitations**: the detector he called for [H012 p. 194] is *not documented as built* (was: *never built*).
- **Not carried into this Method's lines** (corrected in the review fix: the 4.0 and 5.0 code credits [H006 p. 74; H007 p. 37] are in the Practice line, and the hard-pair heuristic figures, 21.2 % first-solution time, 13.8 % primal integral and 8.3 % time [D010 pp. 26–27], and the conservative variable-bound variant left out of the default [D010 p. 20] are in the fix-and-propagate anatomy): the integration test figures of the clique-table analysis (1.8 % overall, 5.7 % on [100,7200]) [H007 p. 10]; the standalone-only scope of the aggregation presolver [H008 p. 21] (in Taste mark 5); the thesis's three defaults with their releases [H012 pp. 83–84, 174, 228, 231]; variants b–d of 08 (GCG 2010's default path [D001 pp. 5, 9–11]; the announced release [D005 pp. 12–13]; PaPILO as an option in SoPlex 6.0, team [D013 p. 13]).
- **Earlier keys → cards**: PHD20 p. 2 = [H012 p. 10]; p. 50 = [H012 p. 58]; pp. 164–165 → [H012 p. 173] (the 15.3 % on the affected runs); pp. 185–186 = [H012 pp. 193–194]; p. 166 = [H012 p. 174]; EJCO14 pp. 107–108 = [D004 pp. 9–10]; ZR 20-10 p. 18 = [H011 p. 18].
- **Review fix (T3.6)**: *Stated* labelled as a joint paper's (five authors [D005 p. 1]); the counts are split (7 evidence, 5 variants; one study, PaPILO in SoPlex, is a team line [D013 p. 13]). Moved here from SKILL.md's variant bullets (the 5.0 date stays in the Corrections list and the fix-and-propagate anatomy; the 2010 GCG controls back step 3 [H001 pp. 119–121]): *✗ Correction: the reworked start heuristics are default from SCIP 5.0 in the paper, the report and the thesis [D010 p. 27; H007 p. 22; H012 p. 228]; the repository's earlier date (03) is not checked by the cards.*; *⚠ Already in 2010: a whole-tree Farkas-pricing gain motivated a GCG default change, while class-dependent results kept the cap and got separate root and non-root controls [H001 pp. 116, 120–123].*
- **Claim audit (2026-12-06)**: *Step 1*: *with seeds* → *with permutations or seeds*: the 2014 article ran each of the 168 MMM models in its original order and three random permutations, counting a model solved only if all four runs finished within 2 h [D004 pp. 9–13]; the 2019 report used five seeds [H010 p. 32]. *Step 2*: the hard subset keeps its definition [H012 p. 58]; reading it first is labelled this skill's order (the thesis focuses on hard instances because they need improvement most, PHD20 p. 50, and sets no order); the affected subset cites PHD20 p. 50; *check the untouched* is a cross-reference to Method 2 step 4 and no longer sits under [H012 p. 58]. The primal measures cite both cards [H007 p. 22; D010 pp. 26–27]; *a default can rest on them when mean time is flat* is labelled this skill's reading of the 5.0 case: both reworked heuristics were enabled by default in SCIP 5.0 although average solving time stayed unchanged, with four more solves, a 3 % lower primal integral and 11 % less time to the first solution, and on the test set's COR@L-derived instances 4 % less time and a 10 % lower primal integral [H007 p. 22]; D010 shows the measures (solve time 2.4 % lower overall), not a default made while time was flat [D010 pp. 26–27]. *Step 3*: *separate root and non-root controls when the regimes differ [H001 pp. 119–121]* → *..., with equal defaults while results split by class [H001 pp. 119–122]*: GCG added separate root and later-node limits because the root generates thousands of columns against two to six per later node, but both default to a 100-column cap and the full block set (p. 121), and in Table 7.3 the 10 % block limit raises time on CPMP and lowers it on RAP, no limit the reverse (pp. 121–122). *Step 4*: *documented option with class and preconditions; print the loss in its own section [D005 pp. 12–13; H012 p. 194]* → *an option, not the default* ([04 E3](04-mentorship.md): priority 0 against 10000 for the default rule), *document the winning class* [H005 p. 10] (not competitive on general MIP, effective for scheduling), *and the preconditions for broader use* [D005 p. 13; H012 p. 194], *print the loss in its own section* [D005 pp. 12–13] (section 5.2); D005 gives no default-adoption result. For the word budget, the multi-aggregation figures of the Practice line now point to the multi-aggregation anatomy, which keeps them: *against the full strong branching it extends, SCIP 3.1 defaults otherwise (not tested against the default hybrid rule): scheduling 126 → 135 of 263 solved and 17 % less time on the 122 both solved, general MIPs 26 % more time on the 49 of 107 both solved [D005 pp. 8–9, 11–12]*; the correction bullet's *the 7.0 report's 18.6 % is a separately reported speedup from integration-time runs on the roughly 30 % of its MIP test set affected; it gives no times, so its overlap with these pairs and its reduction equivalent are unconfirmed [H011 p. 18]* is shortened without a pointer, and its full wording stays in *Numbers with two values* above. Re-audit (2026-12-06): *Step 1* places each citation at its detail, *permutations [D004 pp. 9–13] or seeds [H010 p. 32]*: D004 carries the default settings, hybrid branching as SCIP's default rule, the merged MMM set and the permutations (pp. 9–13); H010 p. 32 carries the seeds, and its run against the default hybrid rule comes only on pp. 35–37. The correction bullet's *separate runs* became *integration-time runs*, which is what [H011 p. 18] states (experiments run when the rule was included into SCIP); *separate* asserted the very relation the clause calls unconfirmed.

### Before T3.6 (moved verbatim)

**Method 4: Default by evidence, option by niche *(deepened)***
**One line**: Default only what pays under default settings with the default rule, mainly on hard instances, without moving the untouched ones; a class win with an average loss ships as a documented option with niche and preconditions, the loss in print.
**Evidence**:
- Stated: three thesis methods "are used by default" (PHD20 p. 2), each 8–13 % faster on hard instances, "where improvement is particularly needed" (p. 50); for multi-aggregated branching "the additional overhead did not pay off on average" (p. 185), yet it ships since SCIP 3.2 for the classes where it pays, with preconditions named (cheap detection; propagation, conflict analysis and LP updates for general disjunctions; pp. 185–186); the degeneracy-aware rule is "enabled by default" (p. 166).
- Practice: strong branching with propagation default on 2014-01-15 (SCIP 9daf999c9f) after the hybrid-branching test; the degeneracy switch defaults to below the root, so root strong branching keeps producing restart-triggering bound changes (SCIP 82e374da98, 2019; ZR 20-10 p. 18); multi-aggregated and lookahead branching at priority 0 against 10000 for the default rule ([04 E3, E4](04-mentorship.md)). The degeneracy-aware rule: 15.3 % faster on affected MMMC instances (pp. 164–165), 18.6 % on those of the 7.0 release set (ZR 20-10 p. 18): different sets, not merged.
- Say–do: ✅ stated + practised 2014–2020; the fix-and-propagate default release differs between repository (4.0) and thesis (5.0) (03).
**Steps**:
1. Test under default settings with the default rule (hybrid branching, not the sandbox rule) on merged public sets with seeds (EJCO14 pp. 107–108).
2. Read hard first (at least 100 s for one version), then all and oneopt; structure-specific methods on the affected subset (p. 50); check the untouched (Method 2 step 4).
3. Broad gain → default, scoped by what the old rule still contributes (below the root only, when root side-effects matter).
4. Average loss with a class win → documented option with class and preconditions; print the loss.
5. Keep expensive information inside the non-default rule; move its cheap part into the default (Method 3).
**Applies to stage**: judging results; shipping.
**Different from standard practice**: a third outcome besides default and drop.
**Limitations**: needs authority over defaults; options reach only users who read documentation; the detector he called for was never built; a vendor may prefer automatic per-model switching (Rothberg's lens, *inferred*).

<a id="method-5"></a>

## Method 5: Isolate first, then integrate

### Full-text evidence (08 §2, copied)

Counts are distinct works whose digest links the method (E = evidence, V = variant, C = contradiction), first as in the digests, then as used here after leaving out the links that rest on sealed content. *Studies* merges the version groups of the header. *E by period*: 2010–14 / 2015–19 / 2020–24.

| Method | Digest links (E / V / C) | Used here (E / V) | Studies | E by period | Say–do after the full texts |
|---|---|---|---|---|---|
| M5 Isolate first, then integrate | 8 / 5 / 0 | 8 / 5 | 10: GCG pricing; strong branching with propagation; multi-aggregated branching; presolve; start heuristics; cloud branching; and the variants MIPLIB 2010, reoptimization, SCIP-Jack, SCIP 8.0 (team) | 2 / 5 / 1 | ✅ 2010–2020 |

**Method 5 · Isolate first, then integrate**

- **Strongest practice.**
  - 2010: root-only Farkas and reduced-cost pricing timed apart from unrelated work under their own time limits, then selected variants retested on the full tree, where some change rank [H001 pp. 66, 71, 115–123]; root and non-root pricing profiled separately [H001 pp. 119–120].
  - 2012–14: shadow calls. After each standard strong-branching call the propagated variant runs on the same variable and its results are recorded, not fed back; instances with fewer than ten calls are dropped [D003 TR p. 5; D004 p. 5]; calls are classified by cutoff, better bound or same bound [D003 TR pp. 5–6]; then sandbox, default full strong branching and default hybrid branching [D004 pp. 9–13]; the thesis adds the restored basis between the two calls [H012 p. 73].
  - 2015: multi-aggregated branching in a pure environment (known optimum; cuts, heuristics, propagation, restarts and conflict analysis off) and in the default one; on general MIPs nodes fall 13 % in the first and rise 6 % in the second [D005 pp. 9, 12]; presolve compared with restarts off and its reductions reported apart from total time [D006 TR pp. 16, 18, 23].
  - 2015–19: start heuristics isolated before default runs: "Note that the classification is done individually for all three variants and the sets of affected instances differ significantly so that the times should not be compared directly." [H004 TR p. 13]; "all variants were run one after the other, without applying primal solutions found by one of the variants during the process." [D010 p. 18]; root-only runs before the six-seed default runs [D010 pp. 11, 24–27].
  - 2019: a sandbox with the optimum as cutoff and the heuristics off, the expensive intervals computed in both arms because restoring the LP solution can still change the solver's state [H010 p. 16; H012 p. 145]; then timed default runs without a known cutoff over five seeds [H010 p. 32].
- **Stated.** "First, we measured the success in its immediate task." [H012 p. 230]; the restarts sentence of [D006 TR p. 16] (Method 2).
- **Say–do update.** ✅ unchanged; now from 2010 [H001 pp. 64–76, 115–123].
- **Variants.** Team: phase-specific diagnostic subsets of MIPLIB 2010 [D002 pp. 6–8]; a recorded pricing sequence replayed so that solver outputs cannot change the inputs [D007 TR p. 11]; the LP backend swapped on the sets with work left after presolve [D008 p. 25]; same-base-build comparisons and a proposed common presolved input [D013 pp. 9, 13]. His own 2012 report states no replications for its end-to-end sandbox [D003 TR pp. 5, 7, 11].
- **Proposed text.**
  - Step 3 widened (§5 B): *List the channels through which the component changes the search besides its output (incumbents and cutoffs, conflicts, propagation state, the LP solver's state, presolve re-entry through restarts). In the isolated stage close each channel or give both arms the same side work; in the integrated stage rerun with the main side channel off to price it.*
  - Practice: add the 2010 root-then-tree pricing study [H001 pp. 66, 71, 115–123].

### Added in T3.6

- **Evidence condensed.** Stated → "First, we measured the success in its immediate task." [H012 p. 230]. Practice → the 2010 root-then-tree pricing study [H001 pp. 66, 71, 115–123]; shadow calls [D003 TR p. 5; D004 p. 5] and the staged runs [D004 pp. 9–13]; pure and default environments [D005 pp. 9, 12]; isolated heuristic variants: "all variants were run one after the other, without applying primal solutions found by one of the variants during the process." [D010 p. 18]; the same side work in both arms [H010 p. 16] (08 §2, proposed text).
- **Say–do**: ✅ with the counts of the 08 §2 table (13 cards: 8 evidence, 5 variants; 10 studies); now from 2010 [H001 pp. 64–76, 115–123].
- **Variant bullets** (first pass; both left SKILL.md in the review fix, below): ⚠ team protocols [D002 pp. 6–8; D007 TR p. 11; D008 p. 25]; ⚠ his 2012 report's end-to-end sandbox without stated replications [D003 TR pp. 5, 7, 11] (08 §2 variants).
- **Step 3 widened** (08 §5 B, the proposed Method 5 step 3, nearly word for word): list the side channels (incumbents and cutoffs, conflicts, propagation state, the LP solver's state, presolve re-entry through restarts); close or equalise them in the isolated stage; price the main one by a rerun in the integrated stage [D004 p. 5; H010 p. 16; D010 pp. 18, 27] (EP2, EP4); *drop instances where the component barely acts* now cites [D003 TR p. 5]. Cross-review: the drop is scoped to the shadow-call statistics, the solve runs keeping every instance in their all row [D003 TR p. 7; D004 p. 9] and the untouched instances' cost going to Method 2 step 4; step 3 adds that under default settings the channels the sandbox had closed are named when explaining the effect, as for part of full strong cloud branching's 5 % node reduction (rounded cloud solutions and SCIP's reuse of strong-branching results at a revisited node) [H010 pp. 33–34].
- **Limitations**: *side-effects never vanish (p. 57)* now cites [H012 pp. 62–65]; the first pass also added the replications of the 2012, 2013 and 2015 reports, which the review fix moved to Inner Tensions 3 [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23; H004 TR pp. 11–14].
- **Not carried into SKILL.md**: the thesis's restored basis between the two calls [H012 p. 73] (catalog EP2; carried in step 3 since the claim audit); the presolve reductions reported apart from total time [D006 TR pp. 16, 18, 23]; the start heuristics' isolation sentence [H004 TR p. 13] and root-only runs [D010 pp. 11, 24–27] (catalog EP10); the cloud sandbox and timed runs [H010 p. 32; H012 p. 145]; the remaining team variants [D013 pp. 9, 13].
- **Earlier keys → cards**: PHD20 p. 51 = [H012 p. 59]; p. 65 = [H012 p. 73]; p. 222 = [H012 p. 230]; pp. 217–218 = [H012 pp. 225–226]; ZR 12-46 p. 3 = [D003 TR p. 5]; EJCO14 p. 108 = [D004 p. 10].
- **Review fix (T3.6)**: *Say–do* takes back the qualification of the Before block, *the sandbox definition changed over time (02)*, now with card pages: cutting planes off too in the 2012 sandbox [D003 TR p. 5], conflicts from strong-branching children suppressed in 2017 [D009 TR pp. 5–6]; the counts are split (8 evidence, 5 variants; four studies are team lines: MIPLIB 2010, reoptimization, SCIP-Jack and SCIP 8.0). Removed from SKILL.md (the replications are Inner Tensions 3's, the protocols catalog EP13's): *⚠ Team protocols: phase-specific diagnostic subsets [D002 pp. 6–8]; a recorded pricing sequence replayed [D007 TR p. 11]; the LP engine swapped on sets with work left after presolve [D008 p. 25].*; *⚠ His 2012 report ran its end-to-end sandbox once per instance [D003 TR pp. 5, 7, 11].* (the card says only that the protocol does not specify replications); and from the Limitations, *his 2012, 2013 and 2015 reports ran once per instance [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23]* (same correction; the 2013 and 2015 reports are co-signed).
- **Claim audit (2026-12-06)**: *Step 1* cites the thesis page that names the measures of the immediate task, the fair node number for a branching rule and the success in constructing solutions and the primal integral for heuristics [H012 p. 230], beside [D010 pp. 25–27; D006 TR p. 18]. *Step 3*: the channel list is labelled this skill's list, and each closure cites its own source: *(shadow call with restored basis, results recorded only; restarts off; no shared incumbents) or give both arms the same side work; in the integrated stage rerun with the main side channel off to price it [D004 p. 5; H010 p. 16; D010 pp. 18, 27]* → shadow call with results recorded only [D004 p. 5], basis restored [H012 p. 73], restarts off [D006 TR p. 16] (cited for the restart setting only, as in catalog EP4), no shared incumbents [D010 p. 18], the same side work in both arms [H010 p. 16], the integrated rerun with conflict generation off [D010 p. 27]; neither D004 nor D010 mentions restarts. For the word budget the cloud example is shortened to its channels; the replaced wording: *part of full strong cloud branching's 5 % node reduction on MMMC instances both rules solved came from rounded cloud solutions and from SCIP's reuse of strong-branching results at a revisited node, which the earlier full strong runs had switched off [H010 pp. 33–34].*
- **Playbook cross-review (2026-12-06)**: *Practice*: *on general MIPs* → *on general MIPs with multi-aggregations*, cited [D005 pp. 9–10, 12]: the 2015 general test sets were restricted to instances on which presolve multi-aggregated and that needed branching [D005 p. 10]; the 08 text above keeps the paper's wording.

### Before T3.6 (moved verbatim)

**Method 5: Isolate first, then integrate *(deepened)***
**One line**: Measure the component's immediate task in isolation (a sandbox, or shadow calls beside the old method without using the result), then under default settings, expecting and reporting the shrinkage.
**Evidence**:
- Stated: two types of experiment per branching rule (PHD20 p. 51); each method evaluated "in two steps", first "the success in its immediate task" (p. 222); the sandbox "may miss effects" of runs that must find the optimum (p. 51); shadow calls isolate "each single strong branching call" (p. 65); a smaller effect expected under defaults (EJCO14 p. 108, paraphrase).
- Practice: a harness setting the cutoff and switching plugins off (SCIP 4e8f9ccf95, 2012); the 2012 report ran the new method right after each standard call on the same variable, recording only, and dropped instances with fewer than ten calls (ZR 12-46 p. 3); restarts off for presolver comparisons (ZR 13-48); then default runs with hybrid branching (time 5.8 % lower, p. 75); heuristics judged first by success rate and time to the first solution (pp. 217–218).
- Say–do: ✅ stated + practised 2012–2020; the sandbox definition changed over time (02).
**Steps**:
1. Name the immediate task and its measure (fair nodes; success rate, time to first solution, primal integral; reductions and their time).
2. Build cutoff and plugin switches into the harness before the study.
3. Isolate per call (shadow call, restore state, record only) or freeze re-entry paths; drop instances where the component barely acts.
4. Stage two under defaults with the default rule; explain the smaller effect; decide with Method 4.
**Applies to stage**: experiment design.
**Different from standard practice**: both stages in a fixed order, single calls isolated inside one search.
**Limitations**: needs instrumentable code and known optima; side-effects never vanish (p. 57); users of a closed solver cannot run shadow calls.

<a id="method-6"></a>

## Method 6: Wire in what the solver already knows

### Full-text evidence (08 §2, copied)

Counts are distinct works whose digest links the method (E = evidence, V = variant, C = contradiction), first as in the digests, then as used here after leaving out the links that rest on sealed content. *Studies* merges the version groups of the header. *E by period*: 2010–14 / 2015–19 / 2020–24.

| Method | Digest links (E / V / C) | Used here (E / V) | Studies | E by period | Say–do after the full texts |
|---|---|---|---|---|---|
| M6 Wire in what the solver already knows | 13 / 3 / 0 | 13 / 3 | 10: GCG; strong branching with propagation; multi-aggregated branching; presolve dominance; start heuristics; cycle detection and Locks; clique-table presolve; degeneracy; and the variants reoptimization, SCIP-Jack | 2 / 8 / 3 | ✅ 2010–2020 |

**Method 6 · Wire in what the solver already knows**

- **Strongest practice.**
  - The mismatch first: on aflow30a, almost half of 87 processed nodes beat the predicted bound although every strong-branching LP was solved to optimality, and the node LP closed 10 % of the predicted-to-primal gap [D004 p. 3; H012 p. 70]; the node's propagation brought into the trial: "The only difference to “standard” strong branching is that domain propagation is performed before solving the LP." [D003 TR p. 4]; prediction errors on aflow30a fall from 47 % to 17 % [D004 p. 6]; propagation takes under 5 % of trial time [D004 p. 6; D003 TR p. 6].
  - By-products: "With this improvement, probing preprocessing is performed as a side product of SBDP." [D003 TR p. 7]; tighter parent bounds on 94 of 147 instances, 3.15 per call when both children survive [D004 p. 8]; trial LP solutions rounded: incumbents improved on 19 instances, 53 solutions and 8 first solutions [D004 pp. 12–13]; the up child evaluated first because about 69 % of infeasible trial children were up children [D004 p. 8].
  - Presolve records: the stored multi-aggregations of eliminated integer variables as branching candidates [D005 pp. 5–8; H012 pp. 180–184]; conflicts from preceding presolve rounds used for binary dominance fixings [D006 TR p. 13].
  - Stored structures: "Thereby, fixings are determined based on the predicted impact they have on the subsequent domain propagation." [H004] (abstract); the clique table, the variable-bound graph and the locks choose order and direction [D010 pp. 5–6, 16–17, 21; H004 TR pp. 6, 9]; the clique table's implication graph gives aggregations and fixings in presolve [H007 p. 10]; the variable-bound graph gives cycle detection [H006 pp. 7–9]; directional locks drive Locks [H006 p. 25]; the partner's start-up proxy is routed into an existing heuristic [H009 p. 13].
  - Basis data (joint): the premise tested before the rule: 385 of 440 final root LPs were dual degenerate [H010 p. 7], with a mean degeneracy rate of 45.8 % at the root and 45.7 % at depth 100 [H010 p. 10]: "While the average degeneracy rate is almost constant during the tree search across the testbed, it can evolve significantly on individual instances, in both directions." [D011 p. 8]; basis statistics then reweight the existing hybrid score [H010 pp. 35–36; H011 pp. 17–18].
  - GCG 2010: SCIP's original-space propagation enforces proper variables, and a callback feeds master bounds into SCIP's pseudocosts [H001 pp. 92–95].
- **Stated.** The quotes of [D003 TR p. 4] and [H004] (abstract) above.
- **Say–do update.** ✅; the record now reaches back to GCG [H001 pp. 92–95] and includes his 4.0 and 5.0 presolve and heuristic code [H006 pp. 7–9, 25; H007 pp. 10, 22].
- **Variants.** GCG reuses SCIP's machinery without a measured prediction mismatch, and the user supplies the structure [D001 pp. 2, 4–7]; reoptimization reuses a tree across model edits with a repair recipe (Witzig's line) [D007 TR pp. 6–8, 16]; SCIP-Jack reuses LP arc values and dual-ascent output (Rehfeldt's line) [D008 pp. 5–6].
- **Proposed text.**
  - Practice: add the by-product figures [D004 pp. 8, 12–13], the 4.0 and 5.0 code [H006 pp. 7–9, 25; H007 p. 10] and the premise test with its counts [H010 pp. 7, 10].
  - Limitations: *modest inside the default hybrid rule*: 4 % in 2014 [D004 pp. 12–13]; 5.8 % oneopt and 9.8 % hard in thesis chapter 3, 11 % in chapter 8 [H012 pp. 82, 230].

### Added in T3.6

- **Evidence condensed.** Stated → "The only difference to “standard” strong branching is that domain propagation is performed before solving the LP." [D003 TR p. 4]; the earlier thesis quotations (PHD20 pp. 4, 63, 189) are not on a card and stay in the Before block. Practice → the aflow30a mismatch [D004 p. 3] and the prediction errors [D004 p. 6]; the by-products [D004 pp. 8, 12–13]; presolve's multi-aggregations [D005 pp. 5–8]; stored structures for fixings [D010 pp. 5–6, 16–17, 21]; the degeneracy premise [H010 p. 7] (08 §2, proposed text).
- **Say–do**: ✅ with the counts of the 08 §2 table (16 cards: 13 evidence, 3 variants; 10 studies); dated 2010–2020 (was 2012–2019), since the record reaches back to GCG [H001 pp. 92–95].
- **Variant bullets**: ⚠ GCG without a measured mismatch [D001 pp. 2, 4–7]; ⚠ the reoptimization and SCIP-Jack team lines [D007 TR pp. 6–8, 16; D008 pp. 5–6] (08 §2 variants).
- **Steps**: step 1 [D004 p. 3] (EP1); step 3 [D004 pp. 3–5; D010 pp. 5–6] (DM1, DM5); step 4 [D004 pp. 7–8, 12–13; D003 TR pp. 6–7] (DM2, DM3); step 5 [H010 pp. 7, 10; D009 TR pp. 3–4, 6–7] (step 4's D003 pages and step 5's second source since the claim audit, below).
- **Limitations** (08 §2, proposed text): *modest inside the default hybrid rule (p. 75)* now carries the numbers, 4 % in 2014 [D004 pp. 12–13] and 5.8–11 % in the thesis [H012 pp. 82, 230], with the side-effect share [H012 p. 78].
- **Not carried into SKILL.md**: the clique-table presolve and cycle detection [H007 p. 10; H006 pp. 7–9]; Locks [H006 p. 25]; the start-up proxy [H009 p. 13] (Method 2); the conflicts reused for dominance fixings [D006 TR p. 13]; the mean degeneracy rates and their spread over depth, "While the average degeneracy rate is almost constant during the tree search across the testbed, it can evolve significantly on individual instances, in both directions." [D011 p. 8; H010 p. 10]; GCG's propagation of original-space bounds and its pseudocost callback [H001 pp. 92–95].
- **Earlier keys → cards**: PHD20 p. 62 = [H012 p. 70]; p. 63 = [H012 p. 71]; pp. 61, 67 = [H012 pp. 69, 75]; p. 68 = [H012 p. 76]; p. 75 = [H012 p. 83]; EJCO20 p. 244 = [D011 p. 4].
- **Review fix (T3.6)**: Practice separates the two figures of [D004 p. 6]: the 47 % → 17 % wrong predictions come from rerunning the aflow30a example with propagation (87 → 81 nodes), the under-5 % propagation cost from the shadow calls; the counts are split (13 evidence, 3 variants; reoptimization and SCIP-Jack are team lines). Moved here from SKILL.md's variant bullets: *⚠ GCG reuses SCIP's machinery without a measured mismatch; the user supplies the structure [D001 pp. 2, 4–7].*; *⚠ Team lines: reoptimization reuses a tree across model edits (Witzig's) [D007 TR pp. 6–8, 16]; SCIP-Jack reuses LP arc values and dual-ascent output (Rehfeldt's) [D008 pp. 5–6].*
- **Claim audit (2026-12-06)**: *Step 1*: *Measure a cheap prediction's error (branching score, fixing order) on instances with known optima [D004 p. 3]* → *a simplified prediction's error where the optimum is known, as on aflow30a [D004 p. 3]*, with *other predictions, such as a fixing order, likewise (this skill's extension)*: the page compares strong branching's predicted child bounds with the bounds the nodes reach when processed, on one instance, with the optimum supplied and every trial LP solved to optimality; that prediction is not cheap (two LPs per candidate), and the card calls it simplified because it omits part of the node's processing; the One line follows (*cheap* → *simplified*). *Step 4*: the infeasibility found by propagation alone (in about 15 % of the cases) and the 69 % share of up children among infeasible children are on [D003 TR p. 6], the side-product sentence on p. 7, so the pin is [D003 TR pp. 6–7]. *Step 5*: each premise has its own source: degeneracy [H010 pp. 7, 10]; tree size as a measure of decisions [D009 TR pp. 3–4, 6–7] (a rule that solves the whole node as a sub-MIP records a one-node tree; full strong branching's factor-15 node reduction is largely side-effects; reliability branching reports almost five times the nodes of full strong branching but only about 34 % more fair nodes). *Limitations*: *partly side-effects [H012 p. 78]* is scoped to where it was measured, *in the sandbox with full strong branching* (about 43 % of the tree-size reduction there; the hybrid results of pp. 82–83 give no split). The Steps line above carries the new pins.

### Before T3.6 (moved verbatim)

**Method 6: Wire in what the solver already knows *(deepened)***
**One line**: Measure where a cheap prediction goes wrong, then make the decision use what the solver already computes or discards (node propagation, clique table, variable-bound graph, locks, presolve's multi-aggregations, alternative LP optima).
**Evidence**:
- Stated: on aflow30a, with every strong-branching LP solved to optimality, almost half of the nodes later got a better bound than predicted (PHD20 p. 62); strong branching "can and should react upon the continuous improvement in domain propagation techniques" (p. 63); multi-aggregated variables "may represent high-level decisions" (p. 4); start heuristics "make domain propagation their driving force" (p. 189); the degeneracy study first tested the premise that dual degeneracy is common (EJCO20 p. 244, paraphrase).
- Practice: strong branching moved into the MIP solver, accepting slower LP solves (pp. 61, 67); shadow statistics gave tricks (about 69 % of infeasible children were up-children, so the up child goes first; p. 68); start heuristics ordered by clique table, variable-bound graph and locks (default); multi-aggregations as branching candidates (2015).
- Say–do: ✅ stated + practised 2012–2019.
**Steps**:
1. Measure a cheap prediction's error (branching score, fixing order) on instances with known optima.
2. List what processing follows the decision and what the solver stores or discards.
3. Make the prediction replicate the real processing, or let stored structure drive the decision.
4. Mine by-products (infeasible children without an LP, implied bounds, integral auxiliary solutions) and statistics for ordering tricks.
5. Test the premise before building (is degeneracy common? does tree size measure decisions?); evaluate with Methods 5 and 1.
**Applies to stage**: idea generation; design.
**Different from standard practice**: rerouted information instead of a new estimator, after a measured mismatch.
**Limitations**: needs internals; modest inside the default hybrid rule (p. 75) and partly side-effects; each piece is common, the combination recurs; the prior already held the reuse idea.

<a id="workflows"></a>

## Stage workflows

### Added in T3.6

- **Steps** now name the [technique catalog](../technique-catalog.md)'s ids (PD, DM, EP, WM) and, where a step rests on one card, its page; inputs, checkpoints and outputs are unchanged.
  - A: the mismatch plot (EP1 [D004 p. 3]) and the partner's measure (EP9 [H009 pp. 19, 21]); the premise test [H010 pp. 7, 10]; numbered questions matched to experiments (WM1).
  - B: rerouted information named (DM1, DM4, DM5); the cheap signal and the lookahead cuts (DM7, DM8); cheap work first so a cheap failure averts the expensive step (Hh2, DM6; 08 §5 F); each deduction tagged with what it certifies (Hh10; 08 §5 A).
  - C: shadow calls and the sandbox (EP2, EP3); side channels closed or equalised (EP4; 08 §5 B); subsets with both-solved added (EP6, EP7); clean sets (EP11); the main side channel priced by a rerun [D010 p. 27]; *quiet comparators* (a thesis phrase not on a card) became *no shared incumbents* [D010 p. 18].
  - D: a component that finds nothing on standard sets ships off [H006 p. 9] (DM13); corrections at the start of the chapter (WM4); the negative result and the scope stated with the result (WM3, WM7); the release comparison apart from the component evidence (EP12).
  - E: the partner's measure (EP9), proxies (DM9), numerical safeguards (DM10), low-payoff changes and missed limits printed (WM8 [H009 pp. 16, 19–21]).
- **No new workflow**: 08 proposes none.
- **Review fix (T3.6)** (usefulness review, presolve test): B step 4 points a presolver's expensive part to Method 2 step 4 (conservative activation, which the paper states without a rule [D006 TR p. 16]; the exhaustive tier as this skill's reading); C step 1 adds the phase-alone run for a presolver or start heuristic, reductions and presolve time or a root-only or one-node-limit run (catalog EP10, widened with [D006 TR pp. 16, 18, 23]); C step 3 points to Method 5 step 3 for the priced side channel instead of repeating [D010 p. 27].
- **Claim audit (2026-12-06)**: Workflow E step 3: *Keep partner settings in a partner branch* → *Keep partner settings as the partner's customised parameters*, as Method 2 step 5 now reads [H009 pp. 19–20].

### Before T3.6 (moved verbatim)

**Stage Workflows**

**Workflow A: Choosing what to build**
**Input**: statistics on a target set with known optima, or a partner's models and limits.
**Steps**:
1. Measure a prediction's mismatch (M6 step 1) or the partner set's shortfall (M2 steps 1–2).
2. Test the premise (M6 step 5); write two or three numbered questions (Hh7).
**🔴 Checkpoint**: no measured shortfall, no project; a shortfall only on the driver set → plan an option or a detector (M4), not a default.
**Output**: a mismatch statement with instance evidence; the questions.

**Workflow B: Designing the component**
**Input**: the mismatch statement; solver source.
**Steps**:
1. Reroute information the solver already has (M6).
2. Build the full-cost version; measure its potential: fair nodes for a branching rule, else M5 step 1's measure (M3, M1).
3. Cut it to the affordable part or a cheap signal (M3).
4. Give each design choice a parameter and the new computation statistics (Hh3); cheap work first (Hh2).
**🔴 Checkpoint**: potential (step 2, affected instances) within noise → stop. Else, for a branching rule, a version pays only if (1 − r)(1 + o) < 1, r its node reduction and o its extra time per node under defaults (this skill's arithmetic, not his). An elaborate cut that loses the potential → the simple variant; no version pays → only a cheap signal (M3 step 4), or stop.
**Output**: a prototype with switches and statistics.

**Workflow C: Evaluating the component**
**Input**: the prototype; merged public sets and the driver set.
**Steps**:
1. Stage one in isolation on M5 step 1's measure (M5); side tricks ablated; for a branching rule, fair accounting (M1).
2. Stage two under defaults with the default rule; seeds as instances; subsets all, oneopt, hard, affected (Hh1).
3. Do-no-harm split (M2 step 4); quiet comparators, tuning sets apart (Hh5).
**🔴 Checkpoint**: nodes only on all-solved instances; inconsistent runs listed; side-effects never called decisions; no stage-two gain beyond noise in any subset → B step 3 once (this skill's limit), then drop; otherwise → D.
**Output**: two-stage tables, each subset with its bias.

**Workflow D: Deciding and reporting what ships**
**Input**: C's tables.
**Steps**:
1. Default by evidence, option by niche (M4).
2. Rerun earlier references at full strength; print corrections (M1 step 5).
3. Headline numbers, shipping status and losses up front (Hh7); record who wrote what, and the protocol (Hh8).
**🔴 Checkpoint**: default only if hard instances gain beyond noise and the untouched stay within it; a class win with an average loss → documented option, niche, preconditions and loss in print; neither → drop, saying why; no structure-specific default without cheap detection; shipping is the code owners' call (Integrity Rule 3).
**Output**: default, option or drop, with the deciding numbers; documented options; a report with losses and corrections.

**Workflow E: Running a partner project**
**Input**: a partner, its models, its customers' limits.
**Steps**:
1. Adopt the partner's measure, tight limits as goals (M2 step 1).
2. Build generic components through proxies (M2 step 3); harden numerics on the partner's scaling (Hh6).
3. Keep partner settings in a partner branch; track the partner set release over release (M2 step 5).
**🔴 Checkpoint**: a fix bound to partner semantics gets a proxy or stays in partner settings; nothing enters the general default without the do-no-harm split.
**Output**: partner releases; generic components; a joint report.

**Stages without evidence** (no distillable Gamrath method; generic advice marked "not Gamrath-style"): literature reading; answering reviewers; agenda and funding; doctoral supervision; teaching; release acceptance inside COPT; patents.

<a id="heuristic-1"></a>

## Heuristic 1: Control variability; state every bias; report the spread

### Full-text evidence (08 §2.7 and §5 E, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| Hh1 variability, biases | H006, H007, H008, H010, H011, D002, D004, D010, H004, H012 | five seeds per model, a solve counted only if every seed finishes, time averaged over seeds; the propagation changes credited to him and Benjamin Müller also shrink the fastest-to-slowest seed spread from 7.6 % to 5.5 % [H006 pp. 14, 74]; the original encoding and the permuted ones reported apart, seeds proposed for future comparisons to keep model order [H006 pp. 70–71]; "In order to reduce the impact of performance variability [51], each instance is solved five times with different random seed initializations, including seed zero, with which SCIP is released." [H011 p. 4]; MIPLIB 2010 (team): 100 permutations of 67 models, maximum-to-minimum time ratios from 1.29 to 915 [D002 p. 14]; the [H004 TR p. 13] sentence (Method 5) | his 2012 report and the co-signed 2013 and 2015 reports state no replications [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23; H004 TR pp. 11–14]; the 2014 article adds three permutations [D004 p. 9]; six seeds in 2017–19 [D010 p. 25]; five in 2019 and in the thesis [H010 pp. 16, 32; H012 pp. 55, 167]; widened in §5 E |

**E. Hh1 widened · Report the spread itself; keep the original order apart**

- **Cards**: the seed spread as an outcome [H006 p. 14]; the original encoding and the permutations reported apart, with seeds proposed where model order may carry structure [H006 pp. 70–71]; per-instance permutation distributions (team) [D002 pp. 14–15].
- **Checks**: §4 row 6.

### Added in T3.6

- **Widened** (08 §5 E): the seed spread reported as an outcome, with the propagation changes credited to him and Müller cutting the fastest-to-slowest spread from 7.6 % to 5.5 % [H006 pp. 14, 74]; the original encoding reported apart from permutations, seeds proposed where model order may carry structure [H006 pp. 70–71]; the release protocol "In order to reduce the impact of performance variability [51], each instance is solved five times with different random seed initializations, including seed zero, with which SCIP is released." [H011 p. 4]; numerically inconsistent results excluded [H011 pp. 4–5].
- The biases stated keep their keys (PHD20 pp. 47–48; Gould and Scott 2016); the Lodi and Tramontani citation (PHD20 p. 47) and the thesis quotation of p. 48 stay in the Before block.
- **Not carried into SKILL.md**: MIPLIB 2010's 100 permutations of 67 models with time ratios from 1.29 to 915 (team) [D002 p. 14]; the dating of replications (none stated in the 2012, 2013 and 2015 reports, three permutations in 2014, six seeds in 2017–19, five in 2019 and the thesis; wording corrected in the review fix) [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23; H004 TR pp. 11–14; D004 p. 9; D010 p. 25; H010 pp. 16, 32; H012 pp. 55, 167], used in Inner Tensions 3.
- **Review fix (T3.6)**: the spread example is labelled as the team's 4.0 report, whose credit section assigns the propagation changes to him and Müller [H006 p. 74].

### Before T3.6 (moved verbatim)

1. **Hh1 Control variability; state every bias** *(deepened)*: seeds or permutations, each instance–seed pair an instance (PHD20 p. 47, after Lodi and Tramontani, DOI 10.1287/educ.2013.0112); inconsistent runs listed. Biases stated: time-outs make speedups lower bounds; PAR10 may overstate slowdowns; profiles cannot reliably rank more than two versions (Gould and Scott, DOI 10.1145/2950048); "there is no choice that comes without any drawbacks" (p. 48). Say–do gaps: Inner Tensions 3.

<a id="heuristic-2"></a>

## Heuristic 2: Pay for effort in tiers; let a cheap failure avert expensive work

### Full-text evidence (08 §2.7 and §5 F, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| Hh2 effort in tiers | H005, H006, D006, D004, H012, D010, H011 | "Each presolving round starts with running the fast algorithms and only calls medium and exhaustive ones, if the reductions obtained by presolving so far are not enough to trigger another presolve round." [H005 p. 6], credited to him [H005 p. 26]; "Consequently, the FINAL presolving level is always the last one and never triggers another round of presolving." [H006 p. 20], presolve levels credited to him [H006 p. 74]; extra presolve work scheduled conservatively on shared data structures [D006 TR p. 16]; the up child first and a stop at the first infeasible child [D004 pp. 7–8]; children before grandchildren [H012 pp. 91–92]; the cheaper start heuristics first so that their incumbent gives the costlier one a cutoff [D010 p. 25; H012 pp. 207, 224]; strong branching skipped at highly degenerate nodes [H011 p. 18] | widened in §5 F |

**F. Hh2 widened · Order evaluations so that a cheap failure averts an expensive one, and take the order from shadow statistics**

- **Cards**: the up child first, from the 69 % share of infeasible up children, and a stop at the first infeasible child [D004 pp. 7–8]; children before grandchildren [H012 pp. 91–92]; the cheaper heuristics first for their cutoff [D010 p. 25]; a one-shot last presolve tier [H006 p. 20].
- **Checks**: §4 row 3.

### Added in T3.6

- **Widened** (08 §5 F): order evaluations so that a cheap failure averts an expensive one, taking the order from shadow statistics: the up child first and a stop at the first infeasible child [D004 pp. 7–8]; the cheaper start heuristics first for their cutoff [D010 p. 25]. The presolving levels now cite the card and its credit line [H005 pp. 6, 26].
- **Not carried into SKILL.md** (the first two items paraphrased there since the review fix): "Each presolving round starts with running the fast algorithms and only calls medium and exhaustive ones, if the reductions obtained by presolving so far are not enough to trigger another presolve round." [H005 p. 6]; the one-shot final level: "Consequently, the FINAL presolving level is always the last one and never triggers another round of presolving." [H006 p. 20] (catalog DM6); conservative scheduling on shared data structures [D006 TR p. 16]; children before grandchildren [H012 pp. 91–92]; strong branching skipped at highly degenerate nodes [H011 p. 18] (Method 3, DM7).
- **Review fix (T3.6)**: the tier trigger is exact now, paraphrasing the two card quotations above: the costlier presolvers run only when the reductions so far would not trigger another round, and a final level never triggers one [H005 pp. 6, 26; H006 pp. 20, 74] (*fall short* left the trigger open); catalog DM6 uses the same words.

### Before T3.6 (moved verbatim)

2. **Hh2 Pay for effort in tiers** *(new)*: presolvers classed fast, medium or exhaustive, escalating when reductions fall short (SCIP 3.2 presolving levels, ZR 15-60 p. 6, credited to him); expensive presolvers activated conservatively (ZR 13-48 p. 14); faster heuristics first because their solution "provides a cutoff bound" (PHD20 p. 216); strong branching skipped where a cheap signal says it will not pay (ZR 20-10 p. 18).

<a id="heuristic-3"></a>

## Heuristic 3: Instrument, parametrize, revert, assert, revalidate

### Full-text evidence (08 §2.7 and §5 G and §3.2, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| Hh3 instrument, assert | H002, H001, H006 | team guidance: a debug build with assertions and a known optimum to catch code that cuts it off, plus settings-based regression tests [H002 pp. 18–19, 22]; GCG revalidates the columns created since a node's last deactivation and fixes violators locally [H001 pp. 92, 97]; propagation marks buffered and restored around probing: "To this end, all marked constraints are buffered when probing is started and this information is restored when probing ends." [H006 p. 13] (with Müller [H006 p. 74]) | *practice only* becomes card-supported; widened in §5 G |

**G. Hh3 widened · Revalidate or restore state that a component uses outside its own context**

- **Cards**: on node re-entry GCG checks only the columns created since the node's last deactivation and fixes violators locally [H001 pp. 92, 97]; probing restores the propagation marks [H006 p. 13]; team analogues: reversible dual fixings in reoptimization (Witzig's line) [D007 TR pp. 8, 16] and parallel presolve reductions revalidated before a deterministic commit: "Instead of applying results immediately, presolvers return their reductions to the core, where they are applied in a deterministic, sequential order." [D013 p. 13].
- **Checks**: §4 row 5.

9. **Research Heuristic 3.** *(new; practice only)*: card evidence now exists, as team guidance and in code he co-wrote [H002 pp. 18–19, 22; H001 pp. 92, 97; H006 pp. 12–13, 74].

### Added in T3.6

- **Now card-supported** (08 §3.2 item 9), was *practice only*: team guidance on a debug build with assertions, a known optimum and settings-based regression tests [H002 pp. 18–19, 22].
- **Widened** (08 §5 G): revalidate or restore state that a component uses outside its own context: GCG checks only the columns created since a node's last deactivation and fixes violators locally [H001 pp. 92, 97]; "To this end, all marked constraints are buffered when probing is started and this information is restored when probing ends." [H006 p. 13] (with Müller [H006 p. 74]).
- The commit evidence (29 reverts among 2,645 commits; SCIP bb94fc300e) keeps its note-03 basis; no card checks it.
- **Not carried into SKILL.md**: team analogues, reversible dual fixings in reoptimization (Witzig's line) [D007 TR pp. 8, 16] and parallel presolve reductions applied in a fixed order: "Instead of applying results immediately, presolvers return their reductions to the core, where they are applied in a deterministic, sequential order." [D013 p. 13]; temporary objective edits on probing nodes [H005 p. 16] (catalog DM12).
- **Review fix (T3.6)**: the tag *now card-supported* (edit history) dropped; a pointer to Heuristic 10 for dual reductions, whose known-optimum test needs the qualification given there.
- **Claim audit (2026-12-06)**: *clocks, statistics and a parameter per design choice before a default switch* is not on the H002 pages, which give the debug build with asserts, a debug solution so that code cannot cut off an optimum, settings-based test runs [H002 p. 18], parameter menus [H002 p. 19] and extensive asserts and test suites [H002 p. 22]. It is the practice-only text of the earlier Hh3 (Before block), resting on note 03, event E5: in July 2013 he added clocks for propagation time in strong branching, LP-iteration and solution statistics, and parameters for the child order, for solving both children and for probing-like tightening (e.g. SCIP 0bd7b15a5c), before strong branching with propagation became default on 2014-01-15 (SCIP 9daf999c9f). SKILL.md now attributes the clause there (*strong branching with propagation: SCIP 0bd7b15a5c; 03 E5*) and keeps [H002 pp. 18–19, 22] for the team guidance. No card checks the commits; they rest on note 03, like the other Hh3 commit evidence.

### Before T3.6 (moved verbatim)

3. **Hh3 Instrument, parametrize, revert, assert** *(new; practice only)*: clocks, statistics and a parameter per design choice before a default switch; fast reverts (29 of his 2,645 SCIP commits); invariants enforced (a zero-locks assertion for freed variables, SCIP bb94fc300e, 2019; debug-solution checks).

<a id="heuristic-4"></a>

## Heuristic 4: Generic inside a maintained framework

### Full-text evidence (08 §2.7 and §3.2, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| Hh4 generic in a maintained framework | D001, H001, H002, H003, D008, D013 | "We maintain two SCIP instances, one for the original, one for the extended" [D001 p. 4]; "The concept of pricing solvers was added to the project by the author of this thesis." [H001 p. 54]; SCIP's existing separators reached through an adapter [H001 pp. 109–110]; a specialised knapsack pricer through the same interface: 220.1 → 84.3 s and time-outs 9 → 1 on the small p-median sets [H001 p. 124; D001 p. 9]; SCIP-Jack (team): the legacy model and routines kept as plugins while the maintained solver supplies cut storage, aging and the tree [H003 pp. 4–5]; "This glue code consists of an additional class with a function that issues calls to include all SCIP plugins required for the sequential version of the code." [D008 p. 26] | specialised codes expected to win [D001 pp. 8, 11] |

14. **Research Heuristic 4, the knapsack pricer.** *Cut p-median time by over 60 % (DIP10 p. 127)*: 220.1 → 84.3 s with time-outs 9 → 1 [H001 p. 124; D001 p. 9]; the card gives the experiment's page (printed p. 118); the key's p. 127 (file p. 133) lies in the summary chapter [H001 pp. 131–134].

### Added in T3.6

- **Card evidence** (08 §2.7, Hh4 row): "We maintain two SCIP instances, one for the original, one for the extended" [D001 p. 4]; "The concept of pricing solvers was added to the project by the author of this thesis." [H001 p. 54]; the knapsack pricer, 220.1 → 84.3 s and time-outs 9 → 1 on the small p-median sets [H001 p. 124; D001 p. 9] (08 §3.2 item 14: the experiment is on file p. 124, printed p. 118; the earlier key's p. 127 lies in the summary chapter).
- **Not carried into SKILL.md**: SCIP's separators reached through an adapter [H001 pp. 109–110]; SCIP-Jack (team) keeping its legacy model as plugins [H003 pp. 4–5] and its glue code [D008 p. 26]; specialised codes expected to win [D001 pp. 8, 11] (Inner Tensions 1).

### Before T3.6 (moved verbatim)

4. **Hh4 Generic inside a maintained framework** *(overturned in part)*: generic methods as plugins of a host solver that gains with each release (SEA10 pp. 1–2; GCG on SCIP from 2008); missing host features added to the host (SCIP c0c728e6dc); hooks so problem-specific parts can replace generic ones (a knapsack pricer cut p-median time by over 60 %, DIP10 p. 127).

<a id="heuristic-5"></a>

## Heuristic 5: Keep comparisons clean

### Full-text evidence (08 §2.7, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| Hh5 clean comparisons | H001, D010, D006, H010 | small sets for tuning and complete sets for the comparison with SCIP, because the small sets were partly selected on GCG's performance [H001 p. 41]; equal set weights in the overall means [H001 p. 43]; isolated variants without shared incumbents [D010 p. 18]; restarts off [D006 TR p. 16]; the same side work in both arms [H010 p. 16] | — |

### Added in T3.6

- **Card evidence** (08 §2.7, Hh5 row): small sets for tuning and complete sets for the comparison because the small sets were partly selected on GCG's performance [H001 p. 41]; equal set weights [H001 p. 43]; isolated variants without shared incumbents [D010 p. 18]; restarts off [D006 TR p. 16].
- The thesis quotation on quiet comparators (PHD20 p. 149) is not on a card; the point survives as *the same side work in both arms* [H010 p. 16] in Method 5 step 3 and stays quoted in the Before block.
- **Earlier keys → cards**: DIP10 p. 35 = [H001 p. 41]; DIP10 pp. 36–37 = [H001 pp. 42–43].

### Before T3.6 (moved verbatim)

5. **Hh5 Keep comparisons clean** *(new)*: tune on small sets, compare on complete ones (DIP10 p. 35); quiet comparators, "to reduce the effect of performance variability on the comparison" (p. 149); re-entry paths frozen (ZR 13-48); sets weighted equally (DIP10 pp. 36–37).

<a id="heuristic-6"></a>

## Heuristic 6: Let partner models test the numerics

### Full-text evidence (08 §2.7, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| Hh6 partner numerics | H009, D002 | infinity raised from 10^20 to 10^30, a safety threshold of 10^15 for special handling, reliability checks with recomputation for incremental activities, row feasibility relative to the largest contribution [H009 p. 18]; coefficients from 10^-3 to 10^7 [H009 p. 7] | project-team work; MIPLIB's instability indicators (team) [D002 p. 8] |

### Added in T3.6

- **Card evidence** (08 §2.7, Hh6 row): coefficients from 10^-3 to 10^7 [H009 p. 7]; infinity raised from 10^20 to 10^30, a safety threshold of 10^15, reliability checks with recomputation for incremental activities, row feasibility relative to the largest contribution [H009 p. 18] (project-team work); MIPLIB 2010's instability indicators (team) [D002 p. 8].
- *Coefficients over about ten orders of magnitude* became the card's range; the earlier key SC16 p. 16 = [H009 p. 18].

### Before T3.6 (moved verbatim)

6. **Hh6 Let partner models test the numerics** *(new)*: with coefficients over about ten orders of magnitude, feasibility relative to the row's largest contribution, reliability checks on updated activities, a larger infinity value (SC16 p. 16); small presolved violations can become infeasible original solutions (Miltenberger's thesis p. 121, observed, [04 E11](04-mentorship.md)).

<a id="heuristic-7"></a>

## Heuristic 7: Numbered questions, headline numbers first

### Full-text evidence (08 §2.7, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| Hh7 numbered questions | D004, H010, H012, D005 | "How does the strong branching effort change?" [D004 p. 4]; three numbered research questions, each matched to an experiment [H010 pp. 4–5]; numbered questions in chapters 3–5 [H012 pp. 72, 86, 131]; two research questions and chapter claims with publication credits in the introduction [H012 pp. 10–13]; a separate section for the general-case loss [D005 pp. 12–13] | — |

### Added in T3.6

- **Card evidence** (08 §2.7, Hh7 row): "How does the strong branching effort change?" [D004 p. 4]; three numbered research questions, each matched to an experiment [H010 pp. 4–5]; two research questions and chapter claims with publication credits in the introduction [H012 pp. 10–13].
- **Not carried into SKILL.md**: the numbered questions of thesis chapters 3–5 [H012 pp. 72, 86, 131]; the separate section for the general-case loss [D005 pp. 12–13] (Method 4 step 4, WM3); the instance-wise appendix tables (PHD20 pp. 257–482) keep their key.
- **Earlier keys → cards**: PHD20 pp. 2–4 = [H012 pp. 10–12]; the conclusion's results and releases are on [H012 pp. 229–231].

### Before T3.6 (moved verbatim)

7. **Hh7 Numbered questions, headline numbers first** *(new)*: two or three numbered questions per chapter (PHD20 pp. 2, 64, 78, 123); results and the shipping release in introduction and conclusion (pp. 2–4, 220); instance-wise tables (pp. 257–482).

<a id="heuristic-8"></a>

## Heuristic 8: Release engineering with attribution and a written protocol

### Full-text evidence (08 §2.7 and §5 H, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| Hh8 release engineering, attribution | H005, H006, H007, H008, H011, H013, D012 | per-feature credit sections in every release report from 3.2 to 8.0 (§9); "In the following we try to make the corresponding contributions of the authors and possible contact points more transparent." [H013 p. 82]; the 5.0 protocol: 666 public models screened to 417 by solvability across versions and five seeds, instance–seed pairs as observations, shifts of 1 s and 100 nodes, brackets by the slower time [H007 pp. 6–8]; affected = different dual simplex iteration counts [H008 p. 12; H011 p. 5]; testing on solvable subsets can underestimate gains on newly solvable instances [H011 p. 4]; the release comparison measures the combined release [H011 pp. 5–6]; MIPLIB 2017 committee member, 76 instances from his submissions after cleanup [D012 pp. 2, 8] | MIPLIB 2010 was his first PhD project at ZIB [H012 p. 3]; widened in §5 H |

**H. Hh8 widened · The release protocol in detail**

- **Cards**: screening by solvability across versions and seeds, with the bias it creates stated [H007 p. 6; H011 p. 4]; instance–seed pairs as observations, shifts of 1 s and 100 nodes [H007 p. 7; H011 p. 5]; affected = different dual simplex iteration counts [H008 p. 12; H011 p. 5]; both-solved and one-solved rows [H008 pp. 12–13; D013 pp. 4–5]; the release comparison kept apart from component tests [H011 pp. 4–6, 18–21].
- **Checks**: §4 row 6.

### Added in T3.6

- **Widened** (08 §5 H): the release protocol in detail: screening by solvability across versions and seeds with its bias stated [H007 p. 6; H011 p. 4]; instance–seed pairs as observations, shifts of 1 s and 100 nodes [H007 p. 7; H011 p. 5]; affected = different dual simplex iteration counts [H008 p. 12; H011 p. 5]; the release comparison kept apart from component tests [H011 pp. 4–6, 18–21]; the 5.0 base set, 666 public models screened to 417 [H007 pp. 6–8].
- Per-feature credit sections in every release report [H011 pp. 39–40] (scoped to 3.2–8.0, each report cited, in the claim audit below); "In the following we try to make the corresponding contributions of the authors and possible contact points more transparent." [H013 p. 82].
- **Not carried into SKILL.md**: both-solved and one-solved rows [H008 pp. 12–13; D013 pp. 4–5] (catalog EP7); testing on solvable subsets can underestimate gains on newly solvable instances [H011 p. 4]; MIPLIB 2017 committee member, 76 instances from his submissions after cleanup [D012 pp. 2, 8] (Trajectory); MIPLIB 2010 as his first PhD project [H012 p. 3] (How to Use).
- **Earlier keys → cards**: ZR 15-60 pp. 26–27 → [H005 p. 26]; ZR 20-10 pp. 39–40 = [H011 pp. 39–40]; ZR 20-10 pp. 4–5 = [H011 pp. 4–5].
- **Review fix (T3.6)**: the screened sets are kept apart from the 7.0 base set: 417 of 666 models for 5.0 and 425 for 6.0, screened by solvability for routine tests [H007 pp. 6–8; H008 pp. 11–12], and for 7.0 a 514-model base set selected by the MIPLIB 2017 method, whose 6.0–7.0 comparison used the complete sets [H011 p. 4] (the first pass merged them; the claim audit below adds that the 5.0 and 6.0 release comparisons ran on the screened sets); *competitors in the same harness* from the Before block is back, keyed to note 03, event E2 (cluster scripts extended for CPLEX and CBC in December 2010; no card checks it).
- **Claim audit (2026-12-06)**: *per-feature credit sections in every release report [H011 pp. 39–40]* → *in every release report from 3.2 to 8.0*, each report's section cited [H005 p. 26; H006 p. 74; H007 pp. 37–38; H008 p. 37; H011 pp. 39–40; H013 pp. 82–83] (08 §9 lists the same six; H002 is no release report, and no card covers 9.0 or 10.0). The screened sets: *for routine tests (417 of 666 for 5.0, 425 for 6.0), and for 7.0 ..., the release comparison run on the complete sets* → *(417 of 666 for 5.0, 425 for 6.0, the sets their release comparisons ran on), and for 7.0 ..., its solvable subset for regular tests and the release comparison on the complete sets*: the 5.0 release table counts 2,069 instance–seed observations on the 417-model set [H007 pp. 7–8], the 6.0 table 2,113 on the 425-model set, of 2,125 possible [H008 pp. 11–12]; only 7.0 kept the solvable subsets for regular testing and compared on the complete sets [H011 p. 4]. *affected = changed dual simplex iterations* → *... among observations solved by some version*: by definition a subset of the [0,7200] bracket [H011 p. 5].

### Before T3.6 (moved verbatim)

8. **Hh8 Release engineering with attribution and a written protocol** *(deepened)*: per-author code contributions in release reports (ZR 15-60 pp. 26–27; ZR 20-10 pp. 39–40); a 514-instance base set by the MIPLIB 2017 method, five seeds, solvable subsets with their bias stated, shifts 1 s and 100 nodes (ZR 20-10 pp. 4–5); competitors in the same harness; MIPLIB 2010 maintained until 2017.

<a id="heuristic-9"></a>

## Heuristic 9: Student prototypes in production code; the supervisor hardens and re-baselines

### Full-text evidence (08 §2.7, copied)

| Heuristic | Cards | Strongest additions from the full texts | Variant or precision |
|---|---|---|---|
| Hh9 student prototypes | H008, H012, D005 | the 6.0 credit sentence for lookahead [H008 p. 37]; the thesis credits Schubert's preliminary rule and corrects its weaker baseline [H012 p. 85]; Melchiori's preliminary version credited [H012 p. 177], and she is a coauthor of the paper [D005 p. 1] | — |

### Added in T3.6

- **Card evidence** (08 §2.7, Hh9 row): "The lookahead branching rule (Section 2.4) was added by CS and GG." [H008 p. 37]; the thesis credits Schubert's preliminary rule and corrects its weaker baseline [H012 p. 85]; Melchiori's preliminary version credited [H012 p. 177], and she is a coauthor of the paper [D005 p. 1].
- The commit counts (212 and 114) and Melchiori's 2015 prototype keep their basis in [04 E3, E4](04-mentorship.md); no card checks them.
- **Cross-review** (Codex Sol finding, adjudicated in the launching session): *Already known* read *2012–2019; none since 2020*, but the SCIP 7.0 report of 2020 lists him first [H011 p. 1] and the 8.0 report of 2021 has him on its byline [H013 p. 1] with no code credit [H013 pp. 82–83]; SKILL.md now reads *2012–2020* and names both reports. The Before block below keeps the old wording. Claim audit (2026-12-06): *2012–2020* → *until 2020*: [H011 p. 1] supports only the end, and MIPLIB 2010, ZIB-Report 10-31 with his name on the byline and a solver snapshot as of March 2011, is earlier [D002 pp. 1, 19].

### Before T3.6 (moved verbatim)

9. **Hh9 Student prototypes in production code; the supervisor hardens and re-baselines** *(new; two cases)*: Schubert built lookahead from the plugin template in SCIP's main repository (212 commits); the measure was designed together; Gamrath took over (114 commits), reran against the strongest reference and printed the correction (p. 77), the student's credit kept visible; likewise Melchiori's prototype (2015) ([04 E3, E4](04-mentorship.md)).

**Already known** (prior practices 1 and 5): ideas become plugins of the open solver with a release report; results appear first as ZIB-Reports (2012–2019; none since 2020).

<a id="heuristic-10"></a>

## Heuristic 10: State what each deduction certifies, and use it only there

### Full-text evidence (08 §5 A and §4 row 2, copied)

**A. New heuristic · State what each deduction certifies**

- **One line**: for every bound, fixing, row or cut a component derives, write down what it preserves (a prediction or a valid bound; every feasible point, at least one optimum, or only improving solutions; locally or globally) and under which termination condition, and use it only where that holds.
- **Cards**: a trial LP stopped at an iteration limit gives a predictive objective that need not be a valid bound, for example when final pivots would undo perturbation [D004 pp. 2, 4, 12]; propagated trial LPs give a bound at least as good only when solved to optimality [D003 TR p. 4; D004 p. 4]; the restricted master's value is kept apart from the certified full-master bound, and a node is pruned only once pricing certifies the dual: "This solution can have a better objective value than the optimal solution of the restricted LP, hence the node must not be pruned." [H001 pp. 53–54, 62–64]; a surviving branch's bound or row is valid locally for improving solutions [D005 pp. 6–8]; the dominance fixings and singleton stuffing guarantee at least one optimum, not every feasible point [D006 TR pp. 10–13; H009 pp. 10–11]; a relaxator's solution enters the enforcement loop only if the relaxator declares that it contains all LP rows [H006 pp. 14–15] (credited to Gally, Gamrath and Müller [H006 p. 74]). Team analogue: "It is important to emphasize that it only checks feasibility of a given solution, it cannot check optimality in general." [D012 p. 22; D002 p. 10].
- **Checks**: §4 row 2. Executable, recurrent 2010–2017, stated in his own texts; it fails exclusivity, hence a heuristic, not a method.
- **Steps**: (1) list the component's deductions; (2) tag each with its guarantee, its scope and the termination condition it needs; (3) apply globally only what holds globally, and keep estimates out of pruning; (4) test with a known optimum in a debug build (Hh3) [H002 pp. 18, 22].
- **Placement**: tenth heuristic. If the editor prefers to stay at nine, fold it into Hh3 as its *assert* part.

| Cluster (merged by meaning) | Works read in full or part | 1 Recurrence | 2 Say–do | 3 Executable, non-standard | 4 Exclusivity | Result |
|---|---|---|---|---|---|---|
| 2. Know what each deduction certifies (prediction or valid bound; all feasible points, one optimum or improving solutions; local or global; declared coverage) | D004, H001, D005, D006, H006, H009 (6; team analogues D002, D012) | ✅ 2010–2017 | ✅ stated in his sole-authored texts [H001 p. 64; D004 pp. 2, 4, 12] and practised | ✅ | ✗ correctness discipline that every solver developer needs | new heuristic (§5 A) |

### Added in T3.6

- **New** (08 §5 A; §4 row 2): executable, recurrent 2010–2017, stated in his own texts [H001 p. 64; D004 pp. 2, 4, 12]; it fails exclusivity, hence a heuristic, not a method. Placed as the tenth heuristic (the framework's band is 5–10), not folded into Hh3.
- In SKILL.md: the iteration-limited trial LP [D004 pp. 2, 4, 12]; the quotation of [H001 p. 64]; the dominance fixings [D006 TR pp. 10–13]; the test with a known optimum in a debug build (Hh3 [H002 pp. 18, 22]).
- **Not carried into SKILL.md** (in the 08 text above): the propagated trial LPs' guarantee only at optimality [D003 TR p. 4; D004 p. 4]; the local validity of a surviving branch's bound or row [D005 pp. 6–8]; singleton stuffing [H009 pp. 10–11]; the relaxator's declared coverage [H006 pp. 14–15] (credited to Gally, Gamrath and Müller [H006 p. 74]); the team analogue on solution checking [D012 p. 22; D002 p. 10].
- **Review fix (T3.6)** (usefulness review): the known-optimum test is qualified for reductions that keep only some optimum (dominance and other dual fixings): compare optimal values, or use a debug solution the reduction keeps, rather than require a given optimum to survive. This is this skill's inference from the guarantee of [D006 TR pp. 10–13], marked so in SKILL.md; no card states it.

### Before T3.6

None: the heuristic is new in this pass.

<a id="misreadings"></a>

## Common misreadings

### Full-text evidence (08 §2.7 and §3.2 item 12, copied)

- **Common Misreadings.** 1: SAP funded his ZIB position [H012 p. 3] and the cooperation began in 2010 [H009 p. 4]. 3: GCG needs a user-supplied structure [H001 pp. 34, 40; D001 p. 4]. 4: tree-size estimation and clairvoyant restarts are credited to Anderson, Le Bodic, Hendel and Pfetsch [H011 p. 40].

12. **Common Misreading 4.** Confirmed [H011 p. 40].

### Added in T3.6

- **Card ids** (08 §2.7, Common Misreadings; §3.2 item 12): 1: the cooperation began in 2010 [H009 p. 4] and funded his position [H012 p. 3]; presolve developed on supply-chain models first, then checked on MIPLIB sets [D006 TR pp. 3–4, 18–19]. 3: GCG needs a user-supplied structure [H001 pp. 34, 40; D001 p. 4]; specialised codes expected to win [D001 pp. 8, 11]. 4: confirmed [H011 p. 40].
- **Misreading 1**: *the first structure-based heuristics also came out of the SAP work (SC16 §9)* → *early structure-based heuristics are among the SCIP 2.1 changes of the SAP account* [H009 p. 20]; the card does not say *first*.
- **Misreading 2**: adds that the SCIP 8.0 report credits no code to him [H013 pp. 82–83] (08 §9).
- **Earlier keys → cards**: ZR 13-48 p. 16 = [D006 TR p. 18]; DIP10 p. 28 = [H001 p. 34]; ZR 20-10 p. 40 = [H011 p. 40].
- **Review fix (T3.6)**: Misreading 2 no longer says that only talk abstracts followed EJCO20: he is third of 16 authors of the MIPLIB 2017 paper [D012 pp. 1–2, 47] and on the bylines of the SCIP 8.0 report and its article [H013 pp. 82–83; D013 p. 1]; it now reads *last first-authored research paper* and *last sole-authored text*. Misreading 3 names the SEA 2010 paper with Lübbecke as the voice that expected tailor-made codes to win [D001 pp. 8, 11] (the Before block keyed it to the diploma thesis, DIP10 p. 1).
- **Claim audit (2026-12-06)**: Misreading 2 cites the page with the full author list for *third of 16 authors* [D012 pp. 1–2, 47]: pp. 1–2 give the shortened byline (third author) and the committee footnote, the 16 names are on p. 47; the Review fix bullet above follows.

### Before T3.6 (moved verbatim)

**Common Misreadings**

1. **Common picture (and the prior): the supply-chain work was a later transfer to industry.** The reverse: the SAP cooperation began in 2010 and paid for his position (PHD20 p. i); presolvers were developed on SAP instances first, then checked on MIPLIB sets (ZR 13-48 p. 16); the first structure-based heuristics also came out of the SAP work (SC16 §9).
2. **Common picture: an academic ZIB SCIP developer.** Since February 2020 he develops the closed commercial COPT (HP); his last research paper is EJCO20, followed only by four talk abstracts, eight MIPLIB 2017 solutions found with COPT 6.5 and committee seats; he is not an author of the SCIP 9.0 and 10.0 reports (arXiv:2402.17702, arXiv:2511.18580).
3. **Common picture (prior): GCG solves any MIP generically, without user input.** GCG 0.7 needed a user-supplied block structure (DIP10 p. 28), and he expected tailored codes to win (Inner Tensions 1); automatic detection came later from Lübbecke's group (Bergner et al. 2015, DOI 10.1007/s10107-014-0761-5).
4. **Common picture (team.json hint; Rothberg's hand-off): restarts are his topic.** The SCIP 7.0 report credits tree-size estimation and clairvoyant restarts to Anderson, Le Bodic, Hendel and Pfetsch (ZR 20-10 p. 40); his own restart code found is one 11-line change (2019, SCIP 6d5f7c2a6f).

<a id="anatomy-sbdp"></a>

## Anatomy: Strong branching with domain propagation (CPAIOR 2013; EJCO 2014; thesis chapter 3)

### Full-text evidence (08 §3.2 item 7, copied)

7. **Signature Work Anatomy, strong branching with propagation.** *Abandoned paths: a higher per-LP iteration limit inside hybrid branching (03 E5)*: in the full texts the cap was hit for 9.8 % of children with propagation against 4.9 % without, and raising it did not improve the hybrid rule [D004 p. 12; H012 pp. 81–82]; cite the cards. *Minimum evidence*: the shadow-call statistics are [D003 TR pp. 5–6; D004 p. 6], and the 47 % → 17 % prediction errors on aflow30a come from a rerun of that example with propagation, 87 → 81 nodes [D004 p. 6]; *32.8 % less time on hard instances in 2020 (p. 70)* stands: it is the sandbox comparison of full strong branching with and without propagation on that page (hard subset, 1,077.7 → 724.6 s, checked in the local text; the card does not record the time figures), whose card entry gives 25.2 % fewer raw and 14.4 % fewer fair nodes [H012 p. 78]; keep it with its setting, since the default hybrid rule gains less (below). *Reception: modest inside hybrid branching (p. 75)*: 4 % in 2014 [D004 pp. 12–13]; 5.8 % oneopt and 9.8 % hard in the thesis, 11 % in its conclusion [H012 pp. 82, 230].

### Added in T3.6

Rests now on the full texts (08 §3.2 item 7):
- **Origin**: [D004 p. 3; H012 p. 70] (PHD20 p. 62).
- **Key insight**: the card quotation of [D003 TR p. 4] (Method 6) and the by-products [D004 pp. 8, 12–13].
- **Minimum evidence**: the shadow-call statistics are [D003 TR pp. 5–6; D004 p. 6] (was ZR 12-46 p. 3). *32.8 % less time on hard instances in 2020 (p. 70)* is not on the card; the card's entry for that page gives 25.2 % fewer raw and 14.4 % fewer fair nodes [H012 p. 78], added beside it in the first pass, which dropped the time figure (restored in the review fix, below).
- **Abandoned paths**: now card-supported: the iteration cap was hit for 9.8 % of children with propagation against 4.9 % without, and raising it did not improve the hybrid rule [D004 p. 12; H012 pp. 81–82] (was 03 E5).
- **Reception**: default since SCIP 3.1 [D004 p. 14]; *modest inside hybrid branching (p. 75)* → 4 % in 2014 [D004 pp. 12–13], 5.8 % oneopt and 9.8 % hard in the thesis, 11 % in its conclusion [H012 pp. 82, 230]. The earlier *his re-analysis cut its decision share* is covered by [H012 p. 78].
- **Methods**: M4 added (the default decision).
- **Review fix (T3.6)** (all three reviews): the first pass listed *Strong-branching anatomy: no 32.8 % figure on the card; the hard-time gain is 9.8 % or 11 % [H012 pp. 82, 230].* as a correction and dropped the figure. The full text does not contradict it: on the page the card cites, the sandbox comparison of full strong branching with and without propagation gives the hard subset 1,077.7 → 724.6 s, a 32.8 % time reduction (PHD20 p. 70 = [H012 p. 78], read on the page; the card records only that page's node figures), while the 9.8 % and 11 % belong to the default hybrid rule [H012 pp. 82, 230]. The Minimum evidence row gives the figure with its setting again, and the Corrections line was removed. The row also separates the shadow-call cost from the aflow30a rerun (47 % → 17 % wrong predictions, 87 → 81 nodes [D004 p. 6]), which the first pass had put under the shadow calls.
- **Claim audit (2026-12-06)**: Minimum evidence counts runs, not models: each MMM instance in its original order and three random permutations of rows and columns, 672 runs, 401 solved by both versions [H012 pp. 77–78] (the thesis treats each permutation as an instance; SKILL.md defines MMM as 168 models); the 32.8 % on hard runs keeps its source key, PHD20 p. 70 = [H012 p. 78] (Table 3.2, hard row, 1,077.7 → 724.6 s), and now follows the card citation. Was: *sandbox with full strong branching: 32.8 % less time on hard instances (PHD20 p. 70), 25.2 % fewer raw and 14.4 % fewer fair nodes on the 401 all-solved instances [H012 p. 78]*.

### Before T3.6 (moved verbatim)

**Strong branching with domain propagation (CPAIOR 2013, DOI 10.1007/978-3-642-38171-3_25; EURO J. Comput. Optim. 2014, DOI 10.1007/s13675-014-0021-8; PHD20 ch. 3), sole author**

| Dimension | Content |
|---|---|
| Origin | On aflow30a, almost half of the nodes later beat the predicted bound (PHD20 p. 62) |
| Why then | *Inferred*: strong node propagation in SCIP 3.0; observed: branching a top-impact component (Achterberg and Wunderling, DOI 10.1007/978-3-642-38189-8_18) |
| Key insight | Run in strong branching the propagation the node will run anyway (p. 63) |
| Minimum evidence | Shadow-call statistics (ZR 12-46 p. 3); 32.8 % less time on hard instances in 2020 (p. 70) |
| Abandoned paths | A higher per-LP iteration limit inside hybrid branching (03 E5) |
| Reception | Default since SCIP 3.1; modest inside hybrid branching (p. 75); his re-analysis cut its decision share |
| Methods | M6, M5, M1 |

<a id="anatomy-fairnodes"></a>

## Anatomy: Measuring the Impact of Branching Rules (OR 2017; ZR 17-34; thesis chapter 2)

**2026-12-12 reading increment.** The same H012 card now includes the individual rows from Appendix B.1. The full strong count goes from 2 to 6 against 4 on neos-522351 and from 37 to 7,029 against 3,649 on neos-551991 [H012 pp. 267–268]. Our arithmetic check applies Lemma 2.1 to the 331 tuples with four plain integer fields among 459 printed tuples [H012 pp. 62–63, 265–269]. It excludes 128 with other formatting. The appendix introduction explains the shortened numbers [H012 p. 265]. Table 2.1 reports means computed separately, so combining those means cannot generally reproduce the mean of fair counts [H012 pp. 66–67]. This is EP14.

The survey describes how a child can lack a solved LP on entry, what the study used for node selection, and the distinction between ranking and deletion [H012 pp. 43–47]. The restrict-and-relax discussion identifies the need to recover the real search domain when an auxiliary fixing could cause a false cutoff [H012 p. 51]. EP15–16, the two queue scores and the small binary tests are our engineering inferences.


### Added in T3.6

Rests now on the full texts (08 §2, Method 1):
- **Origin**: the thought experiment [D009 TR pp. 3–4; H012 p. 60] (was PHD20 pp. 51–55).
- **Key insight**: the oracle, quoted from [D009 TR p. 5] ("It is based on the notion of a branching oracle, which, given the current LP solution, does nothing else than returning a variable to branch on."); Lemma 2.1 [H012 pp. 62–63]. The earlier *charge each side-effect the nodes needed to prove it (p. 222)* is the same point.
- **Minimum evidence**: [D009 TR p. 6] for 59 % and 84 % (the thesis gives the same on 153 instances [H012 p. 66]); the 30n20b8 reversal [D009 TR p. 8; H012 p. 266].
- **Abandoned paths**: scoring LPs are effort outside the recreated tree [H012 pp. 63–64] (was PHD20 pp. 55–56).
- **Reception**: the joint cloud study uses the measure, credited to Gamrath and Schubert [H010 pp. 16–17, 40]; the 7.0 report compares lookahead scores on fair nodes [H011 p. 21]; the machine-learning use stays *observed*.
- **Version note**: the report read is the July 2017 copy of ZR 17-34, 29 pages with its appendix; the 6-page proceedings paper and the revised report were not read (card key).

### Before T3.6 (moved verbatim)

**Measuring the Impact of Branching Rules for Mixed-Integer Programming (Operations Research Proceedings 2017, DOI 10.1007/978-3-319-89920-6_23; PHD20 ch. 2), with Schubert**

| Dimension | Content |
|---|---|
| Origin | The super-strong-branching thought experiment and a counting lemma (pp. 51–55) |
| Why then | *Inferred*: rules with side-effects were all compared with strong branching, whose counts include side-effects |
| Key insight | Charge each side-effect the nodes a side-effect-free oracle needs to prove it (p. 222) |
| Minimum evidence | Full strong branching against pseudocost: decisions 59 %, side-effects a further 84 % (p. 58) |
| Abandoned paths | Counting every strong-branching LP as a node (pp. 55–56) |
| Reception | Used in machine-learning branching work (observed; Method 1) |
| Methods | M1 |

<a id="anatomy-presolve"></a>

## Anatomy: Progress in presolving (MPC 2015; ZR 13-48) with the SAP paper (ZR 16-45)

### Full-text evidence (08 §3.2 item 10, copied)

10. **Signature Work Anatomy, presolving.** *First-authored team papers*: the presolve paper's five names stand in alphabetical order [H009 pp. 10, 22] and its text describes a joint implementation without a division of labour [D006 TR pp. 3–16]; write *team paper (alphabetical byline)*.

### Added in T3.6

Rests now on the full texts (08 §3.2 item 10):
- **Heading**: *first-authored team papers* → *team papers (alphabetical byline on the first)*: the five names stand in alphabetical order [H009 pp. 10, 22] and the text describes a joint implementation without a division of labour [D006 TR pp. 3–16].
- **Origin**: the SAP project [H009 p. 4]; Bixby and Rothberg's factor of ten as cited by the paper [D006 TR p. 4] (was ZR 13-48 p. 2).
- **Why then**: SCIP 1.2.0 as the first release of the partner benchmark [H009 p. 19] (was SC16 p. 17).
- **Key insight**: [D006 TR pp. 3–4, 18–19] (was SC16 p. 19).
- **Minimum evidence**: [D006 TR pp. 16, 18, 24]: basic against advanced presolve (the paper's three new techniques switched on together), shifted mean solve time 1,000.8 → 527.0 s on the 41 partner supply-chain models; 346.4 against 346.6 s on the 129 untouched MMM models; 299.4 → 235.9 s (21 %) on the 39 affected; restarts off (was ZR 13-48 pp. 14–16).
- **Abandoned paths**: [H009 pp. 16, 19–20]: probing reduced, one LP of more than five million variables and constraints missing its limit, long-step ratio testing with little aggregate benefit (was SC16 pp. 17–18).
- **Reception**: in SCIP 3.0 [H009 p. 20]; Gurobi's view stays *observed* (Method 2).
- **Methods**: M5 and M6 added (restarts off; conflicts reused for dominance fixings [D006 TR p. 13]).
- **Review fix (T3.6)**: long-step ratio testing left the Abandoned paths row: it is the project team's SoPlex work, and it shipped, with little aggregate gain on the partner set [H009 pp. 16, 20] (catalog WM8 keeps the low payoff); the reduced probing and the missed limit stay [H009 pp. 19–20].

### Before T3.6 (moved verbatim)

**Progress in presolving for mixed integer programming (Math. Program. Comput. 2015, DOI 10.1007/s12532-015-0083-5) with the SAP paper (DOI 10.4208/jcm.1905-m2019-0055), first-authored team papers**

| Dimension | Content |
|---|---|
| Origin | The SAP project (HP); root presolve worth about a factor of ten (Bixby and Rothberg, DOI 10.1007/s10479-006-0091-y; ZR 13-48 p. 2) |
| Why then | SCIP 1.2.0, released just before, as baseline (SC16 p. 17) |
| Key insight | Supply-chain structure that general presolvers exploit without supply-chain semantics (SC16 p. 19) |
| Minimum evidence | SAP time roughly halved; MMM's untouched instances unchanged, touched ones 21 % faster (ZR 13-48 pp. 14–16) |
| Abandoned paths | Probing reduced for SAP; one huge LP still missed its limit (SC16 pp. 17–18) |
| Reception | In SCIP 3.0; Gurobi found its own dominated-columns version marginal (Method 2) |
| Methods | M2 |

<a id="anatomy-lookahead"></a>

## Anatomy: Lookahead branching (thesis chapter 4; SCIP 6.0 and 7.0)

### Added in T3.6

Rests now on the full texts (08 §2, Method 3):
- **Origin**: [H012 pp. 85–89] for Glankwamdee and Linderoth's rule and Schubert's preliminary rule (was p. 78 and 04 E4).
- **Why then**: the count was extended to lookahead [H012 pp. 96–97].
- **Minimum evidence**: the full version's sandbox figures [H012 pp. 104–105] (was p. 222, 40 % fewer fair nodes).
- **Abandoned paths**: the candidate filter [H012 p. 114] (was p. 101, *a first filter*); the corrected student comparison [H012 p. 85] (was p. 77).
- **Reception**: the 7.0 figures, comparator left implicit [H011 p. 21]; the sceptical view of routine use in hybrid branching [H012 pp. 126–127] (the thesis sentence of p. 119 is not on a card and stays in the Before block); the credit sentence "The lookahead branching rule (Section 2.4) was added by CS and GG." [H008 p. 37] supports Hh9.
- **Not carried into SKILL.md**: the abbreviated variant's figures keyed PHD20 p. 118, kept in the Before block (the conclusion's figures, PHD20 p. 223, are carried since the review fix).
- **Review fix (T3.6)**: the filter is not an abandoned path as such: the thesis leaves it out of its preferred variant after it raised fair nodes 13.4 % [H012 pp. 114, 116], while the 7.0 report says a filtering mechanism was added to the rule [H011 p. 21]. Reception adds the thesis's comparator and the pseudocost result, 21 % smaller trees at 19 % more time against full strong branching, and with pseudocosts more than 13 % less time and 4 % smaller trees (PHD20 p. 223 = [H012 p. 231], read on the page), and drops *comparator left implicit*, since the thesis names it. Cross-review: each figure now names its subset as the card gives it, trees on all-solved instances and time on oneopt (20.8 %, 18.8 %, 13.6 % and 3.9 % [H012 pp. 123–124]).
- **Claim audit (2026-12-06)**: Reception names what the 7.0 figures measure, *abbreviated lookahead on MMMC* [H011 p. 21] (the plugin's default setting), since Minimum evidence reports the full version; *non-default* cites the thesis's list of the three methods default in SCIP 7.0 [H012 p. 231]. Abandoned paths: the student status behind *the student's comparison* cites [04 E4](04-mentorship.md); the card names Schubert only as a collaborator.

### Before T3.6 (moved verbatim)

**Lookahead branching (PHD20 ch. 4; SCIP 6.0 and 7.0), with Schubert**

| Dimension | Content |
|---|---|
| Origin | Glankwamdee and Linderoth's lookahead (DOI 10.1287/ics.2011.0010; p. 78) and Schubert's 2017 master's thesis ([04 E4](04-mentorship.md)) |
| Why then | *Inferred*: fair nodes could separate lookahead's decisions from its side-effects (p. 78) |
| Key insight | Deeper looks decide better; only a cut-down version is affordable |
| Minimum evidence | Full version 40 % fewer fair nodes than full strong branching, at prohibitive cost (p. 222) |
| Abandoned paths | The full rule; a first filter (p. 101); the student's comparison, corrected (p. 77) |
| Reception | Pseudocost variant over 13 % faster than full strong branching (p. 223); non-default; "We are skeptical about that" for hybrid use (p. 119) |
| Methods | M3, M1, M4, Hh9 |

<a id="anatomy-gcg"></a>

## Anatomy: Generic Branch-Cut-and-Price (diploma thesis, 2010) with SEA 2010 *(new)*

### Added in T3.6

**New anatomy** (the original design of GCG, named in team.json's hint; D001 read in full, H001 at chapter level):
- **Origin**: problem-specific branch-and-price rebuilt for each class; Lübbecke and Pfetsch steered the topic, Lübbecke supervised, Achterberg gave implementation hints [H001 pp. 5, 7–8].
- **Why then**: generic decomposition codes (DIP, BaPCod, G12) were emerging [H001 pp. 13–14]; how much of the machinery can live inside a maintained solver and inherit its improvements [D001 pp. 1–2].
- **Key insight**: the two synchronised SCIP instances, quoted from [D001 p. 4]; the pricing-solver interface he added [H001 p. 54].
- **Minimum evidence**: root Farkas and reduced-cost pricing timed apart from unrelated work, then selected variants on the full tree [H001 pp. 66, 71, 115–123]; the complete-set comparison with default SCIP: 33 of 39 coloring instances against 12, 56 of 70 RAP instances against 5 [H001 pp. 127, 129]; all 540 bin-packing instances [H001 p. 127].
- **Abandoned paths**: strong branching omitted because master solves are costly, dynamic disaggregation omitted [H001 pp. 93–94]; the reused separators found no cuts on the four classes [H001 pp. 110–111].
- **Reception**: a user-supplied structure is needed and profitable detection is left open [H001 pp. 34, 134]; specialised implementations expected to win [D001 pp. 8, 11]; by SCIP 4.0 the GCG work in the release is credited to Lübbecke, Puchert and Witt [H006 p. 74]; automatic detection came later from Lübbecke's group (Bergner et al. 2015; observed, Common Misreadings 3).
- **Methods**: Hh4 (generic core with pluggable specialists), M5 (root, then tree), M6 (SCIP's propagation reused [H001 pp. 92–95]), M4 (a default change for the next release [H001 p. 116]).
- **Review fix (T3.6)**: the table left SKILL.md for this ledger: decomposition is milp-team's field (team.json) and Activation Rules hand it off, while his in-scope default start-heuristic line had no anatomy (usefulness review). SKILL.md keeps a one-line pointer here, and the [fix-and-propagate anatomy](#anatomy-fixprop) takes its place. The table as it stood in SKILL.md:

**Generic Branch-Cut-and-Price (diploma thesis, TU Berlin 2010) with SEA 2010 (DOI 10.1007/978-3-642-13193-6_21), the latter with Lübbecke (new in the first pass)**

| Dimension | Content |
|---|---|
| Origin | Branch-and-price codes rebuilt for each model class; Lübbecke and Pfetsch steered the topic [H001 pp. 5, 7–8] |
| Why then | Generic decomposition codes were emerging (DIP, BaPCod, G12) [H001 pp. 13–14]; SCIP offered a maintained host to inherit from [D001 pp. 1–2] |
| Key insight | "We maintain two SCIP instances, one for the original, one for the extended" [D001 p. 4]; pricing solvers behind one interface [H001 p. 54] |
| Minimum evidence | Root pricing timed apart, then the full tree [H001 pp. 66, 71, 115–123]; against default SCIP, 33 of 39 coloring and 56 of 70 RAP instances solved against 12 and 5 [H001 pp. 127, 129] |
| Abandoned paths | Strong branching and dynamic disaggregation left out; the reused separators found no cuts on the four classes [H001 pp. 93–94, 110–111] |
| Reception | User-supplied structure, detection left open [H001 pp. 34, 134]; specialised codes expected to win [D001 pp. 8, 11]; by SCIP 4.0 GCG is credited to Lübbecke, Puchert and Witt [H006 p. 74] |
| Methods | Hh4, M5, M6, M4 |

### Before T3.6

None: the anatomy is new in this pass.

<a id="anatomy-multiaggr"></a>

## Anatomy: Branching on Multi-aggregated Variables (CPAIOR 2015; thesis chapter 6) *(new)*

### Added in T3.6

**New anatomy** (D005 read in full; thesis chapter 6 at chapter level):
- **Origin**: presolve's multi-aggregation removes branchable original decisions (high-level variables in the thesis's words [H012 p. 177]) while general disjunctions are hard to select [D005 pp. 1–4, 6]; Melchiori's preliminary version in her master's thesis [H012 p. 177].
- **Why then**: the paper cites his propagation work in strong branching among the variable-branching advances [D005 pp. 2–4, 14–15]; the substitutions were already stored by presolve [D005 pp. 5–6].
- **Key insight**: the stored integer affine substitutions as split candidates, scored with the existing product score, ties kept by the ordinary candidate: "Note that possible ties are broken in favor of candidate variables, since those are evaluated first and we are looking for strict improvements." [D005 p. 8]; Algorithm 1 [D005 pp. 6–8].
- **Minimum evidence**: scheduling under defaults, against the full strong branching the rule extends (no run against the default hybrid rule) [D005 pp. 8–9], 126 → 135 of 263 solved, 17 % less time and 37 % fewer nodes on 122 common solves; multi-aggregations 39 % of the choices, the first at the root in 85 % [D005 p. 11]; thesis: 211 against 200 runs and 12.9 % oneopt time [H012 pp. 192, 194].
- **Abandoned paths**: broad use, deferred until propagation and conflict analysis handle general disjunctions [D005 p. 13]: 26 % more time and 6 % more nodes on 49 common general solves [D005 p. 12], in a section of its own with likely causes [D005 pp. 12–13].
- **Reception**: in SCIP since 3.2 for the classes where it pays [H005 p. 10; H012 p. 194]; preconditions for broader use: cheap detection of useful substitutions, propagation and conflict support for general disjunctions, cheaper LP row updates [H012 p. 194].
- **Credit**: joint with Melchiori, Berthold, Gleixner and Salvagnin [D005 p. 1; H012 p. 177]; the 3.2 report credits the rule's code to him [H005 p. 26].
- **Review fix (T3.6)**: *Why then* is marked inferred and rests on the paper's own reasons, the stored substitutions [D005 pp. 5–6] and a candidate list linear in the model size where general disjunctions are costly to select [D005 pp. 3–4]; the first pass wrote that the paper *places it after his propagation work*, but the paper only lists that article among other branching criteria [D005 p. 3].
- **Claim audit (2026-12-06)**: Origin: *high-level decisions* → *original decisions* [D005 pp. 1–4, 6]: multi-aggregation restricts variable-based branching (p. 1), and branching on the aggregated variables mimics branching on decision variables of the original model (p. 3); the general word high-level is the thesis's, for redundant variables removed during presolving [H012 p. 177], and for the word budget it stays here, not in the SKILL.md row. Abandoned paths: broad use is deferred, not dropped: before the general-MIP potential can be used, propagation, conflict analysis and similar components must handle general disjunctions efficiently, while the rule goes into the next release for the classes where it pays [D005 p. 13]; the later status is the Reception row's [H005 p. 10; H012 p. 194].
- **Playbook cross-review (2026-12-06)**: Abandoned paths: *general MIPs* → *general MIPs with multi-aggregations*, cited [D005 pp. 10, 12–13]: the general test sets kept only instances on which presolve multi-aggregated and that were not solved in presolve or at the root without branching (p. 10), so the 26 % loss falls where the rule had candidates (the playbook's multi-aggregation entry, cross-review fix 14).

### Before T3.6

None: the anatomy is new in this pass.

<a id="anatomy-fixprop"></a>

## Anatomy: Structure-driven fix-and-propagate heuristics (SBPH15; MPC 2019; thesis chapter 7) *(new)*

### Added in the review fix (T3.6)

**New anatomy** (usefulness review: his in-scope default start-heuristic line had none; H004 and D010 read in full, thesis chapter 7 at chapter level), built only from statements this ledger, 08 and the catalog already carry:
- **Origin**: early incumbents let branch-and-bound prune, yet a generic interface gives the solver little application structure [H004 TR pp. 4–5]; early structure-based heuristics are among the SCIP 2.1 changes of the SAP account [H009 p. 20] (Common Misreading 1).
- **Why then** (*inferred*): the clique table and the variable-bound graph were already kept for presolve and propagation [H004 TR p. 6].
- **Key insight**: "Thereby, fixings are determined based on the predicted impact they have on the subsequent domain propagation." [H004] (abstract); the clique table, the variable-bound graph and the locks choose order and direction [D010 pp. 5–6, 16–17, 21] (08 §2, Method 6; catalog DM5).
- **Minimum evidence**: all three heuristics on against all off (SCIP 4.0, otherwise default; MMMC, six seeds), on the 874 hard of 2,967 instance–seed pairs: 21.2 % less time to the first solution, 13.8 % lower primal integral and 8.3 % less time [D010 pp. 11, 24–27]; a separate rerun without their conflict generation lost about one third of the solving-time gain, on an instance set the paper does not name [D010 p. 27] (08 §2, Methods 1 and 4).
- **Abandoned paths**: the conservative, objective-free variable-bound variant, last on every criterion but the number of solutions, left out of the default [D010 p. 20] (08 §2, Method 4).
- **Reception**: the updated versions of all three default from SCIP 5.0 [D010 p. 27] (08 §3.2 item 6); for the 5.0 rework of the clique and variable-bound heuristics, mean time unchanged, four more solves and 11 % less time to the first solution [H007 p. 22]; one of the three thesis methods default in 7.0 [H012 p. 231]; credited to him: the bound, clique and variable-bound heuristics in 3.2 [H005 p. 26], Locks in 4.0 [H006 p. 74] and the clique and variable-bound rework in 5.0 [H007 pp. 22, 37] (08 §9).
- **Credit**: joint with Berthold, Heinz and Winkler [H004 TR p. 3; H012 p. 195].
- **Methods**: M6 (stored structures), M5 (root-only runs before default runs; the side channel priced), M4 (a default on primal measures), Hh2 (the cheaper heuristics first [D010 p. 25]).
- **Claim audit (2026-12-06)**: Why then: *presolve and propagation already kept* → *presolve already kept* [H004 TR pp. 4, 6]: global structures are detected in presolving and stored for later use (p. 4); cliques and variable bounds found in presolving, among others by probing, are stored in the clique table and the variable-bound graph (p. 6); cuts and propagation use them (pp. 5–6) but do not keep them. The wording above, *kept for presolve and propagation*, states their use and stays. Minimum evidence: *subset* → *instance set* (here and above), since p. 27 does not say which instances the extra run used; the thesis repeats the sentence without a set [H012 p. 228].

### Before T3.6

None: the anatomy is new in the review fix.

<a id="anti-patterns"></a>

## Research anti-patterns

### Added in T3.6

- **Card ids per row**: 1 [H012 p. 60]; 2 [D009 TR p. 4]; 3 the thesis key kept, plus the 3.2 and 4.0 reports calling their 87-instance charts rough [H005 p. 24; H006 p. 70] (08 §3.2 item 8); 4 [H001 p. 41]; 6 [H012 pp. 85, 129–130]; 7 [H012 p. 194]; 8 [H009 p. 18]; 9 about 1 % of the effect [D004 pp. 10, 13] (was PHD20 pp. 67, 71). Row 5 keeps its keys.
- **New rows** (08 §5 B and §5 A): 10, presolvers compared with restarts on and isolated variants sharing incumbents [D006 TR p. 16; D010 p. 18]; 11, pruning on an estimate (an iteration-limited trial LP; a restricted-master value) [D004 pp. 2, 4; H001 p. 64].
- **Review fix (T3.6)**: the column *His reason (source)* became *Reason (source)*: rows 8 and 10 rest on team or joint texts [H009 p. 18; D006 TR p. 16; D010 p. 18].

### Before T3.6 (moved verbatim)

**Research Anti-patterns**

| Anti-pattern | His reason (source) | Alternative |
|---|---|---|
| Raw tree size as proof of better branching | Side-effects shrink trees without better decisions (PHD20 p. 52) | M1 |
| Node comparisons across time-outs | Not comparable (p. 49) | M1 step 1 |
| One small benchmark as the evidence | 87 instances "usually considered too small" (p. 46) | Hh1 |
| Final comparison on the tuning set | DIP10 p. 35 | Hh5 |
| PAR10 or multi-version profiles without their bias | p. 48; Gould and Scott 2016 | Hh1 |
| A reference with a weaker scoring method or buggy code | pp. 77, 122 | M1 step 5 |
| A structure-specific default without cheap detection | p. 186 | M4 |
| Absolute feasibility tolerances on badly scaled rows | SC16 p. 16 | Hh6 |
| Engineering tricks sold as ideas | p. 67; measured share p. 71 | M1 step 4 |

<a id="trajectory"></a>

## Research trajectory

### Full-text evidence (08 §8 and §3.2 item 13, copied)

**8. Trajectory as seen in the full texts**

| Period | Works (full or partial) | Topics | Representative texts |
|---|---|---|---|
| 2010–14 | 7 (7) | GCG in the diploma and at SEA 2010; MIPLIB 2010; the SCIP suite tutorial; strong branching with propagation; SCIP-Jack's first report | D001, H001, D002, H002, D003, D004, H003 |
| 2015–19 | 13 (13) | multi-aggregated branching; presolve from SAP models (report 2013); reoptimization; structure-based start heuristics; the 3.2–6.0 release reports; SCIP-Jack; fair nodes; the SAP account (report 2016); degeneracy in branching (report 2019) | D005, D006, D007, H004, H005, D008, H006, H007, D009, H008, D010, H009, H010 |
| 2020–24 | 6 (6) | degeneracy (journal); the 7.0 report; the doctoral thesis; MIPLIB 2017; the 8.0 report and article | D011, H011, H012, D012, H013, D013 |

- **Turns.** (1) 2010: from decomposition to the general solver. GCG runs on SCIP with a user-supplied structure, and specialised codes are expected to win [D001 pp. 4, 8, 11; H001 pp. 34, 134]; by 4.0 the GCG work in the release is credited to Lübbecke, Puchert and Witt [H006 p. 74]. (2) 2010–16: the SAP cooperation sets problems and measures [H009 pp. 4, 8, 19; D006 TR pp. 3–4, 16; H012 p. 3]. (3) 2012–20: branching predictions and how to measure them: propagation in strong branching (2012), multi-aggregations (2015), fair nodes (2017), lookahead (2018), degeneracy (2019) [D003 TR p. 4; D005 pp. 5–8; D009 TR pp. 3–7; H008 pp. 16–17; H010 pp. 3–6]. (4) 2016–20: release engineering with a credited share in every release, ending with the 7.0 report on which he is listed first and whose release I²DAMO hired him to manage [H011 p. 1; H012 p. 3]. (5) After 2020: co-authorships only, with no code credit in 8.0 [D012 pp. 1–2, 8; H013 pp. 82–83]; the COPT years have no card.
- **Constant across the periods.** Two stages, the component's own task first and the default solver second, from 2010 to 2020 [H001 pp. 64–76, 115–123; D004 pp. 5–13; D010 pp. 11, 24–27; H010 pp. 16, 32; H012 p. 230]; information the solver already holds put to new use [H001 pp. 92–95; D004 pp. 3–8; D005 pp. 5–8; D010 pp. 5–6; H011 pp. 17–18]; losses and scope printed [D001 p. 11; D005 p. 13; H008 p. 21; H012 p. 194].
- **What changed.** Replications: none stated in his 2012 report and the co-signed 2013 and 2015 reports, permutations in the 2014 article, seeds from 2017 on [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23; H004 TR pp. 11–14; D004 p. 9; H006 p. 14; D010 p. 25; H010 p. 32]; side-effects: raw nodes in 2012–14, fair nodes from 2017, applied back to the 2014 method in 2020 [D003 TR pp. 6–7; D009 TR pp. 1, 3–7; D004 p. 1; H012 pp. 69, 78]; the measure: the partner's best primal bound at its limit in the SAP work [H009 p. 19] against solved counts and time over seeds in the thesis [H012 pp. 55–56].
- **Topics he has no method on.** Cuts, conflict analysis, symmetry, restarts and parallel search: the release reports credit those sections to other authors [H011 pp. 22–26, 39–40; H013 pp. 16, 82–83; H007 pp. 13–21, 37; H006 pp. 40–42, 74]; in the studies he wrote or co-wrote they appear as settings or side channels: restarts off [D006 TR p. 16], the root kept for its restart-triggering bound changes [H011 p. 18], conflicts from the start heuristics priced by a rerun [D010 p. 27], a massively parallel niche proposed without an experiment [D004 pp. 13–14]; cuts also appear as integration code of his, with no cut family of his own: the GCG separator of his diploma thesis maps the master solution to the original space, calls SCIP's existing separators on it and moves their cuts into the master, keeping both forms so the cut duals reach pricing (no cuts found on his four test classes) [H001 pp. 109–111], and the 3.2 report credits him with the extended probing mode, in which cuts can be separated during probing and applied to the probing LP [H005 pp. 16, 26].

13. **Research Trajectory.** Add: MIPLIB 2010 as his first PhD project at ZIB [H012 p. 3]; I²DAMO hired him to manage the 7.0 release, which also gave him months to finish the thesis [H012 p. 3]; first-listed author of the 7.0 report [H011 p. 1]; MIPLIB 2017 committee member, 76 instances from his submissions after cleanup [D012 pp. 2, 8]; no code credit in the 8.0 report [H013 pp. 82–83].

### Added in T3.6

- **Rows** now cite the cards (08 §8 and §3.2 item 13): MIPLIB 2010 as his first PhD project [H012 p. 3]; first-listed on the 3.2 report with its code credits [H005 p. 26]; code credits in 4.0–7.0 [H006 p. 74; H007 p. 37; H008 p. 37; H011 p. 40]; MIPLIB 2017 committee member, 76 instances from his submissions after cleanup [D012 pp. 2, 8]; I²DAMO hired him to manage the 7.0 release, which also gave him months to finish the thesis [H012 p. 3]; first-listed on the 7.0 report [H011 p. 1]; no code credit in 8.0 [H013 pp. 82–83].
- **A two-line summary** under the table: the constant (two stages, the component's own task first [H001 pp. 64–76; H012 p. 230]) and what changed (seeds from 2017; fair nodes from 2017, applied back to 2014 [H012 p. 78]); the claim audit cites the dates (below).
- **Latest**: unchanged; no card covers 2025–26.
- **Review fix (T3.6)**: the 7.0 code-credit page [H011 p. 40] joins the 2016–2020 row; *76 instances submitted* became *76 instances from his submissions after cleanup*, as Table 1 counts them [D012 p. 8]; How to Use and the Honest Boundary now point to the per-release code credits of [Academic lineage](#lineage).
- **Claim audit (2026-12-06)**: the 2010–2013 row cites each item where it is held: MIPLIB 2010 as his first PhD project [H012 p. 3]; strong branching with propagation [D003 TR pp. 1, 4] (ZIB-Report 12-46, December 2012); presolve from SAP models [D006 TR pp. 1, 3–4; H009 p. 10] (ZIB-Report 13-48, August 2013; the techniques tied to SAP's SNP models). Its Trigger cell says what [H009 p. 4] holds, the cooperation begun in 2010. 2014–2016: the 3.2 code credits stay on [H005 p. 26]; his first place on that byline moves to [H005 p. 1] (works.json agrees). 2019–2020: the start at I²DAMO in October 2019 is the homepage's (HP), as in How to Use; [H012 p. 3] gives no date. The summary line cites its dates: seeds from 2017 [H006 p. 14] (the 4.0 report, ZIB-Report 17-12: five seeds for the propagation changes credited to him and Müller), fair nodes from 2017 [D009 TR pp. 1, 5] (ZIB-Report 17-34, July 2017), his 2014 method [D004 p. 1], applied back [H012 p. 78]; [D010 p. 25] (six seeds) does not date seeds to 2017, since the file read is the March 2019 revision of ZR 17-56. 08 §8 and its copy above carry the same citations now. Re-audit (2026-12-06): the row's start year is the homepage's, *At ZIB from 2010 (HP), SAP-funded*, since [H012 p. 3] gives the funding and MIPLIB 2010 without a year (a first wording, *SAP-funded at ZIB from 2010 (HP)*, let the homepage key cover the funding, which the homepage does not state; the check after the fix caught it) (its end is dated in the same cell by the 2012 and 2013 reports [D003 TR p. 1; D006 TR p. 1]); both brackets are split, *presolve [D006 TR pp. 1, 3–4] from SAP models [H009 p. 10]* (D006 speaks of supply-chain instances, not of SAP; H009 p. 10 opens the project's presolving section and refers to the 2015 paper for details) and *The SAP cooperation [H012 p. 3], begun in 2010 [H009 p. 4]*; the seeds cite [H006 pp. 14, 16–17]: p. 14 has the five seeds, pp. 16–17 the randomization parameters new in 4.0 (earlier versions offered no easy way to change the solver's random behaviour). 08 §8 keeps [H006 p. 14] inside its longer list, whose earlier cards state no seeds.

### Before T3.6 (moved verbatim)

**Research Trajectory**

| Period | Direction | Trigger | Representative work |
|---|---|---|---|
| 2006–2010 | The first GCG | Lübbecke and Pfetsch steered the topic (DIP10 p. iii) | DIP10; SEA10 |
| 2010–2013 | SAP-funded at ZIB: MIPLIB 2010, strong branching with propagation, presolve from SAP models | The SAP cooperation (PHD20 p. i) | CPAIOR 2013; EJCO14; MPC 2015 |
| 2014–2016 | Structure-based heuristics, multi-aggregated branching, SCIP 3.2 report | SAP heuristics; project commitments | SBPH15; CPAIOR 2015; SC16 |
| 2016–2020 | Measuring and predicting branching: fair nodes, lookahead, degeneracy; MIPLIB 2017 | Side-effects in branching comparisons | OR 2017; MPC 2019; EJCO20; PHD20 |
| 2019–2020 | Head of SCIP 7.0 development at I²DAMO; defence | Thesis unfinished (p. i) | SCIP70 |
| 2020– | COPT: talks on COPT and its presolve; eight MIPLIB 2017 solutions with COPT 6.5 (2023) | Not stated | OR21, EURO22, ICIAM23, MIP24 |

**Latest**

- 2025-12-05 to 2026-12-05: organizing committee of the MIP Workshop 2026 Land-Doig competition on GPU-accelerated primal heuristics (listed as COPT); no paper, preprint or talk of his found.

<a id="lineage"></a>

## Academic lineage

### Full-text evidence (08 §9 and §2.7, copied)

**9. Collaboration pattern**

| Period | Coauthors (cards) | His position |
|---|---|---|
| 2010 | Lübbecke (D001); acknowledgments: Lübbecke and Pfetsch steering the topic, Lübbecke supervising, Achterberg's implementation hints [H001 p. 5] | sole author of the diploma thesis; two-author paper |
| 2011–14 | the MIPLIB 2010 team of sixteen (D002); Berthold, Gleixner, Heinz, Koch, Shinano (H002); Koch, Rehfeldt, Shinano (H003) | sole author of the strong-branching line (D003, D004); team member elsewhere |
| 2015–19 | Berthold in four small-team works (D005, H004, D010, H010); Koch in three (D006, D008, H009); Salvagnin (D005, H010); Heinz and Winkler (H004, D010); Gleixner (D005, H009); Miltenberger, Martin and Weninger (D006, H009); Melchiori (D005); Hiller and Witzig (D007); Maher, Rehfeldt, Shinano (D008); Schubert (D009); SAP's Kniasew and Schlögel (H009); 20–24 coauthors on each of the 3.2–6.0 reports | lines of his own with stable partners; a code-credited share in each release |
| 2020–23 | Berthold and Salvagnin (D011); the thesis chapters with Schubert, Berthold, Salvagnin, Gleixner, Melchiori, Heinz and Winkler [H012 pp. 53, 85, 129–130, 177, 195]; the 7.0 report with 27 coauthors [H011 p. 1]; the MIPLIB 2017 committee (third author of 16) [D012 pp. 1–2, 47]; the 8.0 report and article with 34 coauthors each | first-listed author of 7.0; then co-authorships without a code share |

Frequencies over the 17 small-team works and theses (release reports and libraries left out): Berthold 6, Koch 5, Gleixner 3, Heinz 3, Shinano 3, Salvagnin 3, Rehfeldt 2, Martin 2, Miltenberger 2, Weninger 2, Winkler 2, and one work each with Lübbecke, Melchiori, Hiller, Witzig, Maher, Schubert, Kniasew and Schlögel (coauthor lists on the cards).

**Code credits by release.**
- 3.2: presolving levels; the bound, clique and variable-bound heuristics; multi-aggregated branching; probing extensions; permutation of the original problem; buffer management with Hendel and Pfetsch; a contributor to SCIP-Jack [H005 p. 26].
- 4.0: variable-bound cycle detection; the extension for independent components; presolve levels and stuffing; Locks; the propagation loop with Müller; relaxation enforcement with Gally and Müller [H006 p. 74].
- 5.0: the clique-table presolve analysis; the rework of the clique and variable-bound pre-root heuristics [H007 p. 37].
- 6.0: lookahead branching with Schubert; the SoPlex aggregation presolver with Miltenberger [H008 p. 37].
- 7.0: the implementation of degeneracy-aware hybrid branching, whose method is Berthold, Gamrath and Salvagnin's, and the lookahead update [H011 pp. 18, 40].
- 8.0: none [H013 pp. 82–83].

The pattern: a sole-authored start (GCG, then strong branching), stable small teams around Berthold (heuristics, branching, degeneracy) and around Koch and the SAP project (presolve, the partner account), one student collaboration that produced the measure and lookahead, release reports whose credit sections separate his code from the team's, and after 2020 co-authorship of team works only.

- **Academic Lineage.** Lübbecke and Marc Pfetsch steered the diploma topic, Lübbecke supervised, Tobias Achterberg gave implementation hints [H001 p. 5].

### Added in T3.6

- **Card ids**: Lübbecke and Pfetsch steering the diploma topic, Lübbecke supervising, Achterberg's implementation hints [H001 p. 5] (08 §2.7, Academic Lineage).
- **Collaborators** with the frequencies of 08 §9 over the 17 small-team works and theses: Berthold 6, Koch 5, Gleixner 3, Heinz 3, Shinano 3, Salvagnin 3; then Winkler, Miltenberger, Weninger and Martin (2 each). Rehfeldt (2, the SCIP-Jack line [H003; D008]) was left out in the first pass and added in the review fix, since Shinano's three include the same line.
- **Claim audit (2026-12-06)**: [H001 p. 5] now covers only what the diploma thesis's acknowledgements hold (Lübbecke and Pfetsch steered the topic; Achterberg's implementation hints); TU Berlin 2010, under Lübbecke, with Grötschel cite [04 C1](04-mentorship.md), which gives the title page and the homepage as their sources; the doctorate's referees and supervisors cite the thesis's title page and p. i (PHD20; read on the page, not on the card). For the word budget *per the title page* left the sentence, since 04 C1 names it. Was: *Lübbecke and Pfetsch steered the diploma topic (TU Berlin 2010, under Lübbecke per the title page), with Grötschel → doctorate under Grötschel, then Koch (referees Koch and Salvagnin) → apprenticeship in the code: Achterberg's implementation hints [H001 p. 5]*. 08 §9 and its copy above give the MIPLIB 2017 author list's page too [D012 pp. 1–2, 47].

### Before T3.6 (moved verbatim)

**Academic Lineage**

Lübbecke and Pfetsch steered the diploma topic (TU Berlin 2010, under Lübbecke per the title page), with Grötschel → doctorate under Grötschel, then Koch (referees Koch and Salvagnin) → apprenticeship in the code: Achterberg's implementation hints (DIP10 p. iii); Berthold, Jarck, Heinz and Winkler introduced him to SCIP (PHD20 p. i) → long-term collaborators Salvagnin, Berthold, Heinz, Winkler, Koch, Gleixner, Miltenberger, Weninger, Martin → downstream: Christoph Schubert (master's, day to day; Koch formal supervisor); Anna Melchiori's prototype integrated; no doctoral students; GCG handed to Lübbecke's Aachen group (2011–2014). Full map: [04 mentorship](04-mentorship.md).

<a id="inner-tensions"></a>

## Inner tensions

### Full-text evidence (08 §2.7 and §3.2 item 8, copied)

- **Inner Tensions.** 1 (generic against tailored): specialised codes expected to win [D001 pp. 8, 11] and a specialised pricer plugged into the generic interface [H001 p. 124]. 3 (protocol against reports): §3.2 item 8.

8. **Inner Tension 3.** *An 87-instance set called too small (PHD20 p. 46) against the SCIP 3.2 report's progress on those 87*: the 3.2 report itself calls its 87-instance chart a rough performance picture [H005 p. 24], the 4.0 report a rough indication from limited benchmarks [H006 p. 70], and from 5.0 on the release reports use larger base sets with five seeds: 417 and 425 screened models for 5.0 and 6.0, 514 selected by the MIPLIB 2017 method for 7.0 [H007 pp. 6–7; H008 pp. 11–12; H011 p. 4]. *Seeds as a rule against single runs in 2013, permutations added after review (03 E5)*: no replications stated in his 2012 report and the co-signed 2013 and 2015 reports [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23; H004 TR pp. 11–14] and three permutations in the 2014 article [D004 p. 9]; *after review* is not on the cards. Change: the tension narrows to the 2012–15 reports he wrote or co-signed.

### Added in T3.6

- **Tension 1**: card ids [D001 pp. 8, 11; H001 p. 124; H009 pp. 20–21] (08 §2.7, Inner Tensions).
- **Tension 2**: *time to optimality for research (p. 47)* → *solved counts and time over seeds for research* [H012 pp. 55–56] (08 §8, What changed); the partner's measure [H009 p. 19].
- **Tension 3 narrowed** (08 §3.2 item 8): no replications stated in his 2012 report and the co-signed 2013 and 2015 reports (wording corrected in the review fix) and three permutations in the 2014 article; *permutations added after review* is not on the cards and is dropped from SKILL.md (kept in the Before block); the 87-instance part narrows, because the 3.2 and 4.0 reports call their charts rough [H005 p. 24; H006 p. 70] and the 5.0–7.0 reports use 417 and 425 screened models and a 514-model base set, with five seeds [H007 pp. 6–7; H008 pp. 11–12; H011 p. 4]; the 7.0 ratio now cites [H011 p. 6].
- **Tension 4**: the thesis's two-word quotation of p. i is not on a card; SKILL.md paraphrases it (the acknowledgements tease colleagues who moved to vendors); the quotation stays in the Before block.
- **Review fix (T3.6)**: the tension is now *against the reports he wrote or co-signed*: the cards say that the 2012, 2013 and 2015 reports do not specify replications, which the first pass wrote as *single runs* (an inference from silence), and only the 2012 report is sole-authored; the 2015 report is cited [H004 TR pp. 11–14] (it was uncited in SKILL.md); the 7.0 ratio is the team report's [H011 p. 6]; the 5.0–7.0 sets are given apart (417 and 425 screened, 514 selected by the MIPLIB 2017 method [H007 pp. 6–7; H008 pp. 11–12; H011 p. 4]). Inner Tension 3 is the one place in SKILL.md that carries the fact; the warning sign points to it.

### Before T3.6 (moved verbatim)

**Inner Tensions**

1. **Generic against tailored**: tailored codes will win (DIP10 p. 1; SEA10 p. 8) against features better exploited inside the general solver (SC16 p. 19); methods not tied to specific models beside SAP-specific settings (SC16 p. 18).
2. **What success means**: time to optimality for research (PHD20 p. 47) against best primal bound within customer limits for SAP (SC16 pp. 16–17).
3. **Stated protocol against his own reports**: speedup as reduction (p. 48) against the 7.0 report's ratio (14 % = 901.1/793.1); 87 instances "too small" (p. 46) against the SCIP 3.2 report's progress on those 87 (ZR 15-60 p. 24); seeds as a rule against single runs in 2013, permutations added after review (03 E5).
4. **Open science and a closed product**: twelve years of open code against no paper since 2020; he called colleagues' move to vendors the "dark side" (p. i) just as he began on COPT (tone, not fact).

<a id="mentor-voice"></a>

## Mentor Voice

### Full-text evidence (08 §2.7, copied)

- **Mentor Voice.** Plain statements of his own share [H001 p. 54]; acknowledgments that thank SAP for funding and record that I²DAMO hired him to manage the 7.0 release [H012 p. 3].

### Added in T3.6

- Quotations now from cards: "We see our results for general MIPs as an important negative result" [D005 p. 13]; "The concept of pricing solvers was added to the project by the author of this thesis." [H001 p. 54] (08 §2.7, Mentor Voice); thanks to SAP for funding his position [H012 p. 3]; the thanks to the SCIP team keep their key (PHD20 p. i), as the card does not record them; doubt beside promise [H012 pp. 126–127].
- The thesis quotations of pp. i and 224 and the page references 67 and 119 are not on a card; they stay in the Before block.
- **Review fix (T3.6)** (all three reviews): the voice no longer quotes the joint sentence of [D005 p. 13] (five authors, no stated division of labour; it stays, labelled, in Method 4 and Taste mark 5); candid sizing now rests on his sole-authored article, side tricks worth about 1 % of time and nodes [D004 p. 10] and a raised iteration limit that did not help [D004 p. 12]; the dry humour of the thesis's closing lines is back as a keyed paraphrase (PHD20 p. 224 = [H012 p. 232], read on the page; the quotation stays in the Before block).

### Before T3.6 (moved verbatim)

**Mentor Voice**

No student account of his supervision was found. His texts show candid sizing of his own tricks (PHD20 p. 67), doubt beside promise (p. 119), team credit ("My work would not have been possible without the large team of researchers working on the SCIP optimization suite.", p. i), dry humour (ending because "it is a good time to conclude this thesis here", p. 224) and short practical answers to users (SCIPML14). Keep the voice plain; no catchphrases are documented.

<a id="roundtable-card"></a>

## Roundtable Card

### Added in T3.6

- **First questions asked**: adds open side channels (Method 5 step 3) and what each deduction certifies (Hh10).
- **Will push back on**: adds pruning on estimates (Hh10; anti-pattern row 11).
- **Likely disagreements**, Berthold: the key PHD20 pp. 122, 166 → [H012 pp. 129–130, 174].
- Unchanged otherwise; the card stays short.
- **Claim audit (2026-12-06)**: Berthold line: *the cheap degeneracy signal made default after their joint reimplementation fixed a bias [H012 pp. 129–130, 174]* → *made default [H012 pp. 174, 231]; their joint implementation fixed a bug that had biased the earlier cloud results [H012 pp. 129–130]*: the card dates the degeneracy-aware rule to SCIP 7.0 and calls cloud generation too costly for hybrid branching (p. 174), gives its default status on p. 231, and records the bug fix in the earlier cloud strong-branching implementation, found while the rules were implemented in SCIP (pp. 129–130); no card links the fix to the default.

### Before T3.6 (moved verbatim)

**Roundtable Card**

- **Lens (one line)**: Account for a gain before shipping it: isolate the component, split decisions from side-effects, then judge it under defaults on hard instances; default where it pays broadly, documented option where it pays on a class.
- **Leads when**: a branching rule, presolve reduction or start heuristic is being designed; a node-count or speedup claim needs auditing; a component built from customer-model structure must not slow others; a class win comes with an average loss; a partner's models define success; an expensive idea must become an affordable default.
- **First questions asked**: What does it get wrong, on which instances? What share of the node reduction is side-effects? Isolated first, then under defaults? Untouched instances within noise? Reference at full strength, build pinned, seeds? Default, or option for which niche?
- **Default recommendation**: measure the mismatch; measure the full-cost version's potential (fair nodes for branching), then cut it down; evaluate in two stages on merged public sets with seeds plus the driver set; default only if hard instances gain and the untouched do not move, else a documented option or drop; print losses and corrections.
- **Will push back on**: raw tree size for rules with side-effects; nodes compared across time-outs; single runs or one small set; weak or buggy references; final comparisons on the tuning set; structure-specific defaults without detection.
- **Likely disagreements** (inferred from each side's methods; no dispute documented; recheck once Berthold and Perregaard are distilled):
  - *Rothberg*: phase-time ceilings, per-model trial windows and cross-solver baselines against fair-node ceilings, documented options and SCIP-only studies (Gamrath: EJCO14, MPC 2015; Rothberg: DOI 10.1287/ijoc.2018.0857).
  - *Achterberg (guest)*: timed knock-outs of the full default (DOI 10.1007/978-3-642-38189-8_18) against a fair-node sandbox first (DOI 10.1007/978-3-319-89920-6_23); a shared do-no-harm gate.
  - *Berthold*: cloud branching (DOI 10.1007/978-3-642-38171-3_3) against the cheap degeneracy signal made default after their joint reimplementation fixed a bias (PHD20 pp. 122, 166).
  - *Perregaard*: disjunctions as cuts (DOI 10.1007/s10107-002-0317-y, not read) against disjunctions for branching (DOI 10.1007/978-3-319-18008-3_10).
- **Blind spots**: no method on cuts, conflicts, symmetry, restarts, parallel search, LP engines or numerics in the tree; SCIP-only evaluation; gains on structured classes; closed code since 2020.

<a id="honest-boundary"></a>

## Honest Boundary

### Full-text evidence (08 §1, §11 and §3.2 item 11, copied)

| Item | Count | Source |
|---|---|---|
| Card entries | 32 in 13 batch files: round 1 b01 and b02 (1 each), c01–c07 (17), s01 (1); round 2 a2-01 (6); round 3 c3-01 (4), c3-02 (2) | digests; 07 |
| Read level | full 19 · partial 7 (the two theses at chapter level, H001 and H012; D003, D006, D009 and H003 with appendix rows skimmed; the 8.0 report H013 by sections) · abstract 6 (a2-01, each superseded by a round-3 full-text card) | digests |
| Works with a card | 26 of the 45 INDEX rows, all with a full or partial card; the 19 rows without a card are talks and one talk abstract, all Role = skip | INDEX.md after `mark_read_from_cards.py` (carded 19, skimmed 7, unread 19) |
| Coverage row (`team_status.py`) | 0 Scholar rows · 45 distinct works indexed · 26 open full texts · 19 read in full · 7 in part · 0 abstract only · 0 metadata only · 19 skipped · 0 book material · 62 quotes verified | 07 |
| Quote gate (2026-12-05) | 62 quotes: 62 exact, 0 not found; no talk quotes | `verify_card_quotes.py` |
| Open texts | all 26 files with text have a full or partial card | INDEX.md |
| Method links | 61 link entries on 25 cards (60 on full or partial cards, one on the abstract card for D006); all point to Methods 1–6; no contradiction link | digests |
| Pool material | 11 new-pattern-candidate entries on 11 cards; 125 proof-device entries (117 on full or partial cards); 115 transferable-technique entries (109 on full or partial cards) | digests |
| Works by period (digest year; all full or partial) | 2010–14: 7 · 2015–19: 13 · 2020–24: 6. Report versions older than the digest year: D006 (2013; published 2015), H009 (2016; 2019), D009 (2017; 2018); D010 is a 2017 report read in its 2019 revision | digests; batch headers |

**What the reading changes in scope.** SKILL.md's keys already pointed into the doctoral thesis, the diploma thesis and several reports. The cards now read every open text in full or in part, including the works SKILL.md cites only by key or not at all: both MIPLIB papers, the 2012 SCIP tutorial report, the SCIP 4.0, 5.0, 6.0 and 8.0 reports, the reoptimization paper, both SCIP-Jack texts, the 2015 structure-based heuristics chapter and the 2019 degeneracy report. Nothing on the cards covers the COPT years (§11).

**11. Open gaps**

- **Works without an open text.** None among the research works: all 26 have a full or partial card. The 19 talk rows (2010–2024) have no transcript and no card, among them the MIP Workshop 2024 talk on COPT presolve; the OR 2021, EURO 2022 and ICIAM 2023 abstracts are not on the work list. The COPT years therefore rest on nothing in the cards: what changed inside COPT, its defaults, test sets and his role stay unknown here.
- **Versions.** The published versions of D001, D002, D003, D005, D006, D007, D008, D009 (the 6-page proceedings paper and the revised report), D010, H004, H009 and D013 were not read; their page citations refer to the files of §1, and a journal page needs the offset.
- **Parts not read.** Parts of thesis chapter 1, most of its bibliography and the appendix tables beyond their openings other than B.1 [H012 pp. 5–8, 253, 265–269]; the diploma thesis's detailed tables [H001 pp. 153–154]; the sections of the 8.0 report beyond those skimmed for its card [H013 pp. 1–6, 11–13, 16, 70–75, 81–83, 113–114]; the multi-aggregation paper's separate instance appendix [D005 p. 10]; appendix rows skimmed in D003, D006, H003 and D009.
- **Divisions of labour.** No split is stated in D005, D006, D010, H004, H009, H010 or D011 beyond their bylines; the release reports name his code only by component (§9).
- **Variability.** His 2012 report and the co-signed 2013 and 2015 reports state no seed or permutation replications [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23; H004 TR pp. 11–14]; their effect sizes carry no stated variance.
- **Spoken voice.** No talk is transcribed; his voice on the cards is written only.
- **Outside the cards.** SKILL.md's commit hashes, SAP release tags, GCG history, the student theses read in note 04, the COPT talk abstracts and the MIPLIB 2017 records found with COPT 6.5 are not checked by any card.

11. **Honest Boundary, attribution.** Confirmed by the ledgers [H005 p. 26]; add the per-release credits of §9 so that his share is named by component.

### Added in T3.6

- **Full-text coverage** (new bullet): this member's row of `team_status.py --coverage` on 2026-12-05, the read levels of 08 §1 and the gaps of 08 §11 (talks without transcripts, the COPT years without a card, 12 published versions not read, unread parts).
- **Field boundary** (first pass): the release reports show other authors' sections on cut selection, conflict analysis, symmetry, restarts and parallel search [H011 pp. 22–26, 39–40; H013 pp. 82–83] (08 §8, then headed *Topics he does not write on*); corrected in the review fix, below.
- **Attribution** (08 §3.2 item 11): the alphabetical presolve byline [H009 pp. 10, 22]; the reoptimization credit sentence and SCIP-Jack [H005 p. 26]; GCG after 2012 [H006 p. 74] and the MIPLIBs [D002 pp. 3, 6–7; D012 pp. 2, 42–44]; per-release code credits in Trajectory.
- **Claimed but unverified**: card pages added where the full texts show a claim stated without an experiment: cheap detectors [H012 pp. 126–127, 194]; learned imitation of lookahead [H012 p. 232; H011 p. 21]; the memory-limited and massively parallel niche [D004 pp. 13–14; H012 pp. 83, 126] (08 §3.2 item 4).
- **Validation**: *Not rerun after the deep reading* added.
- **Corrections from the full texts**: a new short list under the Honest Boundary ([Corrections](#corrections)).
- **Review fix (T3.6)**:
  - *Full-text coverage* adds the last gap of 08 §11: the commit-history facts, SAP release tags, the note-04 student-thesis facts, the COPT abstracts and the MIPLIB 2017 records lie outside the cards (checked against their web sources, not by a card).
  - *Field boundary*: the first pass replaced the Before block's gap statement with a sentence the skill's own evidence contradicts: restarts, conflicts and parallel search do appear in the studies he wrote or co-wrote. The gap statement is back and corrected: no method of his own on cuts, conflict analysis, symmetry, restarts or parallel search; the release reports credit those sections to others [H011 pp. 22–26, 39–40; H013 pp. 82–83]; in his studies they appear only as settings or side channels: restarts off and the root kept for its restart-triggering bound changes [D006 TR p. 16; H011 p. 18], conflicts from the start heuristics priced by a rerun [D010 p. 27], a massively parallel niche proposed without an experiment [D004 pp. 13–14]. 08 §8 (now *Topics he has no method on*) is corrected the same way. Cross-review: *only* is dropped, since cuts also appear as integration code of his without a cut family of his own, the GCG separator adapter [H001 pp. 109–111] and the 3.2 extended probing mode [H005 pp. 16, 26]; 08 §8 follows.
  - *Attribution*: the two-author bylines with Lübbecke and Schubert are in alphabetical order too [D001 p. 1; D009 TR p. 3] (the order itself is cited to works.json since the claim audit, below; the Before block's *several ZIB first authorships are alphabetical* had been narrowed to the presolve paper); *GCG after 2012 [H006 p. 74]* became *GCG by 2016 [H005 p. 26; H006 p. 74]*, since no card gives 2012 and the 3.2 report already credits its GCG section to Witt and Puchert; the per-release credits are linked from [Academic lineage](#lineage).
- **Claim audit (2026-12-06)**: Attribution: *most works are team papers* is now counted over the cards, 22 of the 26 carded works naming coauthors; H001, D003, D004 and H012 have none, the four works the Voices paragraph lists as his own. The alphabetical order of the two-author bylines cites works.json (author fields Gerald Gamrath, Marco E. Lübbecke and Gerald Gamrath, Christoph Schubert; its sources include DBLP and Crossref), the cards [D001 p. 1; D009 TR p. 3] staying on the two-author works, which they support.

### Before T3.6 (moved verbatim)

**Honest Boundary**

This skill is distilled from public information, with these limits:
- **Tacit gaps**: how he chose which mismatch to chase; how he read logs; internal code review (not public); how SAP's priorities were negotiated; supervision beyond the record; his spoken voice (one 2015 seminar audio, untranscribed; no interview).
- **COPT era (2020–2026)**: closed code; four talk abstracts and eight MIPLIB solution records without settings or logs; COPT internals, defaults, test sets and his role unknown.
- **Era and resources**: open SCIP 2008–2020; ZIB clusters (thousands of runs per experiment); SAP funding; 21–35 report authors; protocols that changed over time.
- **Field boundary**: branching, presolve, structure-driven start heuristics, benchmark protocol, release engineering, one partner project; no method of his own on cuts, conflicts, symmetry, parallel search, LP engines or numerics in the tree; restarts not his; decomposition left to Lübbecke's group by 2014; no MINLP.
- **Attribution**: several ZIB first authorships are alphabetical; reoptimization (mainly Witzig; DOI 10.1007/978-3-319-20086-6_14), SCIP-Jack (mainly Rehfeldt; DOI 10.1007/s12532-016-0114-x; ZR 15-60 p. 27), GCG after 2012 and the MIPLIBs are team lines.
- **Critique coverage**: outside critique of his own lines is thin, and its main item is held back for validation; most critiques target later GCG (detection as bottleneck: DOI 10.1007/s12532-022-00230-4; DOI 10.1287/opre.2021.2210) or team lines; an LP-free heuristic won the MIP 2022 competition, untested against his start heuristics (DOI 10.1007/s12532-023-00234-8). No public reply by him to a critic was found.
- **Claimed but unverified** (stated only; not methods): cheap detectors that switch a niche method on where it pays (PHD20 pp. 119, 186); one costly computation reused across components (p. 167; SCIP70 p. 21); machine-learned imitation of lookahead and an announced cooperation (p. 224); the announced follow-up degeneracy article (p. 5); COPT presolve reductions from precedence graphs, symmetry relations and improved probing (MIP24, ICIAM23); COPT performance claims (EURO22, vendor numbers); his COPT role.
- **Sealed items**: four items of his record are sealed for validation and absent here, with any method that would rest only on them.
- Validation 2026-12-05: sealed-item test 7 with the skill / 7 without (4 items; 2 points or less is a tie); task test 6 supported and 0 fabricated grounds with the skill; recorded in `FIDELITY.md`, which restates the sealed items: do not open it while this skill is used.
- **Research date**: 2026-12-05. He is living and active; later work is not covered. Re-run the research periodically (yearly, or after a new talk, paper or MIPLIB record) and update this skill.

<a id="corrections"></a>

## Corrections from the full texts

### Full-text evidence (08 §3.1 and §3.2, copied)

**3.1 Contradiction links**

None: no digest link of the 61 is a contradiction, and no card contradicts a method of SKILL.md. The variants are listed under each method in §2.

**3.2 Claims of SKILL.md that the full texts change or sharpen (full texts win over web snippets and abstracts)**

1. **Method 1, practice (ZR 17-34).** *5 % fewer nodes became about 1 % fewer fair nodes (ZR 17-34 p. 4)*: the figures are on [D009 TR p. 6] (printed p. 5 of the July 2017 copy; the revised report on OPUS was not read), and the displayed means give 6.13 % and 1.14 % [D009 TR p. 6]. Change: give both values and the card page.
2. **Method 1, limitation.** *Strong-branching-type side-effects only*: the count is extended to lookahead [H012 pp. 96–97], and for start heuristics the conflict side channel is priced by a rerun [D010 p. 27; H012 p. 228].
3. **Method 2, limitation.** *Gains attributed without per-technique ablation (03 E3, inferred)*: supported by the full texts [D006 TR pp. 16–18, 23–24; H009 pp. 19–21]; drop *inferred* and cite the cards.
4. **Method 3, limitation.** *The parallel niche is argued, not measured (p. 118)*: confirmed in three texts [D004 pp. 13–14; H008 pp. 16–17; H012 pp. 83, 126]; add the memory niche beside it.
5. **Method 4, practice (degeneracy-aware rule).** Add the 2019 report's value for the same affected subset (19.4 %, stated in its conclusion as a 24.1 % speedup) beside the thesis's 15.3 % [H010 pp. 36–37; H012 p. 173]; the 18.6 % is the 7.0 report's separately reported integration-time speedup on the roughly 30 % of its MIP test set affected, without times, so its overlap with these pairs is unconfirmed [H011 p. 18].
6. **Method 4, say–do (release of the reworked start heuristics).** Three texts give SCIP 5.0 for the reworked versions [D010 p. 27; H007 p. 22; H012 p. 228]; the repository's 4.0 date (note 03) is outside the cards; earlier versions of the bound, clique and variable-bound heuristics are already credited to him in the 3.2 report [H005 p. 26]. Change: *the reworked versions are default from SCIP 5.0 in the papers, the report and the thesis; the repository dates an earlier switch (not checked by the cards)*.
7. **Signature Work Anatomy, strong branching with propagation.** *Abandoned paths: a higher per-LP iteration limit inside hybrid branching (03 E5)*: in the full texts the cap was hit for 9.8 % of children with propagation against 4.9 % without, and raising it did not improve the hybrid rule [D004 p. 12; H012 pp. 81–82]; cite the cards. *Minimum evidence*: the shadow-call statistics are [D003 TR pp. 5–6; D004 p. 6], and the 47 % → 17 % prediction errors on aflow30a come from a rerun of that example with propagation, 87 → 81 nodes [D004 p. 6]; *32.8 % less time on hard instances in 2020 (p. 70)* stands: it is the sandbox comparison of full strong branching with and without propagation on that page (hard subset, 1,077.7 → 724.6 s, checked in the local text; the card does not record the time figures), whose card entry gives 25.2 % fewer raw and 14.4 % fewer fair nodes [H012 p. 78]; keep it with its setting, since the default hybrid rule gains less (below). *Reception: modest inside hybrid branching (p. 75)*: 4 % in 2014 [D004 pp. 12–13]; 5.8 % oneopt and 9.8 % hard in the thesis, 11 % in its conclusion [H012 pp. 82, 230].
8. **Inner Tension 3.** *An 87-instance set called too small (PHD20 p. 46) against the SCIP 3.2 report's progress on those 87*: the 3.2 report itself calls its 87-instance chart a rough performance picture [H005 p. 24], the 4.0 report a rough indication from limited benchmarks [H006 p. 70], and from 5.0 on the release reports use larger base sets with five seeds: 417 and 425 screened models for 5.0 and 6.0, 514 selected by the MIPLIB 2017 method for 7.0 [H007 pp. 6–7; H008 pp. 11–12; H011 p. 4]. *Seeds as a rule against single runs in 2013, permutations added after review (03 E5)*: no replications stated in his 2012 report and the co-signed 2013 and 2015 reports [D003 TR pp. 5, 7, 11; D006 TR pp. 16, 23; H004 TR pp. 11–14] and three permutations in the 2014 article [D004 p. 9]; *after review* is not on the cards. Change: the tension narrows to the 2012–15 reports he wrote or co-signed.
9. **Research Heuristic 3.** *(new; practice only)*: card evidence now exists, as team guidance and in code he co-wrote [H002 pp. 18–19, 22; H001 pp. 92, 97; H006 pp. 12–13, 74].
10. **Signature Work Anatomy, presolving.** *First-authored team papers*: the presolve paper's five names stand in alphabetical order [H009 pp. 10, 22] and its text describes a joint implementation without a division of labour [D006 TR pp. 3–16]; write *team paper (alphabetical byline)*.
11. **Honest Boundary, attribution.** Confirmed by the ledgers [H005 p. 26]; add the per-release credits of §9 so that his share is named by component.
12. **Common Misreading 4.** Confirmed [H011 p. 40].
13. **Research Trajectory.** Add: MIPLIB 2010 as his first PhD project at ZIB [H012 p. 3]; I²DAMO hired him to manage the 7.0 release, which also gave him months to finish the thesis [H012 p. 3]; first-listed author of the 7.0 report [H011 p. 1]; MIPLIB 2017 committee member, 76 instances from his submissions after cleanup [D012 pp. 2, 8]; no code credit in the 8.0 report [H013 pp. 82–83].
14. **Research Heuristic 4, the knapsack pricer.** *Cut p-median time by over 60 % (DIP10 p. 127)*: 220.1 → 84.3 s with time-outs 9 → 1 [H001 p. 124; D001 p. 9]; the card gives the experiment's page (printed p. 118); the key's p. 127 (file p. 133) lies in the summary chapter [H001 pp. 131–134].
15. **Activation Rules (restart facts).** *Restarts off while presolvers are compared* [D006 TR p. 16] and *root strong branching kept for its restart-triggering bound changes* [H011 p. 18]: both confirmed.

### Applied in SKILL.md (T3.6)

| 08 §3.2 item | Where SKILL.md now carries it |
|---|---|
| 1 | This ledger only since the review fix ([Method 1](#method-1)): SKILL.md no longer uses the 2017 figure |
| 2 | Method 1, limitations and variant bullet; Corrections list |
| 3 | Method 2, limitations and step 4; Corrections list |
| 4 | Method 3, limitations; Honest Boundary, claimed but unverified and field boundary |
| 5 | Method 4, variant bullet ✗; Corrections list |
| 6 | Corrections list; fix-and-propagate anatomy, Reception |
| 7 | Strong-branching anatomy, rows Minimum evidence (the 32.8 % kept with its setting since the review fix), Abandoned paths and Reception |
| 8 | Inner Tensions 3 (replications not stated, rather than single runs, since the review fix); warning signs (a pointer); anti-pattern row 3 |
| 9 | Heuristic 3 (its evidence; the tag dropped in the review fix) |
| 10 | Presolving anatomy heading; Honest Boundary, Attribution |
| 11 | Honest Boundary, Attribution; How to Use, Voices |
| 12 | Common Misreadings 4, card id |
| 13 | Research Trajectory rows; How to Use, Who and what |
| 14 | Heuristic 4, figures and page |
| 15 | Nothing to change: the two restart facts of Activation Rules are confirmed and now card-backed in Methods 4 and 5 |

**Moved here from SKILL.md's Corrections list in the review fix** (the list keeps the three lines that change advice; the Method 2 line now names the step it changes):
- *Method 1: the ZR 17-34 figures (5 % raw, about 1 % fair; table means 6.13 % and 1.14 %) are on [D009 TR p. 6].* (no change of advice; [Method 1](#method-1))
- *Strong-branching anatomy: no 32.8 % figure on the card; the hard-time gain is 9.8 % or 11 % [H012 pp. 82, 230].* (withdrawn: the 32.8 % is the sandbox full-strong-branching result of that page, PHD20 p. 70, and the 9.8 % and 11 % belong to the default hybrid rule; [the anatomy](#anatomy-sbdp))
- *Inner Tension 3 narrows: from 5.0 on, screened sets of 417–514 models with five seeds [H007 pp. 6–7; H011 p. 4].* (merged two kinds of set; [Inner tensions](#inner-tensions))
- *Presolve anatomy: a team paper with an alphabetical byline [H009 pp. 10, 22].* (no change of advice; the byline stays in the anatomy heading and in Attribution)

**Claim audit (2026-12-06).** The Method 1 line names the one documented case: *other side channels are priced by reruns [H012 pp. 96–97; D010 p. 27]* → *... other side channels are not counted: the sandbox closes them (step 1) [H012 pp. 64–65], and the start heuristics' conflicts were priced by a rerun [D010 p. 27]*: D010 p. 27 prices that one channel; in the branching studies the other channels are only partly suppressed in the sandbox, not priced [H012 pp. 64–66] (Method 1 step 1; Method 5 step 3). The first claim-audit wording (*..., as the start heuristics' conflicts were*) still implied that the other channels were priced; the check after the fix caught it. Re-audit (2026-12-06): *the sandbox closes them* → *the sandbox suppresses only some of them*, and the explanation above says *only partly suppressed* (was *closed*): the thesis switches off what it can (the optimum as cutoff; heuristics, and with them the rounding of strong-branching LP solutions; conflict analysis for infeasible strong-branching children), node selection can still reorder nodes and so change pseudocosts and branching decisions, and it grants that side-effects can arguably never be avoided completely [H012 pp. 64–65]; Method 1's Limitations already said so [H012 pp. 62–65].

<a id="promotions"></a>

## Promotions, new heuristics and the candidate pool

### Full-text evidence (08 §4, §5 and §6, copied)

**4. Promotions**

**None.** The skill keeps its six core methods. Nine clusters reach three or more distinct works read in full or in part; none passes all four checks as a method distinct from the six.

| Cluster (merged by meaning) | Works read in full or part | 1 Recurrence | 2 Say–do | 3 Executable, non-standard | 4 Exclusivity | Result |
|---|---|---|---|---|---|---|
| 1. Close, equalise or price a component's side channels (incumbents and cutoffs, conflicts, propagation state, LP state, presolve re-entry) | D004, D005, D006, D009, D010, H006, H010 (7; also H012) | ✅ 2012–2019 | ✅ stated [D006 TR p. 16; D010 p. 18] and practised [D010 p. 27; H010 p. 16; H006 p. 13] | ✅ | ⚠ it is Method 1's side-effect idea and Method 5's isolation step carried to more channels | Method 5 step 3 widened; Method 1 variant (§5 B) |
| 2. Know what each deduction certifies (prediction or valid bound; all feasible points, one optimum or improving solutions; local or global; declared coverage) | D004, H001, D005, D006, H006, H009 (6; team analogues D002, D012) | ✅ 2010–2017 | ✅ stated in his sole-authored texts [H001 p. 64; D004 pp. 2, 4, 12] and practised | ✅ | ✗ correctness discipline that every solver developer needs | new heuristic (§5 A) |
| 3. Order and tier the work so that cheap steps screen or avert expensive ones | H005, H006, D004, D006, D010, H011, H012 (7; analogue H013) | ✅ 2012–2020 | ✅ [H005 p. 6], credited to him [H005 p. 26]; [H012 pp. 91–92] | ✅ | ⚠ tiering is common solver engineering; overlaps Method 3 step 3 | Hh2 widened (§5 F) |
| 4. Generic components inside a maintained framework | D001, H001, H002, H003, D008, D013 (6) | ✅ 2010–2023 | ✅ [D001 pp. 1–2, 4; H001 p. 54] | ✅ | ✗ the shared ethos of framework-based solver groups, team-wide at ZIB | Hh4 evidence (§2.7) |
| 5. Keep reused solver state valid (node re-entry, probing, objective changes, parallel commits) | H001, H006, D007, D013 (4) | ✅ 2010–2017, his share in two | ✗ practised, not stated as a rule | ✅ | ✗ standard engineering hygiene | Hh3 widened (§5 G) |
| 6. Release and benchmark protocol (screened sets, seeds as observations, affected and both-solved rows, credit sections) | D002, H005, H006, H007, H008, H011, H013, D012, D013 (9) | ✅ 2011–2023 | ✅ [H011 p. 4] | ✅ | ✗ team protocol, shared with the MIPLIB committees | Hh1 and Hh8 widened (§5 E, H) |
| 7. Give the root its own regime | H001, H008, H011 (3) | ✅ 2010, 2018, 2020 | ✅ reason stated [H011 p. 18]; [H001 pp. 119–121] | ✅ | ⚠ root-specific settings are common | Method 4 step 3 (§2) |
| 8. Default a component on its own task measures | H007, D010, H009 (3) | ✅ 2016–2019 | ⚠ practice; Taste mark 6 states the measure rule | ✅ | ⚠ | Method 4 step 2 (§2) |
| 9. Print losses and scope with the result | D001, D004, D005, H001, H008, H009, D013 (7) | ✅ 2010–2023 | ✅ [D005 p. 13; H008 p. 21] | ✗ not a step | ✗ | Taste mark 5 evidence (§2.7) |

**5. New heuristics**

SKILL.md has nine heuristics; the framework's band is 5–10. One cluster is added as a tenth heuristic (A); the others qualify at heuristic level but are written into the nearest method step or heuristic, where they add explanatory power without a duplicate (B–H).

**A. New heuristic · State what each deduction certifies**

- **One line**: for every bound, fixing, row or cut a component derives, write down what it preserves (a prediction or a valid bound; every feasible point, at least one optimum, or only improving solutions; locally or globally) and under which termination condition, and use it only where that holds.
- **Cards**: a trial LP stopped at an iteration limit gives a predictive objective that need not be a valid bound, for example when final pivots would undo perturbation [D004 pp. 2, 4, 12]; propagated trial LPs give a bound at least as good only when solved to optimality [D003 TR p. 4; D004 p. 4]; the restricted master's value is kept apart from the certified full-master bound, and a node is pruned only once pricing certifies the dual: "This solution can have a better objective value than the optimal solution of the restricted LP, hence the node must not be pruned." [H001 pp. 53–54, 62–64]; a surviving branch's bound or row is valid locally for improving solutions [D005 pp. 6–8]; the dominance fixings and singleton stuffing guarantee at least one optimum, not every feasible point [D006 TR pp. 10–13; H009 pp. 10–11]; a relaxator's solution enters the enforcement loop only if the relaxator declares that it contains all LP rows [H006 pp. 14–15] (credited to Gally, Gamrath and Müller [H006 p. 74]). Team analogue: "It is important to emphasize that it only checks feasibility of a given solution, it cannot check optimality in general." [D012 p. 22; D002 p. 10].
- **Checks**: §4 row 2. Executable, recurrent 2010–2017, stated in his own texts; it fails exclusivity, hence a heuristic, not a method.
- **Steps**: (1) list the component's deductions; (2) tag each with its guarantee, its scope and the termination condition it needs; (3) apply globally only what holds globally, and keep estimates out of pruning; (4) test with a known optimum in a debug build (Hh3) [H002 pp. 18, 22].
- **Placement**: tenth heuristic. If the editor prefers to stay at nine, fold it into Hh3 as its *assert* part.

**B. Method 5 step 3 widened · Close, equalise or price the side channels**

- **One line**: a component changes the search through more than its output; close each channel in the isolated stage or give both arms the same side work, and price the main channel in the integrated stage.
- **Cards**: restarts off so presolvers cannot re-enter [D006 TR p. 16]; isolated variants without shared incumbents [D010 p. 18]; the optimum as cutoff, heuristics off and conflicts from temporary strong-branching children suppressed [D009 TR pp. 5–6]; shadow results kept out of the search [D004 p. 5]; the expensive intervals computed in both arms because restoring the LP solution can still change the solver's state [H010 p. 16; H012 p. 145]; a pre-root heuristic could change later search without contributing a solution, so propagation marks are buffered and restored around probing [H006 pp. 12–13]; the conflict side channel of start heuristics priced at about one third of their solve-time gain [D010 p. 27; H012 p. 228].
- **Checks**: §4 row 1.
- **Steps**: as in the proposed Method 5 step 3 (§2); and in Method 1's limitations, the priced side channel (§2, Method 1).

**C. Method 4 step 3 · Give the root its own regime**

- **Cards**: standard hybrid branching kept at the root for bound changes that can trigger a restart, the new rule below it [H011 p. 18]; thousands of columns generated at the root against two to six per later node, hence separate root and non-root controls [H001 pp. 119–121]; lookahead confined to the upper tree in the 6.0 experiment [H008 p. 17].
- **Checks**: §4 row 7.

**D. Method 4 step 2 · Read a component on the measure of its task**

- **Cards**: [H007 p. 22]; [D010 pp. 25–27]; the partner's measure [H009 p. 19].
- **Checks**: §4 row 8.

**E. Hh1 widened · Report the spread itself; keep the original order apart**

- **Cards**: the seed spread as an outcome [H006 p. 14]; the original encoding and the permutations reported apart, with seeds proposed where model order may carry structure [H006 pp. 70–71]; per-instance permutation distributions (team) [D002 pp. 14–15].
- **Checks**: §4 row 6.

**F. Hh2 widened · Order evaluations so that a cheap failure averts an expensive one, and take the order from shadow statistics**

- **Cards**: the up child first, from the 69 % share of infeasible up children, and a stop at the first infeasible child [D004 pp. 7–8]; children before grandchildren [H012 pp. 91–92]; the cheaper heuristics first for their cutoff [D010 p. 25]; a one-shot last presolve tier [H006 p. 20].
- **Checks**: §4 row 3.

**G. Hh3 widened · Revalidate or restore state that a component uses outside its own context**

- **Cards**: on node re-entry GCG checks only the columns created since the node's last deactivation and fixes violators locally [H001 pp. 92, 97]; probing restores the propagation marks [H006 p. 13]; team analogues: reversible dual fixings in reoptimization (Witzig's line) [D007 TR pp. 8, 16] and parallel presolve reductions revalidated before a deterministic commit: "Instead of applying results immediately, presolvers return their reductions to the core, where they are applied in a deterministic, sequential order." [D013 p. 13].
- **Checks**: §4 row 5.

**H. Hh8 widened · The release protocol in detail**

- **Cards**: screening by solvability across versions and seeds, with the bias it creates stated [H007 p. 6; H011 p. 4]; instance–seed pairs as observations, shifts of 1 s and 100 nodes [H007 p. 7; H011 p. 5]; affected = different dual simplex iteration counts [H008 p. 12; H011 p. 5]; both-solved and one-solved rows [H008 pp. 12–13; D013 pp. 4–5]; the release comparison kept apart from component tests [H011 pp. 4–6, 18–21].
- **Checks**: §4 row 6.

**6. Candidate pool (not promoted)**

| Candidate | Cards | Why not promoted | Where it can live |
|---|---|---|---|
| Keep reused solver state valid | H001 pp. 92, 97; H006 pp. 12–13; D007 TR pp. 8, 16; D013 p. 13 (4) | §4 row 5; his share in H001 and H006 only (reoptimization mainly Witzig's [H005 p. 26]; PaPILO implemented by Gottwald [H011 p. 39]) | Hh3 (§5 G) |
| Check answers independently (exact checker; debug solution) | D002 pp. 10–11, 17–18; H002 pp. 18, 22 (2; related transferables D012 pp. 22–26, D013 p. 9) | team practice, not credited to him | Hh3 note; technique inventory |
| Repair a benchmark by re-solving its selection model | D012 pp. 43–44 (1) | committee work, one work | technique inventory |
| Transform problem variants onto one backend, with decoders and objective identities | D008 pp. 14–20, 31–32 (1; related transferable H003 pp. 6–13) | SCIP-Jack, Rehfeldt's line [H005 p. 26] | Hh4 example; technique inventory |
| Transfer local cuts with nodes in distributed search | H003 p. 14 (1) | team, one work: "For general MIP, we only transfer bound changes of variables in the default setting." [H003 p. 14] | technique inventory |
| Structure that appears only after presolve | H009 pp. 8, 21 (1) | already Method 2 step 2 | Method 2 evidence |
| Measure decisions by selection frequency and gain ratio | D005 p. 11 (card prose) | one work | Method 1 variant (§2) |

**Withheld.** One single-card new-pattern candidate stands only on sealed material; it is named in the operator's report of this stage, not here, and waits for the validation that unseals it.

### Decisions in T3.6

- **No promotion**: six core methods kept (08 §4).
- **New heuristic**: §5 A became Heuristic 10, not folded into Hh3.
- **Widenings** written into SKILL.md: §5 B (Method 5 step 3, Method 1 limitations), §5 C (Method 4 step 3), §5 D (Method 4 step 2), §5 E (Hh1), §5 F (Hh2), §5 G (Hh3), §5 H (Hh8).
- **Candidate pool** (§6) stays here and in the [technique catalog](../technique-catalog.md) (PD8, EP13, DM15).

<a id="rejected"></a>

## Rejected updates (08 §10, copied)

**10. Rejected updates**

1. **A seventh core method, *close or price the side channels*.** Rejected as a duplicate of Methods 1 and 5; folded into Method 5 step 3 and Method 1's limitations (§4 row 1; §5 B).
2. **Promoting Hh2 (effort in tiers) to a method.** Rejected: exclusivity only in part and overlap with Method 3 step 3 (§4 row 3); Hh2 is widened instead (§5 F).
3. **Promoting Hh4 (generic inside a maintained framework) to a method.** Rejected: a team ethos without exclusivity (§4 row 4).
4. **A separate heuristic for reused-state validity.** Rejected: not stated, standard hygiene, his share in two works; folded into Hh3 (§5 G).
5. **Independent answer checking and benchmark repair as his methods.** Rejected: MIPLIB and tutorial team practice without a credit to him (§6).
6. **SCIP-Jack's variant transformations and local-cut transfer as his methods.** Rejected: Rehfeldt's line, one work each (§6).
7. **GCG's strong-branching hierarchy as Method 3 evidence for him.** Rejected: Gaul's code [H013 pp. 72, 83].
8. **Release-level speedups as evidence for his components.** Rejected: each measures a combined release [H007 p. 8; H008 p. 12; H011 pp. 5–6; D013 pp. 4–5].
9. **Components of other authors in the release reports (PaPILO, symmetry, restarts, Benders, cut selection, mixing cuts) as his practice.** Rejected: the credit sections name others [H011 pp. 39–40; H013 pp. 82–83; H008 p. 37].
10. **The SCIP 8.0 report and article as evidence of his methods.** Rejected: no code credit to him [H013 pp. 82–83].
11. **Counting earlier versions as extra evidence** (D003 beside D004; H004 beside D010; D009 beside thesis chapter 2; H010 and D011 beside chapter 5; D005 beside chapter 6; the lookahead material of H008 and H011 beside chapter 4). Rejected: counted once (header).
12. **A heuristic *publish negative results*.** Rejected as a duplicate of Taste mark 5 and Method 4 step 4 (§4 row 9).
13. **Two digest links resting on sealed content.** Not used (header).
14. **The cards' reading notes on inconsistencies inside works.** Not carried (header); the numbers this note uses carry both values (§3.2).

<a id="held-back"></a>

## Held back under the holdout rule

Withheld (08 header and §6; operator report of the T3.6 synthesis): one single-card new-pattern candidate that stands only on sealed material, two digest links whose content is sealed (left out of the method counts: one Method 2 evidence link and one Method 3 variant link), and eleven digest links cited only for their unsealed part. They are named in the operator's report of the stage, never their content, and wait for the validation that unseals them. Nothing in SKILL.md, this ledger or the technique catalog rests only on them.

The card index `07-paper-cards.md` is generated from the digests, and some of its one-line contribution cells restate sealed points; until those digest lines are rewritten or the items are unsealed, it is closed like the card batch files, and neither SKILL.md nor this ledger links it. The [card key](#card-key) below lists the same cards by title, version and pages only.

<a id="sources"></a>

## Sources appendix

### Added in T3.6

- **Deep reading line** (new): the full-text index, the card index (named without a link, closed), 08, this ledger with its card key, and the technique catalog.
- **Closed files**: the paragraph now refers to How to Use for the list and says that the closed files are cited only by card id with page; the local full texts carry sealed pages, so only cited pages are opened, and none while testing.
- **Card ids** added to each source key (08 §3.3); new rows for the works carded but not keyed before: the SCIP 4.0, 5.0 and 8.0 reports [H006; H007; H013], the 8.0 article [D013], ZR 19-17 [H010], the SCIP tutorial report [H002], reoptimization [D007] and both SCIP-Jack texts [D008; H003].

### Before T3.6 (moved verbatim)

**Sources (Appendix)**

Notes 00 and 04 may be opened; 01, 02, 03, 05, 06 and `holdout.md` are sealed (How to Use). Some full texts and code below also hold sealed items: open only a page or commit this skill cites, none while testing. Identifiers checked at Crossref, DataCite and the arXiv API on 2026-12-05.

**Papers (primary)**

- PHD20: *Enhanced predictions and structure exploitation in branch-and-bound*, PhD thesis, TU Berlin, 2020, DOI 10.14279/depositonce-10710 (CC BY 4.0)
- DIP10: *Generic Branch-Cut-and-Price*, Diplomarbeit, TU Berlin, 2010, https://www.zib.de/userpage/gamrath/publications/gamrath2010_genericBCP.pdf
- SEA10: with Lübbecke, *Experiments with a Generic Dantzig-Wolfe Decomposition for Integer Programs*, DOI 10.1007/978-3-642-13193-6_21
- CPAIOR 2013: *Improving Strong Branching by Propagation*, DOI 10.1007/978-3-642-38171-3_25; ZR 12-46, https://webdoc.sub.gwdg.de/ebook/serien/ah/ZIB/ZR-12-46.pdf
- EJCO14: *Improving strong branching by domain propagation*, DOI 10.1007/s13675-014-0021-8
- MPC 2015: with Koch et al., *Progress in presolving for mixed integer programming*, DOI 10.1007/s12532-015-0083-5; ZR 13-48, https://webdoc.sub.gwdg.de/ebook/serien/ah/ZIB/ZR-13-48.pdf
- CPAIOR 2015 (ZR 15-10): with Melchiori et al., *Branching on Multi-aggregated Variables*, DOI 10.1007/978-3-319-18008-3_10
- SBPH15: with Berthold et al., *Structure-Based Primal Heuristics for Mixed Integer Programming*, DOI 10.1007/978-4-431-55420-2_3
- OR 2017 (ZR 17-34): with Schubert, *Measuring the Impact of Branching Rules for Mixed-Integer Programming*, DOI 10.1007/978-3-319-89920-6_23
- MPC 2019: with Berthold et al., *Structure-driven fix-and-propagate heuristics for mixed integer programming*, DOI 10.1007/s12532-019-00159-1
- SC16 (ZR 16-45): with Gleixner et al., *Tackling Industrial-Scale Supply Chain Problems by Mixed-Integer Programming*, DOI 10.4208/jcm.1905-m2019-0055; https://optimization-online.org/2016/11/5741/
- EJCO20: with Berthold and Salvagnin, *An exploratory computational analysis of dual degeneracy in mixed-integer programming*, DOI 10.1007/s13675-020-00130-z
- SCIP32 (ZR 15-60), https://optimization-online.org/2016/03/5360/; SCIP70 (ZR 20-10), https://optimization-online.org/2020/03/7705/; SCIP 6.0 contributions, https://pure.tue.nl/ws/portalfiles/portal/137451871/scipopt_60.pdf; SCIP 9.0, arXiv:2402.17702; SCIP 10.0, arXiv:2511.18580
- Team lines: MIPLIB 2010, DOI 10.1007/s12532-011-0025-9; MIPLIB 2017, DOI 10.1007/s12532-020-00194-3

**Stated methodology (primary)**

- HP: homepage, https://www.zib.de/userpage/gamrath/
- SCIPML14: SCIP mailing-list answer, 2014-03-03, https://listserv.zib.de/pipermail/scip/2014-March/001847.html
- MIP24: *New Presolving Techniques in the Cardinal Optimizer*, MIP Workshop 2024 abstract, https://www.mixedinteger.org/2024/; ICIAM23: *New MIP presolving techniques in the Cardinal Optimizer*, abstract, https://iciam2023.org/registered_data?id=01036
- OR21: https://www.euro-online.org/conf/admin/tmp/program-or2021.pdf; EURO22: https://orbilu.uni.lu/handle/10993/51813

**Process evidence (primary)**

- SCIP and GCG repositories (commit hashes inline), https://github.com/scipopt/scip, https://github.com/scipopt/gcg
- Thesis record, https://depositonce.tu-berlin.de/handle/11303/11820
- MIPLIB 2017 pages with his COPT 6.5 solutions, e.g. https://miplib.zib.de/instance_details_sct31.html; MIP 2026 competition, https://www.mixedinteger.org/2026/competition/

**Students, collaborators and peers (secondary)**

- [04 mentorship](04-mentorship.md), with colleagues' theses (Miltenberger, DOI 10.14279/depositonce-22309)
- Achterberg et al. 2020, DOI 10.1287/ijoc.2018.0857; Achterberg and Wunderling 2013, DOI 10.1007/978-3-642-38189-8_18; Bixby and Rothberg 2007, DOI 10.1007/s10479-006-0091-y; Berthold and Salvagnin 2013, DOI 10.1007/978-3-642-38171-3_3; Glankwamdee and Linderoth 2011, DOI 10.1287/ics.2011.0010; Lodi and Tramontani 2013, DOI 10.1287/educ.2013.0112; Gould and Scott 2016, DOI 10.1145/2950048; Scavuzzo et al. 2024, DOI 10.1007/s10107-024-02130-y; Bergner et al. 2015, DOI 10.1007/s10107-014-0761-5; Basso and Ceselli 2022, DOI 10.1007/s12532-022-00230-4; Yıldız et al. 2022, DOI 10.1287/opre.2021.2210; Luteberget and Sartor 2023, DOI 10.1007/s12532-023-00234-8; Balas and Perregaard 2003, DOI 10.1007/s10107-002-0317-y

<a id="card-key"></a>

## Card key

The cards behind every citation in SKILL.md, this ledger and the technique catalog: work, version read and page offset, read level, and the SKILL.md source key where there is one. File pages are the `[[page N]]` markers of the file indexed for the id in [../sources/papers/INDEX.md](../sources/papers/INDEX.md). The batch column names the closed card file (not to be opened while the skill is used or tested). Bibliographic data from `../sources/publications/works.json`; versions and offsets from 08 §1.

**Source keys and card pages (08 §3.3, copied)**

**3.3 Source keys of SKILL.md and the card pages**

| SKILL.md key | Card | File page against printed page | Read level |
|---|---|---|---|
| PHD20 | H012 | printed = file − 8 from the introduction: the key's p. 52 is [H012 p. 60], p. 222 is [H012 p. 230], p. i is [H012 p. 3] | partial (chapter level) |
| DIP10 | H001 | printed = file − 6: p. 35 is [H001 p. 41], p. 28 is [H001 p. 34]; p. iii is [H001 p. 5] | partial (chapter level) |
| SEA10 | D001 | preprint pages; the LNCS pages were not seen | full |
| ZR 12-46 (CPAIOR 2013) | D003 | TR: printed = file − 2; the key's p. 3 is [D003 TR p. 5] | partial |
| EJCO14 | D004 | printed = file + 98; p. 108 is [D004 p. 10] | full |
| ZR 13-48 (MPC 2015) | D006 | TR: printed = file − 2; p. 16 is [D006 TR p. 18], p. 2 is [D006 TR p. 4] | partial |
| CPAIOR 2015 (ZR 15-10) | D005 | the supplied author manuscript only: p. 1 the unnumbered title page, file pp. 2–15 = manuscript folios 2–15; ZR 15-10's pages not checked | full |
| SBPH15 | H004 | TR 15-26: printed = file − 2 | full |
| ZR 17-34 (OR 2017) | D009 | TR (July 2017 copy): printed = file − 1; the card has the figures on [D009 TR p. 6], printed p. 5; the key's p. 4 may follow the revised report, which was not read | partial |
| MPC 2019 | D010 | ZR 17-56, March 2019: printed = file − 2 | full |
| SC16 (ZR 16-45) | H009 | printed = file − 2: p. 11 is [H009 p. 13], p. 16 is [H009 p. 18], pp. 16–17 are [H009 pp. 18–19] | full |
| EJCO20 | D011 | journal page = file + 240 (inferred: the file carries no journal folios): p. 244 is [D011 p. 4] | full |
| SCIP32 (ZR 15-60) | H005 | file = printed | full |
| SCIP 6.0 contributions | H008 (ZR 18-26) | file = printed | full |
| SCIP70 (ZR 20-10) | H011 | file = printed | full |
| MIPLIB 2010 · MIPLIB 2017 | D002 · D012 | D002: report body p. 1 = file p. 3; D012: journal page = file + 442 | full |
| reoptimization (cited by DOI) | D007 | TR 15-24: printed = file − 2 | full |
| SCIP-Jack (cited by DOI) | D008; report H003 | manuscript pages; H003 printed = file − 2 | full; partial |
| no key | H002, H006, H007, H010, H013, D013 | §1 | full or partial |

SCIP 9.0, SCIP 10.0, SCIPML14, the COPT-era keys (MIP24, ICIAM23, OR21, EURO22), HP and the commit hashes have no card.

**Versions read and their pages (08 §1, copied)**

| ID | Version read | File page against printed page | Published version |
|---|---|---|---|
| D001 | preprint, unnumbered pages [D001 p. 1] | file order only | LNCS 6049, 239–252: not read |
| H001 | diploma thesis, March 2010 | printed = file − 6 in body and appendices; file pp. 3–6 carry Roman numerals [H001 p. 5] | — |
| D002 | ZIB-Report 10-31 | report body p. 1 = file p. 3 [D002 p. 3] | MPC 3(2), 103–163: not read |
| H002 | ZIB-Report 12-27, July 2012 | printed = file − 2 | the report is the publication |
| D003 | ZIB-Report 12-46, December 2012 (TR) | printed = file − 2 | LNCS 7874, 347–354: not read |
| D004 | journal article | file p. 1 = printed p. 99, so printed = file + 98 | the read version |
| H003 | ZIB-Report 14-35, September 2014 | printed = file − 2 | — |
| D005 | author manuscript | file = manuscript page (p. 1 the unnumbered title page) | LNCS 9075, 141–156, and the separate instance appendix: not read |
| D006 | ZIB-Report 13-48, August 2013 (TR) | printed = file − 2 | MPC 7(4), 367–398: not read |
| D007 | ZIB-Report 15-24 (TR) | printed = file − 2 | LNCS 9125, 181–192: not read |
| H004 | ZIB-Report 15-26, April 2015 (TR) | printed = file − 2 | book chapter, 37–53: not read |
| H005 | ZIB-Report 15-60, dated 29 February 2016 | file = printed | — |
| D008 | author manuscript | file = manuscript page (p. 1 the title page) | MPC 9(2), 231–296: not read |
| H006 | ZIB-Report 17-12, revision of 4 September 2017 (release 4.0.1) | printed = file − 2 | — |
| H007 | ZIB-Report 17-61, December 2017 | printed = file − 2 from file p. 3 | — |
| D009 | ZIB-Report 17-34, July 2017 copy, 29 pages with its appendix (TR) | printed = file − 1 on numbered pages | the 6-page proceedings paper (OR 2017, 165–170) and the revised report listed on OPUS: not read |
| H008 | ZIB-Report 18-26, 2 July 2018 | file = printed | — |
| D010 | ZIB-Report 17-56, March 2019 revision | printed = file − 2 | MPC 11(4), 675–702: not read |
| H009 | ZIB-Report 16-45, November 2016 | printed = file − 2 | J. Comput. Math. 37(6), 866–888: not read |
| H010 | ZIB-Report 19-17, April 2019 | printed = file − 2 | — |
| D011 | journal article; the file carries no journal folios [D011 p. 1] | journal page = file + 240, inferred from the 21 file pages in order and the issue range pp. 241–261 in INDEX.md | the read version |
| H011 | ZIB-Report 20-10, 30 March 2020 | file = printed | — |
| H012 | doctoral thesis (DepositOnce) | printed = file − 8 from the introduction (file p. 9 = p. 1); file pp. 3–8 = pp. i–vi | — |
| D012 | journal article extract | journal page = file + 442 | the read version |
| H013 | arXiv:2112.08872v1 | file = printed | — |
| D013 | arXiv:2303.07101v1 | file = arXiv page | TOMS 49(2), 22:1–22:21: not read |

Sources of the offsets: the page-mapping lines of the batch files c01–c07, c3-01, c3-02, b01, b02 and s01.

**All cards**

| Card | Year | Work (title; venue; identifier) | Version read and file pages | Read level | Batch (closed) | SKILL.md key |
|---|---|---|---|---|---|---|
| D001 | 2010 | Experiments with a Generic Dantzig-Wolfe Decomposition for Integer Programs; Experimental Algorithms: SEA 2010 (Ischia Island), Lecture Notes in Computer Science 6049: 239-252; DOI 10.1007/978-3-642-13193-6_21 | preprint, unnumbered pages [D001 p. 1]; file order only | full | c01 | SEA10 |
| H001 | 2010 | Generic Branch-Cut-and-Price; Diploma thesis (Diplomarbeit, Wirtschaftsmathematik), Technische Universität Berlin, March 2010; advisors Marco Lübbecke and Martin Grötschel; 208 pp.; — | diploma thesis, March 2010; printed = file − 6 in body and appendices; file pp. 3–6 carry Roman numerals [H001 p. 5] | partial | b01 | DIP10 |
| D002 | 2011 | MIPLIB 2010; Mathematical Programming Computation 3(2): 103-163; DOI 10.1007/s12532-011-0025-9 | ZIB-Report 10-31; report body p. 1 = file p. 3 [D002 p. 3] | full | c01 | MIPLIB 2010 |
| H002 | 2012 | Solving mixed integer linear and nonlinear problems using the SCIP Optimization Suite; ZIB-Report 12-27, Zuse Institute Berlin; — | abstract only (round 2); superseded by the full-text card of round 3 | abstract | a2-01 | — |
| H002 | 2012 | Solving mixed integer linear and nonlinear problems using the SCIP Optimization Suite; ZIB-Report 12-27, Zuse Institute Berlin; — | ZIB-Report 12-27, July 2012; printed = file − 2 | full | c3-01 | — |
| D003 | 2013 | Improving Strong Branching by Propagation; Integration of AI and OR Techniques in Constraint Programming for Combinatorial Optimization Problems (CPAIOR 2013), Lecture Notes in Computer Science 7874: 347-354; DOI 10.1007/978-3-642-38171-3_25 | abstract only (round 2); superseded by the full-text card of round 3 | abstract | a2-01 | CPAIOR 2013 (ZR 12-46) |
| D003 | 2013 | Improving Strong Branching by Propagation; Integration of AI and OR Techniques in Constraint Programming for Combinatorial Optimization Problems (CPAIOR 2013), Lecture Notes in Computer Science 7874: 347-354; DOI 10.1007/978-3-642-38171-3_25 | ZIB-Report 12-46, December 2012 (TR); printed = file − 2 | partial | c3-01 | CPAIOR 2013 (ZR 12-46) |
| D004 | 2014 | Improving strong branching by domain propagation; EURO Journal on Computational Optimization 2(3): 99-122; DOI 10.1007/s13675-014-0021-8 | journal article; file p. 1 = printed p. 99, so printed = file + 98 | full | c01 | EJCO14 |
| H003 | 2014 | SCIP-Jack - A massively parallel STP solver; ZIB-Report 14-35, Zuse Institute Berlin; — | abstract only (round 2); superseded by the full-text card of round 3 | abstract | a2-01 | — |
| H003 | 2014 | SCIP-Jack - A massively parallel STP solver; ZIB-Report 14-35, Zuse Institute Berlin; — | ZIB-Report 14-35, September 2014; printed = file − 2 | partial | c3-01 | — |
| D005 | 2015 | Branching on Multi-aggregated Variables; Integration of AI and OR Techniques in Constraint Programming (CPAIOR 2015), Lecture Notes in Computer Science 9075: 141-156; DOI 10.1007/978-3-319-18008-3_10 | author manuscript; file = manuscript page (p. 1 the unnumbered title page) | full | c01 | CPAIOR 2015 (ZR 15-10) |
| D006 | 2015 | Progress in presolving for mixed integer programming; Mathematical Programming Computation 7(4): 367-398; DOI 10.1007/s12532-015-0083-5 | abstract only (round 2); superseded by the full-text card of round 3 | abstract | a2-01 | MPC 2015 (ZR 13-48) |
| D006 | 2015 | Progress in presolving for mixed integer programming; Mathematical Programming Computation 7(4): 367-398; DOI 10.1007/s12532-015-0083-5 | ZIB-Report 13-48, August 2013 (TR); printed = file − 2 | partial | c3-01 | MPC 2015 (ZR 13-48) |
| D007 | 2015 | Reoptimization Techniques for MIP Solvers; Experimental Algorithms (SEA 2015), Lecture Notes in Computer Science 9125: 181-192; DOI 10.1007/978-3-319-20086-6_14 | ZIB-Report 15-24 (TR); printed = file − 2 | full | c02 | — |
| H004 | 2015 | Structure-Based Primal Heuristics for Mixed Integer Programming; Optimization in the Real World (Mathematics for Industry 13), Springer Japan: 37-53; DOI 10.1007/978-4-431-55420-2_3 | abstract only (round 2); superseded by the full-text card of round 3 | abstract | a2-01 | SBPH15 |
| H004 | 2015 | Structure-Based Primal Heuristics for Mixed Integer Programming; Optimization in the Real World (Mathematics for Industry 13), Springer Japan: 37-53; DOI 10.1007/978-4-431-55420-2_3 | ZIB-Report 15-26, April 2015 (TR); printed = file − 2 | full | c3-02 | SBPH15 |
| H005 | 2016 | The SCIP Optimization Suite 3.2; ZIB-Report 15-60, Zuse Institute Berlin; — | ZIB-Report 15-60, dated 29 February 2016; file = printed | full | c02 | SCIP32 (ZR 15-60) |
| D008 | 2017 | SCIP-Jack - a solver for STP and variants with parallelization extensions; Mathematical Programming Computation 9(2): 231-296; DOI 10.1007/s12532-016-0114-x | author manuscript; file = manuscript page (p. 1 the title page) | full | c02 | — |
| H006 | 2017 | The SCIP Optimization Suite 4.0; ZIB-Report 17-12, Zuse Institute Berlin; — | ZIB-Report 17-12, revision of 4 September 2017 (release 4.0.1); printed = file − 2 | full | c03 | — |
| H007 | 2017 | The SCIP Optimization Suite 5.0; ZIB-Report 17-61, Zuse Institute Berlin; — | ZIB-Report 17-61, December 2017; printed = file − 2 from file p. 3 | full | c04 | — |
| D009 | 2018 | Measuring the Impact of Branching Rules for Mixed-Integer Programming; Operations Research Proceedings 2017 (OR 2017, Berlin): 165-170; DOI 10.1007/978-3-319-89920-6_23 | abstract only (round 2); superseded by the full-text card of round 3 | abstract | a2-01 | OR 2017 (ZR 17-34) |
| D009 | 2018 | Measuring the Impact of Branching Rules for Mixed-Integer Programming; Operations Research Proceedings 2017 (OR 2017, Berlin): 165-170; DOI 10.1007/978-3-319-89920-6_23 | ZIB-Report 17-34, July 2017 copy, 29 pages with its appendix (TR); printed = file − 1 on numbered pages | partial | c3-02 | OR 2017 (ZR 17-34) |
| H008 | 2018 | The SCIP Optimization Suite 6.0; ZIB-Report 18-26, Zuse Institute Berlin; — | ZIB-Report 18-26, 2 July 2018; file = printed | full | c04 | SCIP 6.0 contributions |
| D010 | 2019 | Structure-driven fix-and-propagate heuristics for mixed integer programming; Mathematical Programming Computation 11(4): 675-702; DOI 10.1007/s12532-019-00159-1 | ZIB-Report 17-56, March 2019 revision; printed = file − 2 | full | c05 | MPC 2019 |
| H009 | 2019 | Tackling Industrial-Scale Supply Chain Problems by Mixed-Integer Programming; Journal of Computational Mathematics 37(6): 866-888; DOI 10.4208/jcm.1905-m2019-0055 | ZIB-Report 16-45, November 2016; printed = file − 2 | full | c05 | SC16 (ZR 16-45) |
| H010 | 2019 | Exploiting Dual Degeneracy in Branching; ZIB-Report 19-17, Zuse Institute Berlin; — | ZIB-Report 19-17, April 2019; printed = file − 2 | full | c05 | — |
| D011 | 2020 | An exploratory computational analysis of dual degeneracy in mixed-integer programming; EURO Journal on Computational Optimization 8(3-4): 241-261; DOI 10.1007/s13675-020-00130-z | journal article; the file carries no journal folios [D011 p. 1]; journal page = file + 240, inferred from the 21 file pages in order and the issue range pp. 241–261 in INDEX.md | full | c06 | EJCO20 |
| H011 | 2020 | The SCIP Optimization Suite 7.0; ZIB-Report 20-10, Zuse Institute Berlin; — | ZIB-Report 20-10, 30 March 2020; file = printed | full | c06 | SCIP70 (ZR 20-10) |
| H012 | 2020 | Enhanced predictions and structure exploitation in branch-and-bound; Doctoral thesis (Dr. rer. nat.), Technische Universität Berlin, Fakultät II - Mathematik und Naturwissenschaften, 2020; vi+486 pp.; DOI 10.14279/depositonce-10710 | doctoral thesis (DepositOnce); printed = file − 8 from the introduction (file p. 9 = p. 1); file pp. 3–8 = pp. i–vi. Updated 2026-12-12 with §§1.4–1.5 and Table B.1 | partial | b02 | PHD20 |
| D012 | 2021 | MIPLIB 2017: data-driven compilation of the 6th mixed-integer programming library; Mathematical Programming Computation 13(3): 443-490; DOI 10.1007/s12532-020-00194-3 | journal article extract; journal page = file + 442 | full | c07 | MIPLIB 2017 |
| H013 | 2021 | The SCIP Optimization Suite 8.0; ZIB-Report 21-41, Zuse Institute Berlin; arXiv:2112.08872 [math.OC]; arXiv:2112.08872 | arXiv:2112.08872v1; file = printed | partial | s01 | — |
| D013 | 2023 | Enabling Research through the SCIP Optimization Suite 8.0; ACM Transactions on Mathematical Software 49(2): 22:1-22:21; DOI 10.1145/3585516 | arXiv:2303.07101v1; file = arXiv page | full | c07 | — |
