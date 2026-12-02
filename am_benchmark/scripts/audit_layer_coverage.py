#!/usr/bin/env python3
"""Flag annotation columns that a prediction file did not actually predict.

The structural gate and the label audit accept a file whose LEMMA, UPOS, XPOS,
FEATS, HEAD or DEPREL column is a verbatim copy of gold, or blank throughout.
Such a column scores 100 % (copied) or near 0 % (blank) without measuring the
system. The first delivery had both: parser-only and tagger-only component files
carried the other columns over from gold.

For every usable canonical run this compares each column with its gold cohort,
word by word (the gold mapping already guarantees identical sentences and word
forms; this script re-checks the forms). A column is flagged

- COPIED when it equals gold on every word and gold is not blank throughout;
- BLANK when it is ``_`` on every word but gold is not.

Read-only. Prints one line per run and exits 1 if any column is flagged.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

BENCHMARK_DIR = Path(__file__).resolve().parents[1]
DEFAULT_MAPPING = BENCHMARK_DIR / "reports" / "prediction_gold_mapping.tsv"
COLUMNS = {"LEMMA": 2, "UPOS": 3, "XPOS": 4, "FEATS": 5, "HEAD": 6, "DEPREL": 7}


def words(path: Path) -> list[list[str]]:
    rows = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            columns = line.rstrip("\n").split("\t")
            if len(columns) == 10 and columns[0].isdigit():
                rows.append(columns)
    return rows


def coverage(gold: list[list[str]], pred: list[list[str]]) -> dict[str, dict[str, float]]:
    if len(gold) != len(pred):
        raise ValueError(f"word counts differ: gold {len(gold)}, prediction {len(pred)}")
    stats = {name: {"same": 0, "pred_blank": 0, "gold_blank": 0} for name in COLUMNS}
    for g, p in zip(gold, pred):
        if g[1] != p[1]:
            raise ValueError(f"word forms differ: gold {g[1]!r}, prediction {p[1]!r}")
        for name, index in COLUMNS.items():
            stats[name]["same"] += g[index] == p[index]
            stats[name]["pred_blank"] += p[index] == "_"
            stats[name]["gold_blank"] += g[index] == "_"
    total = len(gold)
    return {name: {key: 100 * value / total for key, value in counts.items()}
            for name, counts in stats.items()}


def flags(stats: dict[str, dict[str, float]]) -> list[str]:
    found = []
    for name, s in stats.items():
        if s["same"] == 100 and s["gold_blank"] < 100:
            found.append(f"{name} COPIED")
        elif s["pred_blank"] == 100 and s["gold_blank"] < 100:
            found.append(f"{name} BLANK")
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--mapping", type=Path, default=DEFAULT_MAPPING,
                        help="prediction_gold_mapping.tsv to check (default: reports/).")
    args = parser.parse_args()

    gold_cache: dict[str, list[list[str]]] = {}
    flagged = total = 0
    with args.mapping.open(encoding="utf-8") as handle:
        for run in csv.DictReader(handle, delimiter="\t"):
            if run["evaluation_ready"] != "true":
                continue
            total += 1
            gold = gold_cache.setdefault(run["gold_file"], words(BENCHMARK_DIR / run["gold_file"]))
            stats = coverage(gold, words(BENCHMARK_DIR / run["selected_prediction"]))
            found = flags(stats)
            flagged += bool(found)
            same = " ".join(f"{name}={s['same']:.1f}" for name, s in stats.items())
            print(f"{run['language']} {run['test_condition']:11s} {run['model']:10s} "
                  f"{run['training_condition']:22s} {'; '.join(found) or 'ok':24s} identical to gold: {same}")
    print(f"\n{flagged} of {total} runs have a copied or blank column")
    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main())
