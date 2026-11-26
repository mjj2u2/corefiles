# Decisions

| Date | Decision | Why |
|---|---|---|
| 2026-11-26 | Started work after the user said "Go", without waiting for answers to the open questions; logged assumptions in QUESTIONS.md | The user wants momentum, and the mockup is the correction point |
| 2026-11-26 | Use only Media Library images with no "DO NOT COPY", "Church use … only" or "online viewing only" note; link each image back to its Media Library page | Media Library FAQ: images may be used for "noncommercial, personal, and Church-related purposes unless otherwise indicated"; for websites "we ask that you link the image back to where you found it" |
| 2026-11-26 | Use the IIIF URL pattern `/imgs/<id>/full/!<w>,/0/default` for responsive sizes | This is the same image server the Church site uses |
| 2026-11-26 | Store content in a data file separate from the template | Lets the user correct text without touching code (from the brief) |
| 2026-11-26 | Image rule tightened: only ipCode CODE_0/CODE_0MR and not hideDownload | The site's own rights codes mark some Gospel Art Book images "Do Not Copy" or "Church Use Only" even when the description doesn't say so |
| 2026-11-26 | Replaced 8 restricted picks (days 2, 3, 16, 17, 23, 24, 26, 29) | Failed the rights check |
| 2026-11-26 | Day 23 = the road to Bethlehem plus Nephi's night of prayer, with quote 3 Ne 1:13; Day 24 quotes = Luke 2:10–11, JtC ch. 8, Christensen | Avoids repeating a quote, and keeps the "night before" accurate (3 Ne 1:19) |
| 2026-11-26 | Month bookends: "author and finisher of our faith" (Heb. 12:2) and D&C 19:1 "Alpha and Omega … the beginning and the end" | Gives the panorama its frame; President Oaks uses Heb. 12:2 in "Kingdoms of Glory" |
| 2026-11-26 | Restructure to **Shadow + fulfillment**: each of Dec 1–23 has a shadow (era panel, chronological) and a fulfillment in His mortal life, tagged with JtC chapters; a Roadmap page shows all 42 JtC chapters and the day(s) covering each | User's answer to Q2 |
| 2026-11-26 | Adopt North Pole Post's design language in a reverent key: Cinzel caps, gold foil, double gold frames, flourish divider, roman numerals, paper/night bands, starry tracker-style journey with a countdown. **No script fonts** (NPP uses Pinyon Script). Palette: midnight blue in place of cranberry velvet | User's style reference plus the 'not cursive, holy not Santa' rule |
| 2026-11-26 | Voice: teen everyday language. Scripture and prophet quotes stay verbatim, plus a one-line "In plain words" paraphrase under each (field `plain`; no curly quotes inside it). Section renamed from "The Link" to "How They Connect" | User: "I want it relatable" → simpler, warmer wording |
| 2026-11-26 | Full redesign: white, Newsreader + Inter, calendar + feelings spectrum + timeline; paintings always whole (contain) | User disliked the dark/gold look and the cropped heads |
| 2026-11-26 | Strict timeline; each day = His act + emotion + what it shows; no Then/In His Life | User choice |
| 2026-11-26 | Ship as a portal app (`apps/living-christ`, port 8044, public tile) instead of an artifact; push to branch `living-christ`, not main | User: "in apps and published in the portal"; a branch keeps main safe until the user merges and deploys on the server |
