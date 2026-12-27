#!/usr/bin/env python3
"""Check a train/test split of an image dataset for copies.

Reports, for every test image,
  * whether a byte-identical file exists in the training folder (MD5), and
  * the Hamming distance to the nearest training image under a 64-bit
    difference hash (dHash: the picture is shrunk to 9 x 8 grey pixels and each
    pixel is compared with its right-hand neighbour).

A distance of 0 to 4 bits is a close visual copy. Larger thresholds match
unrelated pictures too: always read the control column (nearest training image
of a DIFFERENT class), which shows how often the fingerprint matches by chance.

Usage
    python duplicate_audit.py --train path/to/train --test path/to/test --out audit.csv

The class of an image is the name of the folder it sits in.
Requires: numpy, pillow.
"""
import argparse, csv, hashlib, os, sys
import numpy as np
from PIL import Image, ImageOps

EXT = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".tif", ".tiff"}


def list_images(root):
    out = []
    for d, _, files in os.walk(root):
        for f in sorted(files):
            if os.path.splitext(f)[1].lower() in EXT:
                out.append(os.path.join(d, f))
    return sorted(out)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def dhash(path):
    """64-bit difference hash as an array of 64 booleans (None if unreadable)."""
    try:
        im = ImageOps.exif_transpose(Image.open(path)).convert("L").resize((9, 8), Image.BILINEAR)
    except Exception:
        return None
    a = np.asarray(im, dtype=np.int16)
    return (a[:, 1:] > a[:, :-1]).reshape(-1)


def nearest(bits_a, bits_b, chunk=256):
    """For each row of bits_a: distance to, and index of, the nearest row of bits_b."""
    b = bits_b.astype(np.uint8)
    dist = np.empty(len(bits_a), dtype=np.int32)
    idx = np.empty(len(bits_a), dtype=np.int64)
    for s in range(0, len(bits_a), chunk):
        a = bits_a[s:s + chunk].astype(np.uint8)
        d = (a[:, None, :] != b[None, :, :]).sum(2)
        idx[s:s + chunk] = d.argmin(1)
        dist[s:s + chunk] = d.min(1)
    return dist, idx


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--train", required=True)
    ap.add_argument("--test", required=True)
    ap.add_argument("--out", default="duplicate_audit.csv")
    ap.add_argument("--bits", type=int, default=4, help="near-copy threshold in bits (default 4)")
    args = ap.parse_args()

    tr, te = list_images(args.train), list_images(args.test)
    if not tr or not te:
        sys.exit("No images found in one of the folders.")
    cls = lambda p: os.path.basename(os.path.dirname(p))
    tr_md5 = {}
    for p in tr:
        tr_md5.setdefault(md5(p), p)
    h_tr = [dhash(p) for p in tr]
    h_te = [dhash(p) for p in te]
    ok_tr = [i for i, h in enumerate(h_tr) if h is not None]
    ok_te = [i for i, h in enumerate(h_te) if h is not None]
    B_tr = np.stack([h_tr[i] for i in ok_tr])
    B_te = np.stack([h_te[i] for i in ok_te])
    c_tr = np.array([cls(tr[i]) for i in ok_tr])
    dist, idx = nearest(B_te, B_tr)

    rows, n_exact, n_near, n_ctrl = [], 0, 0, 0
    for k, i in enumerate(ok_te):
        p = te[i]
        exact = tr_md5.get(md5(p), "")
        other = c_tr != cls(p)
        d_other = int(nearest(B_te[k:k + 1], B_tr[other])[0][0]) if other.any() else -1
        near = dist[k] <= args.bits
        n_exact += bool(exact); n_near += bool(near); n_ctrl += (0 <= d_other <= args.bits)
        rows.append([p, cls(p), exact, int(dist[k]), tr[ok_tr[idx[k]]], c_tr[idx[k]], d_other])
    with open(args.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["test_file", "class", "exact_copy_in_train", "nearest_train_bits", "nearest_train_file",
                    "nearest_train_class", "nearest_other_class_bits"])
        w.writerows(rows)
    n = len(rows)
    print(f"training images: {len(tr)}   test images: {len(te)}   readable test images: {n}")
    print(f"test images with a byte-identical training file : {n_exact} ({100 * n_exact / n:.1f} %)")
    print(f"test images with a training image within {args.bits} bits : {n_near} ({100 * n_near / n:.1f} %)")
    print(f"control, a training image of ANOTHER class within {args.bits} bits: {n_ctrl} ({100 * n_ctrl / n:.1f} %)")
    print(f"details written to {args.out}")


if __name__ == "__main__":
    main()
