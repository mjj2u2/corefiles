# Task Log
Newest first.

## 2026-11-26 — Session 3 (redesign + move into the portal)
**User feedback:** didn't like the look and feel. Wants it redesigned from scratch with more white; no "Then / In His Life"; no cropped heads in paintings. Focus on what He did, how it shows His love and what kind of person He is, and His full range of emotions, so we see Him as a real person and revere Him. Chose a **strict timeline** (Dec 1–23 before His birth, as Jehovah; Dec 24 birth; Dec 25–31 life → return). Then: **"I don't want an artifact. I want this in apps and published in the portal."**

**Done**
- New content plan (`research/make_days_v3.py` → `app/days.json`): each day is one act, an emotion (word plus family: love, joy, sorrow, compassion, patience, strength, humility), "what it shows about Him", refs and JtC chapters. All 42 chapters mapped. Pre-birth acts use only passages where the speaker is Jehovah (JtC ch. 4 p2). Moses 7's weeping God (the Father) and Enos (ambiguous speaker) were avoided. Jacob 5's Lord of the vineyard is Jesus Christ per the BoM Seminary Student Manual 2024.
- Full sample days: Dec 1 (Here Am I), Dec 24 (birth), Dec 26 (Jesus Wept), Dec 31 (It Is Done). verify_quotes: 47/47. verify_refs: 139 refs, 68 phrases, 0 problems.
- 31 images (CODE_0/CODE_0MR), shown whole everywhere (object-fit: contain).
- **App built in `mjj2u2/apps` → `living-christ/`** (branch `living-christ`, pushed): FastAPI + portal SSO, user unit on 8044, nginx route `/living-christ/`, public tile "Author & Finisher" (new `star` icon), full_test.py, deploy.sh, README. CLAUDE.md and NETWORK_ARCHITECTURE.md registries updated (next free port 8045).
- The claude.ai artifact is no longer the target (the user does not want an artifact).

**Not done (needs the user's server; no computer is attached to the session)**
- Merge the branch, then on the server run `cd /home/mike/apps && git checkout main && git merge living-christ && ./living-christ/deploy.sh`. This needs `sudo apps-nginx-deploy`. full_test.py must pass, per apps CLAUDE.md.

**Next**
- The user reviews the new design live in the portal. Then write the other 27 days in full in the same voice.

## 2026-11-26 — Session 2b (voice)
- The user asked for it to be "relatable" and chose **simpler, warmer wording**, with the 3 samples redone first.
- Rewrote Dec 1, 24 and 31 (summary, Then, In His life, How They Connect, story, For you, Ponder) in a teen voice and added `plain` glosses to all 9 key quotes. verify_refs: days 1/24/31 have 0 problems. verify_quotes: 44/44.
- UI: "In plain words" line under quotes; "How They Connect" label; review banner asks whether the voice is right.
- Republished (version 3).
- **Next:** once the user approves the voice, write the other 28 days fully in this voice.

## 2026-11-26 — Session 2 (mockup v2)
**User answers:** the Santa app is North Pole Post (https://p.mj42.net/north-pole-post/, source in `mjj2u2/apps/north-pole-post/`, attached read-only with the user's OK). For the arc, the user chose **Shadow + fulfillment**, using *Jesus the Christ* as the roadmap.

**Done**
- Studied North Pole Post (index.html, styles.css): Cinzel caps, gold foil + shimmer, double gold frames, flourish SVG, roman numerals, paper/velvet bands, starry tracker with route and countdown. Recreated it in a reverent key: midnight lapis instead of cranberry, **no script fonts**, starlight instead of snow, and an Alpha–Omega star seal.
- Mapped all 42 JtC chapters (section headings in `research/jtc-sections.txt`) and the 52 Come, Follow Me OT 2026 lessons (`research/cfm-ot-2026-lessons.txt`).
- New 31-day plan: Dec 1–23 each pair a **Then** (shadow, chronological by era) with **In His life** (fulfillment, tagged with JtC chapters) and **The Link** (why they match, with sources). Dec 24 = birth. Dec 25–31 = Resurrection → Millennium. **All 42 JtC chapters are covered** (the generator asserts it).
- Pairings backed by Church sources: Moses 6:63 (the principle); the Guide to the Scriptures list "Types or symbols of Christ" (Passover lamb, manna, rock/living water, brass serpent, Adam's sacrifice); scripture links (John 3:14; John 6:32; 3 Ne 15:5; Matt 11:10; Matt 1:22–23; John 8:56; Luke 4:25–26); CFM 2026 lesson 12 (Joseph ↔ Luke 4:18).
- Images: two per day for Days 1–23 (54 total). All CODE_0/CODE_0MR, rights re-checked.
- New tool `tools/verify_refs.py`: fetches every reference and checks every “quoted phrase” in the day texts against that day's sources. **237 refs, 128 phrases: 0 problems.** verify_quotes.py: 44/44.
- Rebuilt `app/index.html`: hero with starfield canvas and Christmas Eve countdown, ribbon, "How the Picture Is Painted" steps, panorama with shadow plus fulfillment thumbnail, journey route with today star, witnesses band, day diptych (Then › In His life + The Link), **Roadmap page** (#roadmap), outline, sources, credits.
- **Republished** to https://claude.ai/artifact/RyrwJYcd4rDED1khP4fSKJ (version 2).

**Next (after review)**
- Write Days 2–23 and 25–30 in full: summary, 2–3 verified quotes, read list, For you, Ponder. Then set meta.mockup=false and republish.
- Open question #7 (modern teen example per day) is still unanswered.


## 2026-11-26 — Session 1
**Done**
- Wrote the build prompt (`prompts/christ-december-app-prompt.md`).
- Confirmed churchofjesuschrist.org is reachable from the container.
- Built `tools/fetch_source.py`, which extracts verse and paragraph text by id. Tested on D&C 93 and Jesus the Christ ch. 2.
- Found the Media Library JSON API (`/media/api/getcollection`) and the IIIF image URL pattern. Built `tools/media_catalog.py` and catalogued about 1,078 images.
- Read the Media Library FAQ for terms of use (see IMAGE_CREDITS.md).
- Set up the logs.

- Deep research for Dec 1, 24 and 31 (see RESEARCH_LOG.md). Found the "cornerstone" sources: The Living Christ, Christensen 2016, JtC chapter map, Bible Dictionary "Dispensations".
- Built the 31-day outline. Every reference was fetched and checked against the current text (46 references).
- Reordered the arc to be truly chronological: Jaredites (Day 9) before Abraham; Abinadi (Day 17) before King Benjamin (Day 18). Alma 7 moved into Day 21/27 quotes.
- Image rights: found the site's per-image `ipCode`; checked 833 images; picked 31 CODE_0/CODE_0MR images; replaced 8 restricted picks.
- Built the app: `app/index.html` (hash routes #home, #day-01…#day-31, #outline, #about, #credits) plus `app/days.json` (the editable content file). Images are fetched by `tools/fetch_images.py` into app/img (gitignored).
- Wrote `tools/verify_quotes.py`: 44/44 quotes and phrases pass against live sources (logged in VERIFICATION.md).
- **Published the mockup:** https://claude.ai/artifact/RyrwJYcd4rDED1khP4fSKJ (private to the user until they share it).

**Next (after the user's review)**
- Apply corrections from the user (see QUESTIONS.md).
- Write the other 28 days in full: summary, story (≤120 words), 2–3 verified quotes, read list, for-you, ponder. Add every quote to days.json with a `verify` block and every inline phrase to PHRASES in verify_quotes.py. Run `python3 tools/verify_quotes.py --log` until everything passes.
- Set `meta.mockup` to false and republish to the same artifact (same file path, or pass the URL from a new session after `Artifact read`).

**Blocked / waiting on the user**
- Santa app link (style reference): not found in the repo or the user's artifacts.
- Arc balance: only 7 days after Dec 24.
