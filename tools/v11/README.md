# v11 toolkit (week 3, Dec 23-29)
- `reel.html` = v8 engine, palette fixed to navy/blue/cyan (no lime), plus: device `kind:'post'` (4:5 card), device `seq` (per-frame site scroll from shots.py), `scroll`, `sub` caption, and a `report` chapter demo.
- `render.py cfg.json out.mp4 [t1,t2]` renders (paths assume /home/claude/w3: eng/, shots/, f_pod/, f_cons/, music/).
- `shots.py stills` / `shots.py seq site.html d|m secs outdir` captures concept sites (site/podcast.html, site/consult.html, before pages).
- `statics.py` builds the posters / editorial carousels / blueprint on styles/post.html.
- Music: real tracks reused from earlier reels (phonk 99.4 BPM drop 5.02, phonk v5 cut drop 3.11, trap 112 BPM drop 5.06, upbeat 123 BPM cut 2.41).
- Higgsfield images: cloudfront is blocked from this workspace; transfer them through Higgsfield sandbox_exec with image_paths (the returned image is saved locally).
