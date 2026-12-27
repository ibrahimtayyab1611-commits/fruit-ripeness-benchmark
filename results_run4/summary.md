# Run 4: development run (the test split stayed locked)

Images after cleaning: 5082 | train 3747, validation 655, test 680 (not used).
Total time: 191 min. Errors: 0. Skipped for time: 0.

## A. Main models, several random seeds (validation accuracy in %, mean ± standard deviation)

| Model | All fruits | With mirror averaging | Compressed photos | banana | mango | tomato |
|---|---|---|---|---|---|---|
| effnet_sigmoid | 84.2 ± 1.2 (n=3) | 84.9 ± 0.9 (n=3) | 79.8 ± 2.9 (n=3) | 79.8 ± 2.0 (n=3) | 95.1 ± 6.3 (n=3) | 89.8 ± 2.4 (n=3) |
| effnet_softmax | 85.7 ± 1.8 (n=3) | 86.0 ± 1.9 (n=3) | 83.8 ± 2.9 (n=3) | 81.7 ± 2.5 (n=3) | 96.0 ± 3.5 (n=3) | 90.8 ± 0.6 (n=3) |
| resnet50_sigmoid | 87.2 ± 0.2 (n=3) | 88.4 ± 0.4 (n=3) | 85.8 ± 0.6 (n=3) | 84.6 ± 0.9 (n=3) | 96.0 ± 2.7 (n=3) | 89.6 ± 2.5 (n=3) |
| convnext_sigmoid | 89.8 ± 1.0 (n=3) | 89.6 ± 0.8 (n=3) | 87.2 ± 2.0 (n=3) | 88.0 ± 1.3 (n=3) | 98.7 ± 0.0 (n=3) | 90.4 ± 1.3 (n=3) |

## A2. Damaged photos (validation, all fruits, accuracy in %)

| Model | Clean | Mean of the 32 damaged cases | JPEG level 4 | Low resolution level 4 | Blur level 4 | Dim light level 4 | Over-exposed level 4 | Warm lamp level 4 | Cool lamp level 4 | Noise level 4 |
|---|---|---|---|---|---|---|---|---|---|---|
| CNN effnet_sigmoid | 83.2 | 65.6 | 55.0 | 41.5 | 61.2 | 58.2 | 60.6 | 72.8 | 58.0 | 34.8 |
| CNN effnet_softmax | 87.8 | 70.2 | 55.9 | 58.6 | 69.9 | 61.5 | 60.0 | 72.4 | 64.9 | 22.3 |
| CNN resnet50_sigmoid | 87.3 | 76.0 | 51.9 | 54.4 | 65.3 | 55.7 | 69.9 | 79.2 | 63.8 | 60.9 |
| CNN convnext_sigmoid | 90.7 | 81.5 | 63.7 | 66.4 | 69.8 | 76.5 | 75.3 | 80.8 | 66.0 | 67.2 |
| Logistic regression (L2) | 79.1 | 50.1 | 45.6 | 61.5 | 62.4 | 19.7 | 54.7 | 28.4 | 27.3 | 36.5 |
| Logistic regression (L1) | 79.8 | 51.0 | 48.4 | 64.4 | 67.8 | 25.2 | 39.8 | 24.6 | 27.9 | 36.5 |
| SVM (RBF kernel) | 82.1 | 52.6 | 57.4 | 67.9 | 66.1 | 35.3 | 44.6 | 35.3 | 35.3 | 35.3 |
| k-nearest neighbours | 82.6 | 51.5 | 54.5 | 66.7 | 64.1 | 41.4 | 35.1 | 26.6 | 27.9 | 39.5 |
| Logistic regression (L2), with augmentation | 76.8 | 52.8 | 51.1 | 71.0 | 64.6 | 26.0 | 55.0 | 32.8 | 21.5 | 36.0 |
| Logistic regression (L1), with augmentation | 77.1 | 53.7 | 53.7 | 71.1 | 64.4 | 25.0 | 56.2 | 32.8 | 28.1 | 27.6 |
| SVM (RBF kernel), with augmentation | 79.8 | 54.8 | 59.5 | 69.2 | 63.4 | 35.3 | 53.0 | 35.3 | 35.3 | 35.3 |
| k-nearest neighbours, with augmentation | 80.5 | 51.5 | 56.8 | 71.8 | 68.4 | 35.6 | 40.8 | 24.4 | 27.9 | 35.9 |

## B. The same network, three ways of making the held-out set (accuracy in %)

| Dataset | Naive: all files, random split | Duplicates removed, random split | Grouped by fruit (ours) | Held-out photos with an exact copy in training (naive) | Held-out photos whose fruit is in training (dedup) |
|---|---|---|---|---|---|
| banana_bd | 91.1 ± 6.9 (n=2) | 93.9 ± 0.6 (n=2) | 93.2 ± 1.4 (n=2) | 0.0 | 2.8 |
| banana_id | 81.6 ± 2.4 (n=2) | 81.6 ± 2.4 (n=2) | 78.1 ± 0.7 (n=2) | 0.0 | 94.2 |
| mango | 98.7 ± 0.6 (n=2) | 96.5 ± 0.0 (n=2) | 93.3 ± 3.8 (n=2) | 0.0 | 45.1 |
| tomato | 90.6 ± 0.4 (n=2) | 88.7 ± 0.9 (n=2) | 85.8 ± 3.7 (n=2) | 34.9 | 92.3 |

## C. A different camera: train on one banana dataset, grade the other (accuracy in %)

**banana_id->banana_bd**

| Variant | Backbone | Augmentation | Preprocessing | Own dataset (validation) | Other dataset | Other dataset, mirror averaging |
|---|---|---|---|---|---|---|
| base_effnet | efficientnet_b0 | base | none | 78.0 ± 1.4 (n=2) | 62.9 ± 0.4 (n=2) | 63.8 ± 1.0 (n=2) |
| strong_aug | efficientnet_b0 | strong | none | 76.5 ± 3.0 (n=2) | 60.9 ± 1.0 (n=2) | 61.3 ± 2.3 (n=2) |
| grey_bg | efficientnet_b0 | base | wb | 78.0 ± 0.9 (n=2) | 61.1 ± 1.2 (n=2) | 61.6 ± 0.1 (n=2) |
| cut_out | efficientnet_b0 | base | mask | 73.5 ± 2.6 (n=2) | 64.4 ± 4.0 (n=2) | 65.1 ± 3.6 (n=2) |
| all_three | efficientnet_b0 | strong | mask_wb | 70.7 ± 3.7 (n=2) | 65.8 ± 3.8 (n=2) | 66.8 ± 4.2 (n=2) |
| resnet50 | resnet50 | base | none | 82.7 ± 2.6 (n=2) | 63.0 ± 1.9 (n=2) | 65.0 ± 1.3 (n=2) |
| convnext | convnext_tiny | base | none | 84.9 ± 3.7 (n=2) | 64.1 ± 1.2 (n=2) | 64.2 ± 1.7 (n=2) |
| convnext_all | convnext_tiny | strong | mask_wb | 79.8 ± 0.7 (n=2) | 66.8 ± 1.0 (n=2) | 67.3 ± 1.5 (n=2) |
| colour SVM | - | - | none | - | 25.3 | - |
| colour SVM | - | - | wb | - | 28.5 | - |
| colour SVM | - | - | mask | - | 25.5 | - |
| colour SVM | - | - | mask_wb | - | 31.0 | - |

**banana_bd->banana_id**

| Variant | Backbone | Augmentation | Preprocessing | Own dataset (validation) | Other dataset | Other dataset, mirror averaging |
|---|---|---|---|---|---|---|
| base_effnet | efficientnet_b0 | base | none | 95.6 ± 2.1 (n=2) | 56.9 ± 2.0 (n=2) | 56.5 ± 1.5 (n=2) |
| strong_aug | efficientnet_b0 | strong | none | 92.7 ± 0.7 (n=2) | 56.7 ± 1.0 (n=2) | 56.4 ± 1.2 (n=2) |
| grey_bg | efficientnet_b0 | base | wb | 95.1 ± 1.4 (n=2) | 57.4 ± 0.2 (n=2) | 58.6 ± 1.0 (n=2) |
| cut_out | efficientnet_b0 | base | mask | 94.2 ± 1.4 (n=2) | 59.1 ± 0.7 (n=2) | 59.6 ± 1.0 (n=2) |
| all_three | efficientnet_b0 | strong | mask_wb | 96.1 ± 1.4 (n=2) | 57.1 ± 0.9 (n=2) | 58.0 ± 0.5 (n=2) |
| resnet50 | resnet50 | base | none | 96.1 ± 2.7 (n=2) | 55.7 ± 0.2 (n=2) | 56.5 ± 0.6 (n=2) |
| convnext | convnext_tiny | base | none | 95.1 ± 1.4 (n=2) | 57.3 ± 1.4 (n=2) | 57.3 ± 0.8 (n=2) |
| convnext_all | convnext_tiny | strong | mask_wb | 99.0 ± 1.4 (n=2) | 60.7 ± 0.6 (n=2) | 60.5 ± 0.2 (n=2) |
| colour SVM | - | - | none | - | 25.5 | - |
| colour SVM | - | - | wb | - | 34.9 | - |
| colour SVM | - | - | mask | - | 39.6 | - |
| colour SVM | - | - | mask_wb | - | 46.1 | - |

## Notes

- Fruit cut-out accepted for 99.4 % of the photos; for the rest the original photo was used. See figures/preprocessing_examples.png.
- 'mean ± standard deviation (n)' is over random seeds. With two or three seeds the spread is only a rough guide.
- Differences smaller than about 3 points between two rows should not be read as real.
- In part B the three protocols train on the same number of images (the size of the grouped training set).
- Skipped for time: nothing
- Errors: none