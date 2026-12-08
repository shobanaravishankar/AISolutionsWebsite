# Revised animated demo production

These sources preserve the scripts and motion-graphics implementation for the five revised films. They create illustrative scenes, not recordings of connected business systems. The first-cut Windows desktop-voice videos remain in Git history and under the original asset names.

The agreed casting is fixed: **Jenny (`en-US-JennyNeural`) for the AI assistant; Neerja Expressive (`en-IN-NeerjaExpressiveNeural`) for customers, callers and owners; Aria (`en-US-AriaNeural`) for narration and professional reviewer roles.** No live voice-agent configuration was changed.

## Inputs and outputs

- `reviewed-campaign.json`: complete spoken scripts and on-screen states. The two financial page-completeness statements are narrowed to expected printed labels and adviser review.
- `preview/assets/business-demos/*.webp`: the five illustrative business interiors used as moving backdrops.
- `animation-review/timeline.json`: the short restaurant excerpt's scene data, also loaded by the shared graphics module.
- `animated-full/`: generated utterances, scene timeline, audio tracks, storyboards, MP4s and validation evidence. This output directory is ignored by Git; final deliverables are staged separately in `live-site/assets/business-demos/`.

## Rebuild on Windows

The reference build uses Segoe UI fonts, Python, Pillow 13.0.0, edge-tts 7.3.1 and FFmpeg. Speech generation sends the fictional script text to the Microsoft Edge speech service through the existing edge-tts library. It does not require a new paid subscription in the production setup used here. Service availability and permitted use should be checked for a future production environment.

Use a dedicated environment with `Pillow==13.0.0`, `edge-tts==7.3.1` and an FFmpeg binary. Set `AI_DEMO_FFMPEG` to that binary's absolute path if FFmpeg is not on PATH. From this directory:

```powershell
python prepare_full_narration.py
python render_full_demos.py --stills
python render_full_demos.py restaurant
python render_full_demos.py spa
python render_full_demos.py legal
python render_full_demos.py finance
python render_full_demos.py marketing
python polish_captions.py restaurant
python polish_captions.py spa
python polish_captions.py legal
python polish_captions.py finance
python polish_captions.py marketing
python check_full_media.py
python check_animation.py
python check_narration.py
```

Inspect the storyboards before the full render. Audio cache metadata binds each utterance to its exact text, voice and rate; changes regenerate the affected utterances. The narration retains internal pauses and trims only leading/trailing silence. The scene-reading pauses bring each current film to five minutes without accelerating the selected voices.

The caption finishing pass preserves audio, retains the initial animated render under a separate name, and gives all films a consistent caption band. Caption chunks use word-weighted timing within known utterance bounds; they are not force-aligned word timestamps. Rebuilding speech can change timing, so regenerate the published VTT/transcript/manifest alongside new media.

## What moves

The films combine a slow camera move through an industry setting with animated dialogue indicators and workflow elements: order rows and kitchen status; calendar selection and saved-booking receipt; upload progress, source-page scanning and typed drafts; expected-page checks and adviser handoff; campaign drafts, approval stages and reporting paths. State cards enter progressively. Incoming messages type on, tickets move between statuses, and paths show information moving to staff.

The renderer does not create photorealistic acting, animated human characters or a live-system demonstration. All operational events are authored scenario fixtures. No real calls, messages, bookings, signatures, account decisions or campaign publications occur during video production.
