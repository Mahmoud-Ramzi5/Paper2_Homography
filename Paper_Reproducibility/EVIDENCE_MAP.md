# Evidence map

Every number below is printed in the paper (table numbers of the paper) and computed from the named file by `check_evidence.py`. Rows of Tables 9 and 10 that are quoted from other papers are not listed.

| Table | Row | Column | Printed | File | Value |
|---|---|---|--:|---|---|
| 6 | Detector, 100 / 10 (used) | epochs run | 48 | `training/detect_plus_e100/results.csv` | `epochs` |
| 6 | Detector, 100 / 10 (used) | best epoch | 38 | `training/detect_plus_e100/results.csv` | `best` |
| 6 | Detector, 100 / 10 (used) | val. mAP50-95 | 0.739 | `training/detect_plus_e100/results.csv` | `map` |
| 6 | Detector, 100 / 10 (used) | TS-WorldCup median m | 0.16 | `results/detect_plus_e100__tswc.json` | `err_median_m` |
| 6 | Detector, 100 / 10 (used) | TS-WorldCup fitted % | 99.8 | `results/detect_plus_e100__tswc.json` | `fit_pct` |
| 6 | Detector, 100 / 10 (used) | WorldCup 2014 median m | 0.41 | `results/detect_plus_e100__wc14.json` | `err_median_m` |
| 6 | Detector, 100 / 10 (used) | WorldCup 2014 fitted % | 74.7 | `results/detect_plus_e100__wc14.json` | `fit_pct` |
| 6 | Detector, 100 / 10 (used) | Roboflow test median m | 0.13 | `results/detect_plus_e100__rf_test.json` | `err_median_m` |
| 6 | Detector, 200 / 20 | epochs run | 57 | `training/detect_plus_e200/results.csv` | `epochs` |
| 6 | Detector, 200 / 20 | best epoch | 37 | `training/detect_plus_e200/results.csv` | `best` |
| 6 | Detector, 200 / 20 | val. mAP50-95 | 0.760 | `training/detect_plus_e200/results.csv` | `map` |
| 6 | Detector, 200 / 20 | TS-WorldCup median m | 0.17 | `results/detect_plus_e200__tswc.json` | `err_median_m` |
| 6 | Detector, 200 / 20 | TS-WorldCup fitted % | 98.3 | `results/detect_plus_e200__tswc.json` | `fit_pct` |
| 6 | Detector, 200 / 20 | WorldCup 2014 median m | 0.43 | `results/detect_plus_e200__wc14.json` | `err_median_m` |
| 6 | Detector, 200 / 20 | WorldCup 2014 fitted % | 75.8 | `results/detect_plus_e200__wc14.json` | `fit_pct` |
| 6 | Detector, 200 / 20 | Roboflow test median m | 0.15 | `results/detect_plus_e200__rf_test.json` | `err_median_m` |
| 6 | Pose, 100 / 10 | epochs run | 100 | `training/pose_plus_e100/results.csv` | `epochs` |
| 6 | Pose, 100 / 10 | best epoch | 98 | `training/pose_plus_e100/results.csv` | `best` |
| 6 | Pose, 100 / 10 | val. mAP50-95 | 0.823 | `training/pose_plus_e100/results.csv` | `map` |
| 6 | Pose, 100 / 10 | TS-WorldCup median m | 0.39 | `results/pose_plus_e100__tswc.json` | `err_median_m` |
| 6 | Pose, 100 / 10 | TS-WorldCup fitted % | 100.0 | `results/pose_plus_e100__tswc.json` | `fit_pct` |
| 6 | Pose, 100 / 10 | WorldCup 2014 median m | 0.72 | `results/pose_plus_e100__wc14.json` | `err_median_m` |
| 6 | Pose, 100 / 10 | WorldCup 2014 fitted % | 74.7 | `results/pose_plus_e100__wc14.json` | `fit_pct` |
| 6 | Pose, 100 / 10 | Roboflow test median m | 0.95 | `results/pose_plus_e100__rf_test.json` | `err_median_m` |
| 6 | Pose, 200 / 20 (used) | epochs run | 161 | `training/pose_plus_e200/results.csv` | `epochs` |
| 6 | Pose, 200 / 20 (used) | best epoch | 141 | `training/pose_plus_e200/results.csv` | `best` |
| 6 | Pose, 200 / 20 (used) | val. mAP50-95 | 0.912 | `training/pose_plus_e200/results.csv` | `map` |
| 6 | Pose, 200 / 20 (used) | TS-WorldCup median m | 0.31 | `results/pose_plus_e200__tswc.json` | `err_median_m` |
| 6 | Pose, 200 / 20 (used) | TS-WorldCup fitted % | 99.4 | `results/pose_plus_e200__tswc.json` | `fit_pct` |
| 6 | Pose, 200 / 20 (used) | WorldCup 2014 median m | 0.64 | `results/pose_plus_e200__wc14.json` | `err_median_m` |
| 6 | Pose, 200 / 20 (used) | WorldCup 2014 fitted % | 81.7 | `results/pose_plus_e200__wc14.json` | `fit_pct` |
| 6 | Pose, 200 / 20 (used) | Roboflow test median m | 0.77 | `results/pose_plus_e200__rf_test.json` | `err_median_m` |
| 7 | Pose, Roboflow test | Fitted % | 100.0 | `results/pose_plus_e200__rf_test.json` | `fit_pct` |
| 7 | Pose, Roboflow test | Median error m | 0.77 | `results/pose_plus_e200__rf_test.json` | `err_median_m` |
| 7 | Pose, Roboflow test | ≤ 1 m % | 78.6 | `results/pose_plus_e200__rf_test.json` | `within_1m_pct` |
| 7 | Pose, Roboflow test | ≤ 2 m % | 100.0 | `results/pose_plus_e200__rf_test.json` | `within_2m_pct` |
| 7 | Pose, WorldCup 2014 | Fitted % | 81.7 | `results/pose_plus_e200__wc14.json` | `fit_pct` |
| 7 | Pose, WorldCup 2014 | Median error m | 0.64 | `results/pose_plus_e200__wc14.json` | `err_median_m` |
| 7 | Pose, WorldCup 2014 | ≤ 1 m % | 55.9 | `results/pose_plus_e200__wc14.json` | `within_1m_pct` |
| 7 | Pose, WorldCup 2014 | ≤ 2 m % | 75.3 | `results/pose_plus_e200__wc14.json` | `within_2m_pct` |
| 7 | Pose, TS-WorldCup | Fitted % | 99.4 | `results/pose_plus_e200__tswc.json` | `fit_pct` |
| 7 | Pose, TS-WorldCup | Median error m | 0.31 | `results/pose_plus_e200__tswc.json` | `err_median_m` |
| 7 | Pose, TS-WorldCup | ≤ 1 m % | 99.3 | `results/pose_plus_e200__tswc.json` | `within_1m_pct` |
| 7 | Pose, TS-WorldCup | ≤ 2 m % | 99.4 | `results/pose_plus_e200__tswc.json` | `within_2m_pct` |
| 7 | Detection (proposed), Roboflow test | Fitted % | 100.0 | `results/detect_plus_e100__rf_test.json` | `fit_pct` |
| 7 | Detection (proposed), Roboflow test | Median error m | 0.13 | `results/detect_plus_e100__rf_test.json` | `err_median_m` |
| 7 | Detection (proposed), Roboflow test | ≤ 1 m % | 100.0 | `results/detect_plus_e100__rf_test.json` | `within_1m_pct` |
| 7 | Detection (proposed), Roboflow test | ≤ 2 m % | 100.0 | `results/detect_plus_e100__rf_test.json` | `within_2m_pct` |
| 7 | Detection (proposed), WorldCup 2014 | Fitted % | 74.7 | `results/detect_plus_e100__wc14.json` | `fit_pct` |
| 7 | Detection (proposed), WorldCup 2014 | Median error m | 0.41 | `results/detect_plus_e100__wc14.json` | `err_median_m` |
| 7 | Detection (proposed), WorldCup 2014 | ≤ 1 m % | 65.1 | `results/detect_plus_e100__wc14.json` | `within_1m_pct` |
| 7 | Detection (proposed), WorldCup 2014 | ≤ 2 m % | 73.1 | `results/detect_plus_e100__wc14.json` | `within_2m_pct` |
| 7 | Detection (proposed), TS-WorldCup | Fitted % | 99.8 | `results/detect_plus_e100__tswc.json` | `fit_pct` |
| 7 | Detection (proposed), TS-WorldCup | Median error m | 0.16 | `results/detect_plus_e100__tswc.json` | `err_median_m` |
| 7 | Detection (proposed), TS-WorldCup | ≤ 1 m % | 99.8 | `results/detect_plus_e100__tswc.json` | `within_1m_pct` |
| 7 | Detection (proposed), TS-WorldCup | ≤ 2 m % | 99.8 | `results/detect_plus_e100__tswc.json` | `within_2m_pct` |
| 15 | Pose, Test clips | Fitted % | 100.0 | `results/pose_plus_e200__dfl_test.json` | `fit_pct` |
| 15 | Pose, Test clips | Line score (all) | 0.462 | `results/pose_plus_e200__dfl_test.json` | `line_f` |
| 15 | Pose, Test clips | Line score (fitted) | 0.462 | `results/pose_plus_e200__dfl_test.json` | `line_f_fitted` |
| 15 | Pose, Test clips | Jitter m | 0.079 | `results/pose_plus_e200__dfl_test.json` | `jitter_median_m` |
| 15 | Pose, Other matches | Fitted % | 95.0 | `results/pose_plus_e200__dfl_heldout.json` | `fit_pct` |
| 15 | Pose, Other matches | Line score (all) | 0.404 | `results/pose_plus_e200__dfl_heldout.json` | `line_f` |
| 15 | Pose, Other matches | Line score (fitted) | 0.425 | `results/pose_plus_e200__dfl_heldout.json` | `line_f_fitted` |
| 15 | Pose, Other matches | Jitter m | 0.064 | `results/pose_plus_e200__dfl_heldout.json` | `jitter_median_m` |
| 15 | Detection (proposed), Test clips | Fitted % | 100.0 | `results/detect_plus_e100__dfl_test.json` | `fit_pct` |
| 15 | Detection (proposed), Test clips | Line score (all) | 0.663 | `results/detect_plus_e100__dfl_test.json` | `line_f` |
| 15 | Detection (proposed), Test clips | Line score (fitted) | 0.663 | `results/detect_plus_e100__dfl_test.json` | `line_f_fitted` |
| 15 | Detection (proposed), Test clips | Jitter m | 0.108 | `results/detect_plus_e100__dfl_test.json` | `jitter_median_m` |
| 15 | Detection (proposed), Other matches | Fitted % | 94.2 | `results/detect_plus_e100__dfl_heldout.json` | `fit_pct` |
| 15 | Detection (proposed), Other matches | Line score (all) | 0.622 | `results/detect_plus_e100__dfl_heldout.json` | `line_f` |
| 15 | Detection (proposed), Other matches | Line score (fitted) | 0.661 | `results/detect_plus_e100__dfl_heldout.json` | `line_f_fitted` |
| 15 | Detection (proposed), Other matches | Jitter m | 0.085 | `results/detect_plus_e100__dfl_heldout.json` | `jitter_median_m` |
| 15 | Detection + 4-point fallback + retry, Test clips | Fitted % | 100.0 | `results/detect_plus_e100@4r__dfl_test.json` | `fit_pct` |
| 15 | Detection + 4-point fallback + retry, Test clips | Line score (all) | 0.663 | `results/detect_plus_e100@4r__dfl_test.json` | `line_f` |
| 15 | Detection + 4-point fallback + retry, Test clips | Line score (fitted) | 0.663 | `results/detect_plus_e100@4r__dfl_test.json` | `line_f_fitted` |
| 15 | Detection + 4-point fallback + retry, Test clips | Jitter m | 0.108 | `results/detect_plus_e100@4r__dfl_test.json` | `jitter_median_m` |
| 15 | Detection + 4-point fallback + retry, Other matches | Fitted % | 97.5 | `results/detect_plus_e100@4r__dfl_heldout.json` | `fit_pct` |
| 15 | Detection + 4-point fallback + retry, Other matches | Line score (all) | 0.646 | `results/detect_plus_e100@4r__dfl_heldout.json` | `line_f` |
| 15 | Detection + 4-point fallback + retry, Other matches | Line score (fitted) | 0.662 | `results/detect_plus_e100@4r__dfl_heldout.json` | `line_f_fitted` |
| 15 | Detection + 4-point fallback + retry, Other matches | Jitter m | 0.088 | `results/detect_plus_e100@4r__dfl_heldout.json` | `jitter_median_m` |
| 15 | NBJW (Gutiérrez-Pérez & Agudo, 2024a), Test clips | Fitted % | 81.2 | `results/nbjw__dfl_test.json` | `fit_pct` |
| 15 | NBJW (Gutiérrez-Pérez & Agudo, 2024a), Test clips | Line score (all) | 0.405 | `results/nbjw__dfl_test.json` | `line_f` |
| 15 | NBJW (Gutiérrez-Pérez & Agudo, 2024a), Test clips | Line score (fitted) | 0.499 | `results/nbjw__dfl_test.json` | `line_f_fitted` |
| 15 | NBJW (Gutiérrez-Pérez & Agudo, 2024a), Test clips | Jitter m | 1.254 | `results/nbjw__dfl_test.json` | `jitter_median_m` |
| 15 | NBJW (Gutiérrez-Pérez & Agudo, 2024a), Other matches | Fitted % | 85.0 | `results/nbjw__dfl_heldout.json` | `fit_pct` |
| 15 | NBJW (Gutiérrez-Pérez & Agudo, 2024a), Other matches | Line score (all) | 0.471 | `results/nbjw__dfl_heldout.json` | `line_f` |
| 15 | NBJW (Gutiérrez-Pérez & Agudo, 2024a), Other matches | Line score (fitted) | 0.554 | `results/nbjw__dfl_heldout.json` | `line_f_fitted` |
| 15 | NBJW (Gutiérrez-Pérez & Agudo, 2024a), Other matches | Jitter m | 0.620 | `results/nbjw__dfl_heldout.json` | `jitter_median_m` |
| 8 | 0.1 | detect_plus_e100 point_px_median | 1.8 | `results/sweep_mix.json` | `detect_plus_e100/0.1/point_px_median` |
| 8 | 0.1 | detect_plus_e100 err_median_m | 0.133 | `results/sweep_mix.json` | `detect_plus_e100/0.1/err_median_m` |
| 8 | 0.1 | pose_plus_e200 point_px_median | 10.7 | `results/sweep_mix.json` | `pose_plus_e200/0.1/point_px_median` |
| 8 | 0.1 | pose_plus_e200 err_median_m | 0.767 | `results/sweep_mix.json` | `pose_plus_e200/0.1/err_median_m` |
| 8 | 0.25 | detect_plus_e100 point_px_median | 1.7 | `results/sweep_mix.json` | `detect_plus_e100/0.25/point_px_median` |
| 8 | 0.25 | detect_plus_e100 err_median_m | 0.133 | `results/sweep_mix.json` | `detect_plus_e100/0.25/err_median_m` |
| 8 | 0.25 | pose_plus_e200 point_px_median | 10.5 | `results/sweep_mix.json` | `pose_plus_e200/0.25/point_px_median` |
| 8 | 0.25 | pose_plus_e200 err_median_m | 0.754 | `results/sweep_mix.json` | `pose_plus_e200/0.25/err_median_m` |
| 8 | 0.4 | detect_plus_e100 point_px_median | 1.7 | `results/sweep_mix.json` | `detect_plus_e100/0.4/point_px_median` |
| 8 | 0.4 | detect_plus_e100 err_median_m | 0.133 | `results/sweep_mix.json` | `detect_plus_e100/0.4/err_median_m` |
| 8 | 0.4 | pose_plus_e200 point_px_median | 10.3 | `results/sweep_mix.json` | `pose_plus_e200/0.4/point_px_median` |
| 8 | 0.4 | pose_plus_e200 err_median_m | 0.778 | `results/sweep_mix.json` | `pose_plus_e200/0.4/err_median_m` |
| 8 | 0.5 | detect_plus_e100 point_px_median | 1.7 | `results/sweep_mix.json` | `detect_plus_e100/0.5/point_px_median` |
| 8 | 0.5 | detect_plus_e100 err_median_m | 0.132 | `results/sweep_mix.json` | `detect_plus_e100/0.5/err_median_m` |
| 8 | 0.5 | pose_plus_e200 point_px_median | 10.2 | `results/sweep_mix.json` | `pose_plus_e200/0.5/point_px_median` |
| 8 | 0.5 | pose_plus_e200 err_median_m | 0.774 | `results/sweep_mix.json` | `pose_plus_e200/0.5/err_median_m` |
| 8 | 0.7 | detect_plus_e100 point_px_median | 1.6 | `results/sweep_mix.json` | `detect_plus_e100/0.7/point_px_median` |
| 8 | 0.7 | detect_plus_e100 err_median_m | 0.141 | `results/sweep_mix.json` | `detect_plus_e100/0.7/err_median_m` |
| 8 | 0.7 | pose_plus_e200 point_px_median | 9.8 | `results/sweep_mix.json` | `pose_plus_e200/0.7/point_px_median` |
| 8 | 0.7 | pose_plus_e200 err_median_m | 0.843 | `results/sweep_mix.json` | `pose_plus_e200/0.7/err_median_m` |
| 8 | 0.9 | detect_plus_e100 point_px_median | 1.6 | `results/sweep_mix.json` | `detect_plus_e100/0.9/point_px_median` |
| 8 | 0.9 | detect_plus_e100 err_median_m | 0.538 | `results/sweep_mix.json` | `detect_plus_e100/0.9/err_median_m` |
| 8 | 0.9 | pose_plus_e200 point_px_median | 9.0 | `results/sweep_mix.json` | `pose_plus_e200/0.9/point_px_median` |
| 8 | 0.9 | pose_plus_e200 err_median_m | 1.046 | `results/sweep_mix.json` | `pose_plus_e200/0.9/err_median_m` |
| 9 | NBJW, our run | iou_part_mean | 98.6 | `results/published_metrics_mix.json` | `tswc/nbjw/all/iou_part_mean` |
| 9 | NBJW, our run | iou_part_median | 98.8 | `results/published_metrics_mix.json` | `tswc/nbjw/all/iou_part_median` |
| 9 | NBJW, our run | iou_whole_mean | 95.9 | `results/published_metrics_mix.json` | `tswc/nbjw/all/iou_whole_mean` |
| 9 | NBJW, our run | iou_whole_median | 96.7 | `results/published_metrics_mix.json` | `tswc/nbjw/all/iou_whole_median` |
| 9 | NBJW, our run | proj_err_m_mean | 0.25 | `results/published_metrics_mix.json` | `tswc/nbjw/fitted/proj_err_m_mean` |
| 9 | NBJW, our run | proj_err_m_median | 0.22 | `results/published_metrics_mix.json` | `tswc/nbjw/fitted/proj_err_m_median` |
| 9 | Pose (ours) | iou_part_mean | 97.1 | `results/published_metrics_mix.json` | `tswc/pose_plus_e200/all/iou_part_mean` |
| 9 | Pose (ours) | iou_part_median | 98.1 | `results/published_metrics_mix.json` | `tswc/pose_plus_e200/all/iou_part_median` |
| 9 | Pose (ours) | iou_whole_mean | 94.0 | `results/published_metrics_mix.json` | `tswc/pose_plus_e200/all/iou_whole_mean` |
| 9 | Pose (ours) | iou_whole_median | 95.6 | `results/published_metrics_mix.json` | `tswc/pose_plus_e200/all/iou_whole_median` |
| 9 | Pose (ours) | proj_err_m_mean | 0.31 | `results/published_metrics_mix.json` | `tswc/pose_plus_e200/fitted/proj_err_m_mean` |
| 9 | Pose (ours) | proj_err_m_median | 0.29 | `results/published_metrics_mix.json` | `tswc/pose_plus_e200/fitted/proj_err_m_median` |
| 9 | Proposed methodology | iou_part_mean | 98.6 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/all/iou_part_mean` |
| 9 | Proposed methodology | iou_part_median | 99.0 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/all/iou_part_median` |
| 9 | Proposed methodology | iou_whole_mean | 96.5 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/all/iou_whole_mean` |
| 9 | Proposed methodology | iou_whole_median | 97.3 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/all/iou_whole_median` |
| 9 | Proposed methodology | proj_err_m_mean | 0.18 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/fitted/proj_err_m_mean` |
| 9 | Proposed methodology | proj_err_m_median | 0.15 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/fitted/proj_err_m_median` |
| 10 | NBJW, our run | iou_part_mean | 94.4 | `results/published_metrics_mix.json` | `wc14/nbjw/all/iou_part_mean` |
| 10 | NBJW, our run | iou_part_median | 97.4 | `results/published_metrics_mix.json` | `wc14/nbjw/all/iou_part_median` |
| 10 | NBJW, our run | iou_whole_mean | 90.2 | `results/published_metrics_mix.json` | `wc14/nbjw/all/iou_whole_mean` |
| 10 | NBJW, our run | iou_whole_median | 93.9 | `results/published_metrics_mix.json` | `wc14/nbjw/all/iou_whole_median` |
| 10 | NBJW, our run | proj_err_m_mean | 0.82 | `results/published_metrics_mix.json` | `wc14/nbjw/fitted/proj_err_m_mean` |
| 10 | NBJW, our run | proj_err_m_median | 0.52 | `results/published_metrics_mix.json` | `wc14/nbjw/fitted/proj_err_m_median` |
| 10 | Pose (ours) | iou_part_mean | 78.1 | `results/published_metrics_mix.json` | `wc14/pose_plus_e200/all/iou_part_mean` |
| 10 | Pose (ours) | iou_part_median | 96.5 | `results/published_metrics_mix.json` | `wc14/pose_plus_e200/all/iou_part_median` |
| 10 | Pose (ours) | iou_whole_mean | 73.2 | `results/published_metrics_mix.json` | `wc14/pose_plus_e200/all/iou_whole_mean` |
| 10 | Pose (ours) | iou_whole_median | 90.3 | `results/published_metrics_mix.json` | `wc14/pose_plus_e200/all/iou_whole_median` |
| 10 | Pose (ours) | proj_err_m_mean | 0.85 | `results/published_metrics_mix.json` | `wc14/pose_plus_e200/fitted/proj_err_m_mean` |
| 10 | Pose (ours) | proj_err_m_median | 0.60 | `results/published_metrics_mix.json` | `wc14/pose_plus_e200/fitted/proj_err_m_median` |
| 10 | Proposed methodology | iou_part_mean | 72.5 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/all/iou_part_mean` |
| 10 | Proposed methodology | iou_part_median | 97.0 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/all/iou_part_median` |
| 10 | Proposed methodology | iou_whole_mean | 69.8 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/all/iou_whole_mean` |
| 10 | Proposed methodology | iou_whole_median | 93.3 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/all/iou_whole_median` |
| 10 | Proposed methodology | proj_err_m_mean | 0.54 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/fitted/proj_err_m_mean` |
| 10 | Proposed methodology | proj_err_m_median | 0.38 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/fitted/proj_err_m_median` |
| 10 | Proposed methodology + 4-point fallback | iou_part_mean | 77.6 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100@4/all/iou_part_mean` |
| 10 | Proposed methodology + 4-point fallback | iou_part_median | 97.1 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100@4/all/iou_part_median` |
| 10 | Proposed methodology + 4-point fallback | iou_whole_mean | 74.7 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100@4/all/iou_whole_mean` |
| 10 | Proposed methodology + 4-point fallback | iou_whole_median | 93.9 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100@4/all/iou_whole_median` |
| 10 | Proposed methodology + 4-point fallback | proj_err_m_mean | 0.56 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100@4/fitted/proj_err_m_mean` |
| 10 | Proposed methodology + 4-point fallback | proj_err_m_median | 0.38 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100@4/fitted/proj_err_m_median` |
| 10 | Proposed methodology + 4-point fallback + retry | iou_part_mean | 83.7 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100@4r/all/iou_part_mean` |
| 10 | Proposed methodology + 4-point fallback + retry | iou_part_median | 97.3 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100@4r/all/iou_part_median` |
| 10 | Proposed methodology + 4-point fallback + retry | iou_whole_mean | 80.6 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100@4r/all/iou_whole_mean` |
| 10 | Proposed methodology + 4-point fallback + retry | iou_whole_median | 94.1 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100@4r/all/iou_whole_median` |
| 10 | Proposed methodology + 4-point fallback + retry | proj_err_m_mean | 0.57 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100@4r/fitted/proj_err_m_mean` |
| 10 | Proposed methodology + 4-point fallback + retry | proj_err_m_median | 0.38 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100@4r/fitted/proj_err_m_median` |
| 11 | tswc IoU part mean (%) | frames | 885 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/same_frames` |
| 11 | tswc IoU part mean (%) | NBJW | 98.56 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/same_nbjw/iou_part_mean` |
| 11 | tswc IoU part mean (%) | proposed | 98.81 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/same/iou_part_mean` |
| 11 | tswc IoU part mean (%) | difference | +0.24 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/paired/iou_part/mean_diff` |
| 11 | tswc IoU part mean (%) | 95% low | +0.16 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/paired/iou_part/ci95/0` |
| 11 | tswc IoU part mean (%) | 95% high | +0.32 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/paired/iou_part/ci95/1` |
| 11 | tswc IoU whole mean (%) | frames | 885 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/same_frames` |
| 11 | tswc IoU whole mean (%) | NBJW | 95.89 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/same_nbjw/iou_whole_mean` |
| 11 | tswc IoU whole mean (%) | proposed | 96.70 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/same/iou_whole_mean` |
| 11 | tswc IoU whole mean (%) | difference | +0.81 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/paired/iou_whole/mean_diff` |
| 11 | tswc IoU whole mean (%) | 95% low | +0.24 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/paired/iou_whole/ci95/0` |
| 11 | tswc IoU whole mean (%) | 95% high | +1.61 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/paired/iou_whole/ci95/1` |
| 11 | tswc Projection error mean (m) | frames | 885 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/same_frames` |
| 11 | tswc Projection error mean (m) | NBJW | 0.246 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/same_nbjw/proj_err_m_mean` |
| 11 | tswc Projection error mean (m) | proposed | 0.177 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/same/proj_err_m_mean` |
| 11 | tswc Projection error mean (m) | difference | -0.069 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/paired/proj_err_m/mean_diff` |
| 11 | tswc Projection error mean (m) | 95% low | -0.100 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/paired/proj_err_m/ci95/0` |
| 11 | tswc Projection error mean (m) | 95% high | -0.046 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/paired/proj_err_m/ci95/1` |
| 11 | wc14 IoU part mean (%) | frames | 139 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/same_frames` |
| 11 | wc14 IoU part mean (%) | NBJW | 96.86 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/same_nbjw/iou_part_mean` |
| 11 | wc14 IoU part mean (%) | proposed | 96.96 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/same/iou_part_mean` |
| 11 | wc14 IoU part mean (%) | difference | +0.10 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/paired/iou_part/mean_diff` |
| 11 | wc14 IoU part mean (%) | 95% low | -0.24 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/paired/iou_part/ci95/0` |
| 11 | wc14 IoU part mean (%) | 95% high | +0.44 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/paired/iou_part/ci95/1` |
| 11 | wc14 IoU whole mean (%) | frames | 139 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/same_frames` |
| 11 | wc14 IoU whole mean (%) | NBJW | 92.96 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/same_nbjw/iou_whole_mean` |
| 11 | wc14 IoU whole mean (%) | proposed | 93.46 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/same/iou_whole_mean` |
| 11 | wc14 IoU whole mean (%) | difference | +0.50 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/paired/iou_whole/mean_diff` |
| 11 | wc14 IoU whole mean (%) | 95% low | -0.21 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/paired/iou_whole/ci95/0` |
| 11 | wc14 IoU whole mean (%) | 95% high | +1.20 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/paired/iou_whole/ci95/1` |
| 11 | wc14 Projection error mean (m) | frames | 139 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/same_frames` |
| 11 | wc14 Projection error mean (m) | NBJW | 0.611 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/same_nbjw/proj_err_m_mean` |
| 11 | wc14 Projection error mean (m) | proposed | 0.543 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/same/proj_err_m_mean` |
| 11 | wc14 Projection error mean (m) | difference | -0.068 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/paired/proj_err_m/mean_diff` |
| 11 | wc14 Projection error mean (m) | 95% low | -0.122 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/paired/proj_err_m/ci95/0` |
| 11 | wc14 Projection error mean (m) | 95% high | -0.017 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100/paired/proj_err_m/ci95/1` |
| 12 | NBJW | ms per frame | 143.9 | `results/cost_mix.json` | `nbjw/ms_per_frame` |
| 12 | NBJW | parameters (M) | 131.9 | `results/cost_mix.json` | `nbjw/parameters_m` |
| 12 | Pose | ms per frame | 19.0 | `results/cost_mix.json` | `pose_plus/ms_per_frame` |
| 12 | Pose | parameters (M) | 11.5 | `results/cost_mix.json` | `pose_plus/parameters_m` |
| 12 | Detector | ms per frame | 19.8 | `results/cost_mix.json` | `detect_plus/ms_per_frame` |
| 12 | Detector | parameters (M) | 9.5 | `results/cost_mix.json` | `detect_plus/parameters_m` |
| 13 | every 1 | detection hold | 0.15 | `results/temporal_mix.json` | `hold.N1/proj_err_m.median` |
| 13 | every 1 | detection carry | 0.15 | `results/temporal_mix.json` | `propagate_fixed.N1/proj_err_m.median` |
| 13 | every 1 | NBJW hold | 0.22 | `recorded/field_registration/2026-10-24T205232Z/outputs/tswc_nbjw.json` | `hold.N1/proj_err_m.median` |
| 13 | every 1 | NBJW carry | 0.22 | `recorded/field_registration/2026-10-24T205232Z/outputs/tswc_nbjw.json` | `propagate_fixed.N1/proj_err_m.median` |
| 13 | every 5 | detection hold | 0.31 | `results/temporal_mix.json` | `hold.N5/proj_err_m.median` |
| 13 | every 5 | detection carry | 0.18 | `results/temporal_mix.json` | `propagate_fixed.N5/proj_err_m.median` |
| 13 | every 5 | NBJW hold | 0.36 | `recorded/field_registration/2026-10-24T205232Z/outputs/tswc_nbjw.json` | `hold.N5/proj_err_m.median` |
| 13 | every 5 | NBJW carry | 0.25 | `recorded/field_registration/2026-10-24T205232Z/outputs/tswc_nbjw.json` | `propagate_fixed.N5/proj_err_m.median` |
| 13 | every 15 | detection hold | 0.81 | `results/temporal_mix.json` | `hold.N15/proj_err_m.median` |
| 13 | every 15 | detection carry | 0.29 | `results/temporal_mix.json` | `propagate_fixed.N15/proj_err_m.median` |
| 13 | every 15 | NBJW hold | 0.78 | `recorded/field_registration/2026-10-24T205232Z/outputs/tswc_nbjw.json` | `hold.N15/proj_err_m.median` |
| 13 | every 15 | NBJW carry | 0.36 | `recorded/field_registration/2026-10-24T205232Z/outputs/tswc_nbjw.json` | `propagate_fixed.N15/proj_err_m.median` |
| 13 | every 30 | detection hold | 1.55 | `results/temporal_mix.json` | `hold.N30/proj_err_m.median` |
| 13 | every 30 | detection carry | 0.42 | `results/temporal_mix.json` | `propagate_fixed.N30/proj_err_m.median` |
| 13 | every 30 | NBJW hold | 1.58 | `recorded/field_registration/2026-10-24T205232Z/outputs/tswc_nbjw.json` | `hold.N30/proj_err_m.median` |
| 13 | every 30 | NBJW carry | 0.49 | `recorded/field_registration/2026-10-24T205232Z/outputs/tswc_nbjw.json` | `propagate_fixed.N30/proj_err_m.median` |
| 14 | Roboflow test | frames | 28 | `results/line_check.json` | `rf_test/frames` |
| 14 | Roboflow test | shift 0.0 m | 0.67 | `results/line_check.json` | `rf_test/0.0` |
| 14 | Roboflow test | shift 0.5 m | 0.54 | `results/line_check.json` | `rf_test/0.5` |
| 14 | Roboflow test | shift 1.0 m | 0.45 | `results/line_check.json` | `rf_test/1.0` |
| 14 | Roboflow test | shift 2.0 m | 0.37 | `results/line_check.json` | `rf_test/2.0` |
| 14 | Roboflow test | shift 4.0 m | 0.34 | `results/line_check.json` | `rf_test/4.0` |
| 14 | WorldCup 2014 | frames | 40 | `results/line_check.json` | `wc14/frames` |
| 14 | WorldCup 2014 | shift 0.0 m | 0.59 | `results/line_check.json` | `wc14/0.0` |
| 14 | WorldCup 2014 | shift 0.5 m | 0.41 | `results/line_check.json` | `wc14/0.5` |
| 14 | WorldCup 2014 | shift 1.0 m | 0.26 | `results/line_check.json` | `wc14/1.0` |
| 14 | WorldCup 2014 | shift 2.0 m | 0.23 | `results/line_check.json` | `wc14/2.0` |
| 14 | WorldCup 2014 | shift 4.0 m | 0.20 | `results/line_check.json` | `wc14/4.0` |
| 14 | TS-WorldCup | frames | 40 | `results/line_check.json` | `tswc/frames` |
| 14 | TS-WorldCup | shift 0.0 m | 0.76 | `results/line_check.json` | `tswc/0.0` |
| 14 | TS-WorldCup | shift 0.5 m | 0.56 | `results/line_check.json` | `tswc/0.5` |
| 14 | TS-WorldCup | shift 1.0 m | 0.34 | `results/line_check.json` | `tswc/1.0` |
| 14 | TS-WorldCup | shift 2.0 m | 0.28 | `results/line_check.json` | `tswc/2.0` |
| 14 | TS-WorldCup | shift 4.0 m | 0.24 | `results/line_check.json` | `tswc/4.0` |
| abstract | abstract | err_median_m | 0.16 | `results/detect_plus_e100__tswc.json` | `err_median_m` |
| abstract | abstract | err_median_m | 0.31 | `results/pose_plus_e200__tswc.json` | `err_median_m` |
| abstract | abstract | fit_pct | 99.8 | `results/detect_plus_e100__tswc.json` | `fit_pct` |
| abstract | abstract | tswc/detect_plus_e100/all/iou_whole_mean | 96.5 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/all/iou_whole_mean` |
| abstract | abstract | tswc/detect_plus_e100/fitted/proj_err_m_median | 0.15 | `results/published_metrics_mix.json` | `tswc/detect_plus_e100/fitted/proj_err_m_median` |
| abstract | abstract | propagate_fixed.N15/proj_err_m.median | 0.29 | `results/temporal_mix.json` | `propagate_fixed.N15/proj_err_m.median` |
| abstract | abstract | line_f | 0.65 | `results/detect_plus_e100@4r__dfl_heldout.json` | `line_f` |
| abstract | abstract | line_f | 0.40 | `results/pose_plus_e200__dfl_heldout.json` | `line_f` |
| abstract | abstract | fit_pct | 74.7 | `results/detect_plus_e100__wc14.json` | `fit_pct` |
| abstract | abstract | fit_pct | 86.6 | `results/detect_plus_e100@4r__wc14.json` | `fit_pct` |
| abstract | abstract | wc14/detect_plus_e100@4r/all/iou_whole_mean | 80.6 | `results/published_metrics_mix.json` | `wc14/detect_plus_e100@4r/all/iou_whole_mean` |
