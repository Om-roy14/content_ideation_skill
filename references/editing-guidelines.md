# Editing, Pacing & Retention Guidelines

*Grounded in Videos `#13`, `#14`, `#25`–`#29`.*

> **Evidence note:** Items tagged `#NN` are what creators in the research library teach (see `../research/01_Research_Findings.md`). They are practitioner guidance, not tested on Travifai. Numbers are creators' own claims. Untagged items are the skill's working assumptions.
> Software names, shortcuts and settings below (Premiere-style shortcuts, CapCut, Canva) come from the videos. Translate them to whatever editor Travifai's team uses (ask once if it matters, otherwise describe the action in tool-neutral terms).

Every Reel/Short script produced by this skill must include scene-by-scene editing directions implementing these verified retention rules.

---

## 1. Frame 1, Safe Zones & Visual Design (`#04`, `#14`, `#26`, `#27`)
- **Canvas:** `1080 × 1920` (`9:16`), `Rec. 709`, `25/30/60 fps` matching source footage (`#25`, `#27`).
- **UI Safe Zone (`#27`):** Overlay a Safe Zone guide (`~26–27%` opacity during edit). Keep speaker's eyes/face centered in upper-middle, Text Hook clear of top icons, and captions above the bottom caption/username area.
- **Color Separation (`#14`, `#26`):** Ensure host/subject contrasts clearly against background (complementary or triad colors—e.g., bright wardrobe against muted stone/greenery).
- **8 Design Rules on Every Frame (`#26`):** Alignment, Hierarchy (1 dominant focal point), Contrast, Repetition (brand fonts/colors), Proximity, Balance, Color, Emphasis. Unify mixed media (phone clips, maps, stock) via matched color temperature (`Adjustment Layer LUT ~25–60%`, `#25`, `#28`).

---

## 2. Pacing, Cuts & Pattern Breaks (`#25`–`#29`)
- **Zero Dead Air (`#25`, `#27`, `#29`):** Zoom into audio waveforms and cut all breaths, stumbles, and thinking pauses tightly (`Ctrl+B`). Add short audio crossfades (`Ctrl+Shift+D`, `#25`) at jump cuts so audio never clicks.
- **5–10 Second Pattern Break Rule (`#29`):** Never hold an unchanged shot or static overlay for `>5–10` seconds. Trigger a deliberate shift via:
  - Alternating subtle keyframe zooms (`100% ↔ 115–135%`, boundary-matched with `Out Cubic` easing curves `#27`, `#28`)
  - B-roll cutaways (`Pexels` / travel POV clips `#28`)
  - `remove.bg` cutout pop-ins (`0.8s Slide Up` + `0.3s` fade `#27`) or 1-frame opacity flicker PNGs (`#25`)
  - Map/route screen overlays with arrows or circles (`#29`)
- **Dynamic Contrast Pacing (`#26`):** Speed up during high-density lists/transit montages; intentionally **slow down** (or drop music for ambient audio `#37`) on scenic reveals or core takeaways so viewers absorb the moment.
- **Visual Support Rule (`#29`):** *"Your visual should explain what you talk about."* Every named landmark, price breakdown, transfer step, or travel mistake gets immediate visual proof on screen.
- **Next-10-Seconds Audit (`#29`):** Cut any scene that exists purely for aesthetic beauty if it fails *"Why should the viewer stay for the next 10 seconds?"*

---

## 3. Captions & Typography (`#13`, `#15`, `#25`, `#27`, `#28`)
- **Timing:** Captions must begin on **word 1 (`0:00`)** (`#13`).
- **Density & Placement:** Keep standard captions to **1–2 lines max** positioned near the speaker's face (`#27`) so viewers don't spoil punchlines or bounce eyes vertically. *(For fast high-energy hooks, word-by-word contrast highlights or text-behind-subject `Auto Removal` layering work well `#28`, used selectively.)*
- **Manual QA (`#25`):** Always proofread AI captions—fix spelling of foreign destinations, airlines, and brand names, adjust overflowing words, and strip awkward trailing punctuation (`#15`, `#25`).

---

## 4. Audio Mixing & Sound Design (`#25`–`#28`)
Audio carries higher retention weight than video polish (`#26`, `#28`):
1. **Clean Dialogue First:** Remove hotel/street noise and room echo (`Essential Sound → Reduce Reverb` `#25`, `Auphonic` `#28`, or `Supertone Clear` `#26`).
2. **Music Headroom & EQ:** Set background music around **`-27 dB`** (`#25`) and optionally carve mid/vocal frequencies (`#28`) so narration stays effortlessly intelligible on phone speakers (`#27`).
3. **Purposeful, Speed-Matched SFX (`#26`, `#27`, `#28`):**
   - Match SFX duration to exact transition length (`0.5s` whoosh for `0.5s` slide `#27`).
   - Vary consecutive whooshes/pops slightly (pitch/filter `#27`) so repeats don't sound robotic.
   - Layer subtle ambient travel audio (waves, train chime, café murmur, luggage click `#26`, `#28`, `#37`) beneath VO for immersion.
4. **Licensing & QC (`#25`, `#27`):** Recommend only platform-safe / royalty-free audio libraries (YouTube Audio Library, Pixabay, licensed platform sounds) and verify final mix on **smartphone speakers**, not just headphones.

---

## 5. Output Format: Editing or Retention Critique (standalone)
Use when the user has an existing script, rough cut or Reel to improve. Diagnose before rewriting.

1. **What I can and can't judge** from what was supplied (script text only vs. footage vs. analytics). Don't comment on visuals you were not shown.
2. **Diagnosis**, in priority order, each tied to a specific line, timestamp or scene: first 3 seconds (clarity, delay, alignment), seconds 4–15 (proof vs. promise), pacing and pattern breaks, audio, captions and safe zones, CTA.
3. **Fixes**: for each problem, the exact replacement (new line, new cut point, new overlay, zoom or sound change with timing). Prefer the three highest-impact fixes over twenty.
4. **Revised version** as a scene table (see `storytelling-and-scripting.md` section 4). If the request was "improve this script", return the full revised script, using slots where a fact is needed. If it was a critique or diagnosis only, return the weakest section (usually the hook and first 15 seconds).
5. **What to measure** after posting (retention at 3s and through the body, shares or saves according to objective) and one variable to test next.
