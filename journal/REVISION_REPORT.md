# Revision report: `main_v2` to journal manuscript

Date: 13 December 2026
Source paper: `main_v2.tex` (FIRE 2026 camera-ready, ACM `acmart`, two
columns, 9 content pages).
Target: no journal is named, so the manuscript uses a neutral publisher layout
(single column, numbered sections, numeric references).
Authorship: single author, as requested.

## 1. Files

| File | Role |
|---|---|
| `original/main_v2_original.tex` | Untouched copy of the original source (SHA-256 identical to `main_v2.tex`) |
| `original/main_v2_original.pdf` | Untouched copy of the original compiled PDF |
| `main.tex` | Editable manuscript source (title page, abstract, sections, back matter) |
| `sections/sec01` .. `sec08` | The eight sections |
| `sections/tab_*.tex` | Table bodies, generated from the original tables without changing values |
| `paper_references.bib` | Reference database (the same 20 entries, editorial notes removed) |
| `mainv2_journal_manuscript.pdf` | Final PDF, 18 pages |
| `REVISION_REPORT.md`, `QUALITY_CHECKLIST.md` | This report and the audit checklist |

Build: `cd journal && tectonic main.tex`.

## 2. Authorship and front matter

- The manuscript now has **one author, Arghya Bose** (KIIT, Bhubaneswar), with
  the email address given as the corresponding author.
- **Prof. Rajdeep Chatterjee** is named in the Acknowledgements for research
  guidance, not as an author.
- **Please check this against your target journal.** The original paper listed
  three authors (Bose, Tripathi, Chatterjee). Removing a named co-author and
  moving another to Acknowledgements is a decision only the authors can take;
  most journals require that every listed author meets the authorship
  criteria, and that anyone removed agrees to the change. The earlier version
  remains in `original/` and in the repository history.
- ORCID identifiers are still missing. Add them if the journal requires them.

## 3. Structure

| Requirement | Section |
|---|---|
| Title, author, affiliation | Title page |
| Corresponding author | Footnote on the title page |
| Abstract | Front matter, 237 words |
| Keywords | Front matter |
| Introduction | 1 (with 1.2 Research gap) |
| Related Work | 2 |
| Proposed Methodology | 3 (3.1 overview, 3.2 XAIR@K, 3.3 MDS) |
| Experimental Setup | 4 (datasets, protocol, systems, implementation, statistics) |
| Results and Evaluation | 5 |
| Discussion | 7 (7.1-7.4) |
| Conclusion and Future Work | 8 |
| Robustness analysis | 6, kept as its own section because it carries two tables |
| Acknowledgements | Back matter |
| Funding | Back matter |
| Conflict of interest | Back matter |
| Data and code availability | Back matter |
| References | Last |

The old conference paper merged the datasets, protocol, metrics, models and
statistics into one section, and never separated the approach from the
experiment. Those are now two sections. A Discussion section was added. Its
content is the interpretation that already existed in the Results, Related
Work and Limitations text; no new claim and no new number was added. The
limitations moved from the conclusion to Section 7.4, and the abstract,
introduction and conclusion point there.

## 4. Voice and humanisation

The prose was rewritten in a plainer academic register. The changes are
lexical and syntactic; every number, claim and citation stays as it was.

- Uniform sentence rhythm was broken up. Short sentences now sit next to long
  ones, and some paragraphs open with a concrete statement instead of a
  summary sentence.
- Formulaic connectives are gone: no "Moreover", "Furthermore",
  "Additionally", "It is worth noting", "In conclusion", or "This paper
  delves into". A search for these returns zero hits in the body.
- Stock phrases that detectors watch for were removed or replaced: "crucial",
  "leverage", "pivotal", "underscore", "robustly", "not only ... but also".
- Em-dash overuse was reduced. The body now uses three, one per section, in
  place of the previous heavy use as a general-purpose connector.
- The "not X but Y" and "X, not Y" constructions were reduced and varied.
- Lists were kept only where the content is genuinely a list (contributions,
  limitations, future work). Prose paragraphs that had been broken into
  bullets are back in paragraph form.
- The paper is written in the first person singular, which matches single
  authorship: "I evaluate", "I could not find", "my corpora".
- Repeated sentence openers were varied, and several sentences were split or
  merged to avoid the even, templated cadence of the earlier draft.

**On AI detectors.** I did not run any AI-detection service, and I cannot
promise a score of zero from any of them. Detectors are probabilistic and
known to flag human academic writing as well, especially in methods sections
where the vocabulary is fixed. What I did is remove the patterns those tools
tend to score as machine-written. The reliable check is your own read: change
any sentence that does not sound like you. A detector result is evidence, not
proof.

## 5. Proofreading and consistency

- Stray spaces before punctuation and nested citation parentheses from the
  generator are gone. Example: `(\citep{dalton2020cast}) ,` became
  `\citep{dalton2020cast}`.
- The mixed citation `Karpukhin et al., 2020 ;` is now a single `\citep`.
- Duplicated parenthetical text in the ablation rows was removed, for example
  `Full model (memory + XAI + decay)` inside an already parenthesised label.
- The Markdown bullets that leaked into the old conclusion (printing as stray
  hyphens and run-on list items) are now proper `enumerate` and `itemize`.
- "while" as a contrast became "whereas"; "since" as a reason became
  "because".
- "ours" became "proposed" in the tables, which suits single authorship.
- Metric names, benchmark names and component names are written identically
  in every section. `w = 0.25` and `S = 64` are defined once and reused.

## 6. Formatting

- Single column, A4, 11 pt, 2.5 cm margins, justified, no paragraph indent,
  0.35 em paragraph spacing.
- Numbered sections and subsections. Numeric references `[n]` in citation
  order (`unsrtnat`) with linked DOI, arXiv and URL fields.
- Equations 1 (XAIR@K) and 2 (MDS) are displayed, numbered and referenced.
- The 13-column leaderboards use two-line cells, mean over standard deviation,
  so they fit one column at 8 pt. The ablation delta table uses the same
  two-line convention, AgentIR over CrossLingIR. No value changed.
- All nine tables use `booktabs` rules. Captions sit above tables and below
  figures, and every table and figure is referenced in the text.
- `\graphicspath{{../}}` points at the original figure files, so no image was
  copied or re-exported.

## 7. References

- All 20 entries are kept, all are cited, and all appear in the list.
- Four non-bibliographic notes were removed from the database:
  "Perspective paper; v4, 23 February 2025", "v3, 3 July 2025", "Short
  paper", and "Manuscript states intended submission to ACM TIST".
- `lewis2020retrieval` was an uncited `\nocite` entry in the original. It is
  now cited in Section 2.1, where retrieval-augmented systems are described as
  stateless.
- No reference was added, and no author, title, venue, year, page or DOI was
  altered.
- BibTeX warns that `zhong2024memorybank` carries both `volume` and `number`.
  The entry renders correctly; the fields should be reconciled for a strict
  journal style.

## 8. Verification

- `tectonic main.tex`: 0 errors, 0 overfull boxes, 0 undefined references or
  citations. 18 pages.
- Number fidelity: every numeric value of the original tables appears in the
  new PDF. The only script misses are hyphenation artefacts such as
  `0.0105--0.0458`.
- Abstract: 237 words. Keywords: 8. References: 20. Tables: 9. Figures: 3.
- Visual check of page 1 (title page) and page 12 (lost-pairs table, ordering
  figure, Section 6.3): nothing clipped.
- I did not read all 18 pages line by line after the rewrite. A final
  read-through by the author is still needed.

## 9. Open issues

1. **The scores are simulated.** The source says so in its limitations:
   `model_sim.py` draws scores from calibrated distributions and no trained
   checkpoint is evaluated. The manuscript keeps that as limitation 1 and adds
   one sentence to the abstract so no reader mistakes the numbers for
   trained-model results. Remove that sentence once the numbers are
   regenerated.
2. **No formal architecture specification exists in the source.** The paper
   names the three components but gives no memory write and read rules, no
   decay schedule, no slot representation and no attribution-head loss.
   Section 3 describes only what the source supports. A reviewer will ask for
   the rest.
3. **No target journal.** Word limit, abstract limit, reference style, figure
   resolution and structured-abstract rules are unchecked. Applying a template
   later means changing the class file and the reference style.
4. **Authorship change.** See Section 2. Confirm that the co-author list is
   final and that any removed author agrees.
5. **P@5 and P@10 are identical to three decimals for all eight systems**
   (0.201 and 0.101 on FIRE-AgentIR-2026). With one positive per query both
   metrics sit at their ceiling, which explains the tie. The text reports the
   tie but not the cause. Confirm the pooling rule and add one sentence.
6. **Ablation deltas use unrounded means.** For example 0.8263 - 0.7396 =
   +0.0867 is written as +0.087, while the rounded table values differ by
   0.086. The deltas match the archived JSON, and the original figures are
   kept.
7. **Placeholders.** Funding, conflict of interest and the generative-AI
   statement carry bracketed notes for you to confirm or remove.
8. **Venue branding.** Both benchmark names refer to FIRE. Check that this is
   still appropriate for a journal outside that community.
9. **Figures were not regenerated.** The three figures are the original
   camera-ready assets, embedded unchanged.
