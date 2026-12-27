# Run 8: our method next to other methods and other people's networks

Pool: 11953 photos with a stage label from 9 datasets | train 8533, validation 1677, test 1743.
Split of the four old datasets: identical to Run 4, 5, 6 and 7.
Total time: 482 min. Errors: 0. Skipped for time: 0.

How to read this. **Our method is frozen**: its numbers on our test set and on left-out sources are the stored answers of the Run 7 networks (found for exactly these photos). Everything trained here is another method, or a retrained copy of ours that is only needed for photos Run 7 did not have.
The test set was opened in Run 7. Grading other methods on it changes nothing about our method, but no method in this file was tuned on it either.
'Three levels': photos that are unripe, ripe or spoiled (overripe and rotten count as spoiled). Semi-ripe photos are left out, and a 'semi-ripe' answer is an error. This is the only fair way to compare networks whose classes are unripe / ripe / overripe / rotten with ours.

## 1. Same training photos, same test photos (1,743), different methods

| Method | Networks | Test accuracy, single network % | Ensemble % | Macro-F1 % | Ours (frozen, same number of networks) minus this method, points | Photos only ours gets right | Photos only this method gets right | p (sign test) |
|---|---|---|---|---|---|---|---|---|
| **Ours, frozen (Run 7): ConvNeXt-Tiny, ImageNet-22k, sigmoid output, robustness augmentation** | 3 | 92.6 ± 0.6 (n=3) | 93.3 | 91.4 ± 0.9 (n=3) | | | | |
| Ours, retrained copy (ConvNeXt-Tiny, ImageNet-22k weights, sigmoid output, robustness augmentation) | 3 | 92.6 ± 0.6 (n=3) | 93.3 | 91.4 ± 0.9 (n=3) | +0.0 | 0 | 0 | 1.000 |
| EfficientNet-B0, usual transfer learning (softmax output, crop / flip / colour-jitter augmentation only) | 2 | 93.1 ± 0.4 (n=2) | 93.5 | 92.2 ± 0.6 (n=2) | -0.4 | 43 | 50 | 0.534 |
| EfficientNet-B0 with our training recipe (sigmoid output, robustness augmentation) | 2 | 92.3 ± 0.2 (n=2) | 93.2 | 91.2 ± 0.2 (n=2) | -0.2 | 44 | 47 | 0.834 |
| Our network (ConvNeXt-Tiny, ImageNet-22k) with the usual training (softmax output, light augmentation) | 2 | 93.9 ± 0.1 (n=2) | 94.4 | 93.1 ± 0.2 (n=2) | -1.3 | 18 | 41 | 0.004 |
| MobileNetV2, usual transfer learning (softmax output, light augmentation) | 2 | 93.4 ± 0.0 (n=2) | 94.0 | 92.3 ± 0.1 (n=2) | -0.9 | 36 | 52 | 0.109 |
| Inception-v3 features + SVM (a published recipe, re-implemented; no network is trained) | 1 | 86.3 | - | 83.6 | +6.7 | 178 | 61 | 0.000 |

The sign test is photo by photo and like with like: a method with 2 networks is compared with our frozen networks of seeds 42 and 43 together (93.1 %), a method with 1 network with our frozen network of seed 42 (93.1 %). p is the chance of a split at least this uneven if both were equally good; photos of one fruit are not independent, so p is somewhat too small.

By part of the test set (ensembles; the retrained copy shows how close a second training of our recipe comes to the frozen networks):

| Part | Photos | Ours, frozen (3 networks) | Ours, retrained copy (3) | EfficientNet-B0, usual training (2) | EfficientNet-B0, our training (2) | Our network, usual training (2) | MobileNetV2, usual training (2) | Inception-v3 + SVM |
|---|---|---|---|---|---|---|---|---|
| Fruit: banana | 537 | 91.1 | 91.1 | 92.4 | 91.1 | 94.0 | 92.2 | 82.3 |
| Fruit: mango | 79 | 100.0 | 100.0 | 98.7 | 98.7 | 98.7 | 100.0 | 88.6 |
| Fruit: tomato | 1127 | 93.9 | 93.9 | 93.6 | 93.9 | 94.2 | 94.4 | 88.1 |
| Dataset: agri_banana | 57 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 98.2 |
| Dataset: agri_tomato | 90 | 97.8 | 97.8 | 97.8 | 97.8 | 100.0 | 98.9 | 92.2 |
| Dataset: banana_annot | 101 | 95.0 | 95.0 | 97.0 | 93.1 | 96.0 | 96.0 | 95.0 |
| Dataset: banana_bd | 119 | 95.8 | 95.8 | 95.8 | 95.8 | 96.6 | 94.1 | 84.0 |
| Dataset: banana_id | 260 | 85.4 | 85.4 | 87.3 | 86.2 | 90.8 | 88.1 | 73.1 |
| Dataset: laboro | 411 | 90.3 | 90.3 | 92.2 | 91.5 | 91.0 | 91.7 | 80.0 |
| Dataset: mango | 79 | 100.0 | 100.0 | 98.7 | 98.7 | 98.7 | 100.0 | 88.6 |
| Dataset: tomato | 222 | 90.1 | 90.1 | 86.0 | 88.3 | 90.1 | 91.0 | 86.5 |
| Dataset: tomato_bd | 404 | 98.8 | 98.8 | 98.3 | 98.5 | 98.5 | 98.0 | 96.3 |

## 2. Damaged test photos (accuracy in %; mean over the networks of a method)

Each damage has 4 strengths; 'level 4' is the strongest. The mean is over 8 kinds x 4 strengths. Greyscale is extra.

| Method | Clean | Mean of the 32 damaged cases | Lost, points | JPEG level 4 | Low resolution level 4 | Blur level 4 | Dim light level 4 | Over-exposed level 4 | Warm lamp level 4 | Cool lamp level 4 | Noise level 4 | Greyscale |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Ours, frozen (Run 7)** | 92.6 | 88.8 ± 0.6 (n=3) | 3.8 | 73.6 | 73.8 | 81.9 | 91.4 | 87.2 | 90.6 | 88.4 | 81.4 | 63.4 |
| Ours, retrained copy | 92.6 | 88.8 ± 0.6 (n=3) | 3.8 | 73.6 | 73.8 | 81.9 | 91.4 | 87.2 | 90.6 | 88.4 | 81.4 | 63.4 |
| EfficientNet-B0, usual training | 93.1 | 76.7 ± 1.9 (n=2) | 16.4 | 61.8 | 28.3 | 70.2 | 81.5 | 81.0 | 88.2 | 78.2 | 24.7 | 69.0 |
| EfficientNet-B0, our training | 92.3 | 87.4 ± 1.1 (n=2) | 4.8 | 75.5 | 56.3 | 76.2 | 89.9 | 86.4 | 90.4 | 86.3 | 83.0 | 59.2 |
| Our network, usual training | 93.9 | 86.4 ± 0.4 (n=2) | 7.5 | 62.6 | 66.2 | 78.3 | 91.1 | 86.6 | 89.7 | 85.2 | 70.5 | 67.5 |
| MobileNetV2, usual training | 93.4 | 78.2 ± 0.5 (n=2) | 15.2 | 64.8 | 56.5 | 63.9 | 85.0 | 82.4 | 87.3 | 71.4 | 45.4 | 64.1 |
| Inception-v3 features + SVM | 86.3 | 73.4 (n=1) | 12.9 | 62.9 | 48.1 | 56.9 | 70.8 | 71.9 | 78.5 | 75.3 | 53.4 | 60.9 |
| Colour features + SVM (Run 7) | 86.7 | 64.5 | 22.2 | 60.1 | 79.5 | 77.7 | 42.6 | 66.8 | 39.8 | 47.8 | 30.2 | 32.0 |
| Colour features + SVM, trained with augmentation (Run 7) | 86.3 | 72.7 | 13.6 | 70.7 | 80.1 | 75.8 | 50.3 | 68.5 | 53.1 | 45.4 | 51.8 | 27.5 |

'Usual training' has only crop, flip and colour-jitter augmentation. 'Our training' adds lighting, colour-temperature, blur, low-resolution, JPEG and noise augmentation (each weaker than the strongest test level). The rows 'our network, usual training' and 'ours' differ only in that training recipe and the output type.

## 3. A source the method has never seen (leave one source out; accuracy in % on the photos of that source outside the test split)

| Left-out dataset | Photos | Ours, frozen (2 networks) | EfficientNet-B0, usual training | EfficientNet-B0, our training | Our network, usual training | Inception-v3 + SVM |
|---|---|---|---|---|---|---|
| banana_bd | 699 | 74.6 ± 2.3 (n=2) | 66.4 | 76.0 | 77.0 | 60.8 |
| banana_id | 1700 | 60.2 ± 1.2 (n=2) | 53.5 | 56.6 | 61.4 | 46.2 |
| tomato | 1334 | 50.6 ± 1.5 (n=2) | 49.0 | 49.3 | 51.5 | 50.7 |
| laboro | 1915 | 60.8 ± 3.1 (n=2) | 57.6 | 59.3 | 58.3 | 59.2 |
| tomato_bd | 2015 | 89.3 ± 2.8 (n=2) | 65.5 | 82.5 | 89.5 | 75.8 |
| banana_annot | 713 | 87.0 ± 1.3 (n=2) | 75.9 | 81.8 | 81.8 | 63.5 |
| agri_banana | 417 | 81.7 ± 0.2 (n=2) | 84.4 | 85.4 | 79.1 | 60.0 |
| agri_tomato | 748 | 91.8 ± 4.0 (n=2) | 92.4 | 90.6 | 94.1 | 82.5 |
| **Mean of the datasets** | | 74.5 | 68.1 | 72.7 | 74.1 | 62.3 |

Photo by photo, our network of seed 42 against the other method (all left-out sources together): EfficientNet-B0, usual training: only ours right 1153, only the other right 396, p = 9.27e-86; EfficientNet-B0, our training: only ours right 618, only the other right 391, p = 9.03e-13; Our network, usual training: only ours right 407, only the other right 421, p = 0.651; Inception-v3 + SVM: only ours right 1486, only the other right 562, p = 8.41e-96.
A mean is over the datasets a method finished; compare means only when the same datasets are filled.

## 4. Trained on ONE source, graded on another source of the same fruit (accuracy in %)

Most published networks are trained on a single dataset. 'Best' and 'mean' are over the single sources that were used for training. 'All other sources' is leave one source out (ours: frozen Run 7 networks).

| Graded on | Ours: one source, mean (best) | Ours: all other sources | EfficientNet-B0, usual training: one source, mean (best) | EfficientNet-B0, usual training: all other sources | Inception-v3 + SVM: one source, mean (best) | Inception-v3 + SVM: all other sources |
|---|---|---|---|---|---|---|
| banana_bd | 65.3 (66.0) | 74.6 | 62.2 (64.2) | 66.4 | 52.6 (56.5) | 60.8 |
| banana_id | 60.4 (61.1) | 60.2 | 52.6 (53.8) | 53.5 | 38.1 (42.0) | 46.2 |
| tomato | 47.9 (49.5) | 50.6 | 48.9 (49.6) | 49.0 | 24.5 (41.7) | 50.7 |
| laboro | 37.3 (54.3) | 60.8 | 41.0 (49.6) | 57.6 | 29.3 (58.7) | 59.2 |
| tomato_bd | 51.0 (57.1) | 89.3 | 39.0 (39.3) | 65.5 | 33.5 (38.5) | 75.8 |
| banana_annot | 79.2 (84.6) | 87.0 | 69.6 (84.3) | 75.9 | 54.3 (58.3) | 63.5 |
| agri_banana | 78.1 (83.9) | 81.7 | 78.3 (82.3) | 84.4 | 76.6 (83.0) | 60.0 |
| agri_tomato | 51.7 (91.7) | 91.8 | 48.0 (90.1) | 92.4 | 44.0 (88.1) | 82.5 |
| **Mean (rows with both numbers)** | 58.9 | 74.5 | 55.0 | 68.1 | 44.1 | 62.3 |

Every single pair (trained on -> graded on):

| Trained on | Graded on | Ours | EfficientNet-B0, usual training | Inception-v3 + SVM |
|---|---|---|---|---|
| banana_annot | agri_banana | 83.9 | 79.9 | 71.9 |
| banana_annot | banana_bd | 64.7 | 64.2 | 48.6 |
| banana_annot | banana_id | 61.1 | 51.4 | 42.0 |
| banana_bd | agri_banana | 83.9 | 82.3 | 83.0 |
| banana_bd | banana_annot | 84.6 | 84.3 | 50.4 |
| banana_bd | banana_id | 59.8 | 53.8 | 34.1 |
| banana_id | agri_banana | 66.4 | 72.9 | 74.8 |
| banana_id | banana_annot | 73.9 | 54.8 | 58.3 |
| banana_id | banana_bd | 66.0 | 60.2 | 56.5 |
| laboro | agri_tomato | 27.0 | 31.8 | 17.9 |
| laboro | tomato | 46.3 | 48.2 | 7.3 |
| laboro | tomato_bd | 45.0 | 39.3 | 38.5 |
| tomato | agri_tomato | 36.4 | 22.2 | 26.1 |
| tomato | laboro | 20.3 | 32.3 | 0.0 |
| tomato | tomato_bd | 57.1 | 38.7 | 28.5 |
| tomato_bd | agri_tomato | 91.7 | 90.1 | 88.1 |
| tomato_bd | laboro | 54.3 | 49.6 | 58.7 |
| tomato_bd | tomato | 49.5 | 49.6 | 41.7 |

A source that lacks a stage cannot teach it (tomato, tomato_bd and banana_annot: no semi-ripe; Laboro and mango: no spoiled), so some pairs cannot reach 100 %.

## 5. Networks trained on the Kaggle banana dataset: their own test split against bananas from other sources

The Kaggle 'Banana Ripeness Classification Dataset' (13,478 files) is where many 98 to 99 % results come from. Columns 3 to 6 are the three-level accuracy (in %) on our banana photos, which these networks have never seen. Input: the whole photo resized to 224 x 224, as in the public network's own app.

| Network | Its own test split, 4 classes % | banana_bd | banana_id | banana_annot | agri_banana | Mean of our sources |
|---|---|---|---|---|---|---|
| Public network (Hugging Face), as trained by its author | 98.9 (n=1) | 84.7 (n=1) | 75.9 (n=1) | 90.0 (n=1) | 73.6 (n=1) | 81.1 |
| Public network, its noise-and-blur fine-tuned version | 99.5 (n=1) | 76.1 (n=1) | 77.3 (n=1) | 88.2 (n=1) | 76.0 (n=1) | 79.4 |
| The same recipe trained by us on their official split | 99.2 ± 0.1 (n=2) | 73.0 ± 7.6 (n=2) | 67.7 ± 8.1 (n=2) | 90.5 ± 3.8 (n=2) | 78.8 ± 0.8 (n=2) | 77.5 |
| The same, after removing from training every near-copy and every file of the same original photo as a validation or test file | 98.9 (n=1) | 68.6 (n=1) | 73.0 (n=1) | 89.2 (n=1) | 78.7 (n=1) | 77.4 |
| **Ours, this source left out of training (frozen Run 7 networks)** | (see section 6) | 90.8 ± 0.5 (n=2) | 70.6 ± 0.9 (n=2) | 87.0 ± 1.3 (n=2) | 81.7 ± 0.2 (n=2) | 82.5 |
| EfficientNet-B0, usual training, this source left out (trained on our other sources) | | 78.0 | 68.2 | 75.9 | 84.4 | 76.6 |
| EfficientNet-B0, our training, this source left out (trained on our other sources) | | 92.4 | 68.9 | 81.8 | 85.4 | 82.1 |
| Our network, usual training, this source left out (trained on our other sources) | | 86.8 | 71.8 | 81.8 | 79.1 | 79.9 |
| Inception-v3 + SVM, this source left out (trained on our other sources) | | 79.9 | 55.7 | 63.5 | 60.0 | 64.8 |

The same with our padded square copies as input (a check that the result does not hang on how the photo is resized):

| Network | banana_bd | banana_id | banana_annot | agri_banana |
|---|---|---|---|---|
| Public network (Hugging Face), as trained by its author | 84.7 (n=1) | 76.7 (n=1) | 85.8 (n=1) | 73.6 (n=1) |
| Public network, its noise-and-blur fine-tuned version | 76.1 (n=1) | 78.0 (n=1) | 81.3 (n=1) | 76.0 (n=1) |
| The same recipe trained by us on their official split | 73.0 ± 7.6 (n=2) | 67.0 ± 11.5 (n=2) | 90.7 ± 0.4 (n=2) | 78.8 ± 0.8 (n=2) |
| The same, after removing from training every near-copy and every file of the same original photo as a validation or test file | 68.6 (n=1) | 70.0 (n=1) | 87.5 (n=1) | 78.7 (n=1) |

What these networks call our semi-ripe bananas (they have no such class; % called unripe / ripe / spoiled): public network on banana_bd: 27.8 / 55.1 / 17.0; public network on banana_id: 49.3 / 41.8 / 8.9; public network, fine-tuned on banana_bd: 34.1 / 36.4 / 29.5; public network, fine-tuned on banana_id: 49.1 / 41.4 / 9.6; our training, copies removed on banana_bd: 19.9 / 34.7 / 45.5; our training, copies removed on banana_id: 46.5 / 37.4 / 16.1; our training, official split on banana_bd: 15.6 / 53.7 / 30.7; our training, official split on banana_id: 37.0 / 52.2 / 10.7.

Bananas photographed every day (rank correlation of their expected class with the day, per banana; ours in Run 7: 0.943): public network: 0.665 (n=1); public network, fine-tuned: 0.774 (n=1); our training, official split: 0.716 ± 0.047 (n=2); our training, copies removed: 0.525 (n=1).

Published for the same test (Ortiz-Mata et al., AgriEngineering 2026, 8, 459, Table 12): eight classifiers trained on this Kaggle dataset reach 32.8 to 61.2 % on BananaImageBD.

Their networks on their own test split, clean and damaged (accuracy in %, 4 classes):

| Network | Clean | Mean of the 32 damaged cases | JPEG level 4 | Low resolution level 4 | Blur level 4 | Dim light level 4 | Over-exposed level 4 | Warm lamp level 4 | Cool lamp level 4 | Noise level 4 | Greyscale |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Public network (Hugging Face), as trained by its author | 98.9 | 87.9 (n=1) | 87.4 | 53.7 | 58.7 | 98.2 | 88.1 | 97.2 | 92.7 | 27.0 | 83.6 |
| Public network, its noise-and-blur fine-tuned version | 99.5 | 94.9 (n=1) | 82.0 | 68.1 | 87.0 | 98.9 | 91.5 | 97.2 | 84.7 | 98.0 | 83.1 |
| The same recipe trained by us on their official split | 99.2 | 84.1 ± 0.3 (n=2) | 67.3 | 43.1 | 56.7 | 96.5 | 87.3 | 98.0 | 90.7 | 24.3 | 85.2 |
| The same, after removing from training every near-copy and every file of the same original photo as a validation or test file | 98.9 | 83.9 (n=1) | 74.2 | 40.6 | 60.5 | 95.7 | 88.4 | 97.3 | 89.1 | 26.7 | 85.1 |

The public network's page states 98.9 % (99.5 % for the fine-tuned version) on this test split and 83.5 % in greyscale (fine-tuned version). Damage is applied to 256 x 256 copies of their photos, the size at which our own test photos are damaged. Loaded here, public_clean reaches 0.989 on its validation split. Loaded here, public_noise reaches 0.988 on its validation split.

## 6. The Kaggle banana dataset itself, and our method on it

**Split audit.** Official split: 11793 / 1123 / 562 files. Of the 562 test files: 0 are byte-identical to a training file; 0 come from the same original photo as a training file (same name before the export suffix); 58 have a training file with the same 64-bit picture fingerprint, 290 within 4 bits, 442 within 8 bits, 535 within 12 bits. (The fingerprint compares the pictures shrunk to 9 x 8 grey pixels; 'within 8 bits' is our working definition of a near-copy. AgriEngineering 2026, 8, 459 reports 240 of 562 with its own near-duplicate test.) Counting a near-copy or a file of the same original photo: 442. Control: 213 test files have a training file of a DIFFERENT class within 8 bits (a true copy has the same class, so this is how often the fingerprint matches by chance); 393 of the 442 nearest files have the same class. Test files within 4 bits of one of our own banana photos (padded copy or whole photo): 2.

| Network | Training photos | Test, all % | Test photos with a near-copy or same-original file in the official training split % | Test photos without % |
|---|---|---|---|---|
| Public network (Hugging Face), as trained by its author | 11793 (assumed: the official split) | 98.9 (n=1) | 98.6 (n=1) | 100.0 (n=1) |
| Public network, its noise-and-blur fine-tuned version | 11793 (assumed: the official split) | 99.5 (n=1) | 99.3 (n=1) | 100.0 (n=1) |
| The same recipe trained by us on their official split | 11793 | 99.2 ± 0.1 (n=2) | 99.1 ± 0.3 (n=2) | 99.6 ± 0.6 (n=2) |
| The same, after removing from training every near-copy and every file of the same original photo as a validation or test file | 7877 | 98.9 (n=1) | 98.9 (n=1) | 99.2 (n=1) |

**The other direction: networks trained on our data, graded on the Kaggle test split** (three levels, %; none of them has seen this dataset):

| Method | Single network | Ensemble |
|---|---|---|
| Ours, retrained copy (ConvNeXt-Tiny, ImageNet-22k weights, sigmoid output, robustness augmentation) | 79.5 ± 0.5 (n=3) | 80.1 |
| EfficientNet-B0, usual transfer learning (softmax output, crop / flip / colour-jitter augmentation only) | 83.6 ± 2.5 (n=2) | 84.2 |
| EfficientNet-B0 with our training recipe (sigmoid output, robustness augmentation) | 84.0 ± 0.5 (n=2) | 84.9 |
| Our network (ConvNeXt-Tiny, ImageNet-22k) with the usual training (softmax output, light augmentation) | 79.5 ± 1.8 (n=2) | 80.4 |
| MobileNetV2, usual transfer learning (softmax output, light augmentation) | 79.5 ± 1.5 (n=2) | 81.5 |
| Inception-v3 features + SVM, all our data | 70.6 (n=1) | - |
| Trained on banana_annot only, EfficientNet-B0 usual training | 79.4 (n=1) | - |
| Trained on banana_annot only, Inception-v3 + SVM | 79.0 (n=1) | - |
| Trained on banana_annot only, our method | 85.9 (n=1) | - |
| Trained on banana_bd only, EfficientNet-B0 usual training | 58.4 (n=1) | - |
| Trained on banana_bd only, Inception-v3 + SVM | 46.3 (n=1) | - |
| Trained on banana_bd only, our method | 63.7 (n=1) | - |
| Trained on banana_id only, EfficientNet-B0 usual training | 45.9 (n=1) | - |
| Trained on banana_id only, Inception-v3 + SVM | 67.3 (n=1) | - |
| Trained on banana_id only, our method | 79.2 (n=1) | - |

For scale, three-level accuracy of the networks trained on this dataset, on the same test split: public network 99.3 (n=1); public network, fine-tuned 99.5 (n=1); our training, official split 99.4 ± 0.1 (n=2); our training, copies removed 99.1 (n=1).

## 7. A published recipe under three split protocols (Inception-v3 features + SVM; held-out accuracy in %)

| Dataset | Random split of every file | Held-out photos with an exact copy in training % | On those photos | On the others | Random split, exact copies removed | Split by fruit (our split) | Published with this recipe |
|---|---|---|---|---|---|---|---|
| tomato | 91.4 ± 1.4 (n=3) | 41.2 | 98.5 ± 1.7 (n=3) | 86.4 ± 1.4 (n=3) | 83.5 ± 3.0 (n=3) | 83.8 (n=1) | 96.67 (Mputu et al. 2024, this recipe, random 70/10/20 of the 2,400 files) |
| banana_bd | 87.0 ± 2.3 (n=3) | 0.2 | 0.0 (n=1) | 87.2 ± 2.2 (n=3) | 86.2 ± 0.9 (n=3) | 87.4 (n=1) | - |
| banana_id | 75.7 ± 2.1 (n=3) | 0.0 | - | 75.7 ± 2.1 (n=3) | 75.7 ± 2.1 (n=3) | 74.6 (n=1) | - |
| mango | 87.1 ± 2.7 (n=3) | 0.0 | - | 87.1 ± 2.7 (n=3) | 86.2 ± 3.8 (n=3) | 91.1 (n=1) | - |

The split-by-fruit model of each dataset on other sources of the same fruit (accuracy in %): tomato -> agri_tomato 26.1; tomato -> laboro 0.0; tomato -> tomato_bd 28.5; banana_bd -> agri_banana 83.0; banana_bd -> banana_annot 50.4; banana_bd -> banana_id 34.1; banana_id -> agri_banana 74.8; banana_id -> banana_annot 58.3; banana_id -> banana_bd 56.5; banana_annot -> agri_banana 71.9; banana_annot -> banana_bd 48.6; banana_annot -> banana_id 42.0; tomato_bd -> agri_tomato 88.1; tomato_bd -> laboro 58.7; tomato_bd -> tomato 41.7; laboro -> agri_tomato 17.9; laboro -> tomato 7.3; laboro -> tomato_bd 38.5.

Run 7 measured the same three protocols with a trained ConvNeXt-Tiny (tomato: 92.4 random, 97.0 on copies, 89.1 on the others, 87.0 by fruit). The 'split by fruit' column rests on few photos (tomato 222, banana_bd 119, banana_id 260, mango 79).

## Notes

- Every trained network of sections 1 to 4 uses the same loop (3 epochs with the pretrained part fixed, up to 22 epochs of fine-tuning, early stopping on the validation loss, AdamW). EfficientNet-B0 and MobileNetV2 use backbone learning rate 2e-4, the ConvNeXt networks 1e-4. In section 1 all methods have the same training photos; section 3 leaves one source out, section 4 trains on one dataset.
- Inception-v3 + SVM: C is chosen once on the validation split and reused in leave one source out, so the validation photos of the left-out source took part in that one choice among three values. Its features come from our 256 x 256 padded copies.
- The other methods are our re-implementations of common recipes, not the original code or weights of any paper. Only the public network of section 5 is someone else's trained network.
- Frozen numbers come from the Run 7 networks; no network of ours was selected or changed after the test set was opened.
- Every single answer is in predictions.csv; probabilities of the trained methods on the test photos are in run8_probabilities.npz.
- Laboro Tomato has a non-commercial licence (CC BY-NC-SA 4.0). The Kaggle banana dataset and the public network are under Apache 2.0.
- Public network: downloaded and tested (section 5).
- Skipped for time: nothing
- Errors: none