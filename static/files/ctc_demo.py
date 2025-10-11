#!/usr/bin/env python3
"""
Code that Cares — tiny, reproducible clinical-AI demo
- Synthetic "MRI" slice with a circular lesion
- Baseline vs. "improved" segmentation
- Dice score + latency (ms)
Usage:
  python -m pip install --upgrade pip numpy
  python ctc_demo.py --size 192 --seed 42
"""
import time, argparse
import numpy as np

def make_synthetic(n=192, seed=42):
    rng = np.random.default_rng(seed)
    # soft brain-like background
    x = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(x, x)
    brain = np.exp(-(X**2 + Y**2) * 2.8)
    img = (brain * 0.6 + rng.normal(0, 0.05, (n, n))).astype(np.float32)
    # circular "lesion"
    r = max(6, n // 10)
    cx = rng.integers(int(n*0.35), int(n*0.65))
    cy = rng.integers(int(n*0.35), int(n*0.65))
    yy, xx = np.ogrid[:n, :n]
    lesion = (xx - cx)**2 + (yy - cy)**2 <= r**2
    img = np.clip(img + lesion.astype(np.float32) * 0.6, 0, 1)
    gt = lesion
    return img, gt

def dice(a, b):
    a = a.astype(bool); b = b.astype(bool)
    inter = np.logical_and(a, b).sum()
    return float(2 * inter / (a.sum() + b.sum() + 1e-9))

def dilate3x3(b):
    n = b.shape[0]
    p = np.pad(b, 1, mode='constant')
    patches = [p[1+dy:1+dy+n, 1+dx:1+dx+n] for dy in (-1,0,1) for dx in (-1,0,1)]
    return np.any(np.stack(patches, axis=0), axis=0)

def erode3x3(b):
    n = b.shape[0]
    p = np.pad(b, 1, mode='constant')
    patches = [p[1+dy:1+dy+n, 1+dx:1+dx+n] for dy in (-1,0,1) for dx in (-1,0,1)]
    return np.all(np.stack(patches, axis=0), axis=0)

def baseline(img):
    th = np.quantile(img, 0.90)
    return img >= th

def improved(img):
    th = np.quantile(img, 0.88)
    seg = img >= th
    # tiny morphology: close small holes (dilate then erode)
    seg = erode3x3(dilate3x3(seg))
    return seg

def main():
    ap = argparse.ArgumentParser(description="Code that Cares mini-demo")
    ap.add_argument("--size", type=int, default=192, help="image size (pixels)")
    ap.add_argument("--seed", type=int, default=42, help="RNG seed (reproducible!)")
    args = ap.parse_args()

    img, gt = make_synthetic(n=args.size, seed=args.seed)

    t0 = time.perf_counter(); p1 = baseline(img); t1 = (time.perf_counter()-t0)*1000
    t0 = time.perf_counter(); p2 = improved(img); t2 = (time.perf_counter()-t0)*1000

    d1 = dice(p1, gt); d2 = dice(p2, gt)

    print("=== Code that Cares — Minimal Clinical-AI Demo ===")
    print(f"PrivacyByDesign: synthetic_only=True | Cloud=OFF | seed={args.seed}")
    print(f"Baseline     -> Dice: {d1:.3f} | Latency: {t1:.2f} ms")
    print(f"Improved     -> Dice: {d2:.3f} | Latency: {t2:.2f} ms")
    delta = (d2 - d1) * 100
    print(f"ΔDice: {delta:+.1f} pts  | Reproducibility > HeroCoding  | PRs before pizza")

if __name__ == "__main__":
    main()
