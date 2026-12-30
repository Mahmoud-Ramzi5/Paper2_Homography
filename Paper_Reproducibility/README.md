# Results and evidence

No source code is here; the only script is the checker.

| | |
|---|---|
| [EVIDENCE_MAP.md](EVIDENCE_MAP.md) ([.csv](EVIDENCE_MAP.csv)) | 247 numbers of the paper and the file behind each |
| [results/](results) | per-frame results and the summaries computed from them |
| [recorded/](recorded) | two recorded runs of the NBJW comparison |
| [training/](training) | per-epoch logs, settings and curves of the four training runs |
| [check_evidence.py](check_evidence.py) | checks the files and recomputes the mapped numbers |

## Files

A per-frame file is `results/<model>__<set>.json`.

| Name | Meaning |
|---|---|
| `detect_plus_e100` | the proposed detector (at most 100 epochs, patience 10) |
| `detect_plus_e100@4` | with the 4-point fallback |
| `detect_plus_e100@4r` | with the fallback and the retry at confidence 0.25 |
| `pose_plus_e200` | the pose model (at most 200 epochs, patience 20) |
| `detect_plus_e200`, `pose_plus_e100` | the other epoch budget of each model |
| `nbjw` | NBJW with the authors' TS-WorldCup weights |
| `rf_test`, `wc14`, `tswc` | Roboflow, WorldCup 2014 and TS-WorldCup test splits |
| `dfl_test`, `dfl_heldout` | DFL test clips and other matches |

Each row holds the frame, the estimated image-to-pitch homography `h` (null when none), the time in ms, and either
the grid error in meters (`median_m`, `mean_m`) or, for DFL, the line score (`f`) and jitter (`jitter_m`).

## How strong the evidence is

* The files in `results/` are the outputs of the evaluation as it was run. They were not recorded with a hardware
  manifest at run time; `SHA256SUMS` was written when this repository was assembled, so it shows that nothing changed
  since then, not earlier.
* The runs in `recorded/` carry a manifest (parameters, computer, input hashes). They are copies of two runs of the
  evidence store published at [Paper1_GSR](https://github.com/Mahmoud-Ramzi5/Paper1_GSR).
* Rows of Tables 9 and 10 that are quoted from other papers come from those papers and are not mapped.
* The map covers the result tables, the refit and line-score tables and the main numbers of the abstract. Numbers
  that appear only in the running text (for example the speed and size ratios), dataset sizes, settings and hardware
  are not mapped.

## Check

```bash
python check_evidence.py
```
