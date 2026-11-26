#!/usr/bin/env python3
"""Scaffold v2 (shadow + fulfillment): writes living-christ/app/days.json.
After this first run, app/days.json is the source of truth: edit it directly.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = "https://www.churchofjesuschrist.org"
BOOKS = {
    "Genesis": "ot/gen", "Exodus": "ot/ex", "Leviticus": "ot/lev", "Numbers": "ot/num", "1 Samuel": "ot/1-sam",
    "1 Kings": "ot/1-kgs", "2 Kings": "ot/2-kgs", "Psalms": "ot/ps", "Isaiah": "ot/isa", "Micah": "ot/micah",
    "Amos": "ot/amos", "Malachi": "ot/mal",
    "Matthew": "nt/matt", "Mark": "nt/mark", "Luke": "nt/luke", "John": "nt/john", "Acts": "nt/acts",
    "1 Corinthians": "nt/1-cor", "Philippians": "nt/philip", "Colossians": "nt/col", "Hebrews": "nt/heb",
    "1 Peter": "nt/1-pet", "Revelation": "nt/rev",
    "1 Nephi": "bofm/1-ne", "2 Nephi": "bofm/2-ne", "Jacob": "bofm/jacob", "Mosiah": "bofm/mosiah",
    "Alma": "bofm/alma", "Helaman": "bofm/hel", "3 Nephi": "bofm/3-ne", "Ether": "bofm/ether",
    "D&C": "dc-testament/dc", "Moses": "pgp/moses", "Abraham": "pgp/abr",
    "Joseph Smith—History": "pgp/js-h", "Articles of Faith": "pgp/a-of-f",
}
def ref(book, ch, verses=None):
    path = f"{B}/study/scriptures/{BOOKS[book]}/{ch}?lang=eng"
    label = f"{book} {ch}"
    if verses:
        v = str(verses); first = v.split(",")[0].split("-")[0]; last = v.split(",")[-1].split("-")[-1]
        path += f"&id=p{first}-p{last}#p{first}"
        label += ":" + v.replace("-", "–").replace(",", ", ")
    return {"ref": label, "url": path}
def R(s):
    """'John 17:1-5' -> ref dict (book names may contain spaces/digits)."""
    book, cv = s.rsplit(" ", 1)
    ch, _, vv = cv.partition(":")
    return ref(book, ch, vv or None)

JTC_TITLES = {}
for line in open(os.path.join(ROOT, "research/jtc-sections.txt")):
    n, rest = line.split(":", 1); JTC_TITLES[int(n[2:])] = rest.strip().split("|")[0]
def jtc(*chs):
    return [{"chapter": c, "title": JTC_TITLES[c], "url": f"{B}/study/manual/jesus-the-christ/chapter-{c}?lang=eng"} for c in chs]
CFM = lambda n, t: {"ref": f"Come, Follow Me 2026: {t}", "url": f"{B}/study/manual/come-follow-me-for-home-and-church-old-testament-2026/{n:02d}?lang=eng"}
GS_TYPES = {"ref": "Guide to the Scriptures, “Jesus Christ: Types or symbols of Christ”", "url": f"{B}/study/scriptures/gs/jesus-christ?lang=eng"}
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
    {"id": "moses", "name": "Dispensation of Moses", "when": "Out of Egypt"},
    {"id": "israel", "name": "Kings and Prophets of Israel", "when": "David, Elijah, Isaiah"},
    {"id": "foretold", "name": "Prophets Who Foretold Him", "when": "In the Old World and the Americas"},
    {"id": "meridian", "name": "Meridian of Time", "when": "His birth, death and Resurrection"},
    {"id": "fulness", "name": "Fulness of Times", "when": "The Restoration and today"},
    {"id": "future", "name": "His Second Coming", "when": "What is to come"},
    {"id": "millennium", "name": "Millennium and Eternity", "when": "His work finished"},
]

# ---------- Outline days (shadow + fulfillment) ----------
# day: (era, title, shadow_title, shadow_refs, fulfil_title, fulfil_refs, link, link_sources, jtc)
O = {
 2: ("premortal", "My Beloved Son", "In the Council in Heaven, Jesus said, “Here am I, send me,” and “Father, thy will be done.” The Father called Him “my Beloved Son … my Beloved and Chosen from the beginning.”", ["Abraham 3:22-27", "Moses 4:1-2"],
     "At His baptism the Father spoke again from heaven: “This is my beloved Son, in whom I am well pleased.”", ["Matthew 3:13-17"],
     "The Son who said “thy will be done” before the world was came to be baptized “to fulfil all righteousness,” and the Father named Him “beloved” in both places.", ["Moses 4:2", "Matthew 3:15-17"], (2, 10)),
 3: ("premortal", "We Chose Him", "Satan rebelled and “sought to destroy the agency of man.” There was war in heaven, and we chose to follow Jesus Christ.", ["Moses 4:3-4", "Revelation 12:7-11"],
     "After His baptism, the same adversary tempted Jesus in the wilderness. He answered every temptation with scripture: “Get thee hence, Satan.”", ["Matthew 4:1-11"],
     "The Savior who led the faithful in the premortal war defeated the tempter again in mortality, and He shows us how to win too.", ["Revelation 12:11", "Matthew 4:10"], (2, 10)),
 4: ("creation", "The Creator at a Wedding", "Under the Father’s direction, Jesus Christ created the earth and “worlds without number.”", ["Moses 1:33", "John 1:1-3"],
     "At a wedding in Cana, He turned water into wine, “the beginning of miracles.”", ["John 2:1-11"],
     "Talmage wrote that “all nature is miracle”: the Creator who makes grapes grow on the vine simply did it at once at Cana.", ["John 1:3", "John 2:11"], (4, 11)),
 5: ("adam", "Behold the Lamb", "An angel taught Adam that his sacrifices were “a similitude of the sacrifice of the Only Begotten of the Father.”", ["Moses 5:4-8"],
     "John the Baptist saw Jesus coming and cried, “Behold the Lamb of God, which taketh away the sin of the world.”", ["John 1:29-36"],
     "Every lamb Adam offered pointed to the Lamb John pointed to.", ["Moses 5:7", "John 1:29"], (3, 11)),
 6: ("adam", "Born Again", "God taught Adam that we must be “born again into the kingdom of heaven, of water, and of the Spirit.” Then Adam was baptized.", ["Moses 6:58-66"],
     "Jesus taught Nicodemus the same truth: “Except a man be born of water and of the Spirit, he cannot enter into the kingdom of God.”", ["John 3:1-17"],
     "The gospel Jesus taught Nicodemus is the same gospel taught to Adam, “the same in every age of the world.”", ["Moses 6:59", "John 3:5"], (3, 12)),
 7: ("enoch", "The God Who Weeps", "Enoch saw the God of heaven weep over His children, and asked, “How is it that thou canst weep?”", ["Moses 7:28-41"],
     "At the tomb of His friend Lazarus, “Jesus wept.” Then He called, “Lazarus, come forth.”", ["John 11:1-45"],
     "The God Enoch saw weeping came to earth and wept with Mary and Martha, and then He raised the dead.", ["Moses 7:28", "John 11:35"], (28,)),
 8: ("noah", "Peace, Be Still", "God remembered Noah in the ark and “made a wind to pass over the earth, and the waters assuaged.”", ["Genesis 8:1", "Moses 8:19-24"],
     "In a storm on the Sea of Galilee, Jesus “rebuked the wind, and said unto the sea, Peace, be still.”", ["Mark 4:35-41"],
     "The disciples asked, “What manner of man is this, that even the wind and the sea obey him?” He is the same Lord who calmed the Flood.", ["Mark 4:41"], (20,)),
 9: ("jaredite", "Exceeding Faith", "The Lord told the brother of Jared, “Never has man come before me with such exceeding faith as thou hast.”", ["Ether 3:6-16"],
     "Jesus marveled at a Roman centurion: “I have not found so great faith, no, not in Israel.” He healed a palsied man when He “saw their faith.”", ["Matthew 8:5-13", "Mark 2:1-12"],
     "The Lord who rewarded the brother of Jared’s faith was still looking for faith, and finding it in unexpected people.", ["Ether 3:9", "Matthew 8:10"], (14, 15, 18)),
 10: ("abraham", "God Will Provide a Lamb", "Abraham was asked to offer his son Isaac, “a similitude of God and his Only Begotten Son.” He said, “God will provide himself a lamb.”", ["Genesis 22:1-14", "Jacob 4:5"],
     "In the temple Jesus said, “Your father Abraham rejoiced to see my day … Before Abraham was, I am.”", ["John 8:56-58"],
     "Abraham looked forward to the Son of God. The Son of God, who existed before Abraham, stood in the temple and told them so.", ["Jacob 4:5", "John 8:56"], (25,)),
 11: ("abraham", "Rejected by His Own", "Joseph’s brothers hated him and sold him into Egypt, but God sent him there “to save your lives by a great deliverance.”", ["Genesis 37:3-4,26-28", "Genesis 45:4-8"],
     "In Nazareth, Jesus read Isaiah’s words about the Anointed One and said, “This day is this scripture fulfilled in your ears.” His own town rejected Him.", ["Luke 4:16-30"],
     "Come, Follow Me pairs these exact passages: “In many ways, Joseph was like Jesus Christ.”", ["Genesis 45:5-7", "Luke 4:18"], (13,)),
 12: ("moses", "The Lamb Without Blemish", "At the first Passover, each family sacrificed a lamb “without blemish” and put its blood on the doorposts so death would pass over them.", ["Exodus 12:1-13"],
     "At the Passover meal before His death, Jesus gave the sacrament: “This is my body … this is my blood.”", ["Matthew 26:17-30"],
     "Paul wrote, “Christ our passover is sacrificed for us.” The Guide to the Scriptures lists the Passover lamb as a type of Christ.", ["Exodus 12:5", "1 Corinthians 5:7"], (29, 30, 31, 33)),
 13: ("moses", "Bread from Heaven", "In the wilderness God fed Israel with manna and gave them water from a rock.", ["Exodus 16:14-15", "Exodus 17:6"],
     "Jesus fed five thousand and taught, “I am the bread of life.” To a Samaritan woman He offered “living water.”", ["John 6:31-35", "John 4:6-14"],
     "Jesus Himself made the link: “Moses gave you not that bread from heaven; but my Father giveth you the true bread from heaven.”", ["John 6:32", "John 4:14"], (13, 21, 22)),
 14: ("moses", "I Am He That Gave the Law", "On Mount Sinai, Jehovah gave Israel the law.", ["Exodus 19:16-20", "Exodus 20:1-17"],
     "On a mountain in Galilee, Jesus taught a higher law: “Ye have heard … but I say unto you.” He called and ordained Twelve Apostles.", ["Matthew 5:17-48"],
     "To the Nephites He said plainly, “I am he that gave the law … I have come to fulfil the law.”", ["3 Nephi 15:5", "Matthew 5:17"], (16, 17, 19)),
 15: ("moses", "Look and Live", "Moses lifted up a brass serpent, and everyone who looked at it lived.", ["Numbers 21:4-9"],
     "Jesus was lifted up on the cross: “And I, if I be lifted up from the earth, will draw all men unto me.”", ["John 19:16-30", "John 12:32"],
     "Jesus explained it Himself: “As Moses lifted up the serpent in the wilderness, even so must the Son of man be lifted up.”", ["John 3:14-15", "Helaman 8:14-15"], (34, 35)),
 16: ("israel", "The Good Shepherd", "David kept his father’s sheep and rescued a lamb from a lion and a bear. He wrote, “The Lord is my shepherd.”", ["1 Samuel 17:34-35", "Psalms 23:1-6"],
     "Jesus said, “I am the good shepherd: the good shepherd giveth his life for the sheep,” and told of the shepherd who leaves the ninety and nine to find one.", ["John 10:1-18", "Luke 15:3-7"],
     "The Lord David called his shepherd is the Good Shepherd who came to find every lost sheep.", ["Psalms 23:1", "John 10:11"], (24, 25, 26, 27)),
 17: ("israel", "Greater Than Elijah", "Elijah raised a widow’s son from the dead and was later taken up into heaven.", ["1 Kings 17:17-24", "2 Kings 2:11"],
     "Jesus raised a widow’s only son at Nain. On a high mountain He was transfigured, and Moses and Elijah appeared with Him.", ["Luke 7:11-16", "Matthew 17:1-5"],
     "Jesus Himself spoke of Elijah and the widow (Luke 4:25–26). On the mount, the Father said, “This is my beloved Son … hear ye him.”", ["Luke 4:25-26", "Matthew 17:5"], (18, 23)),
 18: ("israel", "He Hath Borne Our Griefs", "Isaiah saw that the Messiah would be “wounded for our transgressions” and that “with his stripes we are healed.”", ["Isaiah 53:1-12", "Mosiah 14:4-5"],
     "In Gethsemane, “being in an agony he prayed more earnestly: and his sweat was as it were great drops of blood.”", ["Luke 22:39-46", "D&C 19:16-19"],
     "King Benjamin also prophesied that “blood cometh from every pore”; the Savior confirmed it in modern revelation.", ["Mosiah 3:7", "D&C 19:18"], (33,)),
 19: ("foretold", "Knowest Thou the Condescension of God?", "Six hundred years before His birth, Nephi saw a virgin in Nazareth holding a child: “Behold the Lamb of God.” Isaiah had foretold that “a virgin shall conceive.”", ["1 Nephi 11:13-22", "Isaiah 7:14"],
     "Gabriel came to Mary in Nazareth: “Thou shalt conceive in thy womb, and bring forth a son, and shalt call his name Jesus.”", ["Luke 1:26-38"],
     "Nephi saw the very town and the very young woman Gabriel would visit.", ["1 Nephi 11:13", "Luke 1:26-27"], (5, 6, 7)),
 20: ("foretold", "Behold, I Send My Messenger", "Malachi prophesied, “Behold, I will send my messenger, and he shall prepare the way before me.”", ["Malachi 3:1"],
     "Zacharias and Elisabeth had a son. Zacharias wrote, “His name is John,” and prophesied that the child would “go before the face of the Lord to prepare his ways.”", ["Luke 1:57-80"],
     "Jesus later said of John: “This is he, of whom it is written, Behold, I send my messenger.”", ["Malachi 3:1", "Matthew 11:10"], (7,)),
 21: ("foretold", "God With Us", "Abinadi testified that “God himself shall come down among the children of men.” An angel told King Benjamin, “His mother shall be called Mary.”", ["Mosiah 15:1-9", "Mosiah 3:5-8"],
     "An angel told Joseph in a dream to take Mary as his wife: “They shall call his name Emmanuel, which being interpreted is, God with us.”", ["Matthew 1:18-25"],
     "What Abinadi and King Benjamin prophesied, Matthew records as fulfilled: God Himself came to be “with us.”", ["Mosiah 15:1", "Matthew 1:23"], (7,)),
 22: ("foretold", "Five Years More", "Samuel the Lamanite stood on the city wall and prophesied: “Five years more cometh, and behold, then cometh the Son of God,” with a day, a night and a day without darkness.", ["Helaman 14:1-8"],
     "Mary and Joseph traveled from Nazareth to Bethlehem, “the city of David,” as Micah had foretold.", ["Luke 2:1-5", "Micah 5:2"],
     "On both sides of the world, the time was drawing near, just as the prophets said.", ["Helaman 14:2", "Luke 2:4"], (8,)),
 23: ("foretold", "On the Morrow Come I", "Unbelievers set a day to kill all who believed Samuel. Nephi prayed all day, and the Lord answered: “On the morrow come I into the world.”", ["3 Nephi 1:4-14"],
     "In Bethlehem, “the days were accomplished that she should be delivered,” and there was no room for them in the inn.", ["Luke 2:6-7"],
     "The night before His birth, He comforted a praying prophet in the Americas while His mother sought shelter in Bethlehem.", ["3 Nephi 1:13", "Luke 2:6"], (8,)),
}
# Days 25-30 outline (single track)
S = {
 25: ("meridian", "He Is Risen", "He preached to the spirits in prison, then rose the third day and appeared to Mary Magdalene and His Apostles.", "The empty tomb", ["Luke 24:1-12", "John 20:11-18", "D&C 138:18-19"], (36, 37), "Christmas Day: “The story of Christmas is not fully told without the story of Easter” (Elder Craig C. Christensen)."),
 26: ("meridian", "Ye Shall Be Witnesses", "He ascended to heaven, sent the Holy Ghost at Pentecost, appeared to Stephen and to Saul, and directed His Apostles.", "The Ascension and the promise that He will return", ["Acts 1:8-11", "Acts 2:1-4", "Acts 9:3-6"], (37, 38), ""),
 27: ("meridian", "Other Sheep", "He came to the Nephites, invited them to feel the prints in His hands “one by one,” blessed their children and wept.", "Christ in the land Bountiful", ["3 Nephi 11:8-17", "3 Nephi 17:21-24"], (39,), ""),
 28: ("fulness", "Light After the Long Night", "After centuries of apostasy, the Father and the Son appeared to Joseph Smith in 1820 and opened the last dispensation.", "The First Vision", ["Amos 8:11-12", "Joseph Smith—History 1:14-20"], (40, 41), ""),
 29: ("fulness", "His Work Today", "He restored His priesthood and Church, appeared in the Kirtland Temple, and today leads His Church through living prophets as temples spread across the earth.", "Jesus Christ appears in the Kirtland Temple", ["D&C 110:1-10", "D&C 1:30"], (1, 41), "President Russell M. Nelson, Oct. 2024: “The Lord is indeed hastening His work.”"),
 30: ("future", "This Same Jesus Shall Come", "Angels promised He would return “in like manner.” He will come in power and great glory, and the wise will be ready like the five virgins.", "The Ascension promise", ["Acts 1:9-11", "Matthew 25:1-13", "D&C 45:44"], (32, 42), "President Russell M. Nelson, Oct. 2024: “Now is the time for you and for me to prepare for the Second Coming.”"),
}

picks = json.load(open(os.path.join(ROOT, "research/image-picks.json")))
def image(d, role):
    p = next((x for x in picks if x["day"] == d and x["role"] == role), None)
    if not p: return None
    artist = p["credit"].split(", by ", 1)[1].split(";")[0].split(" (")[0].strip() if ", by " in p["credit"] else ""
    return {"src": f"img/{p['file']}.jpg", "thumb": f"img/{p['file']}-sm.jpg", "w": p["w"], "h": p["h"],
            "title": p["title"].split(" (")[0], "artist": artist, "page": p["page"] + "?lang=eng", "ipCode": p["ipCode"]}

def tense(d): return "did" if d <= 28 else ("does" if d == 29 else "will")
def label_for(d): return "In His life" if d <= 23 else ""

FULL = {}
FULL[1] = {
 "era": "premortal", "title": "With the Father from the Beginning",
 "summary": "Before this earth was made, you lived with Heavenly Father as His spirit child. Jesus Christ was there too. He was the Firstborn of the Father in the spirit, and He was known as Jehovah. He loved His Father perfectly and was chosen before the foundation of the world to be our Savior. His story did not begin in Bethlehem, and neither did His work for you.",
 "shadow": {"title": "The Firstborn", "text": "Before the world was made, Jesus Christ lived with Heavenly Father. He said, “I was in the beginning with the Father, and am the Firstborn.” He was chosen and ordained to be our Savior, and He came to earth to do His Father’s will: “I came down from heaven, not to do mine own will, but the will of him that sent me.”",
            "refs": [R("D&C 93:21-23"), R("John 6:38"), R("Abraham 3:22-26")]},
 "fulfillment": {"title": "About My Father’s Business", "text": "When Jesus was twelve, His family went to Jerusalem for the Passover. On the way home, Mary and Joseph realized He was missing. After three days they found Him in the temple, “sitting in the midst of the doctors, both hearing them, and asking them questions,” and “all that heard him were astonished at his understanding and answers.” When His mother said they had been searching for Him, He answered, “Wist ye not that I must be about my Father’s business?” Even as a boy, He knew who His Father was and why He had come.",
            "refs": [R("Luke 2:41-52")]},
 "link": {"text": "The One who was “in the beginning with the Father” already knew, at twelve, whose Son He was. Talmage wrote that He was in His Father’s house, “particularly engaged in His Father’s business, the very work to which His Father had appointed Him.”", "sources": [R("D&C 93:21"), R("Luke 2:49"), {"ref": "Jesus the Christ, chapter 9", "url": f"{B}/study/manual/jesus-the-christ/chapter-9?lang=eng"}]},
 "quotes": [
  {"text": "And now, verily I say unto you, I was in the beginning with the Father, and am the Firstborn;", "cite": "Doctrine and Covenants 93:21", "url": R("D&C 93:21")["url"], "verify": {"path": "/study/scriptures/dc-testament/dc/93", "ids": "21"}},
  {"text": "Jesus of Nazareth … existed with the Father prior to birth in the flesh; and that in the preexistent state He was chosen and ordained to be the one and only Savior and Redeemer of the human race.", "cite": "James E. Talmage, Jesus the Christ, chapter 2", "url": f"{B}/study/manual/jesus-the-christ/chapter-2?lang=eng", "verify": {"path": "/study/manual/jesus-the-christ/chapter-2", "ids": "p1"}},
  {"text": "We solemnly testify that His life, which is central to all human history, neither began in Bethlehem nor concluded on Calvary. He was the Firstborn of the Father, the Only Begotten Son in the flesh, the Redeemer of the world.", "cite": "“The Living Christ: The Testimony of the Apostles”", "url": LIVING_CHRIST, "verify": {"path": "/study/scriptures/the-living-christ-the-testimony-of-the-apostles/the-living-christ-the-testimony-of-the-apostles", "ids": "p4"}},
 ],
 "read": [R("D&C 93:21-23"), R("John 1:1-5,14"), R("John 17:1-5"), R("Luke 2:41-52"), R("Abraham 3:22-26")],
 "jtc": jtc(2, 9),
 "forYou": "You were there too. The Lord said, “Ye were also in the beginning with the Father” (D&C 93:23). The Savior you trusted then is the same Savior you can trust now.",
 "ponder": "If Jesus has been working for you since before the world was made, what does that tell you about how much He cares about your life today?",
}
FULL[24] = {
 "era": "meridian", "title": "Unto You Is Born a Saviour",
 "summary": "Tonight we remember the night the Firstborn Son of God in the spirit became the Only Begotten Son of God in the flesh. Jehovah, the Creator of the earth, was born in Bethlehem to Mary and laid in a manger, “because there was no room for them in the inn.” The God who had led Adam, Noah, Abraham and Moses came to live among us and to fulfil every promise He had made.",
 "shadow": {"title": "Every Prophecy Pointed Here", "text": "For thousands of years, prophets looked forward to this night. Isaiah wrote, “For unto us a child is born.” Micah named Bethlehem. Nephi saw the virgin with “the Lamb of God” in her arms. An angel told King Benjamin, “His mother shall be called Mary.” Samuel promised that “there shall a new star arise.”",
            "refs": [R("Isaiah 9:6"), R("Micah 5:2"), R("1 Nephi 11:18-21"), R("Mosiah 3:8"), R("Helaman 14:5")]},
 "story": {"title": "Good Tidings in Two Lands", "source": {"ref": "Luke 2:8–20; 3 Nephi 1:4–21", "url": R("Luke 2:8-20")["url"]},
   "text": "Shepherds were watching their flocks at night near Bethlehem when an angel appeared and “the glory of the Lord shone round about them.” They were afraid, but the angel said, “Fear not.” Then a multitude of angels filled the sky, praising God. The shepherds didn’t wait. They “came with haste,” found the baby lying in a manger, and told everyone what they had seen. Far away in the Americas, believers faced a deadline: if the sign of His birth did not come, they would be put to death. The night before He was born, the sun went down and it never got dark. A new star appeared. He had come, just as He promised."},
 "quotes": [
  {"text": "Fear not: for, behold, I bring you good tidings of great joy, which shall be to all people. For unto you is born this day in the city of David a Saviour, which is Christ the Lord.", "cite": "Luke 2:10–11", "url": R("Luke 2:10-11")["url"], "verify": {"path": "/study/scriptures/nt/luke/2", "ids": "10-11"}},
  {"text": "Tidings of such import had never before been delivered by angel or received by man—good tidings of great joy, given to but few and those among the humblest of earth, but destined to spread to all people.", "cite": "James E. Talmage, Jesus the Christ, chapter 8", "url": f"{B}/study/manual/jesus-the-christ/chapter-8?lang=eng", "verify": {"path": "/study/manual/jesus-the-christ/chapter-8", "ids": "p7"}},
  {"text": "God’s Firstborn Son in the spirit became His Only Begotten Son in the flesh. This child, born in the humblest of circumstances, would carry on His shoulders the salvation of God’s eternal family!", "cite": "Elder Craig C. Christensen, “The Fulness of the Story of Christmas,” First Presidency Christmas Devotional, 2016", "url": CHRISTENSEN, "verify": {"path": "/study/broadcasts/first-presidency-christmas-devotional/2016/12/the-fulness-of-the-story-of-christmas", "ids": "p10"}},
 ],
 "read": [R("Luke 2:1-20"), R("3 Nephi 1:4-21"), R("Isaiah 9:6"), R("Matthew 1:18-25")],
 "jtc": jtc(5, 8),
 "forYou": "The shepherds “came with haste.” Tonight, step away from everything else for a quiet minute and come to Him too.",
 "ponder": "Jesus said He came “to fulfil all things” He had promised “from the foundation of the world” (3 Nephi 1:14). Which of His promises do you need most right now?",
}
FULL[31] = {
 "era": "millennium", "title": "It Is Done",
 "summary": "After He comes again, Jesus Christ will reign personally on the earth for a thousand years of peace, and Satan will be bound. Then all will be resurrected and stand before Him at the Final Judgment. When He has “perfected his work,” He will present the kingdom to His Father, spotless. The One who began this work before the world was will finish it.",
 "story": {"title": "“What Do I See?”", "source": {"ref": "Saints, vol. 1, chapter 14; Doctrine and Covenants 76", "url": f"{B}/study/history/saints-v1/14-visions-and-nightmares?lang=eng"},
   "text": "On February 16, 1832, Joseph Smith and Sidney Rigdon were working on a translation of the Bible in an upstairs room of the Johnson home in Hiram, Ohio. About twelve other men were in the room. As the two pondered John’s words about the resurrection, a vision opened. They saw Jesus Christ at the right hand of God, with angels worshipping Him. “What do I see?” Joseph asked, and he described it. “I see the same,” said Sidney. For an hour they took turns. They learned that God’s plan began before life on earth, and that through Jesus Christ His children will be resurrected and heaven has kingdoms of glory prepared for them. Their witness: “That he lives!”"},
 "quotes": [
  {"text": "And God shall wipe away all tears from their eyes; and there shall be no more death, neither sorrow, nor crying, neither shall there be any more pain: for the former things are passed away. … It is done. I am Alpha and Omega, the beginning and the end.", "cite": "Revelation 21:4, 6", "url": R("Revelation 21:4-6")["url"], "verify": {"path": "/study/scriptures/nt/rev/21", "ids": "4-6"}},
  {"text": "When he shall deliver up the kingdom, and present it unto the Father, spotless, saying: I have overcome and have trodden the wine-press alone", "cite": "Doctrine and Covenants 76:107", "url": R("D&C 76:107")["url"], "verify": {"path": "/study/scriptures/dc-testament/dc/76", "ids": "107"}},
  {"text": "So shall be brought to glorious consummation the mission of the Christ.", "cite": "James E. Talmage, Jesus the Christ, chapter 42", "url": f"{B}/study/manual/jesus-the-christ/chapter-42?lang=eng", "verify": {"path": "/study/manual/jesus-the-christ/chapter-42", "ids": "p32"}},
 ],
 "read": [R("Revelation 21:1-7"), R("D&C 76:19-24"), R("D&C 76:106-108"), R("Articles of Faith 1:10"), R("1 Corinthians 15:22-28"), R("Philippians 1:6")],
 "jtc": jtc(42),
 "forYou": "Whatever feels unfair or unfinished in your life right now, He has promised to make all things new. As the For the Strength of Youth magazine puts it, “Many things we were deprived of in this life will be set right.”",
 "forYouSource": {"ref": "“What do we know about the Millennium?” For the Strength of Youth, Oct. 2026", "url": f"{B}/study/ftsoy/2026/10/what-do-we-know-about-the-millennium?lang=eng"},
 "ponder": "He was there at the beginning, and He will be there at the end. Paul promised that “he which hath begun a good work in you will perform it” (Philippians 1:6). What good work do you hope He finishes in you?",
}

CFM_FOR = {1: CFM(2, "Moses 1; Abraham 3"), 2: CFM(2, "Moses 1; Abraham 3"), 3: CFM(4, "The Fall of Adam and Eve"), 4: CFM(3, "The Creation"),
           5: CFM(4, "The Fall of Adam and Eve"), 6: CFM(5, "Genesis 5; Moses 6"), 7: CFM(6, "Moses 7"), 8: CFM(7, "Genesis 6–11; Moses 8"),
           10: CFM(9, "Genesis 18–23"), 11: CFM(12, "Genesis 42–50"), 12: CFM(15, "Exodus 7–13"), 13: CFM(16, "Exodus 14–18"),
           14: CFM(17, "Exodus 19–20"), 15: CFM(19, "Numbers 11–14; 20–24"), 16: CFM(34, "Psalms: “The Lord Is My Shepherd”"),
           17: CFM(27, "1 Kings 17–22"), 18: CFM(41, "Isaiah 50–57"), 20: CFM(51, "Malachi"), 23: CFM(52, "Christmas")}

days = []
for d in range(1, 32):
    if d in FULL:
        x = dict(FULL[d]); x["status"] = "full"
        if d in CFM_FOR: x.setdefault("alsoSee", []).append(CFM_FOR[d])
    elif d in O:
        era, title, sh, shr, fu, fur, link, links, chs = O[d]
        x = {"era": era, "status": "outline", "title": title,
             "shadow": {"title": "", "text": sh, "refs": [R(r) for r in shr]},
             "fulfillment": {"title": "", "text": fu, "refs": [R(r) for r in fur]},
             "link": {"text": link, "sources": [R(r) for r in links]},
             "jtc": jtc(*chs)}
        x["summary"] = fu
        if d in CFM_FOR: x["alsoSee"] = [CFM_FOR[d]]
        if d == 13 or d == 15 or d == 5 or d == 12: x.setdefault("alsoSee", []).append(GS_TYPES)
    else:
        era, title, summary, scene, rr, chs, note = S[d]
        x = {"era": era, "status": "outline", "title": title, "summary": summary,
             "scene": scene, "read": [R(r) for r in rr], "jtc": jtc(*chs)}
        if note: x["note"] = note
    x["day"] = d; x["date"] = f"Dec {d}"; x["tense"] = tense(d)
    x["image"] = image(d, "shadow")
    f = image(d, "fulfillment")
    if f: x["imageFulfillment"] = f
    days.append(x)

# coverage check
cov = sorted({c["chapter"] for x in days for c in x.get("jtc", [])})
missing = [c for c in range(1, 43) if c not in cov]
assert not missing, missing

meta = {
  "appName": "Author and Finisher",
  "tagline": "What Jesus Christ has done, is doing, and will do for you, one day at a time from December 1 to December 31.",
  "thesis": {"text": "His life, which is central to all human history, neither began in Bethlehem nor concluded on Calvary.", "cite": "“The Living Christ: The Testimony of the Apostles”", "url": LIVING_CHRIST},
  "likeness": {"text": "All things have their likeness, and all things are created and made to bear record of me.", "cite": "Moses 6:63", "url": R("Moses 6:63")["url"]},
  "frame": {"text": "Looking unto Jesus the author and finisher of our faith", "cite": "Hebrews 12:2", "url": R("Hebrews 12:2")["url"]},
  "plan": {"text": "The plan of salvation, which is older than the earth, has been revealed and taught in every dispensation beginning with Adam and is the same in every age of the world.", "cite": "Bible Dictionary, “Dispensations”", "url": f"{B}/study/scriptures/bd/dispensations?lang=eng"},
  "youAreHereAfterDay": 29, "birthDay": 24, "mockup": True,
}
json.dump({"meta": meta, "eras": ERAS, "days": days}, open(os.path.join(ROOT, "app/days.json"), "w"), indent=1, ensure_ascii=False)
print("wrote", len(days), "days; JtC chapters covered:", len(cov))
