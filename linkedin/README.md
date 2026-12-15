# Ace Media — LinkedIn playbook

**Read `STRATEGY.md` first (Dec 15): rotate 7 visual systems, never the same look twice in a row, at least 3 of 5 posts with real imagery, plus the distribution checklist.**

## Strategy (decided Dec 10 2026)
- **Company page only.** The owner decided (Dec 10) that we work only on the Ace Media page, never his personal profile.
  - 5 posts a week, Monday to Friday, 6:00 PM PKT (8 AM US Eastern / 1 PM UK), weekends off. Scheduled through Buffer after the owner approves.
  - Page organic reach is lower than personal profiles in 2026, so every post must earn saves and comments: PDF carousels, real before/after work, strong opinions, and fast replies to every comment.
- **Lead engine:** every post ends with a comment CTA: comment "AUDIT" → we send a free 5-point homepage review (written, with screenshots). Reply to every comment within the first hour, then move the conversation to DMs and offer a call (https://calendly.com/adnanshabbir003, link only in DMs/comments, never in the post body).
- **Formats that work best now:** PDF document carousels (highest saves and dwell time), short native video with captions, one-line bold graphics with a story/opinion caption. Never text-only for the page. No engagement bait, no pods.
- **Do not copy-paste Instagram/Facebook.** Reuse the visuals (reels as native video, carousel designs as PDF documents) but write NEW captions: business lessons, fewer emojis, 3 hashtags max, CTA "comment AUDIT" not "link in bio"/"DM us".

## Weekly mix (owner approved Dec 10: 5 a week)
| Day | Format | Purpose |
|---|---|---|
| Mon | PDF document carousel (6–9 slides, 1080×1350) | Teach a framework/checklist → saves + AUDIT comments |
| Tue | Native video (a reel, new caption) | Show the work (before/after) |
| Wed | Bold-line graphic + opinion caption | Spark discussion, ends with a real question |
| Thu | PDF document carousel (different topic) | Second teaching post |
| Fri | Native video or work showcase | End the week on the work |
Why 5: a LinkedIn post keeps getting shown for 1–2 days, so more than 1 a day makes our own posts compete; weekends have little business traffic; fewer than 5 is too quiet to build presence fast. Max 10 scheduled per channel on Buffer's free plan.

## Accent text style (owner's choice Dec 10; no serif italic anywhere)
Mix these, each with its own job, max two per slide:
- `em` gradient blue→cyan (#6B86FF→#22D3EE; on light backgrounds #3F5AFF→#0EA5E9): the key word of a headline
- `.hl` blue highlight box (#3F5AFF, white text): short labels and CTAs ("AUDIT", "Stock photos")
- `.bl` solid blue (#5B78FF): numbers and scores
- `.ul` blue underline: the "bad" word in before/after lines ("cheap", "dated", "brochure")
The same system applies to Instagram/Facebook covers and posts.

Topic pillars: websites that book calls · premium positioning for coaches/consultants · mobile/UX mistakes · content and video that build trust · behind the scenes of building a site.

## Making slides
`doc.html` (1080×1350): `setup(html, "1/7", isLast)`. Classes: `.tag`, `.n` (big number), `h1`, `h2`, `em` (gradient accent), `.hl`, `.bl`, `.ul`, `p`, `.box` (check box), `.pill`. Fonts load from `../node_modules` (run `npm i @fontsource-variable/manrope @fontsource/instrument-serif` in the repo root) and `logo.png`. Render with Playwright at 1080×1350, then join PNGs into a PDF with Pillow.

## Buffer
- LinkedIn page channel: 6b19d6f25ead0a865d75d4f1 (org 6b148c5d7d7cb37f1b38753b)
- Document: `assets:[{document:{id:null,url:<pdf raw SHA url>,thumbnailUrl:<slide-1 png raw SHA url>,title:"…"}}]`
- Video/image: `{video:{id:null,url:…}}`, `{image:{id:null,url:…,metadata:{altText:"…"}}}`
- Create as drafts (saveToDraft true, mode customScheduled, dueAt +05:00); schedule only after the owner says "approve".
- Before building a week, list LinkedIn drafts/scheduled posts and SKIP any day that already has one.

## Page SEO (set by the owner on LinkedIn; Buffer can't edit it)
- Tagline: Website design for coaches & consultants | Websites, video editing and social media that book calls
- Specialties: website design, web design for coaches, consultant websites, landing pages, personal brand websites, video editing, short-form video, social media management, Instagram reels, LinkedIn content
- Industry: Design Services; Website: https://acemmagency.com; custom URL with "acemedia" in it (the page logo file still says "maverickmediaagency" — update the logo and the public URL if the old name shows)
- About (first line is what Google shows):
  Ace Media designs websites for coaches and consultants that turn visitors into booked calls. We also edit short-form video and manage social media, so your brand looks premium everywhere a client finds you.
  What we do: • Website design and redesign (premium, fast, mobile-first, built to book calls) • Video editing for reels, YouTube and ads • Social media management for Instagram, Facebook and LinkedIn
  Who we help: coaches, consultants, course creators and personal brands who sell their expertise online.
  Free homepage review: comment "AUDIT" on any post or email info@acemmagency.com.
