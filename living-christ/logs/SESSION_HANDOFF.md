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

## Current state (end of session 2, 2026-11-26)
- **Mockup v2 published:** https://claude.ai/artifact/RyrwJYcd4rDED1khP4fSKJ, using the shadow + fulfillment structure and North Pole Post styling. It is waiting on the user's review.
- Content: `app/days.json` is the source of truth. `research/make_days_v2.py` generated it; don't rerun the generator unless you intend to overwrite hand edits.
- Images: `python3 tools/fetch_images.py` downloads all 54 (shadow = dayNN.jpg, fulfillment = dayNN-f.jpg) into app/img (gitignored).
- Verify before every publish: `python3 tools/verify_quotes.py --log` and `python3 tools/verify_refs.py --log`. Both must pass.
- Style reference: `mjj2u2/apps` → `north-pole-post/` (read-only). Keep it reverent, with no script fonts.
- To republish: read the artifact, then publish `living-christ/app/index.html` with url=…, root=living-christ/app, files = days.json plus every img/*.jpg (109 files).
