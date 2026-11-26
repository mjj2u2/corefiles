# Task Log
Newest first.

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
