# A cross-source, leakage-audited benchmark for fruit-ripeness grading

**How reliable are deep learning models for grading fruit ripeness from clean and degraded photographs?**

Muhammad Ibrahim Tayyab and Abdullah Khan
National University of Sciences and Technology (NUST), Pakistan

**Paper (preprint):** M. I. Tayyab and A. Khan, "A Cross-Source, Leakage-Audited Benchmark: How Reliable Are Deep Learning Models for Grading Fruit Ripeness from Clean and Degraded Photographs?", Zenodo, 2026. https://doi.org/10.5281/zenodo.25691823 

In the paper, the final model ("ours" in the result files of this repository) is called **RipeMLNet**.

This repository holds the code, the split lists, every single prediction and the result tables of the study.

## What the study shows

Nine public image collections of banana, mango and tomato (11,953 labelled photographs) were put on one
four-stage scale: unripe, semi-ripe, ripe, spoiled. Photographs that belong together never sit on both sides of a split.

| Question | Result |
|---|---|
| Accuracy on photographs from the training sources (1,743 test photographs) | Ours 92.6 ± 0.6 % (ensemble 93.3 %). EfficientNet-B0, MobileNetV2 and a conventionally trained ConvNeXt-Tiny: 93 to 94 %. The usual accuracy does not separate the methods. |
| Mean accuracy over 32 degraded versions of the test photographs | Ours 88.8 %. Conventionally trained EfficientNet-B0 and MobileNetV2: 76.7 % and 78.2 %. |
| A collection left out of training | Every method drops to 62 to 75 % (ours 74.5 %). |
| Training on one collection instead of all the others | 44 to 59 % instead of 62 to 75 %: several sources add 13 to 18 points. |
| A public network that reports 98.9 % on its own test split | 74 to 90 % on bananas from four other sources. |
| A random file-level split of the Mendeley tomato dataset | 41 % of the held-out images have an exact copy in training. A re-implemented published recipe scores 91.4 % with the copies and 83.5 % without them. |
| Near-copies in the Kaggle banana dataset | Removing them changes accuracy by less than half a point: there the problem is the change of source, not leakage. |

## Where to start

| If you want | Open |
|---|---|
| The whole story, run by run, with every table | `docs/Study_History_and_Detailed_Results.pdf` |
| The final evaluation of our model | `results_run7/summary.md` |
| Other methods and other people's networks | `results_run8/summary.md` |
| The code | `notebooks/` |

## Contents

```
docs/           Study_History_and_Detailed_Results.pdf: what each run was for, what came out, all tables.
notebooks/      Kaggle notebooks, one per run (run 4 to run 8). Each is self-contained.
results_runN/   Output of run N: summary.md, result tables (csv), split lists (manifest*.csv),
                per-image predictions (predictions.csv), stored probabilities (npz), run log,
                and details_runN.zip (training curves and figures).
tools/          duplicate_audit.py: checks any train/test split for exact and near copies.
```

## Reproducing a run

The notebooks were written for Kaggle Notebooks with one NVIDIA T4 graphics processor.

1. Import a notebook from `notebooks/` into Kaggle (File, Import Notebook).
2. Settings: Accelerator **GPU T4 x2**, Internet **on**.
3. Run 8 only: Add Input, Datasets, *Banana Ripeness Classification Dataset* (shahriar26s).
4. Save Version, Save & Run All. Run 7 takes about 9.5 hours, Run 8 about 8 hours.
5. The run writes `results_runN.zip`; its `summary.md` is the file to read first.

The notebooks download the public image collections themselves. No images are stored in this repository.

## Checking a split for copies

```
pip install numpy pillow
python tools/duplicate_audit.py --train path/to/train --test path/to/test --out audit.csv
```

The class of an image is the name of its folder. The script reports byte-identical files, visual near-copies
(64-bit difference hash) and a control that shows how often the fingerprint matches by chance.

## Image collections

All collections are public and keep their own licences. Please cite their authors when you use them.

| Short name | Collection | Source |
|---|---|---|
| banana_bd | BananaImageBD | Mendeley Data, doi:10.17632/ptfscwtnyz.2 |
| banana_id | BananaID | Mendeley Data, doi:10.17632/h6n5srjjyw.1 |
| banana_annot | Annotated Banana Ripeness Stage Dataset | Mendeley Data, doi:10.17632/56c75hvm7r.2 |
| agri_banana, agri_tomato | AgriFreshNET Freshness and Shelf-Life Image Dataset | Mendeley Data, doi:10.17632/42m5tb7yv9.1 |
| mango | Alphonso Mango Ripening Stage Classification Dataset | Mendeley Data, doi:10.17632/tyghd6gxw2.1 |
| tomato | Tomato fruits dataset for binary and multiclass classification | Mendeley Data, doi:10.17632/x4s2jz55dx.1 |
| tomato_bd | Tomato Maturity Detection and Quality Grading Dataset | Mendeley Data, doi:10.17632/s42kpg8h37.1 |
| laboro | Laboro Tomato (CC BY-NC-SA 4.0, non-commercial) | github.com/laboroai/LaboroTomato |
| banana_days | Banana ripening dataset, day 0 to day 7 (probe only) | Mendeley Data, doi:10.17632/d5tczj7fs7.2 |
| (Run 8) | Banana Ripeness Classification Dataset | kaggle.com/datasets/shahriar26s/banana-ripeness-classification-dataset |
| (Run 8) | Public network riperoute-efficientnet-b0 | huggingface.co/Muthu27/riperoute-efficientnet-b0 |

## A note on the test set

The test part holds 1,743 photographs. 1,063 of them (the collections added from Run 5 on) were first used in
the final evaluation, Run 7. The other 680 (BananaImageBD, BananaID, mango, tomato) had been used before,
in the course project this study grew out of, to grade earlier models. No model was trained or tuned on the test part.

## Acknowledgements

With thanks to the National University of Sciences and Technology (NUST), to Kaggle, and to Claude by Anthropic.

## Licence

The code in this repository is released under the MIT licence (see `LICENSE`).
The image collections are not part of this repository and remain under the licences of their authors.
