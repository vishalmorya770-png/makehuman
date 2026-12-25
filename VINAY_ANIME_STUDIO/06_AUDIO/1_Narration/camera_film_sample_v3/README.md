# आवाज़: काला चश्मा वाली, लॉक

विशाल का फैसला (25 दिसंबर): हर फिल्म में यही आवाज़। आवाज़ के बारे में दोबारा कभी नहीं पूछना। टेक खुद नापकर चुनना।

नापने का पैमाना: `film03-kaala-chashma/sound/narration.mp3`

## बनाने का तरीका
1. Google AI Studio, Generate speech, मॉडल Gemini 3.8 Flash TTS, आवाज़ Zeno, फ्री टियर (कोई API key नहीं)।
2. स्टाइल बॉक्स में लॉक किया हुआ टेक्स्ट, बिना बदले:

```
A cheeky 18-year-old Indian boy, high-pitched, thin, bright and sharp voice, never deep or heavy. Authentic everyday North Indian Hindi accent. Playful, mischievous, laughing while talking to his best friend; fast and bouncy, pitch jumps up on surprises, real giggles, quick breaths, natural stumbles. Fun YouTube comedy energy, never announcer-like, never reading.
```

3. स्क्रिप्ट काला चश्मा वाली लय में: लंबे बहते वाक्य, हर वाक्य अलग लाइन पर, बीच में खाली लाइन।
4. सबसे ऊपर काला चश्मा स्क्रिप्ट की पहली 4 लाइनें रखो ताकि मूड वही पकड़े। रिकॉर्डिंग के बाद उन्हें काट दो।
5. डरावनी लाइनों से ठीक पहले `<whispering>` टैग।
6. `samay.py`: बड़े खुलासों पर सन्नाटा जोड़ो। पहले EQ काला चश्मा के औसत स्पेक्ट्रम से मिलाओ (85%, -3 से +8 dB), फिर रफ्तार 1.07 गुना (rubberband)।

## इस टेक का नाप (काला चश्मा से तुलना)
| | काला चश्मा | यह टेक |
|---|---|---|
| चमक (dB) | -4.0 | -4.0 |
| बोलते समय शब्द/सेकंड | 4.07 | लगभग 4.1 |
| आधे सेकंड से लंबी चुप्पी, हर मिनट | 14.9 | 15.9 |

`vo_final.wav` = फाइनल, `vo_G1.wav` = बिना बदला असली टेक, `lines.json` = हर लाइन का समय।
