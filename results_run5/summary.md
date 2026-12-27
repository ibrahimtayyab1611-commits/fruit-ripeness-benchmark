# Run 5: development run (the test split stayed locked)

Network: convnext_tiny. Pool: 11953 images with a stage label from 9 datasets | train 8533, validation 1677, test 1743 (locked, not used). Probes (never trained): 1004.
Split of the four old datasets: identical to Run 4 (train, validation and test lists all match).
Total time: 475 min. Errors: 0. Skipped for time: 0.

## Data

| Dataset | Fruit | 0 unripe | 1 semi-ripe | 2 ripe | 3 spoiled | train | validation | test (locked) |
|---|---|---|---|---|---|---|---|---|
| agri_banana (new) | banana | 0 | 0 | 173 | 301 | 327 | 90 | 57 |
| agri_tomato (new) | tomato | 0 | 0 | 590 | 248 | 575 | 173 | 90 |
| banana_annot (new) | banana | 271 | 0 | 273 | 270 | 623 | 90 | 101 |
| banana_bd | banana | 212 | 203 | 200 | 203 | 596 | 103 | 119 |
| banana_id | banana | 408 | 488 | 616 | 448 | 1396 | 304 | 260 |
| laboro (new) | tomato | 1149 | 622 | 555 | 0 | 1685 | 230 | 411 |
| mango | mango | 249 | 249 | 250 | 0 | 594 | 75 | 79 |
| tomato | tomato | 93 | 0 | 797 | 666 | 1161 | 173 | 222 |
| tomato_bd (new) | tomato | 433 | 0 | 1350 | 636 | 1576 | 439 | 404 |

Probes: tomato_mature 460, semi_fresh_tomato 231, semi_fresh_banana 161, banana_days 152.

## A. Main models (validation accuracy in %, mean ± standard deviation over seeds)

| Model | All validation photos | Old four datasets | New datasets | banana | mango | tomato | With mirror averaging | Compressed photos |
|---|---|---|---|---|---|---|---|---|
| All datasets, sigmoid | 92.8 ± 0.1 (n=3) | 88.3 ± 0.2 (n=3) | 95.8 ± 0.1 (n=3) | 90.5 ± 0.0 (n=3) | 95.1 ± 2.0 (n=3) | 94.1 ± 0.1 (n=3) | 93.0 ± 0.2 (n=3) | 91.7 ± 0.4 (n=3) |
| All datasets, softmax | 92.7 ± 0.4 (n=3) | 88.0 ± 0.8 (n=3) | 95.8 ± 0.3 (n=3) | 90.2 ± 0.4 (n=3) | 98.2 ± 2.0 (n=3) | 93.8 ± 0.4 (n=3) | 93.1 ± 0.3 (n=3) | 91.4 ± 0.3 (n=3) |
| Four old datasets only, sigmoid | 71.5 ± 1.0 (n=3) | 89.1 ± 0.7 (n=3) | 60.3 ± 1.1 (n=3) | 87.8 ± 1.5 (n=3) | 99.1 ± 1.5 (n=3) | 60.1 ± 1.3 (n=3) | 72.2 ± 1.2 (n=3) | 73.5 ± 1.1 (n=3) |

Run 4 for comparison (old four datasets only, old augmentation, ConvNeXt sigmoid): 89.8 ± 1.0 on the old validation photos.
The row 'Four old datasets only' never saw the new datasets, so its 'New datasets' column is a different-camera number.

### A, sigmoid against softmax: stage and continuous score (all validation photos)

| Model | Stage: accuracy % | Stage: macro-F1 % | Stage: off by 2 or more % | Stage: QWK | Score: mean abs. error | Score: Spearman |
|---|---|---|---|---|---|---|
| All datasets, sigmoid | 92.8 ± 0.1 (n=3) | 91.5 ± 0.0 (n=3) | 0.5 ± 0.1 (n=3) | 0.955 ± 0.002 (n=3) | 0.094 ± 0.004 (n=3) | 0.926 ± 0.001 (n=3) |
| All datasets, softmax | 92.7 ± 0.4 (n=3) | 91.3 ± 0.7 (n=3) | 0.6 ± 0.1 (n=3) | 0.955 ± 0.003 (n=3) | 0.104 ± 0.002 (n=3) | 0.926 ± 0.002 (n=3) |
| Four old datasets only, sigmoid | 71.5 ± 1.0 (n=3) | 70.0 ± 0.8 (n=3) | 3.4 ± 1.4 (n=3) | 0.833 ± 0.016 (n=3) | 0.315 ± 0.007 (n=3) | 0.872 ± 0.006 (n=3) |

### A, per dataset (validation accuracy in %)

| Dataset | n | All datasets, sigmoid | All datasets, softmax | Four old datasets only, sigmoid |
|---|---|---|---|---|
| agri_banana | 90 | 100.0 ± 0.0 (n=3) | 100.0 ± 0.0 (n=3) | 93.0 ± 2.8 (n=3) |
| agri_tomato | 173 | 98.5 ± 0.9 (n=3) | 99.2 ± 0.7 (n=3) | 39.3 ± 6.0 (n=3) |
| banana_annot | 90 | 98.5 ± 0.6 (n=3) | 98.9 ± 1.1 (n=3) | 87.0 ± 3.6 (n=3) |
| banana_bd | 103 | 92.6 ± 1.1 (n=3) | 92.9 ± 2.2 (n=3) | 92.9 ± 1.1 (n=3) |
| banana_id | 304 | 84.5 ± 0.3 (n=3) | 83.8 ± 0.5 (n=3) | 84.9 ± 3.2 (n=3) |
| laboro | 230 | 89.0 ± 1.3 (n=3) | 88.6 ± 1.5 (n=3) | 52.6 ± 3.5 (n=3) |
| mango | 75 | 95.1 ± 2.0 (n=3) | 98.2 ± 2.0 (n=3) | 99.1 ± 1.5 (n=3) |
| tomato | 173 | 89.4 ± 0.3 (n=3) | 88.1 ± 1.5 (n=3) | 89.8 ± 3.3 (n=3) |
| tomato_bd | 439 | 96.8 ± 0.9 (n=3) | 96.7 ± 0.7 (n=3) | 60.4 ± 2.6 (n=3) |

## A2. Damaged photos (validation accuracy in %, mean over seeds)

**All validation photos**

| Model | Clean | Mean of the 32 damaged cases | JPEG level 4 | Low resolution level 4 | Blur level 4 | Dim light level 4 | Over-exposed level 4 | Warm lamp level 4 | Cool lamp level 4 | Noise level 4 |
|---|---|---|---|---|---|---|---|---|---|---|
| All datasets, sigmoid | 92.8 | 89.0 ± 0.3 (n=3) | 75.1 | 65.2 | 78.5 | 91.6 | 87.5 | 91.4 | 89.9 | 87.4 |
| All datasets, softmax | 92.7 | 88.7 ± 0.4 (n=3) | 78.9 | 64.9 | 75.5 | 91.3 | 86.7 | 90.2 | 88.8 | 87.3 |
| Four old datasets only, sigmoid | 71.5 | 70.4 ± 0.2 (n=3) | 61.9 | 55.8 | 70.7 | 71.5 | 66.4 | 66.2 | 70.1 | 68.8 |
| Colour SVM | 86.1 | 62.2 (n=1) | 62.7 | 80.3 | 77.2 | 43.9 | 64.9 | 36.0 | 47.3 | 22.2 |
| Colour SVM, with augmentation | 84.9 | 71.0 (n=1) | 72.7 | 80.1 | 74.5 | 51.5 | 68.0 | 48.2 | 37.8 | 25.6 |

**Old four datasets only (Run 4, ConvNeXt, one seed, old augmentation: clean 90.7, mean of the damaged cases 81.5)**

| Model | Clean | Mean of the 32 damaged cases | JPEG level 4 | Low resolution level 4 | Blur level 4 | Dim light level 4 | Over-exposed level 4 | Warm lamp level 4 | Cool lamp level 4 | Noise level 4 |
|---|---|---|---|---|---|---|---|---|---|---|
| All datasets, sigmoid | 88.3 | 83.3 ± 0.3 (n=3) | 67.4 | 64.8 | 70.5 | 86.1 | 78.2 | 86.0 | 81.8 | 80.5 |
| All datasets, softmax | 88.0 | 82.8 ± 0.8 (n=3) | 67.7 | 62.7 | 71.1 | 85.8 | 77.0 | 83.3 | 79.9 | 80.0 |
| Four old datasets only, sigmoid | 89.1 | 83.7 ± 0.2 (n=3) | 68.9 | 58.9 | 71.9 | 86.8 | 77.3 | 85.9 | 80.3 | 81.9 |
| Colour SVM | 78.9 | 56.1 (n=1) | 50.1 | 74.2 | 72.5 | 44.3 | 52.5 | 29.3 | 44.3 | 29.5 |
| Colour SVM, with augmentation | 79.2 | 61.3 (n=1) | 65.6 | 74.4 | 66.1 | 33.0 | 54.7 | 32.7 | 24.3 | 19.4 |

The colour SVM is told which fruit it is looking at (one SVM per fruit); the network is not.

## B. Leave one source out (accuracy in %)

'Included': the network trained on all datasets, graded on the validation photos of this dataset (experiment A).
'Left out': the network never saw this source; graded on the same validation photos, and on all its photos outside the locked test split.

| Dataset | Stages | Included, sigmoid | Included, softmax | Left out, sigmoid (validation photos) | Left out, softmax (validation photos) | Left out, sigmoid (all photos) | Left out, softmax (all photos) | n all |
|---|---|---|---|---|---|---|---|---|
| agri_banana | 2, 3 | 100.0 ± 0.0 (n=3) | 100.0 ± 0.0 (n=3) | 93.3 ± 0.0 (n=2) | 94.4 (n=1) | 80.1 ± 0.0 (n=2) | 77.7 (n=1) | 417 |
| agri_tomato | 2, 3 | 98.5 ± 0.9 (n=3) | 99.2 ± 0.7 (n=3) | 93.4 ± 0.4 (n=2) | 91.9 (n=1) | 90.2 ± 0.4 (n=2) | 90.1 (n=1) | 748 |
| banana_annot | 0, 2, 3 | 98.5 ± 0.6 (n=3) | 98.9 ± 1.1 (n=3) | 76.7 ± 4.7 (n=2) | 90.0 (n=1) | 81.4 ± 2.7 (n=2) | 82.2 (n=1) | 713 |
| banana_bd | 0, 1, 2, 3 | 92.6 ± 1.1 (n=3) | 92.9 ± 2.2 (n=3) | 74.8 ± 5.5 (n=2) | 67.0 (n=1) | 75.5 ± 2.0 (n=2) | 72.8 (n=1) | 699 |
| banana_id | 0, 1, 2, 3 | 84.5 ± 0.3 (n=3) | 83.8 ± 0.5 (n=3) | 59.7 ± 0.2 (n=2) | 59.9 (n=1) | 59.4 ± 1.0 (n=2) | 58.4 (n=1) | 1700 |
| laboro | 0, 1, 2 | 89.0 ± 1.3 (n=3) | 88.6 ± 1.5 (n=3) | 50.2 ± 0.3 (n=2) | 48.3 (n=1) | 58.8 ± 1.6 (n=2) | 55.3 (n=1) | 1915 |
| tomato | 0, 2, 3 | 89.4 ± 0.3 (n=3) | 88.1 ± 1.5 (n=3) | 63.9 ± 0.4 (n=2) | 63.6 (n=1) | 52.1 ± 1.4 (n=2) | 50.0 (n=1) | 1334 |
| tomato_bd | 0, 2, 3 | 96.8 ± 0.9 (n=3) | 96.7 ± 0.7 (n=3) | 76.5 ± 2.3 (n=2) | 85.6 (n=1) | 75.2 ± 0.9 (n=2) | 83.3 (n=1) | 2015 |

Per stage, left out, all photos (recall in %, sigmoid and softmax runs together):

| Dataset | 0 unripe | 1 semi-ripe | 2 ripe | 3 spoiled | Score: Spearman with the true stage |
|---|---|---|---|---|---|
| agri_banana | - | - | 45.0 | 98.7 | 0.799 ± 0.048 (n=3) |
| agri_tomato | - | - | 91.5 | 86.5 | 0.686 ± 0.016 (n=3) |
| banana_annot | 88.5 | - | 83.1 | 73.2 | 0.904 ± 0.022 (n=3) |
| banana_bd | 97.5 | 25.9 | 85.1 | 89.7 | 0.919 ± 0.016 (n=3) |
| banana_id | 95.2 | 25.5 | 77.6 | 37.4 | 0.801 ± 0.009 (n=3) |
| laboro | 93.4 | 6.0 | 44.6 | - | 0.554 ± 0.060 (n=3) |
| tomato | 0.0 | - | 99.8 | 5.3 | 0.401 ± 0.070 (n=3) |
| tomato_bd | 94.4 | - | 62.2 | 96.4 | 0.857 ± 0.010 (n=3) |

## C. The same network, three ways of making the held-out set (accuracy in %)

| Dataset | Naive: all files, random split | Duplicates removed, random split | Grouped by fruit (ours) | Naive minus grouped | Held-out photos with an exact copy in training (naive) | Held-out photos whose fruit (or near-identical photo) is in training (dedup) |
|---|---|---|---|---|---|---|
| banana_bd | 93.6 ± 1.9 (n=4) | 92.9 ± 1.8 (n=4) | 93.0 ± 2.0 (n=4) | 0.7 ± 3.9 (n=4) | 0.0 | 2.1 |
| banana_id | 87.5 ± 2.5 (n=4) | 87.5 ± 2.5 (n=4) | 81.6 ± 4.1 (n=4) | 6.0 ± 3.1 (n=4) | 0.0 | 97.1 |
| mango | 62.9 ± 43.8 (n=4) | 64.1 ± 45.3 (n=4) | 61.3 ± 43.6 (n=4) | 1.5 ± 3.7 (n=4) | 0.0 | 50.7 |
| tomato | 90.2 ± 0.7 (n=4) | 88.7 ± 3.1 (n=4) | 87.0 ± 1.4 (n=4) | 3.2 ± 1.8 (n=4) | 38.5 | 95.6 |

## D. Outside tests of the continuous score (photos of kinds that were never trained)

**Bananas photographed every day.** The score should rise from day to day. These bananas start yellow, so this tests the ripe-to-spoiled half of the scale.

The download stores many photos twice. A photo stored under two different days was dropped; a photo stored under several bananas counts once, for the lowest banana number. The whole series is used here (it is too small to hold a part back), so in the final run it is an outside check, not an untouched test.

| Model | Bananas with 4 or more usable days | Mean rank correlation of score with day (per banana) | Bananas with a positive correlation % | Mean score, first day | Mean score, last day |
|---|---|---|---|---|---|
| All datasets, sigmoid | 19 | 0.944 ± 0.017 (n=3) | 100.0 ± 0.0 (n=3) | 1.75 | 3.00 |
| All datasets, softmax | 19 | 0.939 ± 0.006 (n=3) | 100.0 ± 0.0 (n=3) | 1.84 | 3.00 |
| Four old datasets only, sigmoid | 19 | 0.921 ± 0.035 (n=3) | 100.0 ± 0.0 (n=3) | 1.63 | 3.00 |

**In-between classes.** The class in the middle was never trained. Its score should lie between its two neighbours.
'Order' is the chance that a photo of the later class gets the higher score (50 % = no order, 100 % = always).
Probe photos whose split is 'test' are kept back for the final run and are not in this table.
tomato_mature: in tomato_bd the unripe and the 'mature' tomatoes are on the plant, the fresh and rotten ones on a table. A network that trained on tomato_bd can read the background, so for those rows the probe is NOT a clean test (marked). The rows 'this source left out' and 'Four old datasets only' are the outside tests.

| Probe | Model | Mean score: earlier class | Mean score: probe | Mean score: later class | Order: probe above earlier % | Order: later above probe % |
|---|---|---|---|---|---|---|
| semi_fresh_banana (fresh < probe < rotten) | All datasets, sigmoid | 2.00 | 2.63 | 3.00 | 96.4 ± 3.4 (n=3) | 81.3 ± 2.5 (n=3) |
| semi_fresh_banana (fresh < probe < rotten) | All datasets, softmax | 2.00 | 2.61 | 3.00 | 95.3 ± 1.7 (n=3) | 81.5 ± 6.1 (n=3) |
| semi_fresh_banana (fresh < probe < rotten) | Four old datasets only, sigmoid | 1.08 | 2.81 | 2.96 | 100.0 ± 0.0 (n=3) | 63.1 ± 7.2 (n=3) |
| semi_fresh_banana (fresh < probe < rotten) | agrifresh, sigmoid: this source left out | 1.94 | 2.92 | 2.97 | 94.9 ± 0.5 (n=2) | 51.5 ± 14.1 (n=2) |
| semi_fresh_banana (fresh < probe < rotten) | agrifresh, softmax: this source left out | 1.77 | 2.89 | 2.99 | 95.8 (n=1) | 61.4 (n=1) |
| semi_fresh_tomato (fresh < probe < rotten) | All datasets, sigmoid | 2.01 | 2.25 | 2.96 | 71.7 ± 6.2 (n=3) | 98.1 ± 0.1 (n=3) |
| semi_fresh_tomato (fresh < probe < rotten) | All datasets, softmax | 2.01 | 2.21 | 2.96 | 72.1 ± 3.0 (n=3) | 97.6 ± 1.5 (n=3) |
| semi_fresh_tomato (fresh < probe < rotten) | Four old datasets only, sigmoid | 2.21 | 2.22 | 2.90 | 53.3 ± 2.5 (n=3) | 86.8 ± 1.8 (n=3) |
| semi_fresh_tomato (fresh < probe < rotten) | agrifresh, sigmoid: this source left out | 2.07 | 2.30 | 2.84 | 67.2 ± 3.3 (n=2) | 88.4 ± 1.2 (n=2) |
| semi_fresh_tomato (fresh < probe < rotten) | agrifresh, softmax: this source left out | 2.10 | 2.37 | 2.90 | 72.9 (n=1) | 91.0 (n=1) |
| tomato_mature (immature < probe < fresh) | All datasets, sigmoid (background differs between the classes) | 0.00 | 0.35 | 2.03 | 96.5 ± 2.6 (n=3) | 96.9 ± 1.3 (n=3) |
| tomato_mature (immature < probe < fresh) | All datasets, softmax (background differs between the classes) | 0.00 | 0.35 | 2.03 | 97.8 ± 1.7 (n=3) | 96.3 ± 0.7 (n=3) |
| tomato_mature (immature < probe < fresh) | Four old datasets only, sigmoid | 0.39 | 1.09 | 2.36 | 78.8 ± 6.3 (n=3) | 87.0 ± 4.7 (n=3) |
| tomato_mature (immature < probe < fresh) | tomato_bd, sigmoid: this source left out | 0.10 | 1.02 | 2.30 | 95.9 ± 0.1 (n=2) | 91.6 ± 1.6 (n=2) |
| tomato_mature (immature < probe < fresh) | tomato_bd, softmax: this source left out | 0.10 | 1.08 | 2.29 | 96.6 (n=1) | 94.4 (n=1) |

## E. Can the outer frame of the picture alone tell the stage? (colour SVM, validation accuracy in %)

If 'frame only' is far above 'most common stage', the background gives the stage away in that dataset, and a high accuracy inside that dataset proves little.

| Dataset | Stages | Most common stage | Frame only | Whole picture |
|---|---|---|---|---|
| agri_banana | 2 | 93.3 | 92.2 | 100.0 |
| agri_tomato | 2 | 87.3 | 74.6 | 81.5 |
| banana_annot | 3 | 50.0 | 65.6 | 98.9 |
| banana_bd | 4 | 28.2 | 88.3 | 95.1 |
| banana_id | 4 | 38.2 | 53.0 | 80.9 |
| laboro | 3 | 43.0 | 55.2 | 78.3 |
| mango | 3 | 48.0 | 70.7 | 86.7 |
| tomato | 3 | 63.0 | 66.5 | 75.7 |
| tomato_bd | 3 | 51.5 | 71.5 | 92.9 |

Laboro photos are tight cut-outs, so their frame still shows part of the tomato; a high value there does not mean background.
tomato_bd: unripe tomatoes are photographed on the plant, fresh and rotten ones on a table, so a high 'frame only' value is expected there.

## Notes

- Every number is a validation number or a number on a source left out of training. No photo of the locked test split was trained on or graded, and those photos were also kept out of experiment C. The banana day series is the one exception to 'held back': it has no stage labels and too few bananas to split, so all its photos were graded.
- 'mean ± standard deviation (n)' is over random seeds. With two to four seeds the spread is only a rough guide; differences below about 3 points should not be read as real.
- Stage mapping of the new datasets: banana_annot unripe 0, ripe 2, overripe 3; tomato_bd immature 0, fresh 2, rotten 3 ('mature' is a probe); laboro green 0, half ripened 1, fully ripened 2; AgriFreshNET fresh 2, rotten 3 ('semi fresh' is a probe). Look at figures/samples_*.png to check them by eye.
- The training augmentation of this run includes light level (0.5x to 1.6x), lamp colour (up to 20 %) and noise (up to 25). Damage levels 3 and 4 of the damage test are stronger than anything seen in training.
- In experiment B, when Laboro is left out the network has never seen a semi-ripe tomato, so stage 1 of Laboro cannot be expected to be right; the per-stage table shows this.
- The new datasets carry no fruit numbers. Their photos are grouped by near-identical picture, by burst (photos less than 15 s apart), by blocks of 5 file numbers (banana_annot) and by blocks of 8 consecutive photos (Laboro). The same fruit photographed on another day can still be in training and in validation. So for the new datasets 'included' and validation numbers mean 'same source, other photos' and are upper bounds; the 'left out' numbers of experiment B are the ones to quote.
- In table B the 'included' networks were also early-stopped on the validation photos they are graded on; the 'left out' networks were not. This favours 'included' slightly.
- Laboro Tomato is licensed CC BY-NC-SA 4.0 (non-commercial). Sources: Annotated Banana Ripeness Stage Dataset, Mendeley Data, doi:10.17632/56c75hvm7r.2 (CC BY 4.0); Tomato Maturity Detection and Quality Grading Dataset, Mendeley Data, doi:10.17632/s42kpg8h37.1 (CC BY 4.0); Laboro Tomato, Laboro.AI (CC BY-NC-SA 4.0, non-commercial); AgriFreshNET Freshness and Shelf-Life Image Dataset, Mendeley Data, doi:10.17632/42m5tb7yv9.1 (CC BY 4.0); Banana ripening dataset day 0 to day 7, Mendeley Data, doi:10.17632/d5tczj7fs7.2 (CC BY 4.0).
- Skipped for time: nothing
- Errors: none