# Run 7: the final run (the test set was opened once, in this run)

Pool: 11953 photos with a stage label from 9 datasets | train 8533, validation 1677, test 1743.
Split of the four old datasets: identical to Run 4, 5 and 6.
Total time: 569 min. Errors: 0. Skipped for time: 0.

Terms. Sigmoid output: three yes/no outputs p1, p2, p3 (is the stage at least 1, 2, 3); stage = number of outputs above 0.5, score = p1 + p2 + p3. Softmax output: four class probabilities q0..q3; stage = the most probable class, score = 0*q0 + 1*q1 + 2*q2 + 3*q3. Seed: the number that fixes the random starting weights and the order of the photos; one training per seed. ± is the standard deviation over the seeds. Ensemble: the probabilities of the networks of all seeds are averaged, then decoded.

## 0. Which configuration is primary (decided before any test number was computed)

- Unchanged network: ConvNeXt-Tiny, ImageNet-1k weights, backbone learning rate 0.0002.
- Combined configuration: ConvNeXt-Tiny with ImageNet-22k weights, Backbone learning rate 1e-4 (unchanged: 2e-4).
- Rule (cell 1): the configuration with the higher mean accuracy on left-out sources is primary; a tie or no result gives the combined configuration.
- Result: unchanged 70.2 %, combined 74.5 % (mean over 8 left-out datasets, 16 paired trainings; combined higher in 6 of 8 datasets).
- **Primary configuration: Combined configuration (ImageNet-22k weights, backbone learning rate 1e-4).**

## 1. Test set: 1743 photos never used before (accuracy in %)

| Model | Networks | Test, single network (mean ± SD) | Test, ensemble | 95 % interval of the ensemble | Validation, single network | Test with mirror averaging | Minutes per training and grading |
|---|---|---|---|---|---|---|---|
| Primary: combined, sigmoid | 3 | 92.6 ± 0.6 (n=3) | 93.3 | 91.6 to 94.9 | 92.0 ± 0.3 (n=3) | 92.7 ± 0.8 (n=3) | 17 ± 1 (n=3) |
| Primary: combined, softmax | 3 | 93.1 ± 1.3 (n=3) | 94.5 | 93.2 to 95.8 | 93.0 ± 1.1 (n=3) | 93.0 ± 1.4 (n=3) | 17 ± 3 (n=3) |
| Other: unchanged, sigmoid | 3 | 92.2 ± 0.7 (n=3) | 93.2 | 91.5 to 94.8 | 92.2 ± 0.9 (n=3) | 92.7 ± 0.6 (n=3) | 18 ± 2 (n=3) |

The interval redraws whole groups of photos (all photos of one fruit, one burst or one block together; 453 groups), 2000 times. With one network the 'ensemble' is that network.

| Model | Macro-F1 % | Off by 2 or more stages % | QWK | Score: mean abs. error (stages) | Score: Spearman with the true stage |
|---|---|---|---|---|---|
| Primary: combined, sigmoid | 91.4 ± 0.9 (n=3) | 0.6 ± 0.2 (n=3) | 0.956 ± 0.007 (n=3) | 0.104 ± 0.007 (n=3) | 0.928 ± 0.007 (n=3) |
| Primary: combined, softmax | 91.8 ± 1.2 (n=3) | 0.6 ± 0.1 (n=3) | 0.958 ± 0.006 (n=3) | 0.099 ± 0.017 (n=3) | 0.930 ± 0.002 (n=3) |
| Other: unchanged, sigmoid | 90.9 ± 0.8 (n=3) | 0.7 ± 0.1 (n=3) | 0.954 ± 0.005 (n=3) | 0.111 ± 0.015 (n=3) | 0.928 ± 0.004 (n=3) |

By part of the test set (single networks, mean ± SD; last column: ensemble of the primary sigmoid networks):

| Part | Test photos | Primary: combined, sigmoid | Primary: combined, softmax | Other: unchanged, sigmoid | Primary sigmoid, ensemble |
|---|---|---|---|---|---|
| Four old datasets | 680 | 89.8 ± 1.1 (n=3) | 90.1 ± 1.7 (n=3) | 88.7 ± 1.4 (n=3) | 90.4 |
| New datasets | 1063 | 94.4 ± 0.3 (n=3) | 95.0 ± 1.1 (n=3) | 94.4 ± 0.4 (n=3) | 95.1 |
| Fruit: banana | 537 | 90.5 ± 0.9 (n=3) | 90.6 ± 1.8 (n=3) | 89.6 ± 1.2 (n=3) | 91.1 |
| Fruit: mango | 79 | 98.3 ± 1.9 (n=3) | 99.2 ± 0.7 (n=3) | 98.7 ± 2.2 (n=3) | 100.0 |
| Fruit: tomato | 1127 | 93.1 ± 0.7 (n=3) | 93.9 ± 1.3 (n=3) | 93.0 ± 0.4 (n=3) | 93.9 |
| Dataset: agri_banana | 57 | 100.0 ± 0.0 (n=3) | 100.0 ± 0.0 (n=3) | 100.0 ± 0.0 (n=3) | 100.0 |
| Dataset: agri_tomato | 90 | 96.3 ± 2.8 (n=3) | 98.1 ± 0.6 (n=3) | 97.0 ± 0.6 (n=3) | 97.8 |
| Dataset: banana_annot | 101 | 94.4 ± 1.5 (n=3) | 97.0 ± 1.0 (n=3) | 97.0 ± 1.0 (n=3) | 95.0 |
| Dataset: banana_bd | 119 | 94.4 ± 1.3 (n=3) | 95.8 ± 3.0 (n=3) | 95.5 ± 0.5 (n=3) | 95.8 |
| Dataset: banana_id | 260 | 85.1 ± 1.6 (n=3) | 83.7 ± 2.6 (n=3) | 81.8 ± 2.5 (n=3) | 85.4 |
| Dataset: laboro | 411 | 90.1 ± 2.1 (n=3) | 90.8 ± 0.5 (n=3) | 89.9 ± 0.6 (n=3) | 90.3 |
| Dataset: mango | 79 | 98.3 ± 1.9 (n=3) | 99.2 ± 0.7 (n=3) | 98.7 ± 2.2 (n=3) | 100.0 |
| Dataset: tomato | 222 | 89.6 ± 2.0 (n=3) | 91.4 ± 1.6 (n=3) | 89.5 ± 0.9 (n=3) | 90.1 |
| Dataset: tomato_bd | 404 | 97.4 ± 1.9 (n=3) | 97.4 ± 2.3 (n=3) | 97.0 ± 0.9 (n=3) | 98.8 |

Earlier numbers on the 680 test photos of the four old datasets: Run 2, ResNet50 with sigmoid output, trained on the four old datasets only: 88.1 %.

Confusion matrix of the primary sigmoid ensemble (rows: true stage, columns: predicted stage):

| | predicted unripe | predicted semi-ripe | predicted ripe | predicted spoiled | recall % |
|---|---|---|---|---|---|
| true unripe | 423 | 8 | 5 | 2 | 96.6 |
| true semi-ripe | 20 | 189 | 10 | 0 | 86.3 |
| true ripe | 1 | 28 | 685 | 29 | 92.2 |
| true spoiled | 0 | 1 | 13 | 329 | 95.9 |

## 2. Paired comparisons on the same test photos

| Comparison | Difference of the ensembles, points | Photos only the first gets right | Photos only the second gets right | p (exact sign test) | Difference per seed, points |
|---|---|---|---|---|---|
| Sigmoid minus softmax (primary configuration) | -1.3 | 25 | 47 | 0.013 | -0.6 ± 1.6 (n=3) |
| Combined minus unchanged (sigmoid) | +0.1 | 35 | 33 | 0.904 | +0.4 ± 1.2 (n=3) |

p is the chance of a split at least this uneven if the two models were equally good. Photos of one fruit are not independent, so p is somewhat too small.

Continuous score, primary configuration: mean absolute difference between the sigmoid score and the softmax score on the same photo 0.046 stages; rank correlation between the two scores 0.989.

## 3. Damaged test photos (accuracy in %; networks: mean over their seeds)

Each damage has 4 strengths; 'level 4' is the strongest. 'Mean of the 32 damaged cases' = 8 kinds x 4 strengths. Greyscale is extra and not part of the 32.
Colour SVM: 47 hand-made colour numbers per photo and one support vector machine per fruit. It is told which fruit is in the photo; the networks are not.

| Model | Clean | Mean of the 32 damaged cases | JPEG level 4 | Low resolution level 4 | Blur level 4 | Dim light level 4 | Over-exposed level 4 | Warm lamp level 4 | Cool lamp level 4 | Noise level 4 | Greyscale |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Primary: combined, sigmoid | 92.6 | 88.8 ± 0.6 (n=3) | 73.6 | 73.8 | 81.9 | 91.4 | 87.2 | 90.6 | 88.4 | 81.4 | 63.4 |
| Primary: combined, softmax | 93.1 | 89.8 ± 1.4 (n=3) | 79.1 | 74.4 | 81.2 | 91.2 | 88.1 | 91.1 | 91.4 | 85.6 | 64.6 |
| Other: unchanged, sigmoid | 92.2 | 88.5 ± 0.9 (n=3) | 77.5 | 70.2 | 77.7 | 90.9 | 87.2 | 90.6 | 88.8 | 85.3 | 64.5 |
| Colour SVM | 86.7 | 64.5 | 60.1 | 79.5 | 77.7 | 42.6 | 66.8 | 39.8 | 47.8 | 30.2 | 32.0 |
| Colour SVM, trained with augmentation | 86.3 | 72.7 | 70.7 | 80.1 | 75.8 | 50.3 | 68.5 | 53.1 | 45.4 | 51.8 | 27.5 |

Low resolution by strength (the photo is shrunk by the factor and enlarged again):

| Model | factor 2 | factor 4 | factor 8 | factor 16 |
|---|---|---|---|---|
| Primary: combined, sigmoid | 92.2 | 91.0 | 82.8 | 73.8 |
| Primary: combined, softmax | 92.8 | 90.9 | 81.3 | 74.4 |
| Other: unchanged, sigmoid | 92.0 | 90.0 | 75.6 | 70.2 |
| Colour SVM | 85.7 | 85.4 | 83.9 | 79.5 |
| Colour SVM, trained with augmentation | 85.5 | 83.6 | 82.3 | 80.1 |

Run 5 and Run 6 measured the same on validation photos (Run 5: network 92.8 clean, 89.0 damaged; colour SVM 62.2 damaged).

## 4. Leave one source out (accuracy in %, sigmoid output)

'Included': the final network (all sources in training), graded on the test photos of this dataset. 'Left out': the network never saw this source; graded on all photos of the dataset outside the test split.

| Dataset | Stages | Photos (left out) | Included, unchanged | Left out, unchanged | Included, combined | Left out, combined | Left out: combined minus unchanged, points |
|---|---|---|---|---|---|---|---|
| banana_bd | 0, 1, 2, 3 | 699 | 95.5 ± 0.5 (n=3) | 74.6 ± 2.7 (n=2) | 94.4 ± 1.3 (n=3) | 74.6 ± 2.3 (n=2) | 0.0 ± 0.4 (n=2) |
| banana_id | 0, 1, 2, 3 | 1700 | 81.8 ± 2.5 (n=3) | 58.9 ± 0.9 (n=2) | 85.1 ± 1.6 (n=3) | 60.2 ± 1.2 (n=2) | 1.4 ± 2.1 (n=2) |
| tomato | 0, 2, 3 | 1334 | 89.5 ± 0.9 (n=3) | 52.1 ± 1.4 (n=2) | 89.6 ± 2.0 (n=3) | 50.6 ± 1.5 (n=2) | -1.5 ± 0.2 (n=2) |
| laboro | 0, 1, 2 | 1915 | 89.9 ± 0.6 (n=3) | 58.8 ± 1.6 (n=2) | 90.1 ± 2.1 (n=3) | 60.8 ± 3.1 (n=2) | 2.0 ± 1.5 (n=2) |
| tomato_bd | 0, 2, 3 | 2015 | 97.0 ± 0.9 (n=3) | 75.2 ± 0.9 (n=2) | 97.4 ± 1.9 (n=3) | 89.3 ± 2.8 (n=2) | 14.2 ± 1.9 (n=2) |
| banana_annot | 0, 2, 3 | 713 | 97.0 ± 1.0 (n=3) | 74.5 ± 2.6 (n=2) | 94.4 ± 1.5 (n=3) | 87.0 ± 1.3 (n=2) | 12.6 ± 3.9 (n=2) |
| agri_banana | 2, 3 | 417 | 100.0 ± 0.0 (n=3) | 78.1 ± 0.8 (n=2) | 100.0 ± 0.0 (n=3) | 81.7 ± 0.2 (n=2) | 3.6 ± 0.7 (n=2) |
| agri_tomato | 2, 3 | 748 | 97.0 ± 0.6 (n=3) | 89.9 ± 1.4 (n=2) | 96.3 ± 2.8 (n=3) | 91.8 ± 4.0 (n=2) | 1.9 ± 5.4 (n=2) |
| **Mean of the datasets** | | | 93.5 | 70.2 | 93.4 | 74.5 | +4.3 |

Per stage, left out (recall in %, all seeds together) and how well the score still orders the photos:

| Dataset | Configuration | 0 unripe | 1 semi-ripe | 2 ripe | 3 spoiled | Score: Spearman with the true stage | Score: mean abs. error |
|---|---|---|---|---|---|---|---|
| banana_bd | unchanged | 97.3 | 32.1 | 74.5 | 93.4 | 0.937 ± 0.003 (n=2) | 0.248 ± 0.025 (n=2) |
| banana_bd | combined | 94.1 | 26.4 | 85.6 | 92.2 | 0.939 ± 0.003 (n=2) | 0.255 ± 0.023 (n=2) |
| banana_id | unchanged | 94.6 | 22.9 | 81.2 | 35.3 | 0.811 ± 0.002 (n=2) | 0.449 ± 0.016 (n=2) |
| banana_id | combined | 99.2 | 29.6 | 73.1 | 40.5 | 0.827 ± 0.002 (n=2) | 0.453 ± 0.022 (n=2) |
| tomato | unchanged | 0.0 | - | 99.8 | 6.9 | 0.409 ± 0.099 (n=2) | 0.534 ± 0.017 (n=2) |
| tomato | combined | 0.0 | - | 99.9 | 3.5 | 0.401 ± 0.004 (n=2) | 0.550 ± 0.016 (n=2) |
| laboro | unchanged | 91.9 | 9.0 | 48.9 | - | 0.589 ± 0.010 (n=2) | 0.525 ± 0.013 (n=2) |
| laboro | combined | 97.9 | 4.8 | 49.8 | - | 0.742 ± 0.013 (n=2) | 0.473 ± 0.066 (n=2) |
| tomato_bd | unchanged | 94.1 | - | 57.2 | 96.4 | 0.852 ± 0.004 (n=2) | 0.266 ± 0.016 (n=2) |
| tomato_bd | combined | 93.1 | - | 88.6 | 88.3 | 0.872 ± 0.005 (n=2) | 0.132 ± 0.038 (n=2) |
| banana_annot | unchanged | 86.0 | - | 66.9 | 70.9 | 0.913 ± 0.001 (n=2) | 0.287 ± 0.016 (n=2) |
| banana_annot | combined | 96.2 | - | 87.1 | 77.6 | 0.925 ± 0.007 (n=2) | 0.161 ± 0.017 (n=2) |
| agri_banana | unchanged | - | - | 44.4 | 97.2 | 0.767 ± 0.038 (n=2) | 0.242 ± 0.004 (n=2) |
| agri_banana | combined | - | - | 49.3 | 100.0 | 0.828 ± 0.004 (n=2) | 0.204 ± 0.011 (n=2) |
| agri_tomato | unchanged | - | - | 92.3 | 83.1 | 0.688 ± 0.002 (n=2) | 0.113 ± 0.012 (n=2) |
| agri_tomato | combined | - | - | 94.3 | 84.9 | 0.686 ± 0.008 (n=2) | 0.095 ± 0.042 (n=2) |

## 5. Can a few labelled photos of the new source repair the stage boundaries?

The network is not retrained. Only the three cuts (0.5 by default) on its sigmoid outputs are set again, using about 20 labelled photos per stage of the left-out source (whole fruits, drawn at random, 30 draws). Accuracy is measured on the remaining photos of that source. 'Best possible cuts' sets the cuts on all photos of the source and grades the same photos: an optimistic reference, not an honest number.

| Dataset | Configuration | Cuts at 0.5 | Cuts set on a few labelled photos | Gain, points | Labelled photos used | Best possible cuts |
|---|---|---|---|---|---|---|
| agri_banana | unchanged | 79.1 ± 1.1 (n=2) | 76.1 ± 0.6 (n=2) | -3.0 | 48 | 79.4 ± 0.7 (n=2) |
| agri_banana | combined | 82.7 ± 0.5 (n=2) | 85.7 ± 0.7 (n=2) | +3.0 | 48 | 87.1 ± 1.4 (n=2) |
| agri_tomato | unchanged | 89.8 ± 1.4 (n=2) | 88.8 ± 1.5 (n=2) | -1.0 | 55 | 91.4 ± 0.0 (n=2) |
| agri_tomato | combined | 91.9 ± 4.3 (n=2) | 89.9 ± 0.7 (n=2) | -2.0 | 55 | 93.9 ± 1.0 (n=2) |
| banana_annot | unchanged | 74.5 ± 2.6 (n=2) | 82.1 ± 0.7 (n=2) | +7.6 | 67 | 87.0 ± 0.5 (n=2) |
| banana_annot | combined | 87.1 ± 1.4 (n=2) | 89.7 ± 0.9 (n=2) | +2.6 | 67 | 93.1 ± 0.1 (n=2) |
| banana_bd | unchanged | 74.6 ± 2.7 (n=2) | 79.6 ± 0.5 (n=2) | +5.0 | 80 | 82.8 ± 0.5 (n=2) |
| banana_bd | combined | 74.7 ± 2.3 (n=2) | 80.7 ± 1.7 (n=2) | +6.1 | 80 | 83.7 ± 1.6 (n=2) |
| banana_id | unchanged | 58.9 ± 0.8 (n=2) | 62.5 ± 1.4 (n=2) | +3.6 | 83 | 65.6 ± 0.1 (n=2) |
| banana_id | combined | 60.3 ± 1.3 (n=2) | 64.2 ± 1.3 (n=2) | +4.0 | 83 | 67.4 ± 1.6 (n=2) |
| laboro | unchanged | 58.8 ± 1.6 (n=2) | 57.9 ± 0.9 (n=2) | -0.9 | 99 | 59.0 ± 1.4 (n=2) |
| laboro | combined | 60.7 ± 3.1 (n=2) | 65.3 ± 0.6 (n=2) | +4.5 | 99 | 67.5 ± 0.5 (n=2) |
| tomato | unchanged | 53.0 ± 1.4 (n=2) | 58.2 ± 1.6 (n=2) | +5.2 | 65 | 69.6 ± 3.8 (n=2) |
| tomato | combined | 51.5 ± 1.6 (n=2) | 53.4 ± 1.4 (n=2) | +2.0 | 65 | 67.2 ± 0.2 (n=2) |
| tomato_bd | unchanged | 74.9 ± 0.9 (n=2) | 83.9 ± 0.3 (n=2) | +9.0 | 88 | 88.7 ± 0.1 (n=2) |
| tomato_bd | combined | 89.3 ± 2.9 (n=2) | 90.0 ± 1.2 (n=2) | +0.7 | 88 | 92.2 ± 0.7 (n=2) |
| **Mean of the datasets** | unchanged | 70.4 | 73.6 | +3.2 | | 78.0 |
| **Mean of the datasets** | combined | 74.8 | 77.4 | +2.6 | | 81.5 |

## 6. Numbers that can stand next to published ones

**BananaImageBD as an unseen dataset, three classes** (green, ripe, overripe; a semi-ripe answer counts as an error; all photos of the dataset, test split included, because this network never saw the dataset). This is the protocol of Ortiz-Mata et al., AgriEngineering 2026, 8, 459, Table 12.

| Model | Photos | Accuracy % | Macro-F1 (3 classes) % | Answered 'semi-ripe' (an error) % | The semi-ripe photos were called unripe / semi-ripe / ripe / spoiled % |
|---|---|---|---|---|---|
| Ours, unchanged, BananaImageBD never seen in training | 615 | 88.6 ± 0.5 (n=2) | 89.4 ± 1.5 (n=2) | 2.5 | 23.6 / 32.3 / 43.6 / 0.5 |
| Ours, combined, BananaImageBD never seen in training | 615 | 90.9 ± 0.5 (n=2) | 91.9 ± 0.1 (n=2) | 2.4 | 11.8 / 26.6 / 61.6 / 0.0 |
| Published: eight classifiers trained on one Kaggle banana dataset (their Table 12) | 616 | 32.8 to 61.2 | 30.5 to 70.6 | - | - |

Their networks trained on one source with four classes (unripe, ripe, overripe, rotten); ours trained on the other sources of this study with four stages. So the rows show the same test, not the same training.

**BananaImageBD inside training, green and semi-ripe merged into one class** (test photos of this dataset, n = 119): 94.7 ± 1.3 (n=3) %. A GitHub project (RipenessMeter, MobileNetV3-Small, near-duplicates removed) reports 93.9 % on 98 photos with the same merge.

**One network per dataset, every file, random 70 / 10 / 20 split** (the usual protocol in papers; unchanged network; held-out accuracy in %):

| Dataset | Ours, random split of all files | Held-out photos with an exact copy in training % | Ours on those photos | Ours on the held-out photos without a copy | Held-out photos whose fruit is in training % | Ours, split by fruit | Published |
|---|---|---|---|---|---|---|---|
| tomato | 92.4 ± 0.8 (n=3) | 41.2 | 97.0 ± 0.5 (n=3) | 89.1 ± 1.5 (n=3) | 98.6 | 87.0 (Run 5) | 96.67 (Inception-v3 features + SVM, Mputu et al. 2024, random 70/10/20 split of the 2,400 files); 92 (XGBoost on fused features, Foods 2026) |
| banana_bd | 94.9 ± 0.7 (n=3) | 0.2 | 100.0 (n=1) | 94.9 ± 0.7 (n=3) | 2.2 | 93.0 (Run 5) | 97.56 (a GitHub project, split not described); 95.0 (a fine-tuned vision-language model, grouped split) |
| banana_id | 88.4 ± 0.1 (n=3) | 0.0 | - | 88.4 ± 0.1 (n=3) | 96.9 | 81.6 (Run 5) | 82.7 (the same vision-language model, grouped split) |
| mango | 95.6 ± 0.4 (n=3) | 0.0 | - | 95.6 ± 0.4 (n=3) | 46.7 | 92.3 (Run 6) | 97.6 (colour features + SVM, Prabhu et al. 2024, on 2,400 samples; the public dataset has 750) |

In this final run the literature-style networks use every file of the dataset (Run 6 left our test photos out). They are separate networks and play no part in the final networks.
Published numbers: the GitHub and model-card numbers are not peer reviewed; the mango number is on a larger private set of samples and is not comparable.

## 7. Outside tests of the continuous score (photos of kinds that were never trained)

**Bananas photographed every day** (primary sigmoid networks). The score should rise from day to day. These bananas start yellow, so this tests the ripe-to-spoiled half of the scale.

| Bananas with 4 or more usable days | Mean rank correlation of score with day (per banana) | Bananas with a positive correlation % | Mean score, first day | Mean score, last day |
|---|---|---|---|---|
| 19 | 0.943 ± 0.016 (n=3) | 100.0 ± 0.0 (n=3) | 1.87 | 3.00 |

**In-between classes.** The class in the middle was never trained. Its score should lie between its two neighbours. 'Order' is the chance that a photo of the later class gets the higher score (50 % = no order, 100 % = always).

| Probe | Model | Photos of the probe | Mean score: earlier class | Mean score: probe | Mean score: later class | Order: probe above earlier % | Order: later above probe % |
|---|---|---|---|---|---|---|---|
| semi_fresh_banana (fresh < probe < rotten) | primary, source in training (neighbours: its test photos) | 196 | 2.00 | 2.61 | 3.00 | 96.6 ± 0.2 (n=3) | 92.2 ± 1.9 (n=3) |
| semi_fresh_banana (fresh < probe < rotten) | unchanged, this source left out | 161 | 1.83 | 2.89 | 2.95 | 94.7 ± 0.5 (n=2) | 52.7 ± 13.4 (n=2) |
| semi_fresh_banana (fresh < probe < rotten) | combined, this source left out | 161 | 1.79 | 2.94 | 3.00 | 97.2 ± 0.0 (n=2) | 65.7 ± 1.8 (n=2) |
| semi_fresh_tomato (fresh < probe < rotten) | primary, source in training (neighbours: its test photos) | 290 | 2.00 | 2.24 | 2.93 | 89.0 ± 2.6 (n=3) | 95.6 ± 1.5 (n=3) |
| semi_fresh_tomato (fresh < probe < rotten) | unchanged, this source left out | 231 | 2.06 | 2.30 | 2.82 | 69.0 ± 2.0 (n=2) | 87.8 ± 1.0 (n=2) |
| semi_fresh_tomato (fresh < probe < rotten) | combined, this source left out | 231 | 2.06 | 2.32 | 2.84 | 75.2 ± 1.3 (n=2) | 87.8 ± 0.6 (n=2) |
| tomato_mature (immature < probe < fresh) | primary, source in training (neighbours: its test photos) (background differs between the classes) | 498 | 0.00 | 0.46 | 2.03 | 99.8 ± 0.0 (n=3) | 95.6 ± 2.5 (n=3) |
| tomato_mature (immature < probe < fresh) | unchanged, this source left out | 460 | 0.10 | 1.02 | 2.30 | 95.9 ± 0.1 (n=2) | 91.6 ± 1.6 (n=2) |
| tomato_mature (immature < probe < fresh) | combined, this source left out | 460 | 0.09 | 1.15 | 2.12 | 97.7 ± 0.2 (n=2) | 93.9 ± 0.7 (n=2) |

tomato_mature: in tomato_bd the unripe and the 'mature' tomatoes are on the plant, the fresh and rotten ones on a table. A network that trained on tomato_bd can read the background, so only the rows 'this source left out' are a clean test for it.

## Notes

- The test photos were never used for training, for early stopping, for choosing a setting, or for the rule that named the primary configuration. Their numbers were computed once, in cell 21 of this run. The only exception are the separate literature-style networks of section 6: they split every file of one dataset at random, as papers do, so they also train on photos of our test split. They feed nothing else.
- Early stopping used the validation photos. The 'included' column of section 4 and all of sections 1 to 3 are test numbers; section 4 'left out', section 5 and the rule use photos outside the test split.
- The trained final networks are stored as files in the folder models_run7 of the notebook output (not inside the zip).
- Every single answer of every network is in predictions.csv, final_probabilities.npz and lodo_probabilities.npz, so further tables can be made without a new run.
- Laboro Tomato has a non-commercial licence (CC BY-NC-SA 4.0).
- Skipped for time: nothing
- Errors: none