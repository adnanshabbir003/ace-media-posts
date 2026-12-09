# Ace Media — LinkedIn playbook

## Strategy (decided Dec 10 2026)
- **The company page is the credibility hub, not the reach engine.** In 2026 organic company-page posts get only a few percent of feed space; personal profiles get most of it. So:
  - Page: 3 posts a week (Tue/Wed/Thu, 6:00 PM PKT = 8 AM US Eastern / 1 PM UK), scheduled through Buffer after the owner approves.
  - Adnan's personal profile: 2 founder posts a week (text he pastes) + he reshares every page post with one line of his own, and comments on 10 posts by coaches/consultants a day. This is where most reach and leads will come from.
- **Lead engine:** every post ends with a comment CTA: comment "AUDIT" → we send a free 5-point homepage review (written, with screenshots). Reply to every comment within the first hour, then move the conversation to DMs and offer a call (https://calendly.com/adnanshabbir003, link only in DMs/comments, never in the post body).
- **Formats that work best now:** PDF document carousels (highest saves and dwell time), short native video with captions, one-line bold graphics with a story/opinion caption. Never text-only for the page. No engagement bait, no pods.
- **Do not copy-paste Instagram/Facebook.** Reuse the visuals (reels as native video, carousel designs as PDF documents) but write NEW captions: business lessons, fewer emojis, 3 hashtags max, CTA "comment AUDIT" not "link in bio"/"DM us".

## Weekly mix
| Day | Format | Purpose |
|---|---|---|
| Tue | PDF document carousel (6–8 slides, 1080×1350) | Teach a framework/checklist → saves + AUDIT comments |
| Wed | Native video (latest reel, new caption) | Show the work (before/after) |
| Thu | Bold-line graphic + opinion/story caption | Spark discussion, ends with a real question |

Topic pillars: websites that book calls · premium positioning for coaches/consultants · mobile/UX mistakes · content and video that build trust · behind the scenes of building a site.

## Making slides
`doc.html` (1080×1350): `setup(html, "1/7", isLast)`. Classes: `.tag`, `.n` (big number), `h1`, `h2`, `em` (serif accent), `p`, `.box` (check box), `.pill`. Fonts load from `../node_modules` (run `npm i @fontsource-variable/manrope @fontsource/instrument-serif` in the repo root) and `logo.png`. Render with Playwright at 1080×1350, then join PNGs into a PDF with Pillow.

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
