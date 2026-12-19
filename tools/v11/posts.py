import json
CAL='https://calendly.com/adnanshabbir003'
P=[
dict(key='wed-reel',due='2026-12-23T20:30:00+05:00',type='reel',media=['w3-wed-podcast-glowup.mp4'],
 body='''Your podcast website is hiding the show 🎙

Before: 147 episodes in one long list, 6 buttons, and no reason to press play.

After:
→ One line that says who the show is for
→ The host's real photo, big
→ One button: Listen to episode 1
→ Episodes as cards, newest first

(Concept redesign for a fictional podcast.)''',
 ig='Comment "AUDIT" and we\'ll tell you what your site should lead with.\n\n#podcastwebsite #webdesign #podcasting #creatorbusiness',
 fb=f'Want to know what your site should lead with? Book a free call: {CAL}'),
dict(key='thu-poster',due='2026-12-24T13:00:00+05:00',type='post',media=['w3-thu-frozen-feed.png'],alt=['Poster: an ice block with a phone shape frozen inside. Headline: Is your feed frozen solid?'],
 body='''Is your feed frozen? 🧊

Last post: three weeks ago. A quiet feed tells new visitors you're not really open for business.

Thaw it in 3 steps:
1. Pick 2 formats you can repeat every week
2. Batch-film 4 videos in one afternoon
3. Post 3 times a week for the next 90 days

Steady beats bursts.''',
 ig='Comment "AUDIT" and we\'ll review your feed for free.\n\n#socialmediamanagement #contentstrategy #instagramtips #coachmarketing',
 fb=f'Want a free feed review? Book a call: {CAL}'),
dict(key='thu-reel',due='2026-12-24T20:30:00+05:00',type='reel',media=['w3-thu-studio-montage.mp4'],
 body='''Everything we made this week, cut to the beat ⚡

2 websites, 2 mobile builds, 2 posters, a teaching post, a reel and 2 carousels. All concepts for fictional brands, all built from scratch.

Websites, video and social under one roof, so your brand looks the same everywhere a client finds you.''',
 ig='Comment "AUDIT" and we\'ll show you where your brand doesn\'t match.\n\n#webdesign #videoediting #socialmediamanagement #branddesign',
 fb=f'Want to see where your brand doesn\'t match? Book a free call: {CAL}'),
dict(key='fri-reel',due='2026-12-25T20:30:00+05:00',type='reel',media=['w3-fri-3-videos-january.mp4'],
 body='''3 videos every coach should film in January 🎬

01 Your why: 60 seconds on why you do this work. People buy the person first.
02 One myth, busted: the belief your clients get wrong, fixed on camera.
03 How it works: walk through your first session step by step, so booking feels safe.

Film all three in one afternoon. Save this for January.''',
 ig='Want us to edit them? Comment "AUDIT".\n\n#videoediting #coachmarketing #contentcreator #reelstips',
 fb=f'Want us to edit them? Book a free call: {CAL}'),
dict(key='sat-carousel',due='2026-12-26T13:00:00+05:00',type='post',media=[f'w3-sat-site-signs-{i:02d}.png' for i in range(1,8)],
 alt=['Cover: 5 signs your website is costing you clients.','01: You need a scroll to say what you do.','02: Your button says Submit.','03: The photo is stock.','04: It is slow on a phone.','05: Nothing proves it works.','Two or more? Comment AUDIT for a free homepage review.'],
 body='''5 signs your website is costing you clients 👇

01 You need a scroll to say what you do
02 Your button says "Submit"
03 The photo is stock
04 It's slow on a phone
05 Nothing proves it works

Two or more? Swipe for the fix to each one.''',
 ig='Comment "AUDIT" for a free homepage review with screenshots.\n\n#webdesign #websitedesign #coachingbusiness #smallbusiness',
 fb=f'Want a free homepage review with screenshots? Book a call: {CAL}'),
dict(key='sat-reel',due='2026-12-26T20:30:00+05:00',type='reel',media=['w3-sat-consultant-mobile-glowup.mp4'],
 body='''Open your website on your phone. Be honest 📱

Before: a pop-up, a cookie bar and a stock photo. You still don't know what she does.

After:
→ Who she helps and the result, on the first screen
→ Her real photo
→ One button: Book a free call
→ The same brand on every screen

(Concept redesign for a fictional consultant.)''',
 ig='Comment "AUDIT" and we\'ll check yours on mobile.\n\n#webdesign #mobiledesign #consultants #websitetips',
 fb=f'Want us to check yours on mobile? Book a free call: {CAL}'),
dict(key='sun-static',due='2026-12-27T20:30:00+05:00',type='post',media=['w3-sun-reel-anatomy.png'],alt=['Blueprint of a phone showing a reel, with callouts: hook on screen, first frame moves, captions, safe zone, a cut every 1 to 2 seconds.'],
 body='''The anatomy of a reel people actually finish 🎯

→ Hook on screen, under 8 words
→ The first frame moves
→ Captions word by word, one key word highlighted
→ No text behind the like and share buttons
→ A cut every 1–2 seconds: a new shot or a zoom

Save this and check your next reel against it.''',
 ig='Comment "AUDIT" and we\'ll review your last 3 reels.\n\n#reelstips #videoediting #contentcreator #instagramreels',
 fb=f'Want a free review of your last 3 reels? Book a call: {CAL}'),
dict(key='mon-poster',due='2026-12-28T13:00:00+05:00',type='post',media=['w3-mon-website-maze.png'],alt=['Poster: a glowing cursor lost in a dark maze. Headline: Is your website a maze?'],
 body='''Is your website a maze? 🌀

A menu with 9 links. One page that lists every service. No next step at the bottom. Visitors get lost, then leave.

Build the exit:
1. Keep the menu to 5 links
2. One page per offer, not one page for everything
3. End every page with the same next step: "Book a call"''',
 ig='Comment "AUDIT" and we\'ll find the exit on yours.\n\n#webdesign #uxdesign #websitetips #coachingbusiness',
 fb=f'Want us to find the exit on yours? Book a free call: {CAL}'),
dict(key='mon-reel',due='2026-12-28T20:30:00+05:00',type='reel',media=['w3-mon-smm-monthly.mp4'],
 body='''What your social media manager should send you every month 📊

01 A plan: every post mapped to your offer, before day one
02 The work, done: posts designed, reels edited, captions written. You just approve.
03 A real report: not just likes, but what brought DMs, calls and clients

Missing one? You're paying for posting, not management.

(The report numbers in the video are examples.)''',
 ig='Comment "AUDIT" and we\'ll show you what yours should look like.\n\n#socialmediamanagement #socialmediamanager #coachmarketing #contentstrategy',
 fb=f'Want to see what yours should look like? Book a free call: {CAL}'),
dict(key='tue-carousel',due='2026-12-29T20:30:00+05:00',type='post',media=[f'w3-tue-reel-editor-signs-{i:02d}.png' for i in range(1,8)],
 alt=['Cover: 5 signs your reels need an editor.','01: People leave by second 3.','02: Your clips live in the camera roll.','03: Every reel looks different.','04: No captions.','05: Editing eats your week.','Two or more? Comment AUDIT and we will review your last 3 reels for free.'],
 body='''5 signs your reels need an editor ✂️

01 People leave by second 3
02 Your clips live in the camera roll
03 Every reel looks different
04 No captions
05 Editing eats your week

Two or more? Swipe for the fixes.''',
 ig='Comment "AUDIT" and we\'ll review your last 3 reels for free.\n\n#videoediting #reelstips #contentcreator #videoeditor',
 fb=f'Want a free review of your last 3 reels? Book a call: {CAL}'),
]
json.dump(P,open('/home/claude/w3/plan/posts.json','w'),indent=1)
print(len(P))
