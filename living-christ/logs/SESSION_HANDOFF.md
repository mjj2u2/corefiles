# Session Handoff — START HERE

**Project:** "The Living Christ — A December Journey": 31 daily pages (Dec 1–31) showing what Jesus Christ has done, is doing, and will do, using only official sources of The Church of Jesus Christ of Latter-day Saints. Birth = Dec 24. Millennium / final kingdom = Dec 31. Audience: teens.
**Full brief:** `../prompts/christ-december-app-prompt.md` (repo root `prompts/`).
**Branch:** `ccr-cb7526ff-z0kclt` in `mjj2u2/corefiles`. App lives in `living-christ/`.

## Read these first, in this order
1. `logs/TASK_LOG.md`: what's done and what's next
2. `logs/QUESTIONS.md`: open questions for the user and their answers
3. `logs/DECISIONS.md` and `logs/LEARNINGS.md`
4. `logs/RESEARCH_LOG.md`, `logs/RESOURCES.md`, `logs/IMAGE_CREDITS.md` and `logs/VERIFICATION.md` as needed

## Tools
- `tools/fetch_source.py <study path> <verses|all|grep:regex>`: pulls exact text from churchofjesuschrist.org (cached in tools/.cache, which is gitignored). Use it to verify every quote.
- `tools/media_catalog.py <collection-slug>…`: lists Gospel Media Library images through the site's `/media/api/getcollection` endpoint.
- `research/media-catalog-full.tsv`: about 1,078 Church images (Jesus Christ, Christmas, Gospel Art, Easter collections).

## Current state (end of session 1, 2026-11-26)
- **Mockup published:** https://claude.ai/artifact/RyrwJYcd4rDED1khP4fSKJ. Days 1, 24 and 31 are written in full and verified; 28 days are outlines. It is waiting on the user's review (QUESTIONS.md).
- To rebuild locally: `python3 tools/fetch_images.py` (downloads the images), then serve `app/` (for example `python3 -m http.server` in app/) and open index.html.
- To republish from a new session: read the artifact first (`Artifact action=read url=…`), then publish `living-christ/app/index.html` with `url` set to the artifact and `root=living-christ/app`, and `files` = days.json plus all img/*.jpg.
- `research/make_days_scaffold.py` generated the first days.json. From now on, **edit app/days.json directly**; it is the source of truth.
