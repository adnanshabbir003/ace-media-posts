# Ace Media: social media production

Media for Ace Media's Instagram (@acemmagency) and Facebook page. Files here are public so Buffer can fetch them; only post media and the build tools belong here.

## Weekly workflow
1. **Plan** 10 posts for the week (Wed-Tue or Mon-Sun): 5 reels + 5 carousels. Main slot 8:30 PM PKT daily, extra carousel 1:00 PM PKT three days a week.
2. **Write** a content file `tools/content_weekN.py` with `REELS` and `CAROUSELS` dicts (see `content_week1.py`). Each item: `due`, `caption`, `scenes` (reels) or `slides` (carousels), optional `theme`.
3. **Render**: `cd tools && python3 render.py content_weekN ../weekN` (needs Python, Playwright Chromium, ffmpeg, numpy, scipy, Pillow).
4. **Upload** the `weekN/` folder to this repo (main branch). Raw URL: `https://raw.githubusercontent.com/adnanshabbir003/ace-media-posts/main/weekN/<file>`.
5. **Draft** each post in Buffer (Instagram + Facebook) as a DRAFT with its time. Facebook captions use the Calendly link instead of "link in bio".
6. **Approval**: send the owner one preview image. Schedule only after the owner replies "approve". Never publish without it.

## Styles
- **A, Editor's timeline** (dark): live timeline, moving playhead, clips light up per section, counting timecode. Default for reels.
- **B, Blue dot** (light #F4F1EA): big black type, the logo's blue dot as highlight and full stop. Default for carousels.
- Each week: at least one B reel and one A carousel so the grid alternates.

## Music
`music.py` composes an original track per reel at 120 BPM: kick, clap, hats, bass, pad, whoosh into every cut, impact on every scene, pluck on highlights. Scene lengths snap to the beat. No samples, no licences needed.

## Rules
- Buffer free plan: max 10 scheduled posts per channel at a time.
- CTA: DM "AUDIT" / book at https://calendly.com/adnanshabbir003. No WhatsApp.
- Services to lead with: social media management, video editing, websites.
- Audience: coaches, consultants, creators (US, UK, Europe, Gulf, Pakistan).
