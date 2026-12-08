# 🎬 Cinematic Video Understanding, VFX, CGI & Multi-Track NLE Mastery
*Distilled from 5 open-source AI Video & VFX/CGI skill architectures: `THE-AI-VIDEO-EDITOR`, `openfilm`, `agentic-video-editor`, `remotion-dev/skills`, and `vargHQ/awesome-ai-video-agents`.*

---

## 1. The 5-Stage Agentic Director-to-Reviewer Pipeline (`agentic-video-editor` + `Playbook`)
Never edit blindly in one pass. Treat every movie/video edit as a 5-stage production loop:
1. **Preprocess & Video Understanding:** Probe media (`media_probe`), detect scene boundaries, extract keyframes (`extract_frame`), generate audio waveforms (`generate_waveform`), and transcribe speech to millisecond `.words.json` / `.srt`. Build a structured `footage_index.json` before cutting.
2. **Direct (`EditPlan`):** Define **Logline**, **Visual Motif**, **Motion Identity**, and **Time-Coded Beats** (start/end `s` + `frames`, focal element, supporting elements, exact copy, camera preset, transition seam, BGM/SFX cue).
3. **Build (Deterministic `frame(t)` / Remotion / HyperFrames):**
   - **2D / Editorial / UI Motion:** HTML/Canvas/GSAP (`HyperFrames` style) or React/Remotion.
   - **Real 3D CGI / Camera Orbit / Lighting:** Three.js / WebGL2 (`@remotion/three`) or headless Blender (`bpy`).
   - **2D Character Animation:** Analytic **2-Bone IK Solver (`solveTwoBoneIK`)** + **Lip-Sync Viseme Rig** (`characterRig2D`).
4. **Review & Self-Critique Gate:** Inspect key stills + rendered video across 5 dimensions (`Adherence`, `Pacing`, `Visual Quality`, `Audio/BGM Balance`, `Caption Readability`). If overall score `< 0.65`, feed concrete defects back to Director and fix before final delivery.
5. **Deliver & Verify:** Decode-test with `ffprobe`, verify `yuv420p` + `60fps` + `+faststart` + `-16 LUFS` audio loudness.

---

## 2. Higgsfield DoP Camera Presets (`cameraRig.tsx`)
Use **motivated camera movement** (every move must reveal, connect, or emphasize):
- `dolly-zoom` (Vertigo): Scale camera `1.0 -> 1.35` while counter-scaling subject `1.0 -> 0.78` for psychological shock.
- `crash-zoom`: Rapid `power4.out` push (`1.0 -> 1.45` in `8–12` frames) onto focal point on impact beat.
- `orbit-360` / `bullet-time`: 3D Y-axis rotation (`project3DPoint`) with frozen or slow-mo `timeScale` (`0.15x`).
- `whip-pan`: Horizontal velocity-blurred swipe (`peakBlurPx = 14`).
- `handheld-cinema`: Deterministic `mulberry32` seeded micro-drift (reproducible across renders, never random `Math.random()`).
- `rack-focus`: Foreground blur -> crisp midground subject -> background bokeh shift.

---

## 3. Velocity-Matched Seam Transitions (`seamTransitions.ts`)
Eliminate slideshow cuts using **Cut-the-Curve** and the **Z Scale-Sign Law**:
- **Cut-the-Curve Seam:** Outgoing scene accelerates (`power4.in`, `8f`) and cuts at peak velocity; incoming scene enters mid-flight (`power4.out`, `11f`) in the **exact same direction** (`0` frame overlap, matched velocity).
- **Zoom-Through (Z Scale-Sign Law):** `d(scale)/dt` MUST have the **same sign** on both sides of the cut:
  - *Forward push:* Outgoing grows `1.0 -> 1.24`, Incoming grows `0.75 -> 1.0`.
  - *Backward pull:* Outgoing shrinks `1.0 -> 0.80`, Incoming shrinks `1.26 -> 1.0`.
- **Energy Contrast:** Alternate fast kinetic passages with controlled 1–2s dwell breaths (subtle light/cursor drift, never a dead frozen frame). Reserve the signature spectacle (portal, shatter, 3D orbit) for the climax beat.

---

## 4. VFX & CGI Compositing Stack (`vfxShaders.tsx`)
- **Anamorphic Lens Flare:** Horizontal streak + warm counter-streak + radial hotspot composited with `mixBlendMode: "screen"`.
- **Volumetric God Rays:** Seeded radial light shafts (`mulberry32`) with slow sinusoidal shimmer (`opacity: 0.25–0.35`).
- **3D Projection & Particles:** Deterministic 3D particle depth planes (foreground/midground/background parallax) + 2-Bone IK limbs + lip-sync visemes.
- **Film Grain & LUT Color Grade:** Subtle seeded grain + cohesive color grading pass (`nleTrackEngine`).

---

## 5. Multi-Track NLE, BGM & Captions (`nleTrackEngine.tsx` + `remotion-captions`)
- **Audio & BGM:** Separate VO, SFX, and BGM tracks; duck BGM under narration (`-18 dB` / `vol 0.14–0.20`), swell on pauses (`vol 0.28–0.32`), mix master to `-16 LUFS`.
- **Captions:** Word-level timestamp lock (`.words.json`), clean single-pill or editorial rail/embed captions inside platform safe zones (`y = 220..1440` for 9:16), zero double-text clutter.
