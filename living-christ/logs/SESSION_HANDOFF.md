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

## Current state (end of session 3, 2026-11-26)
- **The app lives in `mjj2u2/apps` → `living-christ/`** (branch `living-christ`; merge it to main and deploy with `./living-christ/deploy.sh` on the server). Follow `apps/CLAUDE.md` (test through https://p.mj42.net only; full_test.py must pass).
- **Source of truth for content:** `apps/living-christ/static/days.json`. This repo keeps the research: tools, catalogs and logs. After editing, verify with
  `python3 tools/verify_quotes.py --file /path/to/apps/living-christ/static/days.json` and `python3 tools/verify_refs.py --file …`.
- Structure: strict timeline; each day = act, emotion (word and family), "shows", refs, JtC; full days add quotes (with `plain`), forYou, ponder. Images: `static/img/dayNN.jpg` (+ `-sm`), never cropped.
- The design is new (white, Newsreader + Inter, calendar, His Heart spectrum, timeline, Roadmap). The user has NOT reviewed it yet.
- The old claude.ai artifact (https://claude.ai/artifact/RyrwJYcd4rDED1khP4fSKJ) is obsolete. The user said they don't want an artifact; offer to delete it.
