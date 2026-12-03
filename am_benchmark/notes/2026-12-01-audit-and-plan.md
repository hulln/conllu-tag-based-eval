# Audit and implementation plan — 1 December 2026

## Where this stands (2 December 2026, published)

- **Done:** audit (§2), plan (§4), and all phases for the 2 December delivery:
  intake, validation and evaluation (§6); interface, labels, lemma/feature
  examples, QA and docs (§7).
- **Published 2 December 2026** (Phase 8): `main` at `7b3b151` and the wip start
  page (wip repo `f586a1a`, entry "v2, 30 Sep 2026, updated 2 Dec 2026"). The
  live page was checked: app, data and new example files are identical to the
  repository, and the Dutch spoken files return 404.
- **Sent to Aaron and KD (2 December 2026):** the new link, with a short note on
  the POSTELEIN scores and a question about the Dutch spoken licence (§8).
  Aaron replied (§9); answer sent 3 December 2026 (§10). Waiting for Aaron's reply.
- **Requested by Aaron:** comparing errors across selected models (§11). Nives
  answered on 3 December 2026. Not built; waiting for Aaron's reply.
- **Default taken, reversible:** every system in the 2 December delivery is
  treated as final, so the interface shows all 56 runs.
- **Still open:**
  - New spaCy files from Aaron (§9). Rerun the §6 and §7 steps when they arrive.
  - Dutch spoken sentences: Aaron says examples are fine with a reference, but the
    corpus licence is restricted (§9). Keep them unpublished until Aaron confirms
    (§10), and then publish a small selection only, not the current local files.
  - Aaron's visual guidelines, if there are any, for the final release (§10).
  - Whether the SL UDPipe models are UDPipe 2 (display names say "UDPipe (SSJ
    model)").
  - The other §5 questions. "POSTELEIN" in capitals was kept as the display name.
  - Not raised with Aaron: the lemmatiser observation (§7) and a possible copy
    error in Table 3 (§8).

Audit scope: nothing was regenerated, redeployed or sent, and no original data was
modified. Every check below was read-only; evaluator runs
were done in memory from a scratch script, with the unmodified
`scripts/conll18_ud_eval_tag-based.py`.

Labels used below: **[verified]** = checked today, with the evidence named;
**[inferred]** = follows from verified facts but not confirmed by Aaron or KD;
**[unknown]** = cannot be checked from here.

## 1. New correspondence

This repository is public, so the emails are summarised here, not quoted, and the
link to Aaron's shared folder is left out (it is in his email).

### KD, 12 October 2026

- The new version (v2) looks good, except that lemma and morphological
  (feature) error pairs do not open the pop-up with example sentences.
- Detailed comments (e.g. removing redundant text) are deferred until Aaron has
  supplied all data and looked at the current UX.

### Aaron, 26 November 2026

- His pipeline is now officially named **POSTELEIN** (POSTagging, fEature
  prediction, Lemmatisation and dEpendency INformation).
- Updated predictions are in his shared Drive folder. He removed "the one from a
  single model"; all predictions should now align, **except UDPipe 2 for Dutch
  spoken**, which went wrong.
- The tools now run as a single pipeline (bash script); reuse through TextLens
  is being discussed.
- POSTELEIN uses multilingual ModernBERT embeddings; monolingual alternatives
  (e.g. NeoBERT) are possible future work.

### Aaron, 2 December 2026

- He has added the **final version of the Dutch UDPipe 2 results** to the Drive
  folder. He believes that completes the models.
- He reports that the evaluation-tool link he has no longer works (see §2.1).
- He is extending the paper from a short to a long paper, possibly with room for
  error analysis.

**Deadline:** Aaron aims to finish the paper by the end of December 2026 for an ACL
(ARR) submission. Findings in §2.4 and §2.8 affect numbers in the paper's Table 3.
A long paper with error analysis makes the interface's error tables (Phase 5) and
the label-audit issues (§2.8) more relevant to it.

## 2. Findings

### 2.1 What changed since the version Aaron and KD saw

- **[verified] No code or data change.** No commit has touched `am_benchmark/`,
  `tables/am_benchmark/` or `tables/am_benchmark_v2/` since `f39f40f`
  (2026-09-30). Later commits are v6 (Slovenian CJVT table) and hosting only.
- **[verified] The link Aaron and KD have is dead.** Every path on
  `https://conllu-tag-based-eval-table.netlify.app/` returns Netlify's 404 "Not
  Found" page (checked 2026-12-01). Commit `0e75329` (2026-11-02) records that this
  Netlify site was replaced by `wip.nhull.eu`.
- **[verified] The prototype is live at `https://wip.nhull.eu/eval/am_benchmark_v2/`.**
  `index.html`, `app.js`, `analysis.js`, `styles.css` and the shared
  `am_benchmark/data/` files there are byte-identical to `HEAD`. The wip site
  builds from git-tracked `tables/` on `main` (`.github/workflows/update-wip.yml`).
- **[verified] Consequence of building from git:** the gitignored Dutch spoken files
  (`am_benchmark_v2/data/examples/*`, `am_benchmark_v2/data/layers/NL-spokentest-*`)
  return 404 on wip. Dutch spoken runs therefore show no lemma or feature error
  tables and no examples. This matches the licence policy.
- **[unknown]** Whether the old Netlify deploy (made from the local folder?)
  served those gitignored Dutch spoken files cannot be checked now that the site
  is gone. If it was deployed with the Netlify CLI from the working tree, they
  were public until early November.

### 2.2 Reproducibility of the published results

- **[verified]** All 36 rows of `reports/authoritative_spacy_stanza_results.tsv`
  reproduce exactly: 10 metrics × 36 runs = 360 values, 0 differences. Gold,
  prediction and evaluator SHA-256 all match the stored hashes.
- **[verified]** The six supplied gold files in `source/gold/` are byte-identical
  to the copies in the Windows Downloads folder.

### 2.3 Aaron's updated predictions

- **[verified] Not obtainable from here.** The Drive folder requires a Google
  sign-in (`embeddedfolderview` → 401; folder URL → redirect to sign-in). No new
  file exists locally; the newest file in `source/` is from 2026-08-26.
- **[verified] Old inventory (baseline for the comparison):** 261 physical files →
  80 source-named runs → 78 canonical runs (`reports/canonical_predictions.tsv`);
  36 spaCy/Stanza stable, 42 provisional. The old delivery already had **no**
  `NL UDpipe2 spokentest` file (only `writtentest`); EN has both.

### 2.4 Aaron's pipeline (POSTELEIN) in the old files

The provisional designation is **"Our"** in Aaron's paper Table 3
(`source/performance-written-kd-sent.png`: `Our (W)`, `Our (W+S)`, `Our (W+D)`).
Neither interface names it; the old files name its components.

- **[verified] `diaparser` = POSTELEIN's parser only.** Its files score 100.0 on
  UPOS, XPOS, AllTags and Lemmas, so those columns are gold copies. Its written-test
  LAS matches the "Our" LAS in all six cells: EN 91.9 (W) / 92.8 (W+S),
  NL 93.4 (W) / 93.1 (W+D), SL 93.5 (W) / 93.8 (W+S).
- **[verified] `singletaskXPOSclassification` = POSTELEIN's XPOS/feature tagger
  only.** UPOS, Lemmas and LAS are 100.0, so those columns are gold copies. XPOS and
  AllTags match "Our (W+S|W+D)" XPOS/Feats in all three languages (EN 98.7/98.7,
  NL 97.0/97.0, SL 97.4/97.4).
- **[verified]** No local written-test run reproduces the "Our" UPOS and Lemma
  values (EN 96.0/93.0, NL 98.0/95.0, SL 99.0/96.7).
- **[inferred]** `singletaskXPOS` (no "classification") is a further tagger variant;
  it may be "the one from a single model" that Aaron removed. To be checked against
  the new inventory.
- **Consequence:** the README's "78 structurally usable" is true structurally, but
  these 12 component runs (`diaparser`, `singletaskXPOS*`) are not complete
  predictions. Scoring them as whole runs would report gold copies as 100 %. They
  were never displayed, so nothing published is wrong.
- **[verified] Documentation error:** `reports/kd_written_table_crosscheck.md` says
  `Our (W)` and `Our (W+S)` are "KD's own system, for which we hold no predictions".
  They are Aaron's pipeline, and we hold its components.

### 2.5 KD's pop-up bug

- **[verified] Reproduced on the live page, all 36 runs** (Playwright, Chromium,
  1440 px): in Morphology, *Part of speech* rows open examples (except Dutch spoken,
  by licence policy); *Lemmas* and *Features* rows never do (0 activatable rows in
  all runs).
- **[verified] Cause: never implemented, not a regression.**
  `tables/am_benchmark_v2/analysis.js:2033-2077` builds both sections without an
  `onActivate` handler. The example files (`build_examples_data.py`) store only
  UPOS, XPOS and dependency patterns. The v2 README ("Rows in the feature and lemma
  tables do not open example sentences") and the QA prompt both list this as known.
  KD either did not see that note or expects the feature.

### 2.6 Other regression checks (live page)

- **[verified]** All 36 runs load with no application error; syntax relation and
  error-type rows open examples (EN, NL, SL); Escape closes the panel; no horizontal
  scroll at 360 px and 768 px.
- **[verified] Console noise:** every run load logs a 404 for
  `am_benchmark_v2/data/examples/index.json` (gitignored). The page handles it;
  the QA checklist asks for a clean console.
- **[verified] Gap:** Dutch spoken has no *Features* error table on the live page,
  because its layer file is gitignored as a whole for the lemma pairs. Feature pairs
  are labels only (`Case=Nom → Case=Acc`), which the feedback note treats as
  licence-safe.
- **[unknown]** Whether the 2026-09-29 QA review (`notes/qa/`, untracked) was run.
  No report was found.

### 2.7 Terminology

- **[verified]** The Dutch *test* label is normalised (`dialecttest` →
  `spokentest`). The Dutch *training* label is not: `diaparser` uses
  `writtenanddialecttrain`, all other Dutch runs `writtenandspokentrain`, and the
  paper writes `W+D`.
- **[inferred]** Same training data under two names. This needs Aaron's
  confirmation before it is merged.

### 2.8 Methodological issues still open (from `reports/label_audit.md`, 2026-09-26)

Still undecided; the v2 table only footnotes them (a/b/c):

- spaCy default writes `ROOT` instead of `root` (LAS lower by 2.9–8.3 points).
- English spaCy default uses ClearNLP labels, not UD (UAS/LAS not comparable).
- spaCy trained on W or W+S predicts no features (UFeats/AllTags/MLAS meaningless).
- Dutch spoken gold marks `Mood=Ind` and `PronType=Art`; Dutch written gold does not.
- The paper's "Feats" column is the evaluator's AllTags, not UFeats
  (`kd_written_table_crosscheck.md`, 9/9 vs 0/9).
- **[unknown]** Whether Aaron and KD were told. All of these affect the paper.

## 3. Confirmed requirements and optional improvements

**Confirmed (from correspondence or earlier decisions):**

1. Use Aaron's supplied `gold_` files.
2. Use the updated predictions; compare old and new inventories first.
3. Dutch `spoken` = `dialect`: one test cohort, one name.
4. Exclude invalid files (Dutch spoken UDPipe 2 per Aaron), and document each exclusion.
5. Keep EN/NL/SL × tools × training × test comparisons.
6. Rename Aaron's pipeline to POSTELEIN.
7. Lemma and feature error rows open example sentences (KD).
8. Dutch spoken sentences stay unpublished until its source and licence are known.

**Deferred by KD:** detailed UX comments, e.g. removing redundant text.

**Optional (proposed, not requested):** publish Dutch spoken feature errors without
its lemma pairs; remove the console 404; mention ModernBERT in the system
description.

## 4. Implementation plan

Each phase ends at a review point. Nothing is deployed or sent without approval.

### Phase 0 — now, no new data needed
- 0.1 Send Aaron and KD the working link
  (`https://wip.nhull.eu/eval/am_benchmark_v2/`). *Needs approval.*
- 0.2 Ask the questions in §5.

### Phase 1 — intake of the new delivery
- 1.1 Download the Drive folder as a zip (needs a signed-in browser). Unpack it
  into a new directory, e.g. `am_benchmark/source_2026-11-26/`. Never into
  `source/`, which stays the immutable baseline. Record the zip's SHA-256, the
  file list and the Drive modification dates in `reports/2026-11-26/intake.md`.
  Add `/am_benchmark/source_*/` to `.gitignore`.
- 1.2 Add `--source-dir` and `--report-dir` to `audit_source.py` and
  `resolve_source.py`, with defaults unchanged, so a rerun on the old `source/`
  reproduces the current reports byte-for-byte. Check that before using the new
  options.
- 1.3 Run the audit and resolution on the new directory into `reports/2026-11-26/`.
- 1.4 New script `compare_deliveries.py`, keyed on (language, model, training,
  test). For each run: added / removed / byte-identical / changed. For changed
  runs: column-level change counts and ID/FORM identity. Also: `_clean`
  vs raw availability, and naming (is it `postelein_*`? is `dialect` still used?).

### Phase 2 — validation of every new run
- 2.1 Language and test-set identity: ordered FORM fingerprint and `sent_id`
  sequence against the six gold cohorts (`testset_identification.md` hashes).
- 2.2 Token alignment and gold correspondence: the existing structural gate and
  evaluator compatibility (`build_gold_requirements.py`).
- 2.3 Label vocabulary: `audit_labels.py` on all runs.
- 2.4 New check, **gold-copy detection**: flag any annotation column that equals
  gold on 100 % of words (as in §2.4), and any column that is empty or `_`
  throughout. Flagged columns are reported as "not predicted", never scored.
- 2.5 Dutch spoken UDPipe 2: Aaron supplied a final version on 2 December.
  Validate it with 2.1–2.4 like every other run. Any earlier, broken version in
  the folder stays noncanonical, with its reason recorded in
  `excluded_or_ambiguous_files.tsv`. Exclude the final file only if it fails a
  check, and document that in the README and the interface's data notes. No
  repair or transformation.
- 2.6 Coverage matrix: language × system × training × test, marking missing,
  excluded and present runs. Check that every run used for *Compare with* has its
  other-modality counterpart.

### Phase 3 — evaluation (methodology unchanged)
- 3.1 Decide with Aaron which systems are final. Today `STABLE_MODELS =
  {"spacy", "stanza"}` is hard-coded in `run_benchmark_evaluation.py`. Replace it
  with an explicit list that cites Aaron's 26 November message, once confirmed.
- 3.2 Evaluate with the unchanged evaluator and `--repeat-check`, into a new
  results TSV. Keep the 36-row TSV. If the spaCy/Stanza files are byte-identical
  to the old ones, their scores must reproduce exactly. If they are not, report the
  differences before replacing anything.

### Phase 4 — POSTELEIN naming
- 4.1 One canonical model id `postelein`. If the new files still come as
  components, record the component names in provenance only.
- 4.2 Display label: add it to `LABELS.model` in `tables/am_benchmark_v2/app.js`
  (and `tables/am_benchmark/app.js` if v1 stays online). Use the spelling Aaron
  confirms ("POSTELEIN" or "Postelein").
- 4.3 Documentation: `am_benchmark/README.md` (systems list),
  `am_benchmark/scripts/README.md`, the reproducibility tab text, and a dated
  correction in `kd_written_table_crosscheck.md` (§2.4). Mention ModernBERT in the
  system description only if Aaron agrees; NeoBERT goes in these notes only.

### Phase 5 — lemma and feature examples (KD's report)
- 5.1 Generator: extend `build_examples_data.py` to write `lemma` and `feats`
  patterns, for allowlisted cohorts only, with the same alignment, the same
  25-example cap and the same pair definitions as `build_layer_errors_v2.py`.
  Store keys as arrays, not `__to__` strings, because lemmas can contain
  underscores. Version the schema.
- 5.2 Interface: add `onActivate` and a `collectExamples` branch for both sections
  in `analysis.js`, and panel titles. Feature rows are single-feature pairs, so the
  highlighted word shows the full FEATS on both sides.
- 5.3 Tests: per-pattern totals equal the table row counts; Dutch spoken stays
  non-interactive, with the existing licence note.
- 5.4 Optional, needs a decision: split the layer file so Dutch spoken feature
  errors (labels only) are published while its lemma pairs stay local.

### Phase 6 — regression QA
- Run the checklist in `notes/qa/2026-09-29-v2-qa-prompt.md` against a local
  server, plus the probe used today (all runs, console, widths). Fix the
  `data/examples/index.json` 404.

### Phase 7 — documentation
- Update `am_benchmark/README.md`, `tables/am_benchmark_v2/README.md`,
  `reports/source_resolution.md` (regenerated) and `gold_questions.md` with the
  decisions taken.

### Phase 8 — publication (only after review)
- Push to `main` (the wip site rebuilds), check the live site, then send the link.

## 5. Open questions

**For Aaron**
1. Access to the Drive folder, or a zip of it. Do the new files replace the old
   delivery completely? Are the `_clean` files still the ones to use?
2. "I removed the one from a single model": which run(s)?
3. POSTELEIN: does it now write all layers (UPOS, XPOS, FEATS, LEMMA, HEAD, DEPREL)
   in one file? For which training conditions? How should the name be written?
4. Dutch training: are `writtenanddialecttrain` and `writtenandspokentrain` the same data?
5. ~~Dutch spoken UDPipe 2: exclude it, or wait for a fixed file?~~ Answered
   2 December: a final version is in the folder.
6. The folder now holds all models (Aaron, 2 December). Are all of them final for
   the table? KD expected about four tools.
7. Corpus and licence of the Dutch spoken test set (GCND?).
8. The label-audit findings (§2.8): known to you? Do they change the paper?

**For KD**
9. XPOS: keep it in the overview table?
10. When should the deferred UX comments be collected?

**For Nives**
11. Was the old Netlify site deployed from the working tree (§2.1)?
12. Was the 2026-09-29 QA review run?

## 6. Delivery of 2 December 2026: intake, validation and evaluation

**Intake [verified].** Zip `ResearchStayParsing_testandpredictions-20261202T174332Z-1-001.zip`
(SHA-256 `8110692da7e81835fff2760cfd5c03c3e70acff57089b1f65d8f63662bcd7f3a`,
117 files, downloaded 2 December 2026) is unpacked, without its top folder, into
`am_benchmark/source_2026-12-02/{EN,NL,SL}` (gitignored). The zip has no gold
files; the six supplied gold files in `source/gold/` stay authoritative and
unchanged. The old `source/` is untouched.

**Inventory against the first delivery [verified].**

- 102 files byte-identical to the first delivery.
- 13 new files: `postelein_writtenandspokentrain_{writtentest,spokentest}` (raw +
  clean) for EN, NL and SL, and `NL/UDpipe2_default_spokentest_clean.conllu`
  (clean only, dated 2026-12-02).
- 2 changed files: `NL/trankit_writtenandspokentrain_spokentest{,_clean}.conllu`.
  The English-content file is replaced; the new clean file is byte-identical to
  the old valid dialect-named file we already used.
- Removed: all 97 numbered copies; the POSTELEIN component files (`diaparser`,
  `singletaskXPOS`, `singletaskXPOSclassification`); the NL Trankit epoch variants
  (`trankit_1/2/50epochs`); the NL Trankit dialect-named file. The NL
  `writtenanddialecttrain` training label is therefore gone.
- Coverage: EN and NL 9 system/training rows × 2 test sets, SL 10 × 2 → **56
  canonical runs** (57 named; NL Stanza default dialect/spoken is a byte-identical
  alias). POSTELEIN has written+spoken training only.

**Validation [verified]** (reports in `reports/delivery_2026-12-02/`):

- Structural gate and evaluator loader: 57/57 clean files pass.
- Gold correspondence: 56/56 runs match their gold cohort's sentences, word
  forms and text spans.
- Wrong-language check (data-driven, cross-language identity): 0 exclusions.
- Label audit (`audit_labels.py`): 18 runs flagged, exactly the September spaCy
  findings; POSTELEIN, Trankit and UDPipe 2 are clean.
- New `audit_layer_coverage.py` (copied-from-gold or blank columns): 12 runs
  flagged, all spaCy W/W+S with FEATS blank (already footnoted). All POSTELEIN
  runs and NL spoken UDPipe 2 predict every column. On the first delivery the
  same check flags all `diaparser`/`singletask*` files (§2.4).
- NL spoken UDPipe 2 (Aaron's final file): passes every check; LAS 73.49, in line
  with Stanza default (73.04) and spaCy written-only (74.57) on the same test set.
  **Not excluded.**

**Evaluation [verified].** Unchanged evaluator, `--repeat-check`, 56/56
successful and deterministic →
`reports/delivery_2026-12-02/general_evaluation_results.tsv`. The 36 spaCy/Stanza
rows are identical to the published `authoritative_spacy_stanza_results.tsv`
(36 × 52 metric fields, 0 differences), because their input files are
byte-identical.

**POSTELEIN against the paper's "Our" row (written test) [verified].** LAS and
Lemmas match the paper. XPOS and UPOS mostly do. The paper's "Feats"
(= AllTags) does not:

| | paper "Our" Feats | POSTELEIN AllTags | POSTELEIN UFeats |
|---|---:|---:|---:|
| EN | 98.7 | 96.22 | 97.30 |
| NL | 97.0 | 92.22 | 94.54 |
| SL | 97.4 | 91.49 | 92.66 |

The paper values equal the old tagger-only files, whose UPOS was copied from gold
(§2.4), which inflates AllTags. **Aaron should know this before revising Table 3.**

**Script changes (defaults unchanged; old reports reproduce).**
- `--source-dir`/`--report-dir`/`--report-path` options for `audit_source.py`,
  `resolve_source.py` and `build_gold_requirements.py`.
- `--canonical` for `audit_labels.py`; `--mapping` for `run_benchmark_evaluation.py`.
- `resolve_source.py` states the old NL Trankit exclusion only when the data
  shows it.
- New `audit_layer_coverage.py`.

Rerun from `am_benchmark/`:

~~~text
python3 scripts/audit_source.py --source-dir source_2026-12-02 --report-path reports/delivery_2026-12-02/source_audit.txt
python3 scripts/resolve_source.py --source-dir source_2026-12-02 --report-dir reports/delivery_2026-12-02
python3 scripts/build_gold_requirements.py --report-dir reports/delivery_2026-12-02
python3 scripts/audit_labels.py --canonical reports/delivery_2026-12-02/canonical_predictions.tsv
python3 scripts/audit_layer_coverage.py --mapping reports/delivery_2026-12-02/prediction_gold_mapping.tsv
python3 scripts/run_benchmark_evaluation.py --execute --repeat-check --mapping reports/delivery_2026-12-02/prediction_gold_mapping.tsv --output reports/delivery_2026-12-02/general_evaluation_results.tsv
~~~

## 7. Interface update for the 2 December delivery (Phases 4–7)

**Data [verified].**
- Manifest regenerated with every system final (`--final-system`, citing Aaron's
  2 December email).
- `authoritative_results.tsv`: 56 runs, deterministic. Its numbers are identical
  to the provisional run, which it replaces.
- `results.js` holds 56 rows and 7 systems. Diagnostics: 56 runs. v2 lemma/feature
  tables: 56 runs; the 36 existing files are byte-identical. Examples: 47 runs
  (the five licensed test sets). Dutch spoken examples and layer files stay
  gitignored.
- The existing diagnostics files changed only in their provenance path (now
  `source_2026-12-02/…`; same file hash).
- With no options, every generator still reproduces the first delivery's output
  byte-for-byte (checked for the reports and `results.js`).

**Names.** `LABELS.model` in both `app.js` files: POSTELEIN, spaCy, Stanza,
Trankit, UDPipe 2, "UDPipe (SSJ model)" and "UDPipe (SST model)". Systems sort
case-insensitively, so POSTELEIN comes first. Two things to confirm with Aaron:
whether the name is written POSTELEIN or Postelein, and whether the SL UDPipe
models are UDPipe 2.

**KD's bug fixed.** Lemma and feature rows open example sentences (schema 3 of
the example files, `tags.lemma`/`tags.feats`). The generator refuses to write a
run whose sample counts differ from the v2 tables.

**QA [verified]** (Playwright/Chromium, local server, all 56 runs):
- Part of speech, Lemmas and Features: the first row of each table opens the
  panel, and its occurrence count equals the row count (168 of 168 sections).
- No console errors and no failed requests locally. On wip, the 404 for the
  gitignored `am_benchmark_v2/data/examples/index.json` will remain, as before.
- No horizontal scroll at 360 px. The v1 page still loads with the new data.

**Error-analysis observation for Aaron [verified].** POSTELEIN's English
lemmatiser produces invented lemmas, e.g. `cactus → custic` (the raw prediction
file has `custic`), `mouse → mic`, `Jespersen → Jessevier`. This matches its low
EN Lemmas score (93.04 written).

**To view locally:**

~~~text
python3 -m http.server 8000 --bind 127.0.0.1 --directory tables
# http://127.0.0.1:8000/am_benchmark_v2/
~~~

## 8. Email to Aaron and KD (2 December 2026)

Sent by Nives (summary). The tool has moved to the wip link; it has all runs of
the final delivery, including POSTELEIN and Dutch spoken UDPipe 2.

Compared with the August version of Table 3, POSTELEIN's LAS and lemmas match but
some tagging scores differ. As far as can be told, the tool's UFeats is features
only, while the table's Feats seems to be the evaluator's AllTags.

Lemma and feature errors open example sentences, not yet for Dutch spoken. The
email asks whether its source and licence allow sharing. It also offers changes
to the website and numbers, tables or figures for the paper.

**Before sending, an independent check [verified]** (a separate agent,
recomputing from the raw files, not given our numbers):
- All 56 runs were recomputed with the evaluator, with 0 differences from the live
  bundle. The displayed table matches. The live app and data files are identical
  to the repository.
- The old Netlify link returns 404 and the new link works.
- The POSTELEIN files are genuine full-pipeline output: no column is copied from
  gold.
- Against Table 3, POSTELEIN's LAS and Lemmas round to the table values in all
  three languages.
- The table's Feats equals AllTags for all 25 other rows (UFeats 0 of 25).
- POSTELEIN's AllTags is lower than the table's Feats by 2.5 (EN), 4.8 (NL) and
  5.9 (SL) points. Its UPOS is higher for EN (98.74 against 96.0) and NL (98.23
  against 98.0), and its SL XPOS is higher (97.66 against 97.4).
- Lemma/feature example panels: 11 runs and 985 examples checked against the
  files; all correct. Not available for the 9 Dutch spoken runs (by design).
- The checker's scratch outputs (scores, screenshots) are in the session
  scratchpad, not kept.

**Not raised in the email:** in Table 3 the "Our" Feats values equal its XPOS
values in all three languages. For EN, Feats (98.7) is above UPOS (96.0), which is
impossible if Feats is AllTags, so it is probably a copy error in the table.
Mention it only if Aaron asks for a comparison.

## 9. Aaron's reply (received by 3 December 2026)

Summary:

- Aaron agrees that the paper's "Feats" column is AllTags. There is room for only
  one of AllTags and UFeats, and the table will probably be updated.
- Dutch spoken examples may be shown, with a reference to the dataset paper
  (doi:10.5334/johd.536).
- The low scores of the fine-tuned spaCy models came from a bug in the morphology
  files. Aaron is retraining them, will say when the new files are ready, and will
  also try to fix `ROOT`/`root` in the spaCy default predictions.

**Source of the Dutch spoken test set [verified]: GCND** (Spoken Corpus of the
Southern Dutch Dialects; Breitbarth et al. 2026, JOHD 12: 64). The recording codes in
`sent_id` match the corpus's public metadata file (OSF, `3_Metadata_GCND.xlsx`) for
6193 of 6196 sentences. The other three have truncated codes. This replaces the WEAK
identification in `reports/testset_identification.md`.

**Licence [verified in the paper]: restricted.** CC-BY-SA for non-commercial use,
on request; reuse "requires a data transfer agreement" because of voices and
sensitive content. The open OSF project holds documentation and metadata only, no
transcripts.

**Size of what we would publish [verified]:** the local example files contain 4986
of the 6196 test sentences (47,053 of 53,069 tokens), in a public repository and on a
public page. That is 80 % of the test set, not a few examples. **Not published.**
Lowering the cap of 25 examples per row does not solve it: one example per row still
gives over 3000 sentences. The CC-BY 4.0 notice in the paper covers the article only,
not the corpus.

**Still true after the `ROOT` fix:** English spaCy default uses ClearNLP labels
(§2.8), so its LAS stays incomparable with UD.

## 10. Email to Aaron (3 December 2026)

Sent by Nives (summary):

- Before the final release, the tool could be adapted to Aaron's visual guidelines,
  if there are any. It is now basically a copy of the Slovene version.
- No rush with the spaCy files; everything will be updated once they are ready.
- Dutch spoken: assumes, as a question, that the data transfer agreement is arranged
  and that the GCND team is fine with sentences being shown publicly.
- POSTELEIN on the written test sets (UFeats / AllTags): EN 97.3 / 96.2,
  NL 94.5 / 92.2, SL 92.7 / 91.5. Rechecked with a fresh evaluator run before sending.
- Offers the same scores for the other models.

**If the Dutch sentences are confirmed:** publish a small fixed selection only
(proposed: about 200 sentences covering the most common errors). This is not built
yet. Cite Breitbarth et al. 2026.

## 11. Comparing errors across models (3 December 2026)

**Aaron's request (summary):** let users tick two or more models and see which error
patterns they share and which are specific to one. Frequency alone may not be enough,
and Aaron is open to ideas on measures.

**Nives's answer (summary, sent 3 December 2026):** probably not a lot of work. For
each error pattern, show the count for each selected model and how many words all of
them get wrong in the same way. Asks whether that would work for the analysis.

**Numbers in the email [verified]** (Slovenian spoken, models trained on written +
spoken; the counts match the live site, the overlap was counted by two scripts):

| Error | POSTELEIN | Stanza | Trankit | Same word in all three |
|---|---:|---:|---:|---:|
| VERB → AUX | 16 | 59 | 17 | 9 |
| parataxis → conj | 22 | 22 | 21 | 5 |

The email gives all of these except the 9.

**For building it:**
- **[verified]** All 56 runs have the same word IDs and forms as their gold file, so
  models can be compared word by word within one language and test set.
- The published error files hold only totals and up to 25 examples per pattern. The
  overlap needs new word-level data. Labels and word positions are enough, without
  corpus text: at most about 210 KB compressed per test set for part of speech and
  dependencies.
- Some models make more errors overall, so a pattern's share of a model's errors is
  fairer than its count for finding model-specific errors. Not in the email.
- **[verified]** English spaCy default: 80–83 % of its relation-label errors use a
  label that is not in UD (`ROOT` included). They would all look specific to spaCy.
- spaCy was left out of the examples because Aaron is retraining it (§9).
