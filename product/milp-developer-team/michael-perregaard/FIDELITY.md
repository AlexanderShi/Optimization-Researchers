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
