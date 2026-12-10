# Ace Media premium post styles (owner-approved Dec 10 2026)

**The bar: PREMIUM ONLY.** The owner rejects ordinary, template-looking, Canva-style work. Every post must look like it came from a top design studio (references: @advibeup, @weareollo, @_cupidesign_, darkbluestudio "La Tavola"). If a design looks ordinary, redo it or drop it.

## Premium checklist (check every post before sending)
- One idea, one focal point. Lots of empty space. Nothing cramped.
- Big confident type (Manrope 600–800, tight letter-spacing), max 2 type sizes + tiny meta labels.
- Navy #04060D / electric blue #3F5AFF / cyan glow only (light variant #F3F4F8 + navy for blueprint). No random colours, no stock icons, no clip-art, no emoji in designs.
- Accent words in the mixed style: gradient (`em`), highlight box (`.hl`), underline (`.ul`), solid blue (`.bl`); max two per design. No serif italic.
- Real-looking imagery only: cinematic AI stills (Higgsfield soul_cinematic, duotone navy/blue) or our own concept sites/mockups. No generic stock.
- Small logo, corner meta labels, generous margins (≥64 px). Grid consistency across the feed.
- Look at the rendered PNG before uploading; compare against the samples here.

## The three styles (rotate them)
1. **Picture-pun poster** (from @advibeup) — `sample_metaphor.png`. One cinematic duotone hero object that is a visual pun on a client problem; 2-line headline top-centre (light line + bold line with gradient word); one-line CTA at the bottom with `.hl` AUDIT; small logo top-right. Image: Higgsfield soul_cinematic, prompt "...monochrome duotone deep navy and electric blue, dramatic rim light, minimal, large empty dark space at the top, no text".
2. **Bold editorial statement** (from @weareollo) — `sample_editorial.png`. Huge left-aligned headline (≈176 px, weight 600), short paragraph, blue glow at the bottom, corner meta labels (logo, year, studio line, "Services →" / "Swipe →"). Also for carousel/PDF covers.
3. **Blueprint / anatomy** (from @_cupidesign_) — `sample_blueprint.png`. Light grid background, construction circle + guide lines, a wireframe (phone/laptop/page) with blue callout lines and small uppercase labels, title at the bottom, "SAVE THIS →". Best for teaching posts and LinkedIn Monday PDFs.

Reels: before/after glow-ups (existing), + mockup montage cut on the beat with inverted (negative) flash frames (Ollo), + numbered chapter services reel with ring motif (Cupid).

## Where to use
- Instagram/Facebook statics + carousels: rotate 1 → 2 → 3.
- LinkedIn: Mon PDF in Blueprint style with an Editorial cover; Wed opinion as Picture-pun poster; Thu PDF Editorial; Tue/Fri reels.

## Files
`post.html` (1080×1350, `setup(html, cls)`; cls `ed` = editorial dark, `bp` = blueprint light, "" = poster), `render_style.py` (renders the three samples; copy and edit). Fonts from `../node_modules` (npm i @fontsource-variable/manrope).
