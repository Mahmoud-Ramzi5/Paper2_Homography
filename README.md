# Pitch landmarks as object classes for football homography estimation

Datasets, results and evidence of the paper by M. Ramzi and M. Alsoos, Department of Artificial Intelligence,
Faculty of Information Technology Engineering, Damascus University.

| Folder | What it holds |
|---|---|
| [`Datasets/`](Datasets) | the landmark labels derived for training, the splits and the evaluated frames |
| [`Paper_Reproducibility/`](Paper_Reproducibility) | per-frame results, training logs and the file behind every linked number |

**Code and weights.** This repository holds no source code and no model weights. They are available from the
corresponding author on request (contact details are in the paper).

## Datasets

| Dataset | Used for | Where |
|---|---|---|
| Roboflow football-field-detection | training, validation, testing | [Roboflow Universe](https://universe.roboflow.com/roboflow-jvuqo/football-field-detection-f07vi) |
| TS-WorldCup | training and testing | [TS-WorldCup.zip](https://cgv.cs.nthu.edu.tw/KpSFR_data/TS-WorldCup.zip) |
| WorldCup 2014 | training and testing | [soccer_data.tar.gz](https://nhoma.github.io/data/soccer_data.tar.gz) |
| DFL Bundesliga Data Shootout videos | test without ground truth | [Kaggle](https://www.kaggle.com/competitions/dfl-bundesliga-data-shootout) |
| Projected landmark labels (ours) | training | [`Datasets/projected_labels`](Datasets/projected_labels) |

The images and videos belong to their providers and are not copied here.

## Results and evidence

* [Paper_Reproducibility/README.md](Paper_Reproducibility/README.md): what the files are and how to check them
* [Paper_Reproducibility/EVIDENCE_MAP.md](Paper_Reproducibility/EVIDENCE_MAP.md): 247 numbers of the paper and the file
  behind each

To check them (Python 3, nothing to install):

```bash
git clone https://github.com/Mahmoud-Ramzi5/Paper2_Homography.git
cd Paper2_Homography/Paper_Reproducibility
python check_evidence.py
```

## License and citation

Every public dataset keeps its own license. The projected labels are derived from the ground-truth homographies of
TS-WorldCup and WorldCup 2014, whose downloads contain no license text: check the providers' terms before reusing
them. To cite this work, see
[CITATION.cff](CITATION.cff).
