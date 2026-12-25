# Camera, lighting aur visual style guide

Kaala Chashma ke scene notes, painted film ke code (`film.py`, `shots.py`) aur asli prompts se ikattha kiya gaya hai.

## Camera

| Bhaav | Camera |
|---|---|
| Darr, bhaagna | Side se saath chalta camera, halka shake, speed lines |
| Achanak sach | Aankhon par tez push-in |
| Rahasya | Dheema drift, dukaan ya purane ghar ke andar |
| Ghabrahat se pehle | Bahut dheema push-in, aadha chehra andhere mein |
| Taqat, paisa | Neeche se upar dekhta low angle, tez cuts |
| Sheesha | Kandhe ke peeche se |
| Ant, sochna | Dheemi movement, bade chhote title |

- Cut hamesha narration par, lagbhag har 1.7 second mein.
- Bhavishya ka har nazara **gol lens ke frame** mein, chhote time label ke saath.

## Lighting aur rang

| Scene | Roshni |
|---|---|
| Raat ki sadak | Deep blue, lamp ki halki teal roshni, zameen par mist |
| Purani dukaan | Garm mombatti aur peetal ke lamp, hawa mein dhool |
| Gareeb kamra | Khidki se orange shaam |
| Ameer ghar, raat | Garm lamp, bahar sheher ki lights |
| Aag | Orange, neele kamre ke mukable |
| Dukh, hospital | Thanda blue |
| Kaali parchhai, maut | Violet, laal aankhein |
| Chashma kaam kare | Teal chamak |
| Tavish ka town | Indigo aasmaan, purple-pink baadal, daayein se garm orange roshni |

## Style ke shabd (prompts mein jodein)

Character:

```
high-quality cinematic 2D anime film character art, clean line art, detailed eyes, soft cel shading, even neutral light
```

Background:

```
Highly detailed hand-painted cinematic 2D anime film background, eye level, soft light, depth and atmosphere, clear empty space in the middle for characters. No people, animals, text, signs, letters or logos.
```

## Captions

Font Mukta (free licence). Safed text, zaroori shabd peele.

## Code mein taiyaar effects (`film.py`)

`RUN` bhaagna, `SPEED` speed lines, `SHAKE` camera shake, `VIS` bhavishya ka lens, `FLAMES` aag, `SMOKE` dhuan, `DUST` dhool, `EMB` chingariyan, `LIDS` aankh khulna, `MIR` sheesha, `SHADOW` kaali parchhai, `TEXT` title, `GRAPH` share graph, `NOTES` udte note.
