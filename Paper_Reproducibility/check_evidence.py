"""Check the results of the paper. Python 3 standard library only.

    python check_evidence.py

1. every file of Datasets/ and Paper_Reproducibility/ still has the SHA-256 written in SHA256SUMS;
2. every number listed in EVIDENCE_MAP.csv is computed again from its file and compared with the printed one.
"""
import csv
import hashlib
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def frame_stats(rows):
    """Summary of a per-frame file: one row per frame, "h" is the estimated matrix or null."""
    fit = [r for r in rows if r["h"] is not None]
    s = {"fit_pct": round(100 * len(fit) / len(rows), 1)}
    err = [r["median_m"] for r in fit if "median_m" in r]
    if err:
        s["err_median_m"] = round(statistics.median(err), 3)
        for t in (1, 2):  # share of ALL frames within t meters
            s[f"within_{t}m_pct"] = round(100 * sum(e <= t for e in err) / len(rows), 1)
    if "clip" in rows[0]:
        s["line_f"] = round(statistics.fmean(r.get("f", 0.0) for r in rows), 3)
        s["line_f_fitted"] = round(statistics.fmean(r.get("f", 0.0) for r in fit), 3)
        s["jitter_median_m"] = round(statistics.median(r["jitter_m"] for r in rows if r.get("jitter_m") is not None), 3)
    return s


def train_stats(path):
    """Epochs run, best epoch (Ultralytics fitness) and its validation mAP50-95."""
    with open(path, newline="") as fh:
        rows = [{k.strip(): float(v) for k, v in r.items()} for r in csv.DictReader(fh)]
    heads = ("B", "P") if "metrics/mAP50-95(P)" in rows[0] else ("B",)
    best = max(rows, key=lambda r: sum(0.1 * r[f"metrics/mAP50({h})"] + 0.9 * r[f"metrics/mAP50-95({h})"] for h in heads))
    return {"epochs": len(rows), "best": int(best["epoch"]), "map": best[f"metrics/mAP50-95({heads[-1]})"]}


def value(row, cache={}):
    path = os.path.join(HERE, row["file"])
    if (path, row["how"]) not in cache:
        if row["how"] == "train":
            cache[path, row["how"]] = train_stats(path)
        else:
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
            cache[path, row["how"]] = frame_stats(data) if row["how"] == "frames" else data
    x = cache[path, row["how"]]
    for part in row["key"].split("/"):
        x = x[int(part)] if isinstance(x, list) else x[part]
    return x


def main():
    problems = []
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as fh:
        sums = [line.rstrip("\n").split("  ", 1) for line in fh]
    for digest, rel in sums:
        path = os.path.join(HERE, "..", rel)
        if not os.path.isfile(path):
            problems.append(f"missing: {rel}")
            continue
        with open(path, "rb") as fh:
            if hashlib.sha256(fh.read()).hexdigest() != digest:
                problems.append(f"changed: {rel}")
    with open(os.path.join(HERE, "EVIDENCE_MAP.csv"), newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        v = value(r)
        got = format(v * float(r["scale"]), r["format"]) if r["format"] else str(v)
        if got != r["printed"]:
            problems.append(f"table {r['table']}, {r['row']}, {r['column']}: paper {r['printed']}, file {got}")
    print("\n".join(problems) or f"OK: {len(sums)} files match their SHA-256, {len(rows)} numbers match the paper")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
