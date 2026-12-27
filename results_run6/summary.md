# Run 6: can the accuracy be raised? (the test split stayed locked)

Pool: 11953 images with a stage label from 9 datasets | train 8533, validation 1677, test 1743 (locked, not used).
Split of the four old datasets: identical to Run 4 and Run 5.
Total time: 263 min. Errors: 0. Skipped for time: 0.

## 1. Screening: every change alone (one training each, seed 42)

These trainings leave out the sources banana_bd, banana_annot, tomato_bd. 'Known sources': validation accuracy on the sources in training (1045 photos). 'Unseen sources': mean accuracy on the three left-out sources (3427 photos). Differences are in percentage points against the first row.

| Change | Known sources % | Difference | Unseen sources % | Difference | Unseen: banana_bd % | Unseen: banana_annot % | Unseen: tomato_bd % | Best epoch / epochs run | Minutes | Gain needed (known sources) | Passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Unchanged network | 90.2 |  | 72.9 |  | 75.8 | 68.2 | 74.7 | 12 / 17 | 9 |  |  |
| Backbone learning rate 1e-4 (unchanged: 2e-4) | 90.9 | +0.7 | 77.3 | +4.4 | 72.8 | 76.7 | 82.3 | 11 / 16 | 8 | +1.2 | yes |
| Backbone learning rate 4e-4 (unchanged: 2e-4) | 91.2 | +1.0 | 73.5 | +0.6 | 72.0 | 70.4 | 78.0 | 16 / 21 | 11 | +1.4 | no |
| Label smoothing 0.1 | 91.0 | +0.8 | 74.5 | +1.6 | 70.0 | 72.2 | 81.3 | 16 / 21 | 11 | +1.3 | no |
| ConvNeXt-Tiny with ImageNet-22k weights | 91.7 | +1.4 | 77.8 | +4.9 | 76.5 | 71.5 | 85.4 | 15 / 20 | 10 | +1.3 | yes |
| Up to 35 fine-tuning epochs, patience 8 (unchanged: 22 and 5) | 88.1 | -2.1 | 80.4 | +7.5 | 75.5 | 77.8 | 87.8 | 9 / 17 | 9 | +1.4 | no |
| ConvNeXt-Small (50 million parameters) | 89.0 | -1.2 | 72.5 | -0.5 | 72.7 | 65.1 | 79.6 | 12 / 17 | 13 | +1.6 | no |
| Input 384 x 384 (unchanged: 224 x 224) | 89.7 | -0.6 | 71.2 | -1.7 | 69.7 | 70.7 | 73.3 | 12 / 17 | 29 | +1.5 | no |

Rule (fixed before the run): a change passes if known-source accuracy rises by at least 0.5 points (1.5 for ConvNeXt-Small and 384 x 384), and by at least 1.5 standard errors of the difference, while unseen-source accuracy falls by at most 2.0, or if unseen-source accuracy rises by at least 4.0 points while known-source accuracy falls by at most 0.5. Of two changes on the same axis the better one is taken.
One training per change: a difference below about 1 point (known sources) or 4 points (unseen sources) can be chance. The confirmation in section 2 is the real test.
The 384 x 384 option cannot add detail where the original photos are small: BananaImageBD photos are about 256 pixels wide and BananaID photos 384, so their larger copies are enlargements.

**Combined configuration: ConvNeXt-Tiny with ImageNet-22k weights, Backbone learning rate 1e-4 (unchanged: 2e-4).**

## 2. Confirmation on all nine datasets (validation accuracy in %, mean ± standard deviation over seeds)

| Configuration | All validation photos | Old four datasets | New datasets | banana | mango | tomato | With mirror averaging | Compressed photos | Ensemble of the seeds | Minutes per training |
|---|---|---|---|---|---|---|---|---|---|---|
| Unchanged network (as in Run 5), sigmoid | 92.2 ± 0.9 (n=3) | 86.7 ± 2.3 (n=3) | 95.7 ± 0.3 (n=3) | 88.5 ± 2.2 (n=3) | 95.6 ± 3.1 (n=3) | 94.1 ± 0.5 (n=3) | 92.2 ± 0.6 (n=3) | 91.4 ± 0.5 (n=3) | 92.7 (3 networks) | 15 ± 2 (n=3) |
| Combined configuration, sigmoid | 92.0 ± 0.3 (n=3) | 85.9 ± 0.5 (n=3) | 95.9 ± 0.4 (n=3) | 87.7 ± 0.5 (n=3) | 98.7 ± 1.3 (n=3) | 94.0 ± 0.7 (n=3) | 92.5 ± 0.4 (n=3) | 90.6 ± 0.6 (n=3) | 93.1 (3 networks) | 15 ± 1 (n=3) |
| Combined configuration, softmax | 91.9 (n=1) | 86.4 (n=1) | 95.4 (n=1) | 87.9 (n=1) | 97.3 (n=1) | 93.8 (n=1) | 92.4 (n=1) | 91.4 (n=1) | - | 11 (n=1) |

Run 5 for comparison (unchanged network, sigmoid): 92.8 ± 0.1 (n=3). Its three networks, combined by majority vote, give 93.7.
An ensemble needs one pass through every network, so it is that many times slower when used.

| Configuration | Macro-F1 % | Off by 2 or more % | QWK | Score: mean abs. error | Score: Spearman | Best epoch (mean) |
|---|---|---|---|---|---|---|
| Unchanged network (as in Run 5), sigmoid | 90.6 ± 1.2 (n=3) | 0.6 ± 0.1 (n=3) | 0.953 ± 0.001 (n=3) | 0.108 ± 0.015 (n=3) | 0.924 ± 0.002 (n=3) | 13.3 |
| Combined configuration, sigmoid | 90.4 ± 0.4 (n=3) | 0.7 ± 0.1 (n=3) | 0.950 ± 0.002 (n=3) | 0.105 ± 0.002 (n=3) | 0.922 ± 0.001 (n=3) | 13.0 |
| Combined configuration, softmax | 90.2 (n=1) | 0.8 (n=1) | 0.948 (n=1) | 0.115 (n=1) | 0.923 (n=1) | 9.0 |

Per dataset (validation accuracy in %):

| Dataset | n | Unchanged network (as in Run 5), sigmoid | Combined configuration, sigmoid | Combined configuration, softmax |
|---|---|---|---|---|
| agri_banana | 90 | 100.0 ± 0.0 (n=3) | 100.0 ± 0.0 (n=3) | 100.0 (n=1) |
| agri_tomato | 173 | 98.7 ± 1.3 (n=3) | 99.4 ± 0.0 (n=3) | 98.3 (n=1) |
| banana_annot | 90 | 98.9 ± 1.1 (n=3) | 99.6 ± 0.6 (n=3) | 100.0 (n=1) |
| banana_bd | 103 | 94.5 ± 2.0 (n=3) | 93.5 ± 2.8 (n=3) | 93.2 (n=1) |
| banana_id | 304 | 80.0 ± 4.1 (n=3) | 78.5 ± 1.1 (n=3) | 78.9 (n=1) |
| laboro | 230 | 88.6 ± 1.8 (n=3) | 87.4 ± 2.3 (n=3) | 87.0 (n=1) |
| mango | 75 | 95.6 ± 3.1 (n=3) | 98.7 ± 1.3 (n=3) | 97.3 (n=1) |
| tomato | 173 | 89.8 ± 1.2 (n=3) | 88.8 ± 1.5 (n=3) | 90.8 (n=1) |
| tomato_bd | 439 | 96.8 ± 0.4 (n=3) | 97.4 ± 0.3 (n=3) | 96.8 (n=1) |

## 3. Damaged photos (validation accuracy in %, one network each, seed 42)

| Configuration | Clean | Mean of the 32 damaged cases | JPEG level 4 | Low resolution level 4 | Blur level 4 | Dim light level 4 | Over-exposed level 4 | Warm lamp level 4 | Cool lamp level 4 | Noise level 4 |
|---|---|---|---|---|---|---|---|---|---|---|
| Unchanged network (as in Run 5), sigmoid | 92.7 | 88.3 | 79.1 | 63.1 | 76.4 | 91.2 | 86.8 | 90.5 | 90.5 | 84.0 |
| Combined configuration, sigmoid | 92.0 | 88.1 | 72.6 | 69.6 | 81.3 | 91.7 | 88.4 | 90.3 | 89.6 | 75.4 |

Run 5 (three seeds): clean 92.8, mean of the damaged cases 89.0.
Pixelation leaves the same number of pixels for every input size. If the combined configuration uses 384 x 384 input, JPEG, noise and the mean column are still not strictly comparable: that damage is applied to a larger stored copy.

## 4. Which epoch to keep: lowest validation loss (as now) or highest validation accuracy?

For every training of steps 1 to 3 the epoch was chosen on one half of the validation photos and the accuracy measured on the other half (both ways round).

| Trainings | Accuracy when the epoch with the lowest loss is kept % | Accuracy when the epoch with the highest accuracy is kept % | Gain, points | Trainings where it helped |
|---|---|---|---|---|
| 15 | 90.8 | 91.3 | +0.49 ± 0.99 | 10 of 15 |

Every training had already been stopped by the loss rule, so the accuracy rule could only choose among the epochs the loss rule allowed. The table can therefore only understate what the accuracy rule would gain.

## 5. Literature-style splits: one network per dataset, all files, random 70 / 10 / 20 split (accuracy in %)

| Dataset | Ours, literature-style split | Held-out photos with an exact copy in training % | Held-out photos whose fruit is in training % | Run 5, grouped split (ours) | Published, as reported |
|---|---|---|---|---|---|
| banana_bd | 94.6 ± 0.4 (n=3) | 0.0 | 1.9 | 93.0 | 97.56 (EfficientNet-B0, a GitHub project); 95.0 (a fine-tuned vision-language model) |
| banana_id | 85.1 ± 1.0 (n=3) | 0.0 | 98.5 | 81.6 | 82.3 (the same vision-language model) |
| mango | 94.1 ± 4.4 (n=3) | 0.7 | 50.9 | see section 6 | 97.69 (random forest / SVM on colour features, Prabhu et al.) |
| tomato | 92.5 ± 1.7 (n=3) | 41.6 | 98.9 | 87.0 | 96.67 (Inception-v3 features + classifier, the dataset's authors) |

The published numbers come from other networks, other splits and partly other class definitions; they were taken from abstracts and project pages and must be checked in the full papers before they go into a manuscript.
The photos of our locked test split are not in these experiments, so our networks see about 14 % fewer photos than a paper using the whole dataset.

## 6. Mango repair: the split experiment of Run 5 for mango, with the decoding fault fixed (accuracy in %)

| Way of splitting | With the fix | Without the fix (as decoded in Run 5) | Single runs with the fix |
|---|---|---|---|
| All files, random split | 96.5 ± 1.7 (n=4) | 63.9 ± 45.1 (n=4) | 95.0, 98.0, 95.0, 98.0 |
| Duplicates removed, random split | 96.3 ± 2.6 (n=4) | 61.9 ± 42.4 (n=4) | 94.1, 99.0, 94.1, 98.0 |
| Grouped by fruit (ours) | 92.3 ± 2.7 (n=4) | 62.0 ± 40.7 (n=4) | 96.0, 89.3, 92.0, 92.0 |

All files, random split minus grouped by fruit: 4.2 ± 4.1 (n=4) points.

## Notes

- Every number is a validation number or a number on sources left out of training. No photo of the locked test split was trained on or graded.
- The changes were chosen by looking at validation accuracy, so the validation accuracy of the combined configuration is slightly optimistic. The test split, opened once in the final run, gives the unbiased number.
- Larger inputs and ConvNeXt-Small use a smaller batch several times per optimiser step (same number of photos per step as before). The network has no batch normalisation, so this does not change what is computed.
- Label smoothing changes only the training loss. Validation loss and early stopping use the unsmoothed loss in every training, so the trainings are comparable.
- Higher-resolution copies that could not be re-read from the original file: 0.
- Skipped for time: nothing
- Errors: none