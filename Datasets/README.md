# Datasets

## Original datasets

None of their images or videos is redistributed here: download them from the providers. `projected_labels/` is derived
from the TS-WorldCup and WorldCup 2014 homographies, so check those providers' terms before reusing it.

| Dataset | Links | License or terms | Cite |
|---|---|---|---|
| Roboflow football-field-detection (317 images) | [Roboflow Universe](https://universe.roboflow.com/roboflow-jvuqo/football-field-detection-f07vi), [copy on Hugging Face](https://huggingface.co/datasets/martinjolif/football-pitch-detection) | CC BY 4.0 | Roboflow, 2024 |
| TS-WorldCup | [TS-WorldCup.zip](https://cgv.cs.nthu.edu.tw/KpSFR_data/TS-WorldCup.zip), [KpSFR repository](https://github.com/ericsujw/KpSFR) | The code repository is under the MIT license; no separate license is stated for the data | [Chu et al., 2022](https://doi.org/10.1109/cvprw56347.2022.00396) |
| WorldCup 2014 | [authors' page](https://nhoma.github.io/), [soccer_data.tar.gz](https://nhoma.github.io/data/soccer_data.tar.gz) | No license or terms stated on the page | [Homayounfar et al., 2017](https://doi.org/10.1109/cvpr.2017.427) |
| DFL Bundesliga Data Shootout | [Kaggle](https://www.kaggle.com/competitions/dfl-bundesliga-data-shootout) | The competition rules on Kaggle | DFL Deutsche Fußball Liga, 2022 |

Please cite the datasets you use from their original sources.

## projected_labels/

Landmark labels made from the published ground-truth homographies: the 32 pitch landmarks are projected into each
image through the inverse homography, and a landmark is labeled when it is in front of the camera and inside the
frame. Frames with fewer than 4 visible landmarks get no label. Only the training splits are here.

| Folder | Labeled frames | Source split |
|---|--:|---|
| `tswc_train` | 2,857 | TS-WorldCup training, 33 sequences |
| `wc14_train_val` | 209 | WorldCup 2014 training and validation |

Both use the YOLO format:

* `detect/`: one square box per visible landmark (1.8% of the image width), class = landmark index;
* `pose/`: one `pitch` object with 32 keypoints (x, y, visibility 0 or 2).

A label file is named after its source image; TS-WorldCup names also carry the sequence folder.
`manifest.csv` gives, per frame, whether it is labeled and how many landmarks are visible.

## landmarks.csv

The 32 classes and their positions on a 105 x 68 m pitch, origin at the center.

## splits/

* `roboflow_train.txt`, `roboflow_valid.txt`, `roboflow_test.txt`: the image names of the three splits (255, 34, 28);
* `dfl_frames.csv`: the DFL frames that were scored: 23 test clips (`dfl_test`) and 40 clips of other matches
  (`dfl_heldout`), with the match folder, file name, MD5 of the file and frame number.

The test splits of TS-WorldCup (887 frames) and WorldCup 2014 (186 images) are the providers' own.
