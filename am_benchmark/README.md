# AM multilingual CoNLL-U benchmark

## Purpose

This directory adapts the repository's existing interactive CoNLL-U evaluation
platform to Aaron Maladry's multilingual benchmark. Prediction preparation is
separated from evaluation so source provenance, gold correspondence, exclusions,
and result status remain auditable.

## Current state (delivery of 2 December 2026)

Aaron's final delivery is unpacked in `source_2026-12-02/` (gitignored); its
reports are in `reports/delivery_2026-12-02/`. The first delivery (August 2026,
`source/`) and its reports in `reports/` are kept unchanged as history.

- 117 files encode 57 source-named runs, which resolve to **56 canonical runs**.
  NL Stanza default exists under both `dialecttest` and `spokentest`; the two
  files are byte-identical and count once.
- The unnumbered `_clean.conllu` file is canonical for every run. All 57 clean
  files pass the structural gate and the evaluator's loader; no file is excluded.
- All 56 runs match their gold cohort's sentences, word forms and text spans.
- Every system in the delivery is treated as final: Aaron called it the complete
  set of models (email of 2 December 2026). The manifest records this with
  `--final-system`/`--final-reason`.
- The unchanged evaluator scores all 56 runs, identically on repetition
  (`reports/delivery_2026-12-02/authoritative_results.tsv`). The 36 spaCy/Stanza
  runs have byte-identical inputs to the first delivery and reproduce its
  published scores exactly.
- `scripts/audit_labels.py` and `scripts/audit_layer_coverage.py` flag only the
  known spaCy issues (`reports/label_audit.md`). No column is copied from gold.

The full audit trail and the open questions are in
`notes/2026-12-01-audit-and-plan.md`.

## Workflow

~~~mermaid
flowchart TD
    A[Delivery source_2026-12-02] --> B[Audit and resolution]
    B --> C[57 source-named runs]
    C --> D[NL spoken/dialect normalisation]
    D --> E[56 canonical runs, all final]
    G[6 authoritative supplied gold cohorts] --> V[Prediction/gold compatibility]
    E --> V
    V --> L[Label and layer-coverage audits]
    L --> R[56 deterministic results]
    R --> U[Interface data: results, diagnostics, layers, examples]
~~~

## Benchmark dimensions

The values are derived from `reports/delivery_2026-12-02/canonical_predictions.tsv`.
Not every combination occurs.

| System | Display name | Languages | Training conditions |
|---|---|---|---|
| `postelein` | POSTELEIN (Aaron's pipeline) | EN, NL, SL | writtenandspokentrain |
| `spacy` | spaCy | EN, NL, SL | default, writtentrain, writtenandspokentrain |
| `stanza` | Stanza | EN, NL, SL | default, writtentrain, writtenandspokentrain |
| `trankit` | Trankit | EN, NL, SL | writtenandspokentrain |
| `UDpipe2` | UDPipe 2 | EN, NL | default |
| `UDpipessj`, `UDpipesst` | UDPipe (SSJ model), UDPipe (SST model) | SL | default |

Test conditions are `writtentest` and `spokentest`. The original NL `dialecttest`
label survives only in provenance fields.

## Gold readiness

Six authoritative gold cohorts, unchanged since August (`source/gold/`):

| Gold cohort | Runs | Supplied file |
|---|---:|---|
| EN written | 9 | `source/gold/en_gold_test_written_final_clean.conllu` |
| EN spoken | 9 | `source/gold/en_gold_test_spoken_final_clean.conllu` |
| NL written | 9 | `source/gold/nl_gold_test_written_final_clean.conllu` |
| NL spoken | 9 | `source/gold/nl_gold_test_spoken_final_clean.conllu` |
| SL written | 10 | `source/gold/sl_gold_test_written_final_clean.conllu` |
| SL spoken | 10 | `source/gold/sl_gold_test_spoken_final_clean.conllu` |

The supplied SL written file is byte-identical to the repository's SSJ gold.
The supplied SL spoken file is structurally identical to the repository's SST
gold but not byte-identical: it adds metadata and changes 10 `MISC` values.

## File map

- `source/` — the first delivery (August 2026), and `source/gold/`, the
  authoritative gold. `source_2026-12-02/` — the current delivery. All
  transferred inputs are gitignored.
- `scripts/` — audit, resolution, gold mapping, evaluation, and UI build tools.
- `reports/delivery_2026-12-02/` — the current delivery's resolution, manifests,
  gold mapping and `authoritative_results.tsv`.
- `reports/*.tsv`, `reports/source_resolution.md` — the first delivery, kept for
  traceability (`authoritative_spacy_stanza_results.tsv` has its 36 stable rows).
- `reports/label_audit.md`, `reports/testset_identification.md`,
  `reports/kd_written_table_crosscheck.md` — investigations.
- `notes/` — feedback, correspondence summaries, audit and plan.
- `../tables/am_benchmark/` — the first interface and the shared generated data.
  `../tables/am_benchmark_v2/` — the current interface, which reads that data.

## Reproduce and view

From `am_benchmark/`, with `R=reports/delivery_2026-12-02`:

~~~text
python3 scripts/audit_source.py --source-dir source_2026-12-02 --report-path $R/source_audit.txt
python3 scripts/resolve_source.py --source-dir source_2026-12-02 --report-dir $R \
  --final-system spacy --final-system stanza --final-system trankit --final-system UDpipe2 \
  --final-system UDpipessj --final-system UDpipesst --final-system postelein \
  --final-reason "Aaron's email of 2 December 2026 calls this delivery the complete set of models."
python3 scripts/build_gold_requirements.py --report-dir $R
python3 scripts/audit_labels.py --canonical $R/canonical_predictions.tsv
python3 scripts/audit_layer_coverage.py --mapping $R/prediction_gold_mapping.tsv
python3 scripts/run_benchmark_evaluation.py --execute --initial-debugging-only --repeat-check \
  --mapping $R/prediction_gold_mapping.tsv --output $R/authoritative_results.tsv
python3 scripts/build_ui_data.py --input $R/authoritative_results.tsv
python3 scripts/build_diagnostics_data.py --mapping $R/prediction_gold_mapping.tsv
python3 scripts/build_layer_errors_v2.py --mapping $R/prediction_gold_mapping.tsv
python3 scripts/build_examples_data.py --mapping $R/prediction_gold_mapping.tsv
python3 scripts/build_examples_v2.py --mapping $R/prediction_gold_mapping.tsv   # NL spoken, local only
cd .. && python3 -m http.server 8000 --bind 127.0.0.1 --directory tables
~~~

The examples step reads the diagnostics and the layer files, so it runs after
them. Without options, every script reproduces the first delivery's reports.

Open `http://127.0.0.1:8000/am_benchmark_v2/`.

Sentence examples, including those behind the lemma and feature error rows, are
published only for cohorts whose treebank may be redistributed: EN written, EN
spoken, NL written, SL written and SL spoken (47 of the 56 runs). NL spoken has
none, because its corpus is not identified with enough confidence to establish
redistribution rights (`reports/testset_identification.md`).
`build_examples_v2.py` writes NL spoken examples into a gitignored folder for
local viewing only.
