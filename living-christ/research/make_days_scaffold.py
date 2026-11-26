#!/usr/bin/env python3
"""One-time scaffold: writes living-christ/app/days.json (the editable content file)."""
import json, os

ROOT = "/home/user/corefiles/living-christ"
B = "https://www.churchofjesuschrist.org"

BOOKS = {  # display name -> gospel library path
    "Genesis": "ot/gen", "Exodus": "ot/ex", "Numbers": "ot/num", "Isaiah": "ot/isa",
    "Matthew": "nt/matt", "Luke": "nt/luke", "John": "nt/john", "Acts": "nt/acts",
    "1 Corinthians": "nt/1-cor", "Philippians": "nt/philip", "Colossians": "nt/col",
    "Hebrews": "nt/heb", "1 Peter": "nt/1-pet", "Revelation": "nt/rev",
    "1 Nephi": "bofm/1-ne", "2 Nephi": "bofm/2-ne", "Jacob": "bofm/jacob", "Mosiah": "bofm/mosiah",
    "Alma": "bofm/alma", "Helaman": "bofm/hel", "3 Nephi": "bofm/3-ne", "Ether": "bofm/ether",
    "D&C": "dc-testament/dc", "Moses": "pgp/moses", "Abraham": "pgp/abr",
    "Joseph Smith—History": "pgp/js-h", "Articles of Faith": "pgp/a-of-f",
}

def ref(book, ch, verses=None):
    """ref('John', 17, '1-5') -> {'ref': 'John 17:1–5', 'url': ...}"""
    path = f"{B}/study/scriptures/{BOOKS[book]}/{ch}?lang=eng"
    label = f"{book} {ch}"
    if verses:
        first = str(verses).split(",")[0].split("-")[0]
        last = str(verses).split(",")[-1].split("-")[-1]
        path += f"&id=p{first}-p{last}#p{first}"
        label += ":" + str(verses).replace("-", "–").replace(",", ", ")
    return {"ref": label, "url": path}

def jtc(n, title):
    return {"chapter": n, "title": title, "url": f"{B}/study/manual/jesus-the-christ/chapter-{n}?lang=eng"}

LIVING_CHRIST = f"{B}/study/scriptures/the-living-christ-the-testimony-of-the-apostles/the-living-christ-the-testimony-of-the-apostles?lang=eng"
CHRISTENSEN = f"{B}/study/broadcasts/first-presidency-christmas-devotional/2016/12/the-fulness-of-the-story-of-christmas?lang=eng"

ERAS = [
    {"id": "premortal", "name": "Premortal Life", "when": "Before the world was"},
    {"id": "creation", "name": "The Creation", "when": "The earth is made"},
    {"id": "adam", "name": "Dispensation of Adam", "when": "The first family"},
    {"id": "enoch", "name": "Dispensation of Enoch", "when": "The city of Zion"},
    {"id": "noah", "name": "Dispensation of Noah", "when": "The Flood"},
    {"id": "jaredite", "name": "The Jaredites", "when": "The great tower"},
    {"id": "abraham", "name": "Dispensation of Abraham", "when": "The patriarchs"},
    {"id": "moses", "name": "Dispensation of Moses", "when": "Israel and the prophets"},
    {"id": "nephite", "name": "The Nephites", "when": "Prophets in the Americas"},
    {"id": "meridian", "name": "Meridian of Time", "when": "His mortal life"},
    {"id": "fulness", "name": "Fulness of Times", "when": "The Restoration and today"},
    {"id": "future", "name": "His Second Coming", "when": "What is to come"},
    {"id": "millennium", "name": "Millennium and Eternity", "when": "His work finished"},
]

FULL = {
 1: {
  "title": "In the Beginning, He Was There",
  "summary": "Before this earth was made, you lived with Heavenly Father as His spirit child. Jesus Christ was there too. He was the Firstborn of the Father in the spirit, and He was known as Jehovah. He loved His Father perfectly and was chosen before the foundation of the world to be our Savior. His story did not begin in Bethlehem, and neither did His work for you.",
  "story": {"title": "A Prayer That Remembered", "source": ref("John", 17, "1-5"),
   "text": "It was the night before Gethsemane. Jesus had finished teaching His Apostles at the Last Supper. Then He “lifted up his eyes to heaven” and prayed to His Father. In that prayer He said something amazing: “O Father, glorify thou me with thine own self with the glory which I had with thee before the world was.” Jesus remembered the glory He had with His Father before this earth was made. And even with Gethsemane and the cross only hours away, He told His Father, “I have finished the work which thou gavest me to do.” He knew where He came from, and He knew why He had come."},
  "quotes": [
   {"text": "And now, verily I say unto you, I was in the beginning with the Father, and am the Firstborn;", "cite": "Doctrine and Covenants 93:21", "url": ref("D&C", 93, "21")["url"],
    "verify": {"path": "/study/scriptures/dc-testament/dc/93", "ids": "21"}},
   {"text": "Jesus of Nazareth … existed with the Father prior to birth in the flesh; and that in the preexistent state He was chosen and ordained to be the one and only Savior and Redeemer of the human race.", "cite": "James E. Talmage, Jesus the Christ, chapter 2", "url": jtc(2, "")["url"],
    "verify": {"path": "/study/manual/jesus-the-christ/chapter-2", "ids": "p1"}},
   {"text": "We solemnly testify that His life, which is central to all human history, neither began in Bethlehem nor concluded on Calvary. He was the Firstborn of the Father, the Only Begotten Son in the flesh, the Redeemer of the world.", "cite": "“The Living Christ: The Testimony of the Apostles”", "url": LIVING_CHRIST,
    "verify": {"path": "/study/scriptures/the-living-christ-the-testimony-of-the-apostles/the-living-christ-the-testimony-of-the-apostles", "ids": "p4"}},
  ],
  "read": [ref("D&C", 93, "21-23"), ref("John", 1, "1-5,14"), ref("John", 17, "1-5"), ref("Abraham", 3, "22-26"), ref("1 Peter", 1, "19-20")],
  "jtc": jtc(2, "Preexistence and Foreordination of the Christ"),
  "forYou": "You were there too. The Lord said, “Ye were also in the beginning with the Father” (D&C 93:23). The Savior you trusted then is the same Savior you can trust now.",
  "ponder": "If Jesus has been working for you since before the world was made, what does that tell you about how much He cares about your life today?",
 },
 24: {
  "title": "Unto You Is Born a Saviour",
  "summary": "Tonight we remember the night the Firstborn Son of God in the spirit became the Only Begotten Son of God in the flesh. Jehovah, the Creator of the earth, was born in Bethlehem to Mary and laid in a manger, “because there was no room for them in the inn.” The God who had led Adam, Noah, Abraham and Moses came to live among us and to fulfil every promise He had made.",
  "story": {"title": "Good Tidings in Two Lands", "source": {"ref": "Luke 2:8–20; 3 Nephi 1:4–21", "url": ref("Luke", 2, "8-20")["url"]},
   "text": "Shepherds were watching their flocks at night near Bethlehem when an angel appeared and “the glory of the Lord shone round about them.” They were afraid, but the angel said, “Fear not.” Then a multitude of angels filled the sky, praising God. The shepherds didn’t wait. They “came with haste,” found the baby lying in a manger, and told everyone what they had seen. Far away in the Americas, believers faced a deadline: if the sign of His birth did not come, they would be put to death. The night before He was born, the sun went down and it never got dark. A new star appeared. He had come, just as He promised."},
  "quotes": [
   {"text": "Fear not: for, behold, I bring you good tidings of great joy, which shall be to all people. For unto you is born this day in the city of David a Saviour, which is Christ the Lord.", "cite": "Luke 2:10–11", "url": ref("Luke", 2, "10-11")["url"],
    "verify": {"path": "/study/scriptures/nt/luke/2", "ids": "10-11"}},
   {"text": "Tidings of such import had never before been delivered by angel or received by man—good tidings of great joy, given to but few and those among the humblest of earth, but destined to spread to all people.", "cite": "James E. Talmage, Jesus the Christ, chapter 8", "url": jtc(8, "")["url"],
    "verify": {"path": "/study/manual/jesus-the-christ/chapter-8", "ids": "p7"}},
   {"text": "God’s Firstborn Son in the spirit became His Only Begotten Son in the flesh. This child, born in the humblest of circumstances, would carry on His shoulders the salvation of God’s eternal family!", "cite": "Elder Craig C. Christensen, “The Fulness of the Story of Christmas,” First Presidency Christmas Devotional, 2016", "url": CHRISTENSEN,
    "verify": {"path": "/study/broadcasts/first-presidency-christmas-devotional/2016/12/the-fulness-of-the-story-of-christmas", "ids": "p10"}},
  ],
  "read": [ref("Luke", 2, "1-20"), ref("3 Nephi", 1, "4-21"), ref("Isaiah", 9, "6"), ref("Matthew", 1, "18-25")],
  "jtc": jtc(8, "The Babe of Bethlehem"),
  "forYou": "The shepherds “came with haste.” Tonight, step away from everything else for a quiet minute and come to Him too.",
  "ponder": "Jesus said He came “to fulfil all things” He had promised “from the foundation of the world” (3 Nephi 1:14). Which of His promises do you need most right now?",
 },
 31: {
  "title": "It Is Done",
  "summary": "After He comes again, Jesus Christ will reign personally on the earth for a thousand years of peace, and Satan will be bound. Then all will be resurrected and stand before Him at the Final Judgment. When He has “perfected his work,” He will present the kingdom to His Father, spotless. The One who began this work before the world was will finish it.",
  "story": {"title": "“What Do I See?”", "source": {"ref": "Saints, vol. 1, chapter 14; Doctrine and Covenants 76", "url": f"{B}/study/history/saints-v1/14-visions-and-nightmares?lang=eng"},
   "text": "On February 16, 1832, Joseph Smith and Sidney Rigdon were working on a translation of the Bible in an upstairs room of the Johnson home in Hiram, Ohio. About twelve other men were in the room. As the two pondered John’s words about the resurrection, a vision opened. They saw Jesus Christ at the right hand of God, with angels worshipping Him. “What do I see?” Joseph asked, and he described it. “I see the same,” said Sidney. For an hour they took turns. They learned that God’s plan began before life on earth, and that through Jesus Christ His children will be resurrected and heaven has kingdoms of glory prepared for them. Their witness: “That he lives!”"},
  "quotes": [
   {"text": "And God shall wipe away all tears from their eyes; and there shall be no more death, neither sorrow, nor crying, neither shall there be any more pain: for the former things are passed away. … It is done. I am Alpha and Omega, the beginning and the end.", "cite": "Revelation 21:4, 6", "url": ref("Revelation", 21, "4-6")["url"],
    "verify": {"path": "/study/scriptures/nt/rev/21", "ids": "4-6"}},
   {"text": "When he shall deliver up the kingdom, and present it unto the Father, spotless, saying: I have overcome and have trodden the wine-press alone", "cite": "Doctrine and Covenants 76:107", "url": ref("D&C", 76, "107")["url"],
    "verify": {"path": "/study/scriptures/dc-testament/dc/76", "ids": "107"}},
   {"text": "So shall be brought to glorious consummation the mission of the Christ.", "cite": "James E. Talmage, Jesus the Christ, chapter 42", "url": jtc(42, "")["url"],
    "verify": {"path": "/study/manual/jesus-the-christ/chapter-42", "ids": "p32"}},
  ],
  "read": [ref("Revelation", 21, "1-7"), ref("D&C", 76, "19-24"), ref("D&C", 76, "106-108"), ref("Articles of Faith", 1, "10"), ref("1 Corinthians", 15, "22-28"), ref("Philippians", 1, "6")],
  "jtc": jtc(42, "Jesus the Christ to Return"),
  "forYou": "Whatever feels unfair or unfinished in your life right now, He has promised to make all things new. As the For the Strength of Youth magazine puts it, “Many things we were deprived of in this life will be set right.”",
  "forYouSource": {"ref": "“What do we know about the Millennium?” For the Strength of Youth, Oct. 2026", "url": f"{B}/study/ftsoy/2026/10/what-do-we-know-about-the-millennium?lang=eng"},
  "ponder": "He was there at the beginning, and He will be there at the end. Paul promised that “he which hath begun a good work in you will perform it” (Philippians 1:6). What good work do you hope He finishes in you?",
 },
}

# Outline days: (day, era, title, one-line summary, story, quote refs, read refs, jtc)
OUT = [
 (2, "premortal", "Here Am I, Send Me", "In the Council in Heaven, the Father asked, “Whom shall I send?” Jesus answered, “Here am I, send me,” and gave the glory to the Father.", ("The Council in Heaven", ref("Abraham", 3, "22-28")), ["Abraham 3:27", "Moses 4:2", "Gospel Principles, ch. 3"], [ref("Abraham", 3, "22-28"), ref("Moses", 4, "1-4")], jtc(2, "Preexistence and Foreordination of the Christ")),
 (3, "premortal", "We Chose Him", "Satan sought to destroy our agency. We chose to follow Jesus Christ, and that choice is why we are here.", ("A young woman keeps a commitment and gives up a state competition (President Russell M. Nelson, Apr. 2017)", {"ref": "Nelson, “Drawing the Power of Jesus Christ into Our Lives”", "url": f"{B}/study/general-conference/2017/04/drawing-the-power-of-jesus-christ-into-our-lives?lang=eng"}), ["Revelation 12:11", "Moses 4:3", "Gospel Principles, ch. 3"], [ref("Revelation", 12, "7-11"), ref("Moses", 4, "1-4")], jtc(2, "Preexistence and Foreordination of the Christ")),
 (4, "creation", "Jehovah, the Creator", "Under the Father’s direction, Jesus Christ created this earth and “worlds without number.”", ("Moses sees the earth and its people", ref("Moses", 1, "27-39")), ["John 1:3", "Moses 1:33, 39", "Nelson, Apr. 2017: “Long before His mortal birth, Jesus was the great Jehovah”"], [ref("John", 1, "1-3"), ref("Moses", 1, "27-39")], jtc(4, "The Antemortal Godship of Christ")),
 (5, "adam", "The Fall and the Promise", "Adam and Eve’s choice opened the way for us to be born. From the start, God promised a Redeemer.", ("Adam and Eve rejoice in the plan", ref("Moses", 5, "9-12")), ["2 Nephi 2:25–26", "Moses 5:10–11"], [ref("2 Nephi", 2, "22-27"), ref("Moses", 5, "9-12")], jtc(3, "The Need of a Redeemer")),
 (6, "adam", "In Similitude of the Only Begotten", "Adam offered sacrifices before he knew why. An angel taught him that they pointed to Jesus Christ.", ("“I know not, save the Lord commanded me”", ref("Moses", 5, "4-8")), ["Moses 5:6–8"], [ref("Moses", 5, "4-8")], jtc(3, "The Need of a Redeemer")),
 (7, "enoch", "Zion and the Lamb", "Enoch saw the day of the Son of Man and “the Lamb is slain from the foundation of the world.”", ("Enoch sees the Savior’s coming and the return of Zion", ref("Moses", 7, "47, 62-65")), ["Moses 7:47", "Moses 7:62"], [ref("Moses", 7, "18-21"), ref("Moses", 7, "47-67")], jtc(42, "Jesus the Christ to Return (note on Enoch)")),
 (8, "noah", "A Covenant Remembered", "Noah preached faith, repentance and baptism “in the name of Jesus Christ.” God set His bow in the cloud as a token of His covenant.", ("Noah builds the ark and preaches", ref("Moses", 8, "19-30")), ["Moses 8:24", "Genesis 9:13, 16"], [ref("Moses", 8, "19-30"), ref("Genesis", 9, "8-17")], None),
 (9, "jaredite", "The Brother of Jared Sees the Lord", "Long before Bethlehem, the premortal Christ showed Himself: “Behold, I am Jesus Christ.”", ("The stones and the finger of the Lord", ref("Ether", 3, "1-16")), ["Ether 3:14", "Ether 3:16"], [ref("Ether", 3, "1-16")], jtc(2, "Preexistence and Foreordination of the Christ")),
 (10, "abraham", "God Will Provide Himself a Lamb", "Abraham’s willingness to offer Isaac was “a similitude of God and his Only Begotten Son.”", ("Abraham and Isaac on the mountain", ref("Genesis", 22, "1-14")), ["Genesis 22:8", "Jacob 4:5"], [ref("Genesis", 22, "1-14"), ref("Jacob", 4, "5")], None),
 (11, "abraham", "The Rejected One Who Saves", "Joseph was sold by his brothers and later saved their lives, a pattern of the Savior.", ("Joseph forgives his brothers", ref("Genesis", 45, "1-15")), ["Genesis 45:5, 7", "Genesis 50:20"], [ref("Genesis", 45, "1-15"), ref("Genesis", 50, "15-21")], None),
 (12, "moses", "I Am, and the Passover Lamb", "Jehovah spoke to Moses from the burning bush. The Passover lamb pointed to “Christ our passover.”", ("The first Passover", ref("Exodus", 12, "1-13")), ["Exodus 3:14", "John 8:58", "1 Corinthians 5:7"], [ref("Exodus", 3, "1-14"), ref("Exodus", 12, "1-13")], jtc(4, "The Antemortal Godship of Christ")),
 (13, "moses", "Look and Live", "Those who looked at the brass serpent lived. Those who look to Christ with faith can live forever.", ("The brass serpent", ref("Numbers", 21, "4-9")), ["Helaman 8:14–15", "John 3:14–15"], [ref("Numbers", 21, "4-9"), ref("Helaman", 8, "13-15")], None),
 (14, "moses", "Every Whit Pointing to Him", "The law of Moses was a teacher. Every part of it pointed to “that great and last sacrifice.”", ("Nephi: “We talk of Christ”", ref("2 Nephi", 25, "23-26")), ["Alma 34:14", "2 Nephi 25:26"], [ref("2 Nephi", 25, "23-29"), ref("Alma", 34, "9-16")], jtc(5, "Earthly Advent of the Christ Predicted")),
 (15, "moses", "His Name Shall Be Called Wonderful", "Isaiah saw the child who would be born and the Savior who would bear our griefs.", ("Isaiah’s witness of the Messiah", ref("Isaiah", 53, "1-12")), ["Isaiah 9:6", "Isaiah 53:4–5"], [ref("Isaiah", 9, "6-7"), ref("Isaiah", 53, "1-12")], jtc(5, "Earthly Advent of the Christ Predicted")),
 (16, "nephite", "The Condescension of God", "Nephi saw Mary in Nazareth holding “the Lamb of God,” and learned the meaning of the tree: the love of God.", ("Nephi’s vision", ref("1 Nephi", 11, "13-22")), ["1 Nephi 11:16–17", "1 Nephi 11:21–22"], [ref("1 Nephi", 11, "1-33")], None),
 (17, "nephite", "God Himself Shall Come Down", "Abinadi gave his life testifying that God Himself would come and redeem His people.", ("Abinadi before King Noah", ref("Mosiah", 15, "1-12")), ["Mosiah 15:1", "Mosiah 16:8"], [ref("Mosiah", 15, "1-12"), ref("Mosiah", 16, "6-9")], None),
 (18, "nephite", "His Name Shall Be Jesus Christ", "An angel told King Benjamin the Savior’s name and His mother’s name, more than a century before His birth.", ("King Benjamin’s tower", ref("Mosiah", 3, "1-11")), ["Mosiah 3:5, 8", "Mosiah 3:17"], [ref("Mosiah", 3, "1-17")], None),
 (19, "nephite", "Samuel on the Wall", "Samuel foretold a day, a night and a day with no darkness, and a new star.", ("Samuel the Lamanite", ref("Helaman", 14, "1-8")), ["Helaman 14:2–5"], [ref("Helaman", 14, "1-13")], None),
 (20, "meridian", "A Voice to Prepare the Way", "Gabriel told Zacharias that his son John would “go before the face of the Lord to prepare his ways.”", ("Zacharias in the temple", ref("Luke", 1, "5-25")), ["Luke 1:13", "Luke 1:76"], [ref("Luke", 1, "5-25"), ref("Luke", 1, "57-80")], jtc(7, "Gabriel’s Annunciation of John and of Jesus")),
 (21, "meridian", "Be It unto Me", "Mary, a young woman in Nazareth, answered God’s call with trust: “Be it unto me according to thy word.”", ("The Annunciation", ref("Luke", 1, "26-38")), ["Luke 1:37–38", "Alma 7:10"], [ref("Luke", 1, "26-56")], jtc(7, "Gabriel’s Annunciation of John and of Jesus")),
 (22, "meridian", "Joseph’s Quiet Faith", "Joseph trusted an angel’s message and protected Mary and the child: “Thou shalt call his name Jesus.”", ("Joseph’s dream", ref("Matthew", 1, "18-25")), ["Matthew 1:21", "Matthew 1:24"], [ref("Matthew", 1, "18-25")], jtc(7, "Gabriel’s Annunciation of John and of Jesus")),
 (23, "meridian", "On the Morrow Come I", "Mary and Joseph traveled to Bethlehem. In the Americas, Nephi prayed all day, and the Lord answered.", ("The road to Bethlehem and Nephi’s prayer", ref("3 Nephi", 1, "4-14")), ["3 Nephi 1:13", "Luke 2:4–5"], [ref("Luke", 2, "1-5"), ref("3 Nephi", 1, "4-14")], jtc(8, "The Babe of Bethlehem")),
 (25, "meridian", "About My Father’s Business", "Simeon held the baby. The boy Jesus taught in the temple. At His baptism the Father said, “This is my beloved Son.”", ("The boy Jesus in the temple", ref("Luke", 2, "40-52")), ["Luke 2:49", "Luke 2:52", "Matthew 3:17"], [ref("Luke", 2, "25-52"), ref("Matthew", 3, "13-17")], jtc(9, "The Boy of Nazareth")),
 (26, "meridian", "He Went About Doing Good", "He healed, taught and lifted people one at a time.", ("The man at the pool of Bethesda", ref("John", 5, "1-9")), ["Acts 10:38", "Matthew 11:28–30", "Luke 4:18"], [ref("John", 5, "1-9"), ref("Luke", 4, "16-21")], jtc(12, "Early Incidents in Our Lord’s Public Ministry")),
 (27, "meridian", "Gethsemane and Calvary", "He suffered for our sins, pains and sicknesses, and He gave His life.", ("“Not my will, but thine, be done”", ref("Luke", 22, "39-46")), ["D&C 19:16–19", "Alma 7:11–12", "Luke 23:34"], [ref("Luke", 22, "39-46"), ref("D&C", 19, "16-19"), ref("Alma", 7, "11-13")], jtc(33, "The Last Supper and the Betrayal")),
 (28, "meridian", "He Is Risen", "He rose the third day, ministered among the dead and the living, and came to the Nephites, letting them come “one by one.”", ("The Savior in the land Bountiful", ref("3 Nephi", 11, "8-17")), ["Luke 24:6", "3 Nephi 11:10–11", "3 Nephi 11:15"], [ref("Luke", 24, "1-12"), ref("3 Nephi", 11, "1-17")], jtc(37, "The Resurrection and the Ascension")),
 (29, "fulness", "That He Lives!", "He and the Father appeared to Joseph Smith. Today He leads His restored Church through living prophets and is hastening His work.", ("The First Vision", ref("Joseph Smith—History", 1, "14-17")), ["Joseph Smith—History 1:17", "D&C 76:22–23", "D&C 110:4"], [ref("Joseph Smith—History", 1, "14-20"), ref("D&C", 110, "1-4")], jtc(41, "Personal Manifestations of God the Eternal Father and of His Son Jesus Christ in Modern Times")),
 (30, "future", "This Same Jesus Shall Come", "Angels promised He would come again “in like manner.” He will come in glory to reign.", ("The Ascension from the Mount of Olives", ref("Acts", 1, "9-11")), ["Acts 1:11", "D&C 45:44", "Nelson, Oct. 2024: “The Lord Jesus Christ Will Come Again”"], [ref("Acts", 1, "9-11"), ref("D&C", 45, "44-59")], jtc(42, "Jesus the Christ to Return")),
]

picks = {p["day"]: p for p in json.load(open(f"{ROOT}/research/image-picks.json"))}
def image(d):
    p = picks[d]
    artist = ""
    if ", by " in p["credit"]:
        artist = p["credit"].split(", by ", 1)[1].split(";")[0].split(" (")[0].strip()
    return {"src": f"img/day{d:02d}.jpg", "thumb": f"img/day{d:02d}-sm.jpg", "w": p["w"], "h": p["h"],
            "title": p["title"].split(" (")[0], "artist": artist, "page": p["page"] + "?lang=eng", "ipCode": p["ipCode"]}

def tense(d):
    return "did" if d <= 28 else ("does" if d == 29 else "will")

days = []
era_of = {1: "premortal", 24: "meridian", 31: "millennium"}
for d in range(1, 32):
    if d in FULL:
        x = dict(FULL[d]); x.update(day=d, era=era_of[d], status="full")
    else:
        o = next(o for o in OUT if o[0] == d)
        _, era, title, summary, (story, src), qrefs, read, j = o
        x = dict(day=d, era=era, status="outline", title=title, summary=summary,
                 story={"title": story, "source": src}, quoteRefs=qrefs, read=read, jtc=j)
    x["date"] = f"Dec {d}"; x["tense"] = tense(d); x["image"] = image(d)
    days.append(x)

meta = {
  "appName": "Author and Finisher",
  "tagline": "What Jesus Christ has done, is doing, and will do for you, one day at a time from December 1 to December 31.",
  "thesis": {"text": "His life, which is central to all human history, neither began in Bethlehem nor concluded on Calvary.", "cite": "“The Living Christ: The Testimony of the Apostles”", "url": LIVING_CHRIST},
  "frame": {"text": "Looking unto Jesus the author and finisher of our faith", "cite": "Hebrews 12:2", "url": ref("Hebrews", 12, "2")["url"]},
  "plan": {"text": "The plan of salvation, which is older than the earth, has been revealed and taught in every dispensation beginning with Adam and is the same in every age of the world.", "cite": "Bible Dictionary, “Dispensations”", "url": f"{B}/study/scriptures/bd/dispensations?lang=eng"},
  "youAreHereAfterDay": 29,
  "mockup": True,
}
json.dump({"meta": meta, "eras": ERAS, "days": days}, open(f"{ROOT}/app/days.json", "w"), indent=1, ensure_ascii=False)
print("wrote", len(days), "days")
