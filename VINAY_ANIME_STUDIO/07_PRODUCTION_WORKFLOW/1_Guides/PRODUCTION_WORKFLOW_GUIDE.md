# Production workflow: nayi film kaise banayein

Ye guide studio ki do poori ho chuki films (The Three Golden Lines aur Kaala Chashma) ke tareeke se bani hai.

## 10 steps

1. **Script.** Chhoti lines mein likhein. Namoona: `05_STORY_AND_STORYBOARD/`.
2. **Awaaz.** Shaant kamre mein record karein. Do recording ko jodna ho to ek hi phone aur ek hi jagah se.
3. **Timing.** Har line kab shuru aur khatam hoti hai, ye pehle pakka karein. Kaala Chashma mein har shot ausatan 1.7 second ka hai aur cut hamesha awaaz par hai.
4. **Characters.** Pehle `01_CHARACTERS` dekhein: shayad character pehle se hai. Naya pose chahiye to `04_PROMPTS/5_Character_Consistency` ki guide se banwayein.
5. **Backgrounds.** Pehle `02_BACKGROUNDS` dekhein. Naya chahiye to `04_PROMPTS/2_Background_Prompts` ka koi prompt badal kar istemaal karein.
6. **Approval.** Animation se pehle har tasveer ko master se milayein.
7. **Bada karna aur kaatna.** Tasveer 4 guna badi (Real-ESRGAN, model animevideov3), phir grey background hatana. Code: `3_Animation_Code/kaala_chashma_painted/up.py`, `cut.py`, `cut3.py`.
8. **Animation.** Saans, palak, baal, aankhein, honth, camera, roshni aur mist, sab Python code se. Slideshow kabhi nahi.
9. **Sound.** Effects shot ke cut par, music awaaz se dheema, aakhir mein sab mix.
10. **Check, phir render.** Poora render karne se pehle har shot ka ek frame dekhein.

## Video settings

| Cheez | Setting |
|---|---|
| Size | 1920x1080 |
| FPS | 24 |
| Format | H.264, yuv420p |
| Sound | AAC stereo 48 kHz, lagbhag -15 LUFS |

## Is pack ka code

Ye code dekhne, seekhne aur nayi film mein dobara istemaal karne ke liye hai. Poori film dobara render karne ke liye bade project ki files bhi chahiye.

| Folder | Kya karta hai |
|---|---|
| `kaala_chashma_painted` | Painted film: camera, roshni, aag, dhuan, cut-out, music |
| `kaala_chashma_sound_effects` | Saare sound effects. Ise film ki narration aur `timeline.json` ek hi folder mein chahiye |
| `three_golden_lines` | Tavish film |
| `tavish_character_tools`, `tavish_animation_tests` | Tavish ke tools aur pehle tests |
| `caption_font` | Captions ka free Hindi font |

Code mein `/tmp/k/` aur `/mnt/project-files/` jaise folder likhe hain. Doosre computer par ye raaste badalne padte hain.

## Naam rakhne ka tareeka

- `character_pose_version`, jaise `aarav_sitting_v2.png`.
- Approve hone par `_MASTER` jodein. Master file ko kabhi overwrite na karein, naya version banayein.

## Pack ko theek rakhna

`MANIFEST.csv` mein har file ki sahi jagah, size aur checksum hai. Files idhar-udhar ho jayein to pack ke main folder mein `python CHECK_PACK.py` se jaanchein, aur `python CHECK_PACK.py fix` se wapas sahi jagah rakhein. Ye kuch bhi delete nahi karta.
