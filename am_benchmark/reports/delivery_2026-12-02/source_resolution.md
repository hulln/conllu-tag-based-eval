# AM benchmark source resolution

Generated 2026-12-02T18:59:00+01:00. This is a read-only source-data investigation; no model evaluation was run.

## A. Executive conclusion

The 117 physical prediction files encode **57 source-named runs** and resolve to **56 canonical logical prediction runs** after Aaron's NL naming clarification. AM's `_clean` choice is available for every run, and **57/57 clean files pass** the strengthened CoNLL-U/evaluator structural gate.

**Use 56 canonical clean predictions structurally:** 36 spaCy/Stanza runs are the recommended initial-debugging subset, while 20 other structurally usable runs remain provisional because their results may change. 0 source-named run(s) are excluded as wrong-language content.

Aaron's six supplied gold files are authoritative for this handoff. All six canonical language/test cohorts are therefore gold-ready.

## B. Physical source-file inventory

A logical run is the language plus model, training condition, and test condition encoded in a filename; raw, clean, numbered, and nonstandard variants are physical representations of that run.

| Language | All regular files | `.conllu` | Logical runs | Numbered copies | `.conllu_` alternates |
|---|---:|---:|---:|---:|---:|
| EN | 40 | 36 | 18 | 0 | 4 |
| NL | 37 | 37 | 19 | 0 | 0 |
| SL | 40 | 40 | 20 | 0 | 0 |
| **Total** | **117** | **113** | **57** | **0** | **4** |

The complete one-row-per-run inventory and selection decision is in `canonical_predictions.tsv`.
The two source-name collisions created by NL normalisation are recorded in `excluded_or_ambiguous_files.tsv`; no distinct usable output was silently discarded.

## C. Duplicate and copy analysis

All **0 numbered copies** are byte-identical to their same-directory unnumbered counterparts; mismatches found: **0**. They are download/copy artifacts, not independent model runs.

Cross-language exact SHA-256 groups found: **0**.

- None.

Cross-language exact ID/FORM surface groups found: **0**. Surface identity is used as corroborating evidence, not as a general language detector.

## D. Raw versus clean findings

Across 57 raw/clean pairs: **31 are byte-identical**, **21 have annotation-only changes**, and **4 change sentence/token ID structure**.

A further 1 pair(s) have another non-structural change type.

The structural cleaning is concentrated in these runs:

| Language | Model | Training | Test | Changed fields |
|---|---|---|---|---|
| NL | postelein | writtenandspokentrain | spokentest | ID=68, HEAD=229, DEPREL=158 |
| NL | spacy | default | spokentest | ID=68, HEAD=1011, DEPREL=962 |
| NL | stanza | default | spokentest | ID=68, HEAD=69, DEPREL=15 |
| NL | stanza | default | spokentest | ID=68, HEAD=69, DEPREL=15 |

The raw structural gate flags 25 logical raw files, while their clean counterparts pass. Raw finding counts by rule: **dependency_cycle=205, duplicate_ordinary_id=12, missing_head_target=5, ordinary_id_gap=32, root_count=1483, self_loop=54**. Cleaning therefore includes evaluator formatting, meaningful token renumbering, and dependency repair; it is not merely whitespace normalization.

## E. Selected clean predictions pass the strengthened structural gate

The gate checks UTF-8 and 10 columns; ordinary, MWT, and empty-node ID syntax (including legal `0.1`); sequential ordinary IDs; valid/non-dangling HEAD values; self-loops; longer dependency cycles; exactly one root; MWT component placement; empty-node base/order consistency; non-empty FORM values; and the final blank line required by the existing evaluator.

**Result: 57/57 unnumbered clean candidates pass with zero findings.** This establishes evaluator-oriented structural safety, not full Universal Dependencies conformance and not correctness against gold annotations.

Independent parser cross-check: the repository's existing CoNLL-U evaluator loader accepted **57/57** clean candidates. Only its load/validation path was called; no evaluation or scoring function was run.

## F. Dutch normalisation, duplicates, and invalid files

Aaron confirmed that NL `dialecttest` and `spokentest` name the same test cohort, so both are canonicalised to `spokentest`. This creates one duplicate logical key:

- Stanza/default: the dialect- and spoken-named clean files are byte-identical; the spoken-named file is retained and the dialect-named copy is an audited exact alias.

- None.

The seven NL raw files with malformed sentence numbering are retained as immutable evidence but are superseded by structurally clean `_clean` versions. Every noncanonical physical file and its reason is listed in `excluded_or_ambiguous_files.tsv`.

## G. The four EN `.conllu_` files are unexplained alternates

None is selected. Each has a normal raw and clean counterpart, and the normal raw equals clean.

| Alternate | Equals raw/clean | Same ID structure | Differences from raw |
|---|---|---|---|
| `source_2026-12-02/EN/stanza_writtenandspokentrain_spokentest.conllu_` | False | True | LEMMA=21 |
| `source_2026-12-02/EN/stanza_writtenandspokentrain_writtentest.conllu_` | False | True | LEMMA=42 |
| `source_2026-12-02/EN/stanza_writtentrain_spokentest.conllu_` | False | True | LEMMA=31 |
| `source_2026-12-02/EN/stanza_writtentrain_writtentest.conllu_` | False | True | LEMMA=72, HEAD=1 |

Because these versions change real annotations—including a HEAD change in one file—renaming them or treating them as canonical would destroy provenance rather than resolve it.

## H. Gold-file readiness

The six files under `source/gold/` are Aaron's authoritative benchmark handoff. Existing repository gold files are retained below only for comparison.

| Candidate | Intended cohort inferred from repository docs | Sentences | Ordinary tokens | Structure matches | ID/FORM surface matches | `sent_id` matches |
|---|---|---:|---:|---:|---:|---:|
| `../data/gold/sl_ssj-ud-dev.conllu` | SL writtentest (10 selected runs) | 1250 | 26500 | 0 | 0 | 0 |
| `../data/gold/sl_ssj-ud-test.conllu` | SL writtentest (10 selected runs) | 1282 | 25442 | 10 | 10 | 5 |
| `../data/gold/sl_sst-ud-test-pog.conllu` | SL spokentest (10 selected runs) | 420 | 11443 | 0 | 0 | 0 |
| `../data/gold/sl_sst-ud-test-stan.conllu` | SL spokentest (10 selected runs) | 420 | 11443 | 0 | 0 | 0 |
| `../data/gold/sl_sst-ud-test.conllu` | SL spokentest (10 selected runs) | 432 | 11443 | 10 | 10 | 5 |
| `source/gold/en_gold_test_spoken_final_clean.conllu` | EN spokentest (9 selected runs) | 583 | 11112 | 4 | 4 | 4 |
| `source/gold/en_gold_test_written_final_clean.conllu` | EN writtentest (9 selected runs) | 881 | 17285 | 4 | 4 | 4 |
| `source/gold/nl_gold_test_spoken_final_clean.conllu` | NL spokentest (9 selected runs) | 6196 | 53069 | 4 | 4 | 4 |
| `source/gold/nl_gold_test_written_final_clean.conllu` | NL writtentest (9 selected runs) | 2357 | 40041 | 4 | 4 | 4 |
| `source/gold/sl_gold_test_spoken_final_clean.conllu` | SL spokentest (10 selected runs) | 432 | 11443 | 10 | 10 | 5 |
| `source/gold/sl_gold_test_written_final_clean.conllu` | SL writtentest (10 selected runs) | 1282 | 25442 | 10 | 10 | 5 |

The handoff itself establishes benchmark authority. Dataset identities and exact/compatible alignment evidence are recorded more fully by `build_gold_requirements.py`.

## I. Exact recommendation for what to use

1. Use the **36 selected spaCy/Stanza `_clean.conllu` files** marked `USE FOR INITIAL DEBUGGING` in `canonical_predictions.tsv` for the authoritative stable evaluation.
2. Retain the **20 other selected clean files** as structurally usable but provisional; their status is `DEFER / RESULT MAY CHANGE` pending result-stability confirmation.
3. Exclude every numbered copy, every raw file, and every `.conllu_` alternate from canonical selection.
4. Wrong-language exclusions in this delivery: 0.
5. Use the six Aaron-supplied gold files for authoritative evaluation.

## J. Resolved decisions and remaining metadata

Gold availability, NL spoken/dialect naming, and treatment of the wrong-language Trankit file are resolved. The exact source release for EN and NL gold remains descriptive metadata rather than an evaluation blocker; the handoff files and their checksums are authoritative. The four EN `.conllu_` alternates remain excluded, and non-spaCy/Stanza families remain provisional.

### Reproducibility note

Run `python3 scripts/resolve_source.py --source-dir source_2026-12-02 --report-dir reports/delivery_2026-12-02` from `am_benchmark/`. The script reads source and gold candidates, writes only these reports, and performs no evaluation or repair.
