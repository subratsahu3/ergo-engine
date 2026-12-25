# ERGO-ENGINE v3.5 3D

**GPU Ray-Marched Kerr Black Hole, Penrose Energy Harvester & Interactive 3D GR Graphs**

**Live Site:** https://subratsahu3.github.io/ergo-engine/

Zero-dependency **3D WebGL GLSL ray-marched Kerr black hole** implementing real General Relativity light bending, Lense–Thirring frame-dragging, Doppler beaming, and interactive 3D scientific graphs.

## Features
- **True 3D Geodesic Ray-Marching:** Traces every pixel along a curved null geodesic (`d²r/dλ² = -1.5 h² r̂ / r⁵` + Kerr spin swirl), producing a pure pitch-black asymmetric shadow, razor-thin photon ring, and gravitationally bent Einstein starfield arcs.
- **Exact Kerr Metric Equations (`G = c = M = 1`):** Horizon `r+ = M(1 + √(1 - a*²))`, exact Bardeen–Press–Teukolsky prograde `ISCO(a*)`, Penrose extraction efficiency `MAX η = 1 - √(r+ / 2)` (up to **29.29%**), and **Blandford–Znajek polar jets** scaling with `a*²`.
- **Interactive 3D GR Scientific Graphs** (drag to orbit right inside the sidebar):
  - **`WELL`** — 3D Flamm's Paraboloid gravity well with Kerr frame-dragging spiral contours
  - **`V_eff`** — 3D relativistic effective orbital potential surface `V_eff(r, L)`
  - **`η(a*,r)`** — 3D Penrose extraction efficiency surface with live operating-point beacon
- **3D Metric Rings & Probes:** Toggle projected 3D rings (`r_E`, `ISCO`, `r_ph = 3M`) and launch/split 3D Penrose probes (`P`).

## Run Locally

Open `index.html` in any WebGL-capable browser, or run:

```bash
python -m http.server 8775 --bind 127.0.0.1 --directory D:\Subrat\ergo-engine
```

## Verify Kerr Metric Equations

```bash
python simulate_kerr.py
```
