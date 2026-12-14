# Journal submission readiness checklist

Audit of `mainv2_journal_manuscript.pdf` (22 pages, 12 figures, 11 tables)
against the required journal structure and standards. Status: PASS, WARN (checked, needs an author
decision), FAIL (not met).

## Structure

| # | Required element | Status | Note |
|---|---|---|---|
| 1 | Title | PASS | Unchanged; it still names the agent and both task settings. |
| 2 | Author name and affiliation | PASS | Arghya Bose, KIIT (Deemed to be University), Bhubaneswar, Odisha, India, with a guidance line for Prof. Rajdeep Chatterjee. |
| 3 | Corresponding author | PASS | Email on the title page and a corresponding-author footnote. |
| 4 | Abstract | PASS | 237 words; background, gap, method, findings, status of the numbers. |
| 5 | Keywords | PASS | Eight terms taken from the paper's own vocabulary. |
| 6 | Introduction | PASS | Section 1, with 1.1 motivation and 1.2 research gap. |
| 7 | Related Work | PASS | Section 2, six subsections. |
| 8 | Proposed Methodology | PASS | Section 3, with two numbered equations. |
| 9 | Experimental Setup | PASS | Section 4, five subsections. |
| 10 | Results and Evaluation | PASS | Section 5, leaderboard and ablation. |
| 11 | Discussion | PASS | Section 7, four subsections including limitations. |
| 12 | Conclusion and Future Work | PASS | Section 8. |
| 13 | Acknowledgements | PASS | Credits Prof. Rajdeep Chatterjee, matching the guidance line on the title page. |
| 14 | Funding statement | WARN | Full statement present; the author should confirm it. |
| 15 | Conflict of interest | WARN | Full statement present; the author should confirm it. |
| 16 | Data and code availability | PASS | Section with the repository URL and the reproduction route. |
| 17 | References | PASS | 20 entries, numeric, all cited. |

## Formatting and publication standards

| # | Requirement | Status | Note |
|---|---|---|---|
| 1 | Journal author guidelines | WARN | No journal selected, so no guideline set was applied. |
| 2 | Official publisher template | WARN | Not used, for the same reason. The source is a neutral `article` class; the swap is a class change. |
| 3 | Not assumed to be IEEE | PASS | Single column, numbered sections, numeric citations. |
| 4 | No invented details | PASS | No author, credential, reference or result was invented. |
| 5 | Findings preserved | PASS | Every table value is unchanged; a script check confirms each one appears in the PDF. |
| 6 | Attribution | PASS | All 20 sources cited; the Acknowledgements credits the research guidance. |
| 7 | Plagiarism and citation consistency | WARN | Citation consistency checked (20 cited, 20 listed). No plagiarism tool was run here; run one before submission. |
| 8 | No claim of acceptance or indexing | PASS | No such claim appears. |
| 9 | Abstract accurately represents the paper | PASS with caveat | The last sentence discloses that the scores come from the harness (open issue 1 of the revision report). |
| 10 | Methodology matches the implementation | WARN | Metric equations and the ablation registry match the code. The memory write/read rules, decay schedule and attribution-head design are not in the source and were not invented. |
| 11 | Results are genuine | FAIL (disclosed) | The scores are harness outputs from calibrated distributions. Disclosed in the abstract, Section 4.4 and limitation 1. Regenerate before citing. |
| 12 | Numerical consistency | PASS | Script check on all original table values. Deltas use unrounded means. |
| 13 | Figures and tables numbered and referenced | PASS | 11 tables, 12 figures, sequential, each referenced in the text. |
| 13a | Figures carry scientific content | PASS | Architecture, corpus composition, pipeline, leaderboard, proposed metrics, per-seed spread, metric relation, ablation heatmap, fold distributions, rank stability, paired-difference forest, correction counts. |
| 13b | Graphs use genuine data | PASS | Every plotted value is read from `results/` by `scripts/make_journal_figures.py`. |
| 13c | Schematics not presented as evidence | PASS | Figs. 1 and 3 are captioned as design drawings. |
| 13d | No fabricated curves | PASS | Confusion matrix, PR curve, ROC curve and loss curves are omitted because no per-sample scores or training runs are archived. |
| 13e | Visual consistency | PASS | One typeface, one palette, 300 dpi, no in-figure titles, panel labels (a)-(d). |
| 13f | Figure data match the code | PASS | The turn-difficulty curve now follows `_build_agent_text()`, and every other plotted value is read from `results/`. |
| 13g | Undefined metric cells marked | PASS | The 0.000 cells for XAIR@10 and MDS are flagged as a convention in Section 5.2 and in the three ablation tables. |
| 14 | Equations formatted and referenced | PASS | Equations 1 and 2, numbered, symbols defined. |
| 15 | Citations complete | PASS | 0 undefined citations or references. |
| 16 | References verifiable | PASS (inherited) | The 20 entries were verified in the original project; four internal notes were removed and nothing was added. |
| 17 | No unsupported claims | PASS | The Discussion adds no number and no claim beyond Results, Related Work and Limitations. |
| 18 | No contradictions between sections | PASS | The shallow-cutoff tie, the fragile families and the simulated harness are worded the same way throughout. |
| 19 | Conclusion matches the findings | PASS | Three findings restated with the same numbers; scope limited to the harness and the two benchmarks. |
| 20 | Spelling and grammar | PASS | Proofread pass complete; no spelling errors found in the rebuilt text. A native-speaker read is still recommended. |
| 21 | Consistent terminology | PASS | Metric, benchmark and component names checked by search. |
| 22 | Professional typography | PASS | 11 pt, 2.5 cm margins, justified, consistent spacing, page numbers. |
| 23 | Human voice | WARN | Rewritten in a plainer, varied academic register with first-person singular (Section 4 of the revision report). No AI detector was run, so a zero score is not claimed. |
| 24 | Authorship | WARN | Single author with Prof. Rajdeep Chatterjee in Acknowledgements, as requested. The original paper listed three authors; confirm the change with everyone involved. |

## Deliverables

| Deliverable | File | Status |
|---|---|---|
| Original backup | `original/main_v2_original.tex`, `.pdf` | Done (byte-identical) |
| Editable manuscript | `main.tex`, `sections/*.tex` | Done |
| Figures | 12 named PNGs in `figures/` at 300 dpi, plus `scripts/make_journal_figures.py` | Done |
| Tables | `sections/tab_*.tex`, plus the capability and metric tables | Done |
| Final PDF | `mainv2_journal_manuscript.pdf` | Done (22 pages) |
| Proofreading and formatting report | `REVISION_REPORT.md` | Done |
| Readiness checklist | `QUALITY_CHECKLIST.md` | This file |

## Before you submit

1. Choose the journal, then apply its template, reference style and limits.
2. Regenerate every number from trained checkpoints, and delete the abstract
   sentence that discloses the harness.
3. Add ORCID identifiers and confirm the funding, conflict-of-interest and
generative-AI statements (the bracketed notes are gone; the wording is now a
full declaration you can accept or change).
4. Confirm the author list and the acknowledgement wording.
5. Run your own plagiarism check.
6. Read the PDF once yourself and rewrite any sentence that does not sound
   like you.
