---
title: "Code that Cares"
type: page
summary: "AIMI’s twice-yearly hackathon for meaningful medical AI."
description: "Information about AIMI’s 'Code that Cares' hackathon series — goals, who can join, dates and how to participate."
date: 2025-10-09
draft: false
toc: false
show_breadcrumb: false
show_related: false
---

<div class="ctc-cta-top">
  <a class="btn btn-primary" href="#idea-form">💡 Submit your idea</a>
</div>

<div class="ctc">

#### Clinicians × Coders × Coffee → Clinically useful AI!
<br><br>
**Code that Cares** is AIMI’s one-day, no-fluff hackathon where cross-disciplinary squads (clinic × ML/AI × data) turn real clinical pain points into working AI prototypes. On Friday we go from idea → baseline → demo — and kick off weekend training before we head home (pizza included).

### Why it exists
Because patients and clinicians deserve solutions that work in practice. Less slideware, more pull requests. Less “vibes,” more validated metrics. We measure usefulness (Dice/AUROC/latency), not just model size.

### What it is
A focused, safe, and fun build space for clinical AI:
- A clear clinical owner with a tractable problem and success metric  
- Clean data path: public/synthetic or pre-approved local data  
- Reproducible code (config-driven, seeded, logged)  
- Local GPU power (no unapproved cloud), DICOM hygiene, privacy by default

### Who it’s for
- Radiologists, pathologists, oncologists, and other clinicians who want to shape AI tools  
- Medical physicists, data engineers, and ML folks who like to ship things that get used  
- Students and curious builders who learn by doing

### How the day runs
Lightning pitches from clinical problem owners → team formation → three sprints (scope → build → demo) → weekend training kick-off.

### Culture & code-speak
~~~
PrivacyByDesign := true
Cloud := off   // unless explicitly approved
Reproducibility > HeroCoding
PRs before pizza
Latency in seconds, not feelings
~~~

---

### Mini demo (Python) — run locally

~~~python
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
    x = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(x, x)
    brain = np.exp(-(X**2 + Y**2) * 2.8)
    img = (brain * 0.6 + rng.normal(0, 0.05, (n, n))).astype(np.float32)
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
~~~

---

### Run the mini demo (download or run in your browser)

<div class="hero-video__cta" style="margin: 0 0 1rem;">
  <a class="btn btn-primary" href="/files/ctc_demo.py" download>⬇️ Download <code>ctc_demo.py</code></a>
  <button class="btn btn-outline" id="ctc-run-btn" type="button">▶︎ Run in your browser</button>
</div>

<pre id="ctc-output" style="min-height: 120px; padding: 12px; border-radius: 8px; overflow:auto;">Loading Python runtime…</pre>

</div> <!-- end .ctc wrapper -->

<!-- Pyodide runner -->
<script>
(function(){
  const out = document.getElementById('ctc-output');
  const runBtn = document.getElementById('ctc-run-btn');
  let ready = false, pyodide = null;

  function log(txt){ out.textContent = String(txt); }

  async function ensurePyodide() {
    if (ready) return;
    log('Fetching Python runtime…');
    const s = document.createElement('script');
    s.src = "https://cdn.jsdelivr.net/pyodide/v0.25.1/full/pyodide.js";
    s.onload = async () => {
      try {
        pyodide = await loadPyodide({ indexURL: "https://cdn.jsdelivr.net/pyodide/v0.25.1/full/" });
        await pyodide.loadPackage(['numpy']);
        ready = true;
        log('Pyodide ready. Click "Run in your browser".');
      } catch (e) {
        log('Failed to initialize Python runtime: ' + e);
      }
    };
    s.onerror = () => log('Failed to load Pyodide script. Are you online?');
    document.body.appendChild(s);
  }

  const code = `
import time, numpy as np, io
buf = io.StringIO()
def p(*a, **k): print(*a, **k, file=buf)

def make_synthetic(n=192, seed=42):
    rng = np.random.default_rng(seed)
    x = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(x, x)
    brain = np.exp(-(X**2 + Y**2) * 2.8)
    img = (brain * 0.6 + rng.normal(0, 0.05, (n, n))).astype(np.float32)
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
    seg = erode3x3(dilate3x3(seg))
    return seg

img, gt = make_synthetic(n=192, seed=42)
t0 = time.perf_counter(); p1 = baseline(img); t1 = (time.perf_counter()-t0)*1000
t0 = time.perf_counter(); p2 = improved(img); t2 = (time.perf_counter()-t0)*1000
d1 = dice(p1, gt); d2 = dice(p2, gt)
p("=== Code that Cares — Minimal Clinical-AI Demo ===")
p("PrivacyByDesign: synthetic_only=True | Cloud=OFF | seed=42")
p(f"Baseline -> Dice: {d1:.3f} | Latency: {t1:.2f} ms")
p(f"Improved -> Dice: {d2:.3f} | Latency: {t2:.2f} ms")
delta = (d2 - d1) * 100
p(f"ΔDice: {delta:+.1f} pts | Reproducibility > HeroCoding | PRs before pizza")
buf.getvalue()
`;

  runBtn?.addEventListener('click', async () => {
    if (!ready) {
      log('Preparing Python runtime…');
      await ensurePyodide();
      return;
    }
    try {
      log('Running demo…');
      const result = await pyodide.runPythonAsync(code);
      log(result);
    } catch (e) {
      log('Error: ' + e);
    }
  });

  // Preload runtime
  ensurePyodide();
})();
</script>

<!-- ===== SKJEMA (Netlify Forms) ===== -->
<section id="idea-form" class="ctc-form card-like">
  <h3 class="ctc-h3">Submit your hackathon idea</h3>
  <p class="ctc-lead">Short and sweet — enough for us to judge feasibility for a 1-day build.</p>
</section>

<form name="ctc-idea" method="POST" data-netlify="true" netlify-honeypot="bot-field" action="/thanks/">
  <input type="hidden" name="form-name" value="ctc-idea">
  <p class="hidden"><label>Don’t fill this out: <input name="bot-field"></label></p>

  <div class="form-grid">
    <div>
      <label for="contact_name">Your name *</label>
      <input id="contact_name" name="contact_name" type="text" required>
    </div>
    <div>
      <label for="contact_email">Email *</label>
      <input id="contact_email" name="contact_email" type="email" required>
    </div>
    <div>
      <label for="org">Organization</label>
      <input id="org" name="org" type="text" placeholder="Hospital/University/Company">
    </div>
    <div>
      <label for="title">Idea title *</label>
      <input id="title" name="title" type="text" required placeholder="E.g., Contrast-free MRI lesion triage">
    </div>
    <div class="full">
      <label for="problem">Clinical problem & why it matters *</label>
      <textarea id="problem" name="problem" rows="4" required placeholder="What hurts today? Who benefits if this works?"></textarea>
    </div>
    <div class="full">
      <label for="impact">Success metric</label>
      <input id="impact" name="impact" type="text" placeholder="e.g., Dice ≥ 0.85, AUROC ≥ 0.90, latency &lt; 200 ms">
    </div>
    <div>
      <label for="data">Data availability *</label>
      <select id="data" name="data" required>
        <option value="">Select…</option>
        <option>Public/synthetic only</option>
        <option>Pre-approved local (no cloud)</option>
        <option>We need guidance</option>
      </select>
    </div>
    <div>
      <label for="privacy">Privacy & constraints</label>
      <input id="privacy" name="privacy" type="text" placeholder="DICOM hygiene, de-ID, GPU room, etc.">
    </div>
    <div class="full">
      <label for="approach">Proposed approach</label>
      <textarea id="approach" name="approach" rows="3" placeholder="Baseline plan: data path, model idea, eval."></textarea>
    </div>
    <div class="full">
      <label for="team">Who’s on the team?</label>
      <input id="team" name="team" type="text" placeholder="Clinician, ML, data — list names/roles if known">
    </div>
    <div class="full">
      <label for="links">Links (optional)</label>
      <input id="links" name="links" type="text" placeholder="GitHub, paper, dataset, etc.">
    </div>
    <div class="full">
      <label><input type="checkbox" name="consent" value="yes" required> I consent to AIMI storing this submission and contacting me about the hackathon.</label>
    </div>
  </div>

  <button type="submit" class="btn btn-primary">Send idea</button>
</form>

<style>
/* Simple, page-scoped styles for the form */
.ctc-form.card-like { background: var(--card-bg, #1f2937); border-radius: 12px; padding: 1.25rem; box-shadow: 0 6px 20px rgba(0,0,0,.15); margin-top: 2rem; }
.ctc-form .ctc-h3 { margin: 0 0 .5rem; }
.ctc-form .ctc-lead { opacity:.9; margin:0 0 1rem; }
.form-grid { display: grid; grid-template-columns: 1fr 1fr; gap: .9rem 1rem; margin-top: .5rem; }
.form-grid .full { grid-column: 1 / -1; }
label { display:block; font-weight:600; margin-bottom:.35rem; }
input[type="text"], input[type="email"], select, textarea { width: 100%; padding: .65rem .75rem; border-radius: 8px; border: 1px solid rgba(255,255,255,.15); background: rgba(255,255,255,.04); }
button[type="submit"] { margin-top: .75rem; }
.hidden { display:none; }
</style>
