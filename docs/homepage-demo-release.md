# Homepage demo update — review branch

Status on December 7, 2026: **preview implemented; first-cut video publication on hold.** The user rejected the recorded voices. The financial script also has two precise page-completeness revisions queued in `demo-feasibility-audit-20261207.md`. This branch is a review checkpoint, not a production release.

## Source preservation

Commit `d67eabc` checkpoints the current publicly served homepage before changes. It is a recovered public static snapshot, not the complete origin source. GitHub `main` and the historical `dist/` predate the current live homepage. This branch builds on the snapshot without replacing historical `dist/`, backend code or other website pages.

## What changed

- Five prominent industry demo cards, industry-specific images, nebula backdrop, direct video fallbacks, and accessible modal playback.
- Desktop/mobile layout, visible Watch demos navigation, no media preload, captions, transcripts and download links. Existing four project-video references and Serenity Spa link retained.
- Independent analytics consent handling. The current live HTML retained analytics buttons but no longer loaded the retired `agent.js` that bound their handlers. `analytics-consent.js` restores those handlers without reintroducing the old chat interface. Existing `jarvis_analytics` yes/no and `jarvis_visit` keys and `/api/event` payload remain compatible. Decline removes the session, persists `no`, closes the notice and sends no analytics events. Preferences can reopen the notice; cross-tab revocation is respected.
- The recovered Cloudflare beacon script is omitted from the edited HTML because it bypassed the opt-in controller. Cloudflare may inject its own beacon at the edge: validate the hosting configuration before release and ensure optional tracking does not run after a decline. Browser storage blocking prevents persistent preference storage; decline still disables analytics and closes the notice for that page.

## Validation completed

- All five original first cuts: 300 seconds, 1280×720, audio/video decode passed in the campaign's media checks; exact source SHA-256 hashes still match the staged files. Mean audio levels were -20.8 to -21.1 dB, peaks -0.4 dB. This confirms readable, non-silent media; it does not certify pleasing voices. User feedback rejects the current sound.
- Browser tests: all five start, pause, seek forward, resume and reach ended state; mobile player fits, Escape closes and clears the source, playback stops and focus returns. The test browser extension mutes its tabs, so speaker audibility was not independently certified.
- Layout tests at widths 320, 390, 768, 1024 and 1440: no horizontal overflow; five cards; all cover images loaded; Watch demos and first card visible in tested first-screen layouts.
- HTTP tests: all MP4 first/last byte ranges return correct 206 responses; all covers, captions and transcripts return 200. Unique HTML IDs, one h1, no autoplay, all videos preload none, all four original video sources preserved.
- Captions: 64–68 cues per film, monotonic timestamps within five minutes. Timing uses scene duration and word weighting, not forced alignment; revise/recheck against the new narration.
- Five automated consent tests cover default denial, decline/reload, opt-in/revocation, denied browser storage, cross-tab decline and malformed stored sessions. Browser verification confirms the real No thanks button dismisses the notice and it stays dismissed after reload. No Allow action was taken in the user's browser.

Evidence JSON files are in `docs/homepage-demo-evidence/`. Screenshots and the local preview remain in the task output directory. Existing backend actions, other pages and the four old media binaries were not exercised in this local snapshot; these routes are not fully mirrored locally.

## Production deployment boundary

The production origin and authenticated deployment connection have not been identified. The Cloudflare dashboard reached sign-in; current source was not available through the inspected local checkout or the deployment computer share. GitHub access works, but a branch push is not evidence of a production deployment.

After the voice/content revisions and final media QA, apply only these files to the **confirmed existing origin's public root**:

1. `index.html`, reviewed against the actual current origin HTML so newer changes are retained.
2. `business-demos.css`, `business-demos.js`, `analytics-consent.js`.
3. `assets/business-demos/` with the revised media, captions, transcripts, images and manifest.

Do not deploy `live-site/` as a complete site, do not deploy old `dist/`, and do not replace Tara, API routes, existing media or other pages. Back up the actual origin index before replacing it. Publish the new assets before switching the index; verify byte-range delivery/MIME types, the real-origin consent behavior, all five playback paths, mobile layout and existing Tara/Serenity links. Roll back by restoring the actual origin index; leave shared runtime data untouched.

## Visual provenance

The five cover images were generated with the imagegen tool from industry-specific prompts: warm amber/violet photorealistic business interiors, no people, text, logos or play controls. Subjects: restaurant service counter; salon/spa treatment space with arched mirror; legal office with books/scales; financial adviser desk and chart; marketing studio with campaign work. They are illustrative covers, not photos of client businesses. Each source PNG was resized to 960×540 and encoded to WebP. The nebula is the existing brand `command-energy-portal.png`, converted to a 1536×1024 WebP; it is not a newly claimed client asset.

## Voice provenance and next step

The original five films use Windows System.Speech at 24 kHz mono, fixed rate -1. Role mapping: Mark narrator; Zira Desktop assistant; David Desktop all other speakers. The new auditions use the already installed edge-tts environment and Microsoft neural voices: Jenny, Neerja Expressive, Aria and Guy. No paid subscription/account was created and no live agent was changed. The supplied sample is for judging tone before rebuilding the five films. Preserve the original films; produce revised files and new matching hashes/captions separately.
