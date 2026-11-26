# Prompt: "The Living Christ — A December Journey" (web app)

> Paste everything below this line into a new Claude Code session.

---

## Who you are and what we're making

You are building a reverent, elegant web app for the month of December. It has **31 daily pages (Dec 1–31)** that walk through what **Jesus Christ has done, is doing, and will do for us**: from His premortal life, through every gospel dispensation, His birth (on **Dec 24, Christmas Eve**), His mortal ministry, Atonement and Resurrection, the Restoration, His work today, His Second Coming, the Millennium, and the final kingdoms (on **Dec 31**).

The main idea, shown on every page: **He has always been working for our salvation, He is working now, and He will keep working until His work is finished.** A **panorama** (a long visual timeline) builds this picture across the month.

The audience is **teenagers**. Make it beautiful, clear, short and easy to understand.

## Rule #1: Official Church sources only, verified live

Accuracy matters more than anything else here.

- **Use only official teachings of The Church of Jesus Christ of Latter-day Saints.** Approved sources:
  - The standard works on churchofjesuschrist.org/study/scriptures (Bible KJV, Book of Mormon, Doctrine and Covenants, Pearl of Great Price), including footnotes, JST, Bible Dictionary, Guide to the Scriptures and Topical Guide.
  - *Jesus the Christ* by James E. Talmage (Church-published). Cite it by chapter on every day it applies.
  - "The Living Christ: The Testimony of the Apostles" and the other proclamations.
  - General Conference talks (churchofjesuschrist.org/study/general-conference).
  - Gospel Topics, *Gospel Principles*, *Preach My Gospel*, *Come, Follow Me*, *For the Strength of Youth* (the guide and the magazine), *Liahona*, *Saints*, *True to the Faith*, and Church Bible / Book of Mormon videos.
- **Don't rely on your training data.** Fetch and read the actual source for every fact, quote and reference. Don't write a quote unless you have read it on the source page in this session. Copy quotes word for word and link each one to its exact page or verse.
- **No outside commentary**: no non-Church websites, blogs, apologetics sites, Wikipedia or speculation. If a point isn't clearly taught in an approved source, leave it out or ask me.
- **Read a lot and dig deep.** For each day, read the main scripture chapters in full, the matching *Jesus the Christ* chapter, and several conference talks before you write anything. Don't skimp on research.
- **Run a verification pass before every delivery.** Re-open every quote and reference and check it against the source: wording, speaker, talk title, date and verse numbers. Record the result in the logs.

## Images: Church resources only

- Use images from the **Gospel Media Library** (churchofjesuschrist.org/media), the **Gospel Art Book**, and Bible / Book of Mormon video stills.
- Read and follow the Church's media terms of use. For each image, record its title, artist, source URL, the exact credit line, and whether the terms allow this use. Some artwork belongs to independent artists and has its own restrictions. If an image's terms are unclear, don't use it. Put it in `QUESTIONS.md` for me instead.
- Show the credit on each page. Add an `IMAGE_CREDITS.md` file and a credits page in the app.
- Use reverent paintings of the Savior. Keep the same visual tone across all 31 days.

## The 31-day arc (a draft: confirm it with me first)

The fixed points are **Dec 1 = the beginning (premortal)**, **Dec 24 = His birth**, and **Dec 31 = the Millennium and the final kingdom**. Use the Church's dispensations as described in the Guide to the Scriptures ("Dispensations"): Adam, Enoch, Noah, Abraham, Moses, the meridian of time, and the dispensation of the fulness of times. Show which dispensation each day belongs to.

Draft (research may change it; propose changes):

| Day | Era / dispensation | Theme | Starting references |
|---|---|---|---|
| 1 | Premortal | The Firstborn, the Beloved Son | D&C 93:21–23; Col 1:15; JtC ch. 2 |
| 2 | Premortal | The Plan and the Council: "Here am I, send me" | Abr 3:22–27; Moses 4:1–4 |
| 3 | Premortal | We chose Him: the War in Heaven and agency | Rev 12:7–11; Moses 4:3 |
| 4 | Premortal / Creation | Jehovah, the Creator | John 1:1–3; Moses 1:33; Mosiah 3:8; JtC ch. 3 |
| 5 | Adam | The Fall, and why we need a Savior | 2 Ne 2:22–27; Moses 5:9–12 |
| 6 | Adam | Sacrifice "in similitude" of the Only Begotten | Moses 5:4–8 |
| 7 | Enoch | Zion, and "the Lamb … slain from the foundation" | Moses 7:47, 53, 62 |
| 8 | Noah | Saved by covenant: the ark and the rainbow | Gen 6–9; JST Gen 9 |
| 9 | Abraham | Abraham and Isaac, a likeness of the Father and the Son | Gen 22; Jacob 4:5 |
| 10 | Abraham (patriarchs) | Joseph in Egypt, the rejected one who saves | Gen 37–45 |
| 11 | Moses | "I AM," and the Passover Lamb | Ex 3:14; Ex 12; 1 Cor 5:7 |
| 12 | Moses | Manna and the brass serpent: look and live | Num 21:8–9; Hel 8:14–15; John 6 |
| 13 | Moses | The law of Moses points to Christ | 2 Ne 25:24–26; Alma 34:13–14 |
| 14 | Prophets of Israel | Isaiah sees the Messiah | Isa 9:6; Isa 53; Mosiah 14 |
| 15 | Book of Mormon (Jaredites) | The brother of Jared sees the premortal Christ | Ether 3 |
| 16 | Book of Mormon | Nephi sees the condescension of God | 1 Ne 11 |
| 17 | Book of Mormon | King Benjamin: His name and His mother's name | Mosiah 3:5–11 |
| 18 | Book of Mormon | Abinadi and Alma: "taking upon him their infirmities" | Mosiah 15; Alma 7:10–13 |
| 19 | Book of Mormon | Samuel the Lamanite: the signs of His birth | Hel 14 |
| 20 | Meridian of time | Zacharias, Elisabeth and John the Baptist | Luke 1:5–25, 57–80 |
| 21 | Meridian of time | Gabriel and Mary: "be it unto me" | Luke 1:26–38 |
| 22 | Meridian of time | Joseph's dream and faithfulness | Matt 1:18–25 |
| 23 | Meridian of time | The night before: the faithful Nephites, and "on the morrow come I" | 3 Ne 1:4–14 |
| **24** | **Meridian of time** | **The Birth of Jesus Christ** | Luke 2:1–20; 3 Ne 1:15–21; JtC ch. 8 |
| 25 | Meridian of time | Shepherds, wise men, His youth and His baptism | Matt 2; Luke 2:40–52; Matt 3 |
| 26 | Meridian of time | His ministry: healing, teaching, inviting | Luke 4:18; Matt 11:28–30 |
| 27 | Meridian of time | Gethsemane and Calvary: the Atonement | Luke 22:39–44; D&C 19:16–19; Alma 7:11–13 |
| 28 | Meridian of time | He is risen, and His visit to the Americas | Luke 24; D&C 138; 3 Ne 11 |
| 29 | Fulness of times | The Restoration, and what He is doing now | JS—H 1:17; D&C 76:22–24; D&C 110; "The Living Christ" |
| 30 | What is to come | His Second Coming | Acts 1:11; D&C 45; D&C 88; D&C 133 |
| 31 | What is to come | The Millennium, the Judgment, the kingdoms of glory, and His work finished | Rev 20; D&C 76; D&C 88; 1 Cor 15:24–28; A of F 10 |

Note: with His birth on Dec 24, only 7 days follow it. Before you finalize, check the balance with me. Two options: give fewer days to the Old Testament, or merge some days.

## What every daily page contains

Keep each section short and precise. Write at about an 8th-grade reading level.

1. **Date, day number, and dispensation/era tag.**
2. **Title**: a few strong words.
3. **Hero image** from Church media, with its credit.
4. **What He did / is doing / will do**: 2–4 short sentences, 80 words at most.
5. **The story**: one scripture account or one true story from a Church source, such as a conference talk or the *For the Strength of Youth* magazine. Tell it in 120 words or fewer, and use a different story each day. **Don't invent stories.** If you write an "in your life" application, label it clearly as an application, not as a story.
6. **Key quotes**: 2–3, verbatim, each linked (one scripture, plus *Jesus the Christ* or a prophet or apostle).
7. **Scriptures to read**: linked references.
8. **For you**: one sentence connecting this day to a teen's life today.
9. **Ponder**: one question.
10. **Panorama strip** showing where this day sits in the whole story (see below).
11. Previous / next day links and a link to the full panorama.

## The panorama

- A long, horizontal, elegant timeline across eternity: **Premortal → Creation → Adam → Enoch → Noah → Abraham → Moses → Prophets → Meridian of Time (birth, ministry, Atonement, Resurrection) → Restoration → Today → Second Coming → Millennium → Final Kingdom.**
- Each day adds one image or "panel" to the mural, so by Dec 31 the full picture is painted. A golden thread of light runs through the whole thing to show that His work never stops.
- Mark **"Today / You are here"** in the present so teens see themselves inside His story.
- **All 31 pages are viewable right now.** Add a toggle for "show everything" vs. "reveal day by day," with "show everything" as the default so I can review it all.
- It should scroll horizontally and smoothly on desktop and phone. Every panel links to its day.

## Look and feel

- **Elegant and holy.** Think warm light, ivory and parchment, deep night blue, soft gold, and lots of space. Quiet animations at most.
- **No cursive or script fonts anywhere.** Use refined serif headings (for example Cormorant Garamond, EB Garamond or Cinzel) with a clean, readable body font. Load fonts only from Google Fonts.
- **Style reference: my Santa app** → `[PASTE LINK OR PATH TO THE SANTA APP HERE]`. Borrow its layout, structure, day-by-day navigation and sense of delight. **Keep it holy, not like Santa**: no Santa, elves, cartoon style or commercial Christmas imagery.
- Mobile-first, fast and accessible: alt text, good contrast, keyboard navigation, a readable text size, and support for both light and dark themes.

## Tech

- A static site (HTML/CSS/JS, no backend). Keep the content in a data file (`days.json` or similar), separate from the page template, so I can correct text without touching code.
- Use one URL per day (`/day/01` … `/day/31`, or `day-01.html` …), plus `index` (the panorama), `about` (sources and method) and `credits`.
- Ask me where to host it: a repo folder, GitHub Pages, or a claude.ai Artifact.

## Logs for working across multiple sessions

Create and maintain these in a `logs/` folder. Update them as you work, not only at the end. **At the start of every session, read all of them first.**

- `TASK_LOG.md`: dated entries recording what was done, what's next, and what's blocked.
- `RESEARCH_LOG.md`: for each day, what you read (with links), key findings, and quotes you collected, verbatim with exact sources.
- `RESOURCES.md`: every source used, with its URL, date accessed and what it was used for.
- `IMAGE_CREDITS.md`: each image's title, artist, URL, credit line and terms status.
- `LEARNINGS.md`: what worked, what to avoid, and my preferences and corrections.
- `DECISIONS.md`: design and content decisions, with the reasons.
- `QUESTIONS.md`: open questions for me, and my answers once I give them.
- `VERIFICATION.md`: the quote-by-quote verification checklist, with pass/fail for each item.
- `SESSION_HANDOFF.md`: a short "start here" summary for the next session.

Commit and push often so nothing is lost when a session ends.

## Order of work

1. **Ask your questions first**: hosting, the Santa app link, the arc balance, and anything unclear. Ask more questions whenever you need to.
2. **Research pass**: read deeply for the arc and fill in `RESEARCH_LOG.md`.
3. **Mockup, then stop for my review.** Deliver:
   - the panorama/home page,
   - three fully finished sample days, **Dec 1**, **Dec 24** and **Dec 31**, with real verified content and real Church images,
   - a one-page outline of all 31 days (title, story, key quotes and references for each).

   **Wait for my corrections before you build the rest.**
4. **Full build**: all 31 pages, the panorama, about and credits.
5. **Verification pass**: check every quote, reference, image credit and link. Report the results to me honestly, including anything you couldn't verify.
6. Deliver it with a link, and update the handoff log.
