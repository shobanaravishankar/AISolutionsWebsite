# Homepage demo update — review branch

Status on December 7, 2026: **homepage preview implemented; revised animated videos produced; production deployment pending current-source reconciliation and access.** The user selected Jenny for AI-assistant roles and Neerja Expressive for customer/client roles and accepted the animated-workflow direction. The two financial page-completeness corrections are incorporated. This branch is a review checkpoint, not a production deployment.

## Source preservation

Commit `d67eabc` checkpoints the current publicly served homepage before changes. It is a recovered public static snapshot, not the complete origin source. GitHub `main` and the historical `dist/` predate the current live homepage. This branch builds on the snapshot without replacing historical `dist/`, backend code or other website pages.

## What changed

- Five prominent industry demo cards, industry-specific images, nebula backdrop, direct video fallbacks, and accessible modal playback.
- Five replacement five-minute films with the selected neural casting, moving workflow elements, industry settings, matching versioned captions/transcripts, and preserved original media. Aria narrates and voices the professional reviewer roles. The two financial wording corrections and a “Ready for adviser” endpoint prevent implying arbitrary document completeness or account approval.
- Desktop/mobile layout, visible Watch demos navigation, no media preload, captions, transcripts and download links. Existing four project-video references and Serenity Spa link retained.
- Independent analytics consent handling. The current live HTML retained analytics buttons but no longer loaded the retired `agent.js` that bound their handlers. `analytics-consent.js` restores those handlers without reintroducing the old chat interface. Existing `jarvis_analytics` yes/no and `jarvis_visit` keys and `/api/event` payload remain compatible. Decline removes the session, persists `no`, closes the notice and sends no analytics events. Preferences can reopen the notice; cross-tab revocation is respected.
- The recovered Cloudflare beacon script is omitted from the edited HTML because it bypassed the opt-in controller. Cloudflare may inject its own beacon at the edge: validate the hosting configuration before release and ensure optional tracking does not run after a decline. Browser storage blocking prevents persistent preference storage; decline still disables analytics and closes the notice for that page.

## Validation completed

- Revised films: all five are 300 seconds, H.264 1280×720 at 24 fps with AAC audio. Full audio/video decoding passed; fast-start metadata precedes media data. Mean audio levels are -22.4 to -21.8 dB and peaks -2.4 to -1.0 dB. Exact SHA-256 hashes match the preview and review-branch assets. All 96 narration requests match the reviewed scripts and casting: 35 Jenny, 26 Neerja Expressive and 35 Aria segments.
- Animation checks compare decoded final frames within the workflow area, confirming changed order modifications, saved booking receipt, draft generation, missing/supplied page states and campaign approval/publishing stages. The final financial scan frame was visually checked: the unverified middle page is marked “PAGE ? / Check original labels.”
- Browser tests repeated against the five `*-animated-v2.mp4` URLs: all start, pause, seek forward, resume and reach ended state; their versioned caption paths load. Closing clears the source, stops playback and returns focus. The test browser extension mutes its tabs, so speaker audibility and subjective voice quality were not independently certified.
- Layout tests at widths 320, 390, 768, 1024 and 1440: no horizontal overflow; five cards; all cover images loaded; Watch demos and first card visible in tested first-screen layouts.
- HTTP tests: all MP4 first/last byte ranges return correct 206 responses; all covers, captions and transcripts return 200. Unique HTML IDs, one h1, no autoplay, all videos preload none, all four original video sources preserved.
- Revised captions: 64–68 cues per film, monotonic timestamps within five minutes, regenerated from the new utterance bounds. Burned-in captions and downloadable VTT use word-weighted chunks, not forced alignment.
- Five automated consent tests cover default denial, decline/reload, opt-in/revocation, denied browser storage, cross-tab decline and malformed stored sessions. Browser verification confirms the real No thanks button dismisses the notice and it stays dismissed after reload. No Allow action was taken in the user's browser.

Evidence JSON files, the revised scene timeline and final screenshot are in `docs/homepage-demo-evidence/`. The first-cut files and checks remain preserved; the homepage now links to the revised versions. Prior five-breakpoint layout and mobile-modal checks cover the unchanged CSS. The attempted new mobile viewport override did not apply (the browser stayed at 1280 pixels); the revised Escape/cleanup check therefore ran on desktop and is labeled accordingly. Existing backend actions, other pages and the four old media binaries were not exercised in this local snapshot; these routes are not fully mirrored locally.

## Production deployment boundary

The production origin and authenticated deployment connection have not been identified. The Cloudflare dashboard reached sign-in; current source was not available through the inspected local checkout or the deployment computer share. The user identified **Krish's Codex** as the maintainer of recent live changes. A source/deployment handoff is being coordinated separately; no recipient acknowledgement or complete synchronized source has been established in this task. Do not duplicate that request or overwrite a newer maintainer revision. GitHub access works, but a branch push is not evidence of a production deployment.

A fresh remote fetch and metadata check at approximately **19:30 EST on December 7, 2026** found only `main` at `e14a165637414903e01c5945319834f31b3077c5` (September 28) and the existing review branch at `2d210fd55c2d1ecadc24beeb69115a195ee08556` before this revision's push. GitHub returned no deployment records and no Actions workflows for this repository. This check found no independent source handoff in the known remote; it does not establish whether Krish has unpublished work or a different repository. The missing items are the complete current origin source and its repository/branch/commit mapping, the actual production public-root/deployment target, and authorized working access to that target. The blocker is source/access, not an ungranted user approval.

After reconciling the actual current source and final media QA, apply only these files to the **confirmed existing origin's public root**:

1. `index.html`, reviewed against the actual current origin HTML so newer changes are retained.
2. `business-demos.css`, `business-demos.js`, `analytics-consent.js`.
3. `assets/business-demos/` with the revised media, captions, transcripts, images and manifest.

Do not deploy `live-site/` as a complete site, do not deploy old `dist/`, and do not replace Tara, API routes, existing media or other pages. Back up the actual origin index before replacing it. Publish the new assets before switching the index; verify byte-range delivery/MIME types, the real-origin consent behavior, all five playback paths, mobile layout and existing Tara/Serenity links. Roll back by restoring the actual origin index; leave shared runtime data untouched.

## Visual provenance

The five cover images were generated with the imagegen tool from industry-specific prompts: warm amber/violet photorealistic business interiors, no people, text, logos or play controls. Subjects: restaurant service counter; salon/spa treatment space with arched mirror; legal office with books/scales; financial adviser desk and chart; marketing studio with campaign work. They are illustrative covers, not photos of client businesses. Each source PNG was resized to 960×540 and encoded to WebP. The nebula is the existing brand `command-energy-portal.png`, converted to a 1536×1024 WebP; it is not a newly claimed client asset.

## Voice and animation provenance

The original five films use Windows System.Speech at 24 kHz mono, fixed rate -1: Mark narrator, Zira Desktop assistant, David Desktop other speakers. The auditions used the already installed edge-tts environment. The user's final casting is Jenny for the AI assistant, Neerja Expressive for customers/callers/owners, and Aria for narration/professional reviewer roles; the earlier Guy audition is superseded. No paid subscription/account was created and no live agent was changed.

The original renderer held one static page per scene with hard cuts. Revision 2 adds camera movement, dialogue indicators, entering/changing order rows, kitchen status transitions, booking selection and receipts, typed messages, document upload/scanning/drafts, expected-page checks, approval stages and staff handoffs. It does not depict animated human characters or a live backend. Production sources and their inputs are retained under `media-production/`.
