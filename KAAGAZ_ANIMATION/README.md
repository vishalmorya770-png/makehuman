# Kaagaz Animation: बत्ती मत जलाना!

**Vishal Cartoon Verse** की family suspense comedy फिल्म का सारा सामान: किरदार, घर, आवाज़, music, कहानी और code. इस स्टाइल का नाम **Kaagaz Animation** है।

![परिवार](_PREVIEW/family.jpg)

## कहाँ क्या है

| क्या | कहाँ |
|---|---|
| किरदार: sheet, चारों तरफ़ से तस्वीर, 6-6 चेहरे (transparent PNG) | [01_CHARACTERS](01_CHARACTERS) |
| घर: दिन और रात की तस्वीरें, सिलेंडर, स्विच | [02_SETS_AND_PROPS](02_SETS_AND_PROPS) |
| आवाज़: 138 लाइनें अलग-अलग, पूरी recording, list | [03_VOICE](03_VOICE) |
| **आवाज़ के प्रॉम्प्ट** | [VOICE_PROMPTS.md](03_VOICE/VOICE_PROMPTS.md) |
| Music, effects की पूरी track और 50 अलग आवाज़ें | [04_MUSIC_AND_SOUND](04_MUSIC_AND_SOUND) |
| कहानी, संवाद | [05_STORY](05_STORY) |
| फिल्म का engine: किरदार, घर, 12 सीन | [06_ENGINE](06_ENGINE) |
| Character sheet और still तस्वीर बनाने का औज़ार | [07_STILL_PICTURE_TOOL](07_STILL_PICTURE_TOOL) |
| Thumbnails, GIMP की layers के साथ | [08_THUMBNAILS](08_THUMBNAILS) |
| **कौन सी चीज़ कहाँ से बनी (Google या अपना code)** | [SOURCES.md](SOURCES.md) |
| स्टाइल के नियम | [STYLE_GUIDE.md](STYLE_GUIDE.md) |
| क्या यहाँ नहीं है | [NOT_INCLUDED.md](NOT_INCLUDED.md) |
| हर file की list | [MANIFEST.csv](MANIFEST.csv) |

## किरदार

| नाम | कौन | Folder |
|---|---|---|
| दादी | पापा की माँ | [1_Dadi](01_CHARACTERS/1_Dadi) |
| दिनेश | पापा | [2_Papa_Dinesh](01_CHARACTERS/2_Papa_Dinesh) |
| मम्मी | बबलू मामा की दीदी | [3_Mummy](01_CHARACTERS/3_Mummy) |
| अंकुर | बड़ा बेटा | [4_Ankur](01_CHARACTERS/4_Ankur) |
| पिंकी | छोटी बेटी | [5_Pinky](01_CHARACTERS/5_Pinky) |
| बबलू | मामा | [6_Mama_Bablu](01_CHARACTERS/6_Mama_Bablu) |

![Sheets](_PREVIEW/sheets.jpg)

## घर

![घर](_PREVIEW/house.jpg)

## Claude या किसी और helper के लिए

- नई फिल्म से पहले पढ़ें: `STYLE_GUIDE.md`, `SOURCES.md`, `03_VOICE/VOICE_PROMPTS.md`.
- काम का पूरा folder दोबारा बनाना: `python3 SETUP.py /path/NEW_FOLDER`. फिर `e4` में `node render.js s2 1600x900 0 24 ../out/test.mp4` एक सेकंड बनाता है।
- पूरी फिल्म: `python3 farm.py` (तस्वीर), `python3 mix2.py` (sound), `bash join_film.sh`.
- किरदार `e4/family.js` में हैं, घर `e4/set.js` में, चाल `e4/anim.js` में, हर सीन `e4/s1.js` से `s12.js` में।
- इस folder की files न बदलें, नई फिल्म अपने folder में बनाएँ।
- इसमें VINAY ANIME STUDIO का कोई किरदार, नाम या logo न डालें। दोनों channel अलग हैं।

© Vishal Cartoon Verse. [Copyright](COPYRIGHT.md)
