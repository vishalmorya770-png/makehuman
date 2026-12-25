# आवाज़: काला चश्मा वाली, लॉक

विशाल (25 दिसंबर, 1:56 PM): "पुरानी वाली काले चश्मे वाली ही आवाज़ करना और कोई नहीं। जो उस वीडियो में दिया था वही।" आवाज़ के बारे में दोबारा कभी नहीं पूछना।

**पैमाना:** `film03-kaala-chashma/sound/narration.mp3`, असली WAV `VINAY_ANIME_STUDIO_SHARED_WORKSPACE/08_AUDIO_ASSETS/Voiceover/original_recording_part1.wav`। दोनों नाप में एक ही हैं, यानी काला चश्मा की आवाज़ पर कोई एडिट नहीं हुआ था।

## तरीका (ठीक काला चश्मा वाला)
1. AI Studio, Generate speech, आवाज़ Zeno, फ्री टियर। पहले देखो कि काला चश्मा वाली पुरानी रिकॉर्डिंग AI Studio की हिस्ट्री में है या नहीं, और वही मॉडल और सेटिंग लो।
2. स्टाइल बॉक्स, बिना बदले:

```
A cheeky 18-year-old Indian boy, high-pitched, thin, bright and sharp voice, never deep or heavy. Authentic everyday North Indian Hindi accent. Playful, mischievous, laughing while talking to his best friend; fast and bouncy, pitch jumps up on surprises, real giggles, quick breaths, natural stumbles. Fun YouTube comedy energy, never announcer-like, never reading.
```

3. स्क्रिप्ट सादी, एक लाइन पर एक या दो वाक्य। कोई `<whispering>` या दूसरा टैग नहीं।
4. करीब 4 मिनट के हिस्से, जैसे काला चश्मा में थे। हर हिस्से के ऊपर काला चश्मा की पहली 3 लाइनें रखो: वो नाप के काम आती हैं, बाद में काट दो।
5. सादी WAV लो। **EQ, रफ्तार, फिल्टर कुछ नहीं।** सिर्फ वाक्यों के बीच की चुप्पी बढ़ सकती है।
6. एक से ज़्यादा टेक लो और `robo.py`, `rang.py` से जो काला चश्मा के सबसे पास हो वही चुनो।

## पुराने टेक, जो विशाल को सही नहीं लगे
सैंपल v3 (EQ + 1.07 रफ्तार) और v3b (बिना खिंचाव, हल्का टोन)। दोनों में `<whispering>` टैग थे। फाइलें `purana/` में हैं, इस्तेमाल मत करना।
