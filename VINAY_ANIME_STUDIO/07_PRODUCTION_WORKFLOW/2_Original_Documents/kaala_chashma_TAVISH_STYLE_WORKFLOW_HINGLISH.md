# Kaala Chashma: animation kaise bani, aur kaise badlein

## Raasta
1. **Awaaz**: `../sound/narration.mp3`. Kis pal kaun si line aur kahan cut hai, ye `../sound/timeline.json` mein hai (123 lines, 293 shots).
2. **Tasveerein**: `originals/` mein 24 tasveerein aur `originals/PROMPTS.md` mein unke prompts. C1 se C8 aur P1 se P8 Gemini se, baaki ChatGPT se.
3. **Bada karna**: har tasveer 4 guna badi ki gayi (Real-ESRGAN, animevideov3).
4. **Kaatna**: har character ko background se alag kiya. Kati hui PNG files `film_source/sprites/` mein hain. `cutall.py`, `cut2.py`, `cut3.py`, `extra_sprites.py` ne ye banayi.
5. **Hilana**: `film_source/film.py` (saans, baal, palak, aankh ki putli, awaaz ke saath honth, camera, roshni, aag, dhuan, chashme wale drishya). Shuruaat ke 22 second `film_source/anim.py` mein.
6. **Shots**: `film_source/shots.py`. Line 27 ke shots `L[27]` mein hain. Kisi scene ko badalna ho to wahi ek line badlein.
7. **Music**: `music/score.py` (har event ka alag slow music, sab code se bana). Poora mix `film_source/mix_sound.py`.

## Commands
- Kuch pal dekhne ke liye: `python3 film.py stills OUT.jpg 38.8 47.4`
- Kuch lines ke saare shots dekhne ke liye: `python3 film.py lines OUT.jpg 20 30`
- Video ka hissa banane ke liye: `python3 film.py seg OUT.mp4 480 960` (frame number, 24 frame ek second)
- `film.py` ke upar `SPR` (kati PNG) aur `UP` (4 guna badi tasveerein) ke folder set karein. Badi tasveerein `originals/` se dobara banti hain.

## Kaun sa character aur background kahan
`SCENE_LIST.md` dekhein.

## Jaani hui kamiyan
- `originals/` ki tasveerein screen se li hui copies hain, asli download nahi. Asli files Gemini aur ChatGPT ki chat mein hain.
- C1, C2 aur C4 ke prompts yaad se likhe hain, shabd thode alag ho sakte hain.
- Gemini ka chhota sitara nishan kuch asli tasveeron par hai; film mein framing se bahar rakha gaya hai.
- Sheet ek hi tasveer hone se kisi character ke haath-pair poori tarah nahi hilte; chalna, bhaagna aur chehra hi hilta hai.
