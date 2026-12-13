# Final quality checklist

Audit of `mainv2_journal_manuscript.pdf` against the manuscript requirements.
Status: PASS, WARN (checked, needs an author decision), or FAIL (not met).

| # | Requirement | Status | Evidence / note |
|---|---|---|---|
| 1 | Abstract represents the paper | PASS with caveat | 249 words; background, gap, method, findings, conclusion, and one sentence on the status of the numbers. The caveat is issue 1 of the revision report. |
| 2 | Introduction establishes the research problem | PASS | Sections 1.1 (motivation) and 1.2 (research gap). |
| 3 | Research gap is explained | PASS | Section 1.2, taken from the original gap paragraph. |
| 4 | Methodology is consistent with the implementation | WARN | Metric equations and the ablation registry match the code and the archived results. The source has no formal specification of the memory write/read rules, the decay schedule or the attribution head; the manuscript does not invent them (revision report, issue 2). |
| 5 | All experimental results are genuine | FAIL (disclosed) | The scores are harness outputs from calibrated distributions, not trained models. Disclosed in the abstract, in Section 4.4 and in limitation 1. Regeneration from checkpoints is required before citation. |
| 6 | All numerical values are consistent | PASS | Script check: every value of the original tables is present in the new PDF. Deltas use unrounded means (issue 6). |
| 7 | Figures and tables are numbered correctly | PASS | 9 tables (dataset statistics, system registry, 2 leaderboards, 2 ablation, 1 delta table, correction counts, lost pairs) and 3 figures; sequential numbers, every one referenced in the text. |
| 8 | Equations are correctly formatted | PASS | Equations 1 (XAIR@K) and 2 (MDS), numbered and referenced. Symbols defined in the text. |
| 9 | In-text citations all appear in the list | PASS | 20 citations, 20 entries, no undefined citation. |
| 10 | References are genuine and verifiable | PASS (inherited) | The 20 entries were verified in the original project; no entry was added or altered beyond removing four internal notes. One BibTeX field warning (issue 8 of the report). |
| 11 | No unsupported claims | PASS | The Discussion adds no number and no claim beyond the Results, Related Work and Limitations text. The new statement in Section 2.1 is supported by its citation. |
| 12 | No contradictions between sections | PASS | Deliberateness checked: the shallow-cutoff tie, the fragile comparison families and the simulated harness are stated in the same terms in the abstract, results, discussion and conclusion. |
| 13 | Conclusion is consistent with the findings | PASS | Three findings restated with the same numbers; scope limited to the harness and the two benchmarks (Section 8.1). |
| 14 | No remaining spelling or grammar errors | PASS (checked) | Proofread pass 1 completed; no spelling errors found in the rebuilt text. A native-speaker read of the final PDF is still recommended. |
| 15 | Manuscript follows applicable journal guidelines | WARN | No target journal was specified, so a neutral layout is used: single column, numbered sections, numeric references, 249-word abstract, tables and figures referenced in text. Journal-specific limits are unchecked (issue 3). |

## Deliverables

| Deliverable | File | Status |
|---|---|---|
| 1 Original backup | `original/main_v2_original.tex`, `original/main_v2_original.pdf` | Done (byte-identical copy) |
| 2 Refined journal manuscript | `mainv2_journal_manuscript.pdf` | Done (19 pages) |
| 3 Editable source | `main.tex`, `sections/*.tex`, `paper_references.bib` | Done (LaTeX) |
| 4 Final PDF | `mainv2_journal_manuscript.pdf` | Done |
| 5 Revision report | `REVISION_REPORT.md` | Done |
| 6 Quality checklist | `QUALITY_CHECKLIST.md` | This file |

## Not done, by design

- No new experiment, model, dataset or reference was added.
- No number was changed.
- No journal template was applied, because no journal was named.
