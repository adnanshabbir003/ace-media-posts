# v8 reel + static toolkit (week 2)
- `reel.html` + `render.py cfg.json out.mp4`: 1080x1920 reel engine. Scene types: hook, device (laptop/phone mockup), grid4, chapter (ring motif + demo: punch, captions, sound, phone, grid9), end (animated cover end card). `flash` = inverted frames on cuts, `punch` = beat zooms.
- Glow-ups: `frames.py` renders the after-site frames, `r1.py` / `r4.py` composite onto the green-screen scenes in assets/ (uses tools/v5/comp.py + tools/v7/reels.py make()), then `assemble.sh main.mp4 end.v.mp4 music.wav out.mp4` adds the end card and music.
- Concept sites: `coach.html` (hash JSON swaps brand/copy/image/accent), `before_coach.html`, `ig.html#before|after`.
- Statics: `build.py` (poster / editorial / blueprint templates on styles/post.html).
- Music: real tracks reused from week1 reels (Pixabay phonk, trap, upbeat). Drops: phonk 5.02 s (v7 cut) / 3.0 s (v5 cut), trap 5.06 s.
