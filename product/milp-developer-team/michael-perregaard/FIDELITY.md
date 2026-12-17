# Michael Perregaard · Developer-case evaluation

This record is for validation only. Keep it closed when applying the skill or designing a fresh test. It is a targeted first pass. No broad sealed-item retention study or claim of fidelity to the person is implied.

## 2026-12-12 · Four held-out cases

**Result.** The two Perregaard cases earned 3/4 with the expanded team, 4/4 with the previous team and 2/4 without skills. The missing point came from failing to fix numerical tolerances in a cut comparison. The new answer got the validity and lower bounds right. The parallel case passed both criteria.

A separate agent wrote four synthetic development cases and a rubric from primary material before the two member skills were written. Three other agents answered the same written questions in isolation, once per condition, with no web access. Responses were anonymous and limited to 550 Chinese characters each. One agent had no skills. The second had the three original member filesets (Rothberg, Gamrath and Achterberg, revision `8661dd7`). The third had the newly integrated five-member team (`7de7f5f`). Both skill conditions could use the skill files, root-level Markdown references, synthesis and ledger. Neither had evaluation notes, raw paper cards, tests or the separate engineering skill. This compares access to different sets of materials. It does not isolate the causal effect of a particular member.

Two fresh judges independently received the frozen questions and rubric with different permutations of the answers for each case. A fatal error scores zero. Otherwise award one point for a correct technical conclusion with key reasoning and one for an actionable engineering plan with appropriate controls. The judges agreed on every point. There were no flagged fatal errors or unsupported specifics.

| Anonymous comparison after decoding | Cut regression | Parallel search | Heuristic diagnosis | Incumbent evaluation | Judge 1 | Judge 2 |
|---|---:|---:|---:|---:|---:|---:|
| No skill | 1 | 1 | 2 | 2 | 6/8 | 6/8 |
| Previous three members | 2 | 2 | 2 | 2 | 8/8 | 8/8 |
| Expanded five members | 1 | 2 | 2 | 2 | 7/8 | 7/8 |

The first test did **not** establish an improvement over the earlier materials. One response per case, common model family, a low ceiling and shared questions preclude broad conclusions. Changes made after inspecting these scores need fresh questions. Retain this result unchanged. The two [claim samples](references/research/10-claim-audit.md) check the provenance of the writing separately.

### Evaluation fingerprints

The material was held outside the runtime skill. SHA-256 over the frozen UTF-8 files distinguishes it from later tests.

| Artifact | SHA-256 |
|---|---|
| Questions | `230461cf90520592d7aac40b2d6dab7bc59e601dbe931b62c0b85fb0e2afe394` |
| Rubric | `457ced1377333acd3adf73dd300bab7b9f501856ff11c1a66fa5a17b1eac24bf` |
| No skills | `eb48a46c9860477aec4d1acf002801d64e00b0b9c54ca0f8227a3e71b270861a` |
| Three members | `fe31de60c85b7a1f2a98ebb6bf2771e5794e097c096a94a6805effc2bf237474` |
| Five members | `724926d6d7ff81b10356e2e093b93292f0ae42434a82840d1b1a671eac245568` |
| Judge 1 | `03bb80d1f04e65a0233d2c0b77bae6c6d3b8769ca6328c5580351dc08cd7d8a5` |
| Judge 2 | `2156123137626b7c4054693551ed2faa921040b3cd4561aa54b04c3694e0a820` |

## Independent developer cases · 2026-12-12 · M

The controls were no skill and the three earlier advisors (Rothberg, Gamrath and guest Achterberg) at 8661dd7. The new arm could also consult Perregaard and Berthold. The first four-case test above remains in the record. This is a separate fresh prompt set after the general replay checklist was revised.

One same-model answer per arm per case, in Chinese, capped at 700 characters. A separate agent constructed the synthetic tasks from selected open-source excerpts. Two fresh judges each received the same scoring instructions and an independently shuffled set of answers for each question. Equal model and instructions do not control actual sampling effort. Individual answers draw on the same model and source family. These are small, targeted comparisons and have no statistical or solver-speed interpretation.

| Judge | Case | No skill | Earlier | New | New minus no skill | New minus earlier |
|---|---|---:|---:|---:|---:|---:|
| 1 | m1 | 8 | 8 | 8 | +0 | +0 |
| 1 | m2 | 8 | 8 | 8 | +0 | +0 |
| 1 | m3 | 8 | 8 | 8 | +0 | +0 |
| 1 | Total / 24 | 24 | 24 | 24 | +0 | +0 |
| 2 | m1 | 8 | 8 | 8 | +0 | +0 |
| 2 | m2 | 8 | 8 | 8 | +0 | +0 |
| 2 | m3 | 8 | 8 | 8 | +0 | +0 |
| 2 | Total / 24 | 24 | 24 | 24 | +0 | +0 |

Each judge recorded 0 wins, 3 ties and 0 losses against each control. All three conditions reached the ceiling. Neither comparison met the preregistered threshold of a two-point gain and wins on at least two questions with no fatal or additional unsupported cases. No fatal errors, unsupported assertions or length violations were marked for any arm. No claim of superiority.

Frozen inputs, SHA-256

- Questions `88c882126a53da5dbd59f237520345e5d512a70d6517220e2e8f2bd17a4a682f`
- Rubric `77e7e8ef183c1ab054c85a64abe22b4ad1dd89989ac1bcb68292722e59be2638`

## Frozen-copy check for the first four cases · 2026-12-12

Both judges saw the same text for every answer after unblinding. The new arm's q2 file changed one second after the anonymous packets were written. Its 533-character text in both packets is the scored version (UTF-8 SHA-256 `bc652320a0bd390b24682e43d955c0bc3ef75ee4a5b64c0b294b1e78f1676551`). The 545-character revision is unscored (`fd5b01e53422516c6fec66f28cf97ee79f4660e88e0acaa3a334f3b6f876f7b8`). The unchanged 7/8 applies to the frozen sample. All six answers per arm in the later trial matched the two masked copies.
