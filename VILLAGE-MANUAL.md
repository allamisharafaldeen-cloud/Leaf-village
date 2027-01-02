# The Leaf Village — Manual

Your personal workout, study and sleep tracker. Live at https://allamisharafaldeen-cloud.github.io/Leaf-village/
Code: github.com/allamisharafaldeen-cloud/Leaf-village (main branch). Every push to main redeploys the app (GitHub Pages)
and the sync server (Cloudflare Worker, via GitHub Actions).

## How it works, in one minute
- Everything (XP, ranks, streaks, maxes, Ryō, scrolls) is **calculated from your logs**. Nothing is stored as a score, so
  nothing can drift. Past days cannot be edited, with one exception: if you
  forgot to log **yesterday**, a "Yesterday" card appears on the Plan tab (today only, once in any 7 days).
  You enter the sets and reps you really did; "No, I didn't train" hides it. A day logged late carries a small clock.
- Data lives on each device (IndexedDB) and syncs through the Cloudflare Worker. Pictures, videos and sounds you add
  stay on the device you added them on.
- Sync rules: logged sets and study minutes from two devices are always joined. Settings: the latest edit wins,
  except purchases, used scrolls, claimed quests, Chakra Control sets and deload weeks, which are never lost whichever device edits last.
- Settings → Backup exports everything (except your own pictures/videos) to a .json file. Import restores it.

- The Mission tab holds only the stage, the sensei and the three scrolls. Every card with news or a question sits on top of
  the Plan tab; a red number on that tab says how many wait for an answer.

## Training
- **Groove days**: mini-sets at a % of your max (default 50%), never to failure. Finish the minimum sets to complete.
- **Friday test**: 2 sets to failure per exercise. The best set becomes your max and sets next week's targets.
- **Weights**: the picker above the reps (− / +, 2.5 kg steps). Your working weight = the weight of your latest test.
  The first test of each month is a bodyweight check (keeps the working weight). Hit 12 at your weight → the next test
  suggests +2.5 kg. Weighted reps earn XP × (bodyweight + weight) ÷ bodyweight. Bodyweight comes from your weigh-ins.
- **Strength score** (Stats): estimated one-rep max = (bodyweight + weight) × (1 + reps ÷ 30), from sets of 12 or fewer.
- **Skill tree** (Ninja): moves unlock by bodyweight max (Pull by pull-ups, Push by dips). Unlocking is a badge; a move
  only joins training after its baseline test and if you add it to a day in the Plan tab.
- **Rest timer** (Friday test): starts by itself after each test set (3 min by default; 2–5 min chips, +30 s, Skip).
  A bell rings at zero. No timer after the last set.
- **Plateau → deload week**: if a max at the same weight hasn't beaten the earlier best for 3 Friday tests, Kakashi
  offers a lighter week on the Plan tab: half the groove sets, a share 15% lower (never under 30%), no Friday
  test. It starts the next day and lasts 7 days. It still has to be done (it counts like a normal day). At most one
  every 28 days; "Keep pushing" hides that offer. A deload week can't be cancelled.
- **Goals** (Stats): up to 6, e.g. 20 pull-ups or 10 dips at +20 kg. The date is a straight line through your test
  maxes of the last 8 weeks (needs 3 tests). Weighted goals use the strength score converted to reps at that weight.
- **Progress photos** (Stats): front, side, back, once a month. The camera shows a faint copy of the last photo of
  that pose to line up with, has a 5/10 s timer and moves on to the next pose by itself. Compare any two dates side by
  side (with the weight and tape changes if you weighed in within 10 days). **On this device only**, not synced, not in
  the backup file.
- **Sleep rhythm** (Stats → Sleep): how steady your bed and wake times are over the last 14 nights (a stat, no XP).
  Usual time = the median; drift = the average distance from it. Score = 100 − the average of the two drifts in
  minutes (85+ Like clockwork, 70+ Steady, 50+ Uneven, below Irregular). Needs 5 nights with both times; on-call
  nights are left out. The chart shows each night as a bar from falling asleep to waking.
- **Chakra Control** (bottom of the Workout Scroll): pelvic floor drill, one day on, one day off, counted from 31 Dec 2026
  (the days are fixed: a skipped day does not move the next one). Three guided sets of 10 with a growing and shrinking
  ring. Levels: 3 s, 5 s, then 8 s with 10 quick ones at the end of the last set; up one level after every 7 finished
  days. Optional: all three sets give a flat +5 XP, skipping costs nothing and touches no streak. Leaving the app
  pauses the set. Kept in settings.chakra.log; numbers in CHAKRA (both engines).
- **One-time swap**: trade today's mission with tomorrow's, this week only.
- **On call** (Mission tab, 2 a week, today only): the day counts like an exam day: what you do still earns, nothing
  missed costs XP or breaks a streak, and no scroll is used.
- **Rest Week** (Plan tab; the offer is on top the day after an exam): 3 to 7 days with the study streak frozen. Workouts and
  sleep still count. Each exam (the countdown date, or the last day of an exam-week pass) unlocks one, to start within
  7 days after it; exams less than 10 days apart share one. It never covers past days and can be ended early.
  Travel option: up to 3 days in a row inside it with workouts frozen too, once per Rest Week. No shadow clone race
  that week. Study reminders stay quiet, and workout reminders too on travel days.
- **Weekly quests** (Ninja tab), one card with two parts:
  - *Sensei challenges*: Kakashi, Guy, Jiraiya, the Third Hokage (Village duty and Scholar's week). Bonus XP is added
    by itself the day you finish one. A lost one (a missed mission for Village duty) is greyed out.
  - *Side quests*: 3 optional challenges a week, picked by the week. A finished one shows a red badge on the Ninja tab
    and the card; tap Claim to collect the Ryō. Rewards left from earlier weeks gather in one "Claim all" row.
    Missed = nothing.

## XP, ranks, streaks
- XP from sets, completed missions, tests, new maxes, rest days, study hours, good nights, weekly sensei challenges and
  beating your shadow clone (last weeks' you; the race and the week strip are on the Stats tab). Missed days cost XP
  and break the streak. Streak multiplies XP.
- Ranks follow total XP. Each rank has a cinematic that plays once at rank-up (replay in the Hokage Book).
- The ladder (stretched on 29 Nov 2026 so Hokage takes about six months at full effort, five from that day):
  Genin 1,500 · Chunin 5,000 · Special Jonin 10,000 · Jonin 16,000 · ANBU 22,500 · Akatsuki 35,500 · Sannin 49,500 ·
  Sage Mode 64,500 · Susanoo 79,500 · Tailed Beast 94,500 · Eight Gates 108,500 · Kage 118,000 · Hokage 125,000.
  A rank reached on the old ladder (Hokage at 77,500) by the end of 29 Nov is kept (LADDER_FROM in both engines).
  Simulated: 100% adherence from 1 Nov reaches Hokage on 30 Apr 2027; 85% about seven weeks later.
- Hokage forecast (Ninja tab → Rank ladder): the date at the pace of the last 28 days, and at the best 7 days of the
  last 8 weeks. Missed days cost XP and lower the pace, so the date moves back.

## Ryō and Tsunade's Shop (Ninja tab)
- 3 XP gained = 1 Ryō (5 until 29 Nov 2026; back-paid from day one). Missed days never take Ryō back. Set so that
  at Hokage you hold about 72,000–76,000 Ryō: about 70–75% of the value of all 54 characters (about 45 of them if
  the cheaper ones go first). Pace hardly changes that share, because Hokage needs the same XP however long it
  takes; each character added later makes the share a little smaller (a Rare is about 1.5% of the total).
- Bounties pay Ryō only; the character itself is bought.
- Tsunade's picks: each week one Original and one Bonus character not owned yet are 20% off (PICK_OFF; the shelves
  are SHOP_ORIGINALS in leaf-engine.js). Buying mostly on discount can lift the share at Hokage to about 80–85%.
- Ichiraku Ramen: one bowl a week (Sunday to Saturday); it doubles that day's Ryō.
- Skins (18 forms from other worlds), bounties (missions that unlock forms), card styles, titles, jutsu effects,
  Ichiraku Ramen (double Ryō for the day, one a week), Forbidden Scroll.

- Second wave (added 28 Nov 2026): Thorfinn, Gabimaru, Zuko, Mark Grayson, Aang, Vegeta, Goku. Their missions
  count only from 29 Nov 2026, so none of them unlocked or paid a bounty for earlier logs.
  - Thorfinn (Uncommon): 12 workout missions done. Gabimaru (Rare): 3 sets before 9 am on 12 days.
  - Zuko (Rare): a new max with added weight on 3 test days. Mark Grayson (Rare): 5+ hours of study on 14 days.
  - Aang (Epic): one Sunday-to-Saturday week with every workout mission, the study target every study day, 5 good
    nights and a weigh-in. Vegeta (Epic): 9,001 XP earned. Goku (Legendary): both maxes 5 above the best before 29 Nov.
- Third wave (added 28 Nov 2026, same 29 Nov start): Deku, David Martinez, Atem, Archer, Kafka (Rare); Ashitaka, Samurai
  Jack, Goblin Slayer (Uncommon); Jotaro, Saitama, Kenshiro (Epic); Guts (Legendary).
  - Deku: 8+ sets on 8 groove days. David: 5 sets within 30 minutes on 6 days. Atem: 6 side quests (counted when
    their week ends). Ashitaka: 10 good nights. Jack: 14 days in a row without a missed workout. Goblin Slayer: sets
    on 20 days. Jotaro: 400 reps in one week. Saitama: 100+ reps on 10 days. Archer: 100 study hours. Guts: 60 days in
    a row without a missed workout. Kafka: a set after 9 pm on 10 days. Kenshiro: 7 Friday tests in a row.
- Fourth wave (added 28 Nov 2026, same 29 Nov start): Ben Tennyson (Common); Ikoma, Tatsumi (Uncommon); Baki, Miles,
  Mob, Roy Mustang, Edward Elric, Inuyasha (Rare); Zoro, Miguel, Ichigo, Tatsuya (Epic); Luffy Gear 5 (Legendary).
  - Baki: sets 21 days in a row, rest days too. Zoro: 30 days with all three scrolls complete (not in a row).
    Luffy: 5,000 reps. Miles: a new max on 2 Friday tests in a row. Miguel: 2,099 reps in one calendar month.
    Ikoma: a set before noon and one after 5 pm on 7 days. Tatsumi: added weight on 8 days. Mob: 100% of the study
    target 10 study days in a row (days off don't break it). Roy: the whole workout mission done before noon on 8 days.
    Edward: exactly as many pull-up as dip reps in a day, 5 times. Inuyasha: 200 reps in one day. Ichigo: 15 study
    hours across 3 days in a row. Ben: 10 sets in one day. Tatsuya: 40 study hours in one Sunday-to-Saturday week.
  - Long names show a short one on the stage pill (Luffy, Zoro, Mob, Ben, Miguel, Jinwoo, Atem, Jack).
- Fifth wave (added 29 Nov 2026, same 29 Nov start): Danny Phantom (Uncommon); Ezio, Leon, MMA Champion, Red Hood,
  Yukimaru (Rare); Jon Snow (Epic); Black-suit Superman (Legendary). The last characters made by Claude.
  - Jon Snow: 21 good nights in a row (on call doesn't break it). Ezio: 2 h of study and a set on the same day, 20
    days. Leon: 6 Friday tests finished. Champion: 5 sets within one hour on 10 days. Red Hood: 500 pull-up and 500
    dip reps. Danny: an hour of study on 6 workout rest days. Superman: pull-up max 10 above the best before 29 Nov.
    Yukimaru: 21 days with the Workout and Sleep Scrolls both complete.
- **Adding characters yourself** (`new-characters/README.md` explains it step by step): upload a picture and a
  small .txt (name, anime, rarity, mission kind + number) into `new-characters/` from the GitHub app. The **Add new
  characters** workflow checks the files, cuts the picture (`tools/add_characters.py` → `make_guest.py`), adds the
  form to `CUSTOM_FORMS` in leaf-engine.js (one line, rewritten by the tool) and its box to GUEST_ART, rebuilds the
  friends' copy, runs every test and publishes. Missions count from the day after. Fifteen mission kinds
  (`CUSTOM_KINDS`): reps, reps-one-day, sets-one-day, set-days, set-days-row, missions, tests, new-max-tests,
  study-hours, study-week, study-full-days, good-nights, good-nights-row, all-scrolls, xp. Anything wrong: nothing
  changes, GitHub emails, the run summary says what to fix. Added characters are listed in `new-characters/ADDED.md`.
- Form art is made by `tools/make_guest.py`. Where an effect crosses the outline, a colour rule (`fx`) or a hand-drawn
  body (`polys`) sends the part outside the body to the aura layer, so it only shows as the day's aura charges.
- Tsunade's shop has three tabs: Characters, Scrolls & items, Bounties (the tab stays chosen while the app is open).
  - Characters: filters All · Owned · Can afford · each rarity. Two shelves, chosen by Sharaf (SHOP_ORIGINALS in
    leaf-engine.js): Original characters = the first eleven minus Tobi, plus Inuyasha, Mark Grayson, Miles, Aang, Miguel and
    Kenshiro; everything else is Bonus. The shelf is only where a form sits; its `from` date still decides when its
    mission counts.
  - Bounties: every unpaid bounty in one list, closest to done first; paid ones fold away under "Paid bounties".

## Protection scrolls
- 7 unbroken days in an area (workout, study, sleep) → a scroll for that area (hold 2). 30 days → Rare (any area, hold 2).
  60 days → Forbidden (any area, hold 1; or buy for 3,000 Ryō, one a month).
- A missed day uses one automatically: area → Rare → Forbidden. The streak survives; the day gives no XP and no penalty;
  that area's count restarts. Counting started 24 Nov 2026. The sync server knows the same rules, so a reminder never
  calls a covered day missed, even before the app has been opened.

## Reanimation Jutsu (a broken streak)
- When a workout or study streak of 3+ days broke in the last 7 days, a "Streak broken" card on the Plan tab shows
  what broke it. The jutsu turns the missed days into frozen days: the streak joins up, the XP they cost comes back,
  they earn nothing. One use covers both streaks, up to 3 missed days each, once in 90 days, for 3,000 Ryō.
  The first use ever is free and covers up to 7 days each. Kept in settings.revives; never lost in a sync.

## Settings worth knowing
- Rank wallpapers and scenes: up to 5 pictures + 1 video per rank (and a scene per bought form). On this device only.
- Moving backgrounds: a rank can have one wide looping video made by Sharaf (`live` in RANK_LOOK, index.html; files
  `media/live-<rank>.mp4` and its still `.jpg`). Each tab shows another part of it (`pan`). So far: Jonin. His own wallpapers
  for the rank replace it. Only the still shows with "Moving background" off, Effects on Subtle, or Reduce Motion on.
  A changed video needs a new file name (phones keep the videos across updates).
- Tab backgrounds, sound effects, music, notifications, exam weeks, sleep goal.
- Stage card: the exam countdown is a pill under the streak
  pills (days only, the exam's name on long-press/hover). The full countdown card with the banked hours appears in the
  exam's last week (with the exam-week pass hint); the banked hours are always in Settings → Exam countdown.
- Rank characters (Settings → Rank characters, wallpapers and scenes): a picture of your own for any rank stands on the
  stage instead of the built-in figure (or the crest in the friends' copy). PNG with a transparent background is best;
  it is trimmed to the drawing and kept on this device only. Remove brings the built-in figure back.
- Backup reminder: once 30 days pass since the last backup downloaded on that phone (or none yet, after two weeks of
  use), a small card on the Settings tab asks for one. Later hides it for a week.
- Launch screens (`splash/`): iOS shows them while the app opens. iOS picks them up when the app is added to the Home
  Screen. Don't delete the old icon to get them: that wipes the pictures, videos, music and photos stored on the
  device.

## If something breaks
1. Close the app fully and reopen (gets the newest version). An app left open in the background also updates itself
   the next time you come back to it.
   Settings → Backup lists any problem the app noticed on that device; "Copy for Claude" copies the list to paste.
2. Still broken: Settings → Backup → export, keep the file safe.
3. GitHub → Actions: the monthly **Health check** says whether the app, the sync server and the Cloudflare key are fine.
   Red = open the run and read the failed step. The Cloudflare key never expires.
4. To undo a bad change: GitHub → the repo → commits → find the last good one → "Revert" the bad commit. Pages and
   the Worker redeploy on their own within ~2 minutes.

## For whoever edits the code
- `index.html` is the whole app; `leaf-engine.js` is all the maths (also used by tests); `worker/src/engine.js` is the
  server copy of the maths — **any change to statuses, targets or XP must be made in both**.
- `sw.js`: bump `VERSION` on every release or phones keep the old version. On an update the worker fetches again into
  the new cache every picture the old cache had saved on demand (bonus forms, the worn form), so they still show
  offline after an update.
- Long run (`tests/e2e/longrun.test.mjs`): New Year's Eve with the page open, an exam date passing, months without
  opening the app, and two years of logs (the engine takes ~50 ms on two years; every loop stops at 4,000 days).
- Deploys: `.github/workflows/worker.yml` (actions/checkout@v7, setup-node@v7 on Node 24, Wrangler 4). GitHub Pages
  deploys the app by itself. The Worker keeps a checkpoint of its running totals (v3, includes the scroll inventory).
- New forms by hand (the self-service folder above is the easy way): generate the full picture, save it to `guests/originals/<id>.jpg`, run
  `python3 tools/make_guest.py <id>=guests/originals/<id>.jpg` (needs `pip install rembg`), paste the printed
  GUEST_ART entry into index.html, and add the form to TRANSFORMS and RARITY_OF in leaf-engine.js with a `from` date.
- **Friends' copy** (`open/`, link: `.../Leaf-village/open/`): the same app for friends and family, generated by
  `python3 tools/build_open.py` (needs Pillow). Device-only: its own IndexedDB names and an `open:` prefix on every
  localStorage key (so it never mixes with the main village, even on the same phone), no sync, no notifications, no
  forms, no rank-up videos; rank figures are leaf crests on scenery, its own icon, launch screens and service worker
  (`leafopen-` caches; the main worker skips `/open/`). Setup lets them pick two exercises (pull-ups, chin-ups,
  inverted rows or push-ups; dips, push-ups, squats or pike push-ups). Rebuild it after every app change: the unit
  test `open.test.mjs` fails until you do. Tell friends to export a backup now and then (Settings → Backup).
- Tests: `npm test` (unit + browser + a short random-data check). `npm run test:fuzz` runs 200 random villages
  through the app maths and the server maths and fails if they disagree. Keep them green before pushing.
