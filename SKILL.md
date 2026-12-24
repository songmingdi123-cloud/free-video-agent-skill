---
name: free-video
description: Generate AI videos using free credits. Check the daily deals list first, pick the best free route (MOSS 0-credit, Google Flow daily, Dreamina daily, local Wan), write a shot-by-shot storyboard prompt, then run the bundled script. Use when the user wants a video but does not want to pay.
---

# Free Video Skill

## Workflow
1. Read `data/deals.md` for currently valid free routes. Prefer routes that are still valid, no card required, highest resolution.
2. If MOSS-MOVA-1.1 is still 0-credit and `MOSS_API_KEY` is set, use `scripts/moss_video.py`.
3. Write a professional storyboard prompt: lock characters (face, hair, costume), scene, 3-second beats with camera moves, dialogue in quotes, sound design, negative list (no new people, no face change, no modern objects, no text, no plastic skin).
4. Generate at the highest free resolution, watermark off when allowed. Report duration, resolution, and cost (should be 0).
5. Never bind a card, pay, or submit personal information without explicit user confirmation. Flag card/real-name/auto-renew/region limits from the deals list before recommending a route.
