# HANDOFF: Qorvex Lab Shorts pipeline (read this first)

You are continuing work for **Piyush**, solo creator of the YouTube channel **Qorvex Lab** ("Qorvex Labs" in Studio).
He usually works from an **Android phone**, sometimes from a **Windows laptop** (`D:\YT - Materail\`). Keep replies short, plain-English, phone-readable.
Work branch in this repo: **`ccr-d9ebd865-yhjuig`**. Never commit model names. Never put his email anywhere.

---

## 1. The aim
- Grow the channel to **1,000 subscribers** (monetisation), 50k views by 12 Dec 2026 (stretch). At 28 Nov 2026: ~15 subs, ~6.5k views.
- **Subscribers are the bottleneck, not views.** Series + a reason to follow beat one-off topics.
- Format: **3D Blender YouTube Shorts**, 1080×1920, 30 fps, **~22–30 s, seamless loop**, Zack D Films-style
  (realistic-ish 3D people in a "what if" situation, narrated, punchy captions, real facts).
- What has worked: gross body topics hold viewers best (~64% stayed); putting the **viewer inside the measurement**
  ("subscribe to beat MrBeast") gave 9 of his first 15 subs; **outro CTAs kill retention** → put follow/comment asks
  in the pinned comment, not as an outro. He likes **A/B/C choice** hooks, **hidden-mistake** comment bait,
  and the **cut-away "ant farm" diorama** secret-build format (9M-view reference).

## 2. Videos so far (do not repeat)
Before Claude: Saliva, Farts (438k/sec), 1 Baby vs 4 Men vs Anaconda, Population pee, Usain Bolt vs shark,
527M people stacked, Blood vessels length. Rejected look: realistic space/hangar ("His Helmet Cracked in Space").
Built in this repo (`shorts/`):
| Folder | Video | Status |
|---|---|---|
| `penny-drop/` | penny drop | done |
| `blood-vessels/` | blood vessels v2 (forearm loop) | delivered |
| `zombie-survival/` | Zombie Part 1: "Where would you survive a zombie outbreak?" | delivered |
| `zombie-choices/` | Zombie Part 2: "What would YOU do?" (A/B/C: stay home / dig / water) | delivered |
| `zombie-hideout/` | Zombie Part 3: hideout behind a waterfall (diorama, hidden muddy footprint mistake) | delivered 28 Nov |
| `zombie-love/` | Zombie Part 4: "Can a zombie fall in love?" | **IN PROGRESS: hook test sent, waiting for his OK** |

## 3. Part 4 (current work): "Can a zombie fall in love?"
- Cast: **Zombie Yaku** (him, `animations/zombie/zombie_*_yaku.fbx`), **Zombie Girl** (`zombie_blow_a_kiss_zombiegirl.fbx`),
  **Girl Ch22** (human on a bench, `animations/daily/sitting_enjoying_girl_ch22.fbx`, bones `mixamorig2:`).
- Story: eyes lock + heart pop "LOVE?" → he blows a kiss → love lives in the brain (dopamine = wanting, oxytocin = staying)
  → zombie brain rots front-first (no memories) → wanting circuit is deep, might survive → real "zombie love":
  Toxoplasma makes rats fall for cats (Berdoy et al. 2000) → **twist**: she runs toward him… right past him to the
  human girl ("she doesn't want his heart, she wants your brain") → he collapses (`zombie_falling_hit_on_legs_yaku`)
  and cries (`zombie_crying_yaku`) → loop to the eyes-lock.
- Narration (Kokoro, 10 lines, 24.7 s): see `shorts/zombie-love/build/tts.py` and `audio/vo.json`.
- Done: `build/street.py` (sunny boulevard: HDRI `wide_street_01`, asphalt, props, bench, 3D heart),
  `build/love_shots.py` (S01 1–45 two-shot heart pop, S02 46–103 he blows a kiss), hook audio + captions,
  `output/hook_test.mp4`.
- To do after his OK: write the remaining shots in `love_shots.py` (brain X-ray glow, rot, rats/cat parasite beat,
  her run past him, human girl on the bench, collapse + cry, loop), full `audio.py`, `captions.py`, `manifest.py`
  (copy the pattern from `shorts/zombie-hideout/build/`), render, QA, thumbnail, upload pack.
- Pinned comment idea: "Would you date a zombie? Yes or no 👇" / "Should he get the girl in Part 5? 💔"

## 4. Repos
- **This repo** `piyush-Shimpi/Touch-Canva` (PUBLIC): scripts, plans, final videos. **Never commit Mixamo FBX here.**
- **`piyush-Shimpi/mixamo-library`** (PRIVATE): all 3D assets. Laptop copy: `D:\YT - Materail\mixamo-library`.
  - `characters/` (Remy = main human hero `remy.fbx`; `girl_ch21`, `girl_ch22`, `zombie_yaku`, `zombie_girl`)
  - `animations/<action|daily|reactions|zombie|monster>/`, `environments/<hdri|models|textures|buildings|animals|props|sets|space|vehicles|water>/`
  - `catalog.md` (one line per file), `CREDITS.md` per folder (CC0/CC-BY only, never NonCommercial), `uploads.md`.

## 5. Pipeline (how a video is made)
Per video folder: `build/` scripts, `audio/`, `frames/` (gitignored), `output/` (final.mp4, thumbnail.png, upload_pack.md).
1. **Plan** with the `qorvex-science-shorts` skill (or the `qorvex-idea-lab` skill for topics). Get Piyush's OK.
2. **Scene script** (`build/<set>.py`) builds the set + characters and `exec`s a shots file; saves `<set>.blend`.
   Shared helpers: `shorts/zombie-survival/build/lib_assets.py` (`import_character`, `load_action`, `degore`,
   `append_polyhaven`, `polyhaven_material`, `hdri_world`, `bake_mix`, `key_hide`, `iter_fcurves`).
   Library path comes from env **`MIXAMO_LIB`** (default `/home/user/mixamo-library`).
3. **Shots**: one continuous timeline (local frame == output frame); per-shot cameras `Cam_S01…`; per-shot actions with
   NLA strips (`act()` helper in `zombie-hideout/build/shots.py` / `zombie-love/build/love_shots.py`).
4. **Hook test first** (S01+S02, ~3.4 s) → send → wait for OK → full render.
5. Preview cheaply: `build/prev.py -- <pct> <samples> Cam_S03:127 …` → `build/prev/*.png`.
6. Render: `build/render_shots.py -- <blend> 50 16 Cam_S01:1:45:1 …` (resumable; skips existing frames).
   **On the laptop add `GPU=1`** (OptiX RTX 3050) and you can use 100% resolution.
7. Narration: Kokoro TTS, voice `am_michael`, speed 1.12 (`build/tts.py`). Audio: numpy-synth SFX + music,
   circular (seamless loop), ducking, `loudnorm I=-14` (`build/audio.py`).
8. Captions: ASS, font **Inter Display Black**, max 3 words, keep x within 90–930 (measure with PIL),
   hook shows ONE text element, narration captions at y=1385 (`build/captions.py`).
9. Assemble: `build/assemble.sh` (lanczos upscale + unsharp + grain + captions + loudnorm) → `output/final.mp4`.
10. QA: `python3 -I qa_check.py output/final.mp4 shot_manifest.json qa/` (17 checks + `qa/contact_safe.png`).
    Look at the contact sheet yourself. Known deliberate fails: length >22 s when he asks for ~30 s, night shots dark,
    scream-cut loop seams.
11. Thumbnail (PIL, big 2-word text), `output/upload_pack.md` (3 titles <60 chars, description + sources,
    pinned comment, **Altered or synthetic content = Yes**), send files, commit + push (`git add -f output/final.mp4`).

## 6. Hard-won lessons (avoid repeating these bugs)
- Mixamo clips must be **downloaded on the same character/skeleton** (best: Remy). Clips exported elsewhere
  (`animations/daily/walking.fbx`, `sitting_idle.fbx`, `walking_texting.fbx`, `shocked_step_back.fbx` …) come out as a
  **stiff T-pose on Remy** → avoid, or re-download on Remy, or write a world-space retarget.
- Some exports carry **object-level transform keys**; strip every fcurve not starting with `pose.` (see `street.py`) or the
  rig gets knocked over everywhere NLA is idle.
- NLA strips: set `extrapolation = "NOTHING"` and cover every frame; otherwise poses freeze or snap to rest.
- **Never scale objects to 0** (Cycles stalls) → use `hide_render` keys (`key_hide`). Hide every mesh of a character.
- Cloned characters: `animation_data_clear()` on mesh copies. Repeated Poly Haven props: **collection instances** (OOM otherwise).
- Hard cuts of object position: key at `start-0.4` (subframe) so motion blur doesn't ghost.
- Root-motion clips (walking, swimming, crawl) snap when looped → play once per shot or make in-place.
- Always preview every camera at low res before a long render; check characters aren't inside walls/ceilings.
- Zombie blood → `degore()` (no gore on the channel). Real people only as neutral facts.
- Cloud box: 4 CPU cores → ~25 s/frame at 50% res, 16 samples (a 28 s video ≈ 5 h). Laptop RTX 3050 is much faster.

## 7. Laptop setup (Windows)
- Blender **5.2.3 LTS** installed; OptiX + RTX 3050 enabled in Preferences → System.
- Needs: Git, ffmpeg with libass (`winget install Gyan.FFmpeg`), Python 3 with numpy, pillow, soundfile
  (and `kokoro-onnx` + model files for narration, or generate narration in the cloud).
- Keep `Touch-Canva` and `mixamo-library` side by side in `D:\YT - Materail\` and set
  `set MIXAMO_LIB=D:\YT - Materail\mixamo-library`.
- Build a scene: `blender -b --python shorts\zombie-love\build\street.py`
- Render on GPU: `set GPU=1` then `blender -b --python shorts\zombie-love\build\render_shots.py -- love.blend 100 32 Cam_S01:1:45:1 …`
  (if rendering at 100%, change the `scale=1080:1920` step in assemble to a plain copy).
- Scripts were written on Linux paths in a few places (`/opt/...` venvs, `/usr/share/fonts/...Inter`) → adjust for Windows
  (install the Inter font, point captions/qa to it).

## 8. Next-topic ideas already pitched
Zombie Part 5 (does he get the girl? / zombie army vs subscribers), "Your hair is the only rope" (hanging off a skyscraper),
"You flushed it, here's where it went" (assets ready: toilet, bathroom, sewer tunnel, rat, microbe, smartphone),
"Can our subscribers launch a Moon rocket by pedaling", "He's falling out of your phone", "Since you started watching…",
stay awake 11 days, space without a suit, struck by lightning, Mariana Trench.
