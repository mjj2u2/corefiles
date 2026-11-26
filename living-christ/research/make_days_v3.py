#!/usr/bin/env python3
"""Scaffold v3 (strict timeline; His acts, emotions, character): writes app/days.json.
After the first run, app/days.json is the source of truth: edit it directly.
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = "https://www.churchofjesuschrist.org"
BOOKS = {"Genesis": "ot/gen", "Exodus": "ot/ex", "Numbers": "ot/num", "1 Samuel": "ot/1-sam", "1 Kings": "ot/1-kgs",
    "2 Kings": "ot/2-kgs", "Job": "ot/job", "Psalms": "ot/ps", "Isaiah": "ot/isa", "Micah": "ot/micah",
    "Matthew": "nt/matt", "Mark": "nt/mark", "Luke": "nt/luke", "John": "nt/john", "Acts": "nt/acts",
    "1 Corinthians": "nt/1-cor", "Philippians": "nt/philip", "Hebrews": "nt/heb", "1 Peter": "nt/1-pet", "Revelation": "nt/rev",
    "1 Nephi": "bofm/1-ne", "Jacob": "bofm/jacob", "Mosiah": "bofm/mosiah", "Alma": "bofm/alma", "Helaman": "bofm/hel",
    "3 Nephi": "bofm/3-ne", "Ether": "bofm/ether", "D&C": "dc-testament/dc", "Moses": "pgp/moses", "Abraham": "pgp/abr",
    "Joseph Smith—History": "pgp/js-h", "Articles of Faith": "pgp/a-of-f"}
def R(s):
    book, cv = s.rsplit(" ", 1); ch, _, v = cv.partition(":")
    url = f"{B}/study/scriptures/{BOOKS[book]}/{ch}?lang=eng"; label = f"{book} {ch}"
    if v:
        a = v.split(",")[0].split("-")[0]; z = v.split(",")[-1].split("-")[-1]
        url += f"&id=p{a}-p{z}#p{a}"; label += ":" + v.replace("-", "–").replace(",", ", ")
    return {"ref": label, "url": url}
TITLES = {}
for line in open(os.path.join(ROOT, "research/jtc-sections.txt")):
    n, rest = line.split(":", 1); TITLES[int(n[2:])] = rest.strip().split("|")[0]
def jtc(*cs): return [{"chapter": c, "title": TITLES[c], "url": f"{B}/study/manual/jesus-the-christ/chapter-{c}?lang=eng"} for c in cs]
def Q(text, cite, url, path, ids, plain): return {"text": text, "cite": cite, "url": url, "verify": {"path": path, "ids": ids}, "plain": plain}
JTC_URL = lambda c: f"{B}/study/manual/jesus-the-christ/chapter-{c}?lang=eng"
LIVING_CHRIST = f"{B}/study/scriptures/the-living-christ-the-testimony-of-the-apostles/the-living-christ-the-testimony-of-the-apostles?lang=eng"
CHRISTENSEN = f"{B}/study/broadcasts/first-presidency-christmas-devotional/2016/12/the-fulness-of-the-story-of-christmas?lang=eng"

ERAS = [
 {"id": "premortal", "name": "Before the World", "days": "1–2"},
 {"id": "creation", "name": "The Creation", "days": "3"},
 {"id": "patriarchs", "name": "Adam to Joseph", "days": "4–11"},
 {"id": "moses", "name": "Moses and Israel", "days": "12–15"},
 {"id": "prophets", "name": "Prophets and Kings", "days": "16–20"},
 {"id": "nephites", "name": "In the Americas", "days": "21–23"},
 {"id": "birth", "name": "His Birth", "days": "24"},
 {"id": "life", "name": "His Life, Death and Resurrection", "days": "25–28"},
 {"id": "today", "name": "Today", "days": "29"},
 {"id": "future", "name": "His Return", "days": "30–31"},
]
# Emotion families (color-coded in the UI)
FAM = {"love": "Love", "joy": "Joy", "sorrow": "Sorrow", "compassion": "Compassion", "patience": "Patience", "strength": "Faithfulness", "humility": "Humility"}

# ---------- outline days: (era, title, emotion word, family, act, shows, refs, jtc, image id) ----------
O = {
 2: ("premortal", "The Heavens Wept", "Heartbreak", "sorrow",
     "When Lucifer rebelled and “sought to destroy the agency of man,” he was cast out by the power of the Only Begotten, and “the heavens wept over him.”",
     "Jesus protects your freedom to choose, and heaven grieves for every child who walks away.", ["Moses 4:3-4", "D&C 76:25-26"], (2,), "31ab23f8042d48c2ae173a7126de4a7a35cf5604"),
 3: ("creation", "Made to Gladden the Heart", "Joy", "joy",
     "Under His Father’s direction, Jesus created the earth. He says its good things were made “both to please the eye and to gladden the heart.” When it was made, “all the sons of God shouted for joy.”",
     "He didn’t just make a world that works. He made a beautiful one, because He wanted you to be happy.", ["D&C 59:16-20", "Job 38:4-7"], (4,), "46fd540222aac74955ea881c576811ec39be413e"),
 4: ("patriarchs", "Where Art Thou?", "Tenderness", "compassion",
     "After Adam and Eve ate the fruit, they hid. The Lord came looking: “Where art thou?” Then He made them “coats of skins, and clothed them.”",
     "When you mess up, He doesn’t walk away. He comes looking for you, and He takes care of you.", ["Genesis 3:8-9", "Genesis 3:21"], (3, 4), "1623179e38c588b97de4c6ea9c77c156ec962db2"),
 5: ("patriarchs", "Walk with Me", "Friendship", "love",
     "Enoch felt like a nobody: “but a lad, and all the people hate me; for I am slow of speech.” The Lord answered, “Open thy mouth, and it shall be filled,” and invited him, “walk with me.”",
     "He sees what you can become, not just what you are now, and He wants to walk beside you.", ["Moses 6:31-34"], (4,), "46d0e9f3be2677f5d47c66ea3c32414e182fba2e"),
 6: ("patriarchs", "I Will Remember", "Faithfulness", "strength",
     "After the Flood, the Lord set His bow in the clouds and promised, “I will remember my covenant.”",
     "He keeps His promises. Every single one.", ["Genesis 9:12-16"], (4,), "ce9b865d0ed9ae9369122ac13944f07fc70c5c5f"),
 7: ("patriarchs", "Three Hours of Honest Love", "Honesty", "patience",
     "For “three hours” the Lord talked with the brother of Jared and corrected him for forgetting to pray. Then He said, “I will forgive thee.”",
     "He loves you enough to tell you the truth, and He is quick to forgive.", ["Ether 2:14-15"], (4,), "22ee1e7133c2010c702e4a99fb7fc6b4144d3d03"),
 8: ("patriarchs", "Arise, Why Hast Thou Fallen?", "Delight", "joy",
     "The Lord “touched the stones one by one” to give the Jaredites light. When the brother of Jared fell in fear, the Lord said, “Arise, why hast thou fallen?” and showed Himself to him.",
     "He delights in faith, and He wants to be close to you, not far away.", ["Ether 3:4-16"], (2, 4), "797198058b55a8ccb0670050cf133be765b96045"),
 9: ("patriarchs", "Abraham My Friend", "Friendship", "love",
     "The Lord called Abraham “my friend.” He told Abraham His plans, and patiently listened as Abraham pleaded for the people of Sodom, again and again.",
     "He is not too busy for your questions. He actually listens.", ["Genesis 18:17-33", "Isaiah 41:8"], (4,), "b46d1fddb7494fe2e063953bdca74271f38de4e8"),
 10: ("patriarchs", "The Lord Will Provide", "Mercy", "compassion",
     "On the mountain, Isaac asked, “Where is the lamb?” Abraham said, “God will provide himself a lamb.” The Lord provided a ram, and Abraham named the place Jehovah-jireh.",
     "He provides what you need, and this story points to the day He would give Himself.", ["Genesis 22:1-14", "Jacob 4:5"], (3, 4), "ccabdc313a837a9e0537b157912f31eb67cb17b8"),
 11: ("patriarchs", "The Lord Was with Joseph", "Loyalty", "strength",
     "Sold by his brothers and thrown in prison, Joseph was not alone: “The Lord was with Joseph, and shewed him mercy.”",
     "Even when people let you down, He stays.", ["Genesis 39:2", "Genesis 39:21-23"], (4,), "02de834bf2695fb3906a8b7bbb4afbb7ab728975"),
 12: ("moses", "I Know Their Sorrows", "Empathy", "compassion",
     "From the burning bush He told Moses, “I have surely seen the affliction of my people … for I know their sorrows; And I am come down to deliver them.”",
     "He sees what you are going through, He feels it, and He comes to help.", ["Exodus 3:7-8"], (4,), "f68211f6a9f35efe937d728689f5b45464ba5268"),
 13: ("moses", "On Eagles’ Wings", "Protection", "strength",
     "He led Israel out of Egypt and through the Red Sea. Later He reminded them, “I bare you on eagles’ wings, and brought you unto myself.”",
     "He carries you when you can’t carry yourself.", ["Exodus 19:4"], (4,), "5e9264f55bca3e727fa7b0aedf81b39defaab4cb"),
 14: ("moses", "Merciful and Gracious", "Patience", "patience",
     "He “spake unto Moses face to face, as a man speaketh unto his friend,” and described Himself: “merciful and gracious, longsuffering, and abundant in goodness and truth.”",
     "This is how Jesus describes Himself. Patient. Kind. True.", ["Exodus 33:11", "Exodus 34:5-7"], (4,), "1717b4abbd9b0264497cd9a7e8b1446193e75f69"),
 15: ("moses", "In All Their Affliction", "Suffering with us", "sorrow",
     "Through the long wilderness years, Isaiah wrote, “In all their affliction he was afflicted … in his love and in his pity he redeemed them; and he bare them, and carried them.”",
     "When you hurt, He hurts with you.", ["Isaiah 63:7-9", "Numbers 21:4-9"], (4,), "e4d489d9f0d13fb89fe43727792594f46751a33f"),
 16: ("prophets", "Speak, Lord", "Patience", "patience",
     "The Lord called the boy Samuel in the night. Samuel didn’t recognize His voice, so the Lord called again, and again, until Samuel answered, “Speak; for thy servant heareth.”",
     "He speaks to young people, and He is patient while you learn to recognize His voice.", ["1 Samuel 3:1-10"], (4,), "0fa1384951cc0f3e3e2a02bd43f25c4f2c2f86bc"),
 17: ("prophets", "The Lord Looketh on the Heart", "Understanding", "love",
     "Samuel expected a tall, impressive king. The Lord chose David, the youngest, out with the sheep: “man looketh on the outward appearance, but the Lord looketh on the heart.”",
     "He doesn’t judge you by looks, likes or size. He sees who you really are.", ["1 Samuel 16:6-13"], (4,), "91a96141d4471eac93f6d58e7d6db42cd6fd4192"),
 18: ("prophets", "A Still Small Voice", "Gentleness", "patience",
     "Exhausted and ready to give up, Elijah said, “It is enough.” An angel of the Lord fed him and let him sleep. Then the Lord came to him, not in wind or fire, but in “a still small voice.”",
     "When you are worn out, He is gentle with you. He starts with rest and food, not a lecture.", ["1 Kings 19:4-12"], (4,), "16ff5679f7d89bd0306573a5bfb98e674d60bc9a"),
 19: ("prophets", "I Have Seen Thy Tears", "Compassion", "compassion",
     "King Hezekiah was dying, and he “wept sore.” The Lord sent Isaiah back: “I have heard thy prayer, I have seen thy tears: behold, I will heal thee.”",
     "Your tears are not invisible to Him.", ["2 Kings 20:1-6"], (4,), "75578c17fc349ebe9ac379f6a55792d377e7867a"),
 20: ("prophets", "Graven upon My Hands", "Devotion", "love",
     "Through Isaiah He asked: can a mother forget her baby? “Yea, they may forget, yet will I not forget thee. Behold, I have graven thee upon the palms of my hands.”",
     "You are never forgotten. Not for a moment.", ["Isaiah 49:13-16", "1 Nephi 21:15-16"], (4, 5), "1b152f4348afa3a45c74b20ba89b4d3ee1e56871"),
 21: ("nephites", "The Lord of the Vineyard Wept", "Grief", "sorrow",
     "In Zenos’s allegory, the Lord of the vineyard, who represents Jesus Christ, works and works on His trees. When they go bad, He weeps: “What could I have done more for my vineyard?”",
     "He never stops working for you, and it breaks His heart when anyone is lost.", ["Jacob 5:41", "Jacob 5:47"], (4, 5), "c8c5431a1d97ed0dc3c07e285f29639552886ab5"),
 22: ("nephites", "I Will Ease Your Burdens", "Strength", "strength",
     "Alma’s people were forced into hard labor. The Lord told them, “Lift up your heads and be of good comfort,” and promised, “I will also ease the burdens which are put upon your shoulders.”",
     "He doesn’t always take the hard thing away, but He makes you strong enough to carry it.", ["Mosiah 24:13-15"], (4, 5), "dcb81af2e255165162761729ffd983d88d6d0f14"),
 23: ("nephites", "Be of Good Cheer", "Comfort", "compassion",
     "Believers in the Americas faced death if the sign didn’t come. Nephi prayed all day, and the Lord answered: “Lift up your head and be of good cheer … on the morrow come I into the world.”",
     "He shows up right on time, and He keeps His word.", ["3 Nephi 1:4-14"], (6, 8), "c042e44cdeff60ed608b5183102c6727e5acd907"),
 25: ("life", "Moved with Compassion", "Compassion", "compassion",
     "A leper begged Him for help, and Jesus, “moved with compassion, put forth his hand, and touched him.” When His disciples sent children away, He was “much displeased,” then “took them up in his arms.”",
     "He touches the people others avoid, and He always has time for the little ones.", ["Mark 1:40-42", "Mark 10:13-16", "Luke 7:11-15"], (9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27), "224a22b78a5e684a27207bbf29e60862dd2e55c3"),
 27: ("life", "Not My Will, but Thine", "Anguish", "sorrow",
     "In Gethsemane He “began to be sore amazed, and to be very heavy.” On the cross He prayed, “Father, forgive them,” and made sure His mother would be cared for.",
     "Even at His darkest moment, He was thinking of others.", ["Mark 14:32-36", "Luke 23:34", "John 19:25-27", "D&C 19:16-19"], (32, 33, 34, 35), "e32f5821c733134b9c72a16e0ef6617ace5d9d6f"),
 28: ("life", "He Called Her by Name", "Joy", "joy",
     "Mary was crying at the empty tomb. The risen Lord said one word: “Mary.” Later, in the Americas, He blessed the children and said, “Now behold, my joy is full.”",
     "He knows your name, and being with you brings Him joy.", ["John 20:11-18", "3 Nephi 17:20-24"], (36, 37, 38, 39), "1728928e6402e18fd73be37299150df7bf8895a6"),
 29: ("today", "I Am in Your Midst", "Nearness", "love",
     "He and the Father appeared to Joseph Smith, and He still leads His Church today. To the Saints He said, “be of good cheer, little children; for I am in your midst, and I have not forsaken you.”",
     "He is not just in the past. He is here, now, with you.", ["Joseph Smith—History 1:15-17", "D&C 61:36", "D&C 110:5"], (1, 40, 41), "fe5db8da0174bc36aff99e6ae7b55e337d9eb965"),
 30: ("future", "His Loving Kindness", "Majesty", "joy",
     "He will come again in glory. On that day, the redeemed “shall mention the loving kindness of their Lord … In all their afflictions he was afflicted.”",
     "The King who returns in power is the same Friend who carried you all along.", ["D&C 133:46-53", "Acts 1:9-11"], (32, 42), "a824e2d796036346a7d663cf48aef69807c05400"),
}

FULL = {}
FULL[1] = {"era": "premortal", "title": "Here Am I, Send Me", "emotion": {"word": "Willing love", "family": "love"},
 "act": "Before the world was made, Heavenly Father presented His plan. We would need a Savior. The Father asked, “Whom shall I send?” Jesus answered, “Here am I, send me.” He didn’t ask for credit. He said, “Father, thy will be done, and the glory be thine forever.” He said yes to coming to earth to save us. That was love: for His Father, and for you.",
 "shows": "Jesus doesn’t need to be the center of attention. From the very beginning, He was humble, willing and all in for us. Talmage calls it “the humble offer of Jesus the Firstborn.”",
 "quotes": [
  Q("And the Lord said: Whom shall I send? And one answered like unto the Son of Man: Here am I, send me.", "Abraham 3:27", R("Abraham 3:27")["url"], "/study/scriptures/pgp/abr/3", "27", "The Father asked who would go, and Jesus said, “I’ll go.”".replace("“", "").replace("”", "")),
  Q("But, behold, my Beloved Son, which was my Beloved and Chosen from the beginning, said unto me—Father, thy will be done, and the glory be thine forever.", "Moses 4:2", R("Moses 4:2")["url"], "/study/scriptures/pgp/moses/4", "2", "Jesus wanted what His Father wanted, and He gave all the glory to Him."),
  Q("the humble offer of Jesus the Firstborn—to assume mortality and live among men as their Exemplar and Teacher, observing the sanctity of man’s agency but teaching men to use aright that divine heritage—was accepted.", "James E. Talmage, Jesus the Christ, chapter 2", JTC_URL(2), "/study/manual/jesus-the-christ/chapter-2", "p6", "Jesus humbly offered to come to earth, to be our example and teacher, and to respect our freedom to choose."),
 ],
 "read": [R("Abraham 3:22-28"), R("Moses 4:1-4"), R("D&C 93:21-23")], "jtc": jtc(2),
 "forYou": "Ever done a group project where one person wanted all the credit? Jesus is the opposite. He took on the hardest job in history and gave all the glory to His Father. That’s who is on your side.",
 "ponder": "Jesus said “Here am I, send me” for you. Is there something He is asking you to say yes to right now?",
 "imageId": "56b4345093170ea2387277704313f13bc93f6f6f"}
FULL[24] = {"era": "birth", "title": "Unto You Is Born a Saviour", "emotion": {"word": "Humility", "family": "humility"},
 "act": "Tonight we remember the night Jesus was born. The same Jesus who created the earth came as a tiny baby in Bethlehem. There was no room at the inn, so His first bed was a manger, a feeding box for animals. Shepherds “came with haste” to see Him. Far away in the Americas, the night never got dark, and “a new star did appear.” He came right on time, just like He promised.",
 "shows": "The God of heaven and earth chose to arrive small, poor and quiet. He said He came “not to be ministered unto, but to minister.” He came to be with us.",
 "quotes": [
  Q("Fear not: for, behold, I bring you good tidings of great joy, which shall be to all people. For unto you is born this day in the city of David a Saviour, which is Christ the Lord.", "Luke 2:10–11", R("Luke 2:10-11")["url"], "/study/scriptures/nt/luke/2", "10-11", "Don’t be afraid. This is good news for everyone: your Savior was born today."),
  Q("Tidings of such import had never before been delivered by angel or received by man—good tidings of great joy, given to but few and those among the humblest of earth, but destined to spread to all people.", "James E. Talmage, Jesus the Christ, chapter 8", JTC_URL(8), "/study/manual/jesus-the-christ/chapter-8", "p7", "No angel had ever brought news this big. It went first to ordinary shepherds, but it was meant for the whole world."),
  Q("God’s Firstborn Son in the spirit became His Only Begotten Son in the flesh. This child, born in the humblest of circumstances, would carry on His shoulders the salvation of God’s eternal family!", "Elder Craig C. Christensen, “The Fulness of the Story of Christmas,” First Presidency Christmas Devotional, 2016", CHRISTENSEN, "/study/broadcasts/first-presidency-christmas-devotional/2016/12/the-fulness-of-the-story-of-christmas", "p10", "The Son of God came as a baby, and that baby would carry the salvation of God’s whole family."),
 ],
 "read": [R("Luke 2:1-20"), R("3 Nephi 1:12-21"), R("Mark 10:45"), R("Isaiah 9:6")], "jtc": jtc(5, 6, 7, 8),
 "forYou": "Christmas Eve gets loud: wrapping, travel, family, your phone going off. The shepherds “came with haste.” Tonight, take five quiet minutes to come to Him too. Read Luke 2, or just sit by the tree and think about who was born.",
 "ponder": "The Creator of the world chose to be born in a stable. What does that tell you about what He values?",
 "imageId": "35a6461ba57a4148ca7dc223b09daadd5f233a1b"}
FULL[26] = {"era": "life", "title": "Jesus Wept", "emotion": {"word": "Tears and joy", "family": "sorrow"},
 "act": "Jesus felt things deeply. When His friend Lazarus died, He saw Mary crying, and He “groaned in the spirit, and was troubled.” Then “Jesus wept,” and people said, “Behold how he loved him!” Minutes later He called, “Lazarus, come forth,” and His friend walked out of the tomb. Jesus wept over Jerusalem too. He “rejoiced in spirit” when humble people understood His Father. And when people turned the temple into a market, He drove them out, because He would not let His Father’s house be disrespected.",
 "shows": "Jesus is not cold or distant. He cries with us, He is glad with us, and He stands up for what is holy. Because He feels what we feel, He knows “how to succor his people.”",
 "quotes": [
  Q("Jesus wept. Then said the Jews, Behold how he loved him!", "John 11:35–36", R("John 11:35-36")["url"], "/study/scriptures/nt/john/11", "35-36", "Jesus cried, and everyone could see how much He loved His friend."),
  Q("The sight of the two women so overcome by grief, and of the people wailing with them, caused Jesus to sorrow, so that He groaned in spirit and was deeply troubled.", "James E. Talmage, Jesus the Christ, chapter 28", JTC_URL(28), "/study/manual/jesus-the-christ/chapter-28", "p12", "Seeing Mary and Martha so sad made Jesus sad too."),
  Q("In that hour Jesus rejoiced in spirit", "Luke 10:21", R("Luke 10:21")["url"], "/study/scriptures/nt/luke/10", "21", "Jesus was full of joy."),
 ],
 "read": [R("John 11:1-45"), R("Luke 19:41"), R("Luke 10:21"), R("John 2:13-17"), R("Alma 7:11-12")], "jtc": jtc(12, 26, 28, 29, 30, 31),
 "forYou": "Some people think being strong means never crying. Jesus cried. He cried with His friends, even though He knew He was about to make it right. So when you’re hurting, you don’t have to pretend you’re fine with Him.",
 "ponder": "Jesus wept with Mary even though He knew Lazarus would live again. What does that tell you about how He feels when you are sad?",
 "imageId": "1816dcc9d3d8091cfb9f350377188d538a46f571"}
FULL[31] = {"era": "future", "title": "It Is Done", "emotion": {"word": "Triumph and peace", "family": "joy"},
 "act": "After He comes again, Jesus will rule on the earth for a thousand years of peace, and Satan will be bound. Then everyone will be resurrected and stand before Him. When His work is completely done, He will hand the kingdom back to His Father, spotless. And as John saw, “God shall wipe away all tears from their eyes.” The One who started this work before the world was made is going to finish it.",
 "shows": "Jesus finishes what He starts. He never gives up on His work, and He never gives up on you.",
 "story": {"title": "“What Do I See?”", "source": {"ref": "Saints, vol. 1, chapter 14; Doctrine and Covenants 76", "url": f"{B}/study/history/saints-v1/14-visions-and-nightmares?lang=eng"},
   "text": "It’s February 16, 1832. Joseph Smith and Sidney Rigdon are working on a translation of the Bible in an upstairs room of a farmhouse in Hiram, Ohio. About twelve other men are in the room. Then a vision opens. They see Jesus Christ at the right hand of God, with angels worshipping Him. “What do I see?” Joseph asks, and he describes it. “I see the same,” Sidney says. They go back and forth like that for an hour. Their testimony: “That he lives!”"},
 "quotes": [
  Q("And God shall wipe away all tears from their eyes; and there shall be no more death, neither sorrow, nor crying, neither shall there be any more pain: for the former things are passed away. … It is done. I am Alpha and Omega, the beginning and the end.", "Revelation 21:4, 6", R("Revelation 21:4-6")["url"], "/study/scriptures/nt/rev/21", "4-6", "No more tears, death, sadness or pain. Jesus started everything, and He will finish it."),
  Q("When he shall deliver up the kingdom, and present it unto the Father, spotless, saying: I have overcome and have trodden the wine-press alone", "Doctrine and Covenants 76:107", R("D&C 76:107")["url"], "/study/scriptures/dc-testament/dc/76", "107", "When His work is done, Jesus will give the kingdom to His Father, perfect and clean, because He won the victory alone."),
  Q("So shall be brought to glorious consummation the mission of the Christ.", "James E. Talmage, Jesus the Christ, chapter 42", JTC_URL(42), "/study/manual/jesus-the-christ/chapter-42", "p32", "That is when Jesus’ mission will be complete, and it will be glorious."),
 ],
 "read": [R("Revelation 21:1-7"), R("D&C 76:19-24"), R("D&C 76:106-108"), R("Articles of Faith 1:10"), R("Philippians 1:6")], "jtc": jtc(42),
 "forYou": "Some things in life feel unfair or unfinished: a friendship that fell apart, someone you lost, a goal that didn’t happen. He has promised to make all things new. A Church magazine for youth says it plainly: “Many things we were deprived of in this life will be set right.”",
 "forYouSource": {"ref": "“What do we know about the Millennium?” For the Strength of Youth, Oct. 2026", "url": f"{B}/study/ftsoy/2026/10/what-do-we-know-about-the-millennium?lang=eng"},
 "ponder": "He was there at the very beginning, and He will be there at the very end. Paul promised that “he which hath begun a good work in you will perform it” (Philippians 1:6). What good work do you hope He finishes in you?",
 "imageId": "a5a8f8f08cbd31aa30b3abbebc0245f25fb5c72b"}

def tense(d): return "did" if d <= 28 else ("does" if d == 29 else "will")
days = []
for d in range(1, 32):
    if d in FULL:
        x = dict(FULL[d]); x["status"] = "full"
    else:
        era, title, word, fam, act, shows, refs, chs, img = O[d]
        x = {"era": era, "status": "outline", "title": title, "emotion": {"word": word, "family": fam},
             "act": act, "shows": shows, "read": [R(r) for r in refs], "jtc": jtc(*chs), "imageId": img}
    x["day"] = d; x["date"] = f"Dec {d}"; x["tense"] = tense(d)
    days.append(x)
cov = sorted({c["chapter"] for x in days for c in x["jtc"]})
assert cov == list(range(1, 43)), [c for c in range(1, 43) if c not in cov]

meta = {"appName": "Author and Finisher",
 "headline": "The Heart of Jesus Christ",
 "tagline": "Thirty-one days in December to see what He has done, how He feels, and how much He loves you.",
 "thesis": {"text": "His life, which is central to all human history, neither began in Bethlehem nor concluded on Calvary.", "cite": "“The Living Christ: The Testimony of the Apostles”", "url": LIVING_CHRIST},
 "jehovah": {"text": "We affirm that Jesus Christ was and is Jehovah, the Eternal One.", "cite": "James E. Talmage, Jesus the Christ, chapter 4", "url": JTC_URL(4)},
 "succor": {"text": "that he may know according to the flesh how to succor his people according to their infirmities.", "cite": "Alma 7:12", "url": R("Alma 7:12")["url"]},
 "families": FAM, "birthDay": 24, "mockup": True}
json.dump({"meta": meta, "eras": ERAS, "days": days}, open(os.path.join(ROOT, "app/days.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(days), "days; JtC chapters covered:", len(cov))
