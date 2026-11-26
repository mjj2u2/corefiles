# Learnings

- Scripture pages: verses are `<p class="verse" id="pN">`, so paragraph id = verse number. Footnote markers are `<sup>` elements; strip them when quoting.
- Manual and talk pages also use `<p id="pN">`, so the same tool works for Jesus the Christ and conference talks.
- Media Library collection pages show only 24 items. Use `/media/api/getcollection?offset=&limit=&uri=<slug>&lang=eng`; it returns JSON with `items` and `total`, and items can be sub-collections.
- An image's description field holds the artist, credit, GAB/GAK numbers and **restriction notes** (for example "© … DO NOT COPY", or "This image is to be used for Church purposes only"). Always check it.
- Image detail pages (`/media/image/<slug>`) also list scripture "Sources" and related collections.
- The Media Library FAQ lives at `/tools/help/frequently-asked-questions-about-gospel-media`. The page is mostly navigation; search its text for "restrictions for images".
- **Image rights codes (important).** Each image page has an asset `ipCode` and a `hideDownload` flag; the collection API returns neither, so fetch the page itself (`tools/rights_one.sh`, `tools/check_image_rights.py`). The site JS shows "Church Use Only" when ipCode == "CODE_4", and the UI string table labels `ipCode1DNC` "Do Not Copy". Observed spread across 833 non-temple images: CODE_0 720, CODE_0MR 10, CODE_1 24, CODE_4 37, CODE_4MR 8, CODE_7 10, CODE_9 21. **Project rule: use only CODE_0 / CODE_0MR with hideDownload=false.** Several famous images are restricted (Hofmann's *Christ's Image* is CODE_4; Bloch's *The Birth of Jesus* is CODE_4MR; *Nephi's Vision of the Virgin Mary* is CODE_4; Brickey's *Road to Bethlehem* is CODE_9).
- A grep of the whole page for "DO NOT COPY" always matches, because those words live in the UI string table. Read the asset's own fields instead.
- Image page `legalText`: "Unless otherwise indicated, individuals may post material from the Gospel Media portion of this site to another website or on a computer network for their own personal, noncommercial use. This right can be revoked at any time and for any reason."
- The `creditLine` field was empty for all 31 picks. Credit with title, artist (from the description, when given), "Gospel Media Library" and a link.
- Newer conference talks (2023+) use hashed paragraph ids such as `p_lPiWz` instead of `p1`; fetch_source.py handles both.
- Come, Follow Me OT 2026 is at `/study/manual/come-follow-me-for-home-and-church-old-testament-2026/NN` (01–52). Lesson 01 cites Moses 6:63 and the Guide to the Scriptures "Types or symbols of Christ" (in `/study/scriptures/gs/jesus-christ`, section title15). Use these to justify shadow pairings.
- No unrestricted Media Library images exist for the Temptation, the Transfiguration, the Passover meal, manna or Jonah (the Jonah image is hideDownload). Pairings were adjusted to scenes with usable art.
- The Media Library has no search API; only `/media/api/getcollection`. Useful extra collections: `bible-images-the-life-of-jesus-christ` (and its sub-collections: miracles, teachings, final events, nativity, acts).
- On the design: images with width/height attributes need `height:auto` in CSS, or aspect-ratio and object-fit crops won't apply (this caused stretched panels in the first v2 render).
