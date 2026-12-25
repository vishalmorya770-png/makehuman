# Scene descriptions and animation notes

**No AI video prompts exist for this film.** Every movement is written in code (see `09_ANIMATION_PROJECT_FILES`). The notes below were written afterwards from the finished film. They describe each scene so that a person or another AI can animate it again.

General direction for both versions: real movement, never a slideshow. Cut about every 1.7 seconds, always on the narration. Every vision is seen through a round lens with a small label for how far ahead it is. Glasses glow teal when they work. Key words in captions are yellow.

## Scene 1: The Strange Discovery

- **Time:** 0:00.00 to 1:26.09, 46 shots
- **Places:** Night road at 2 a.m., then a few days earlier: old room, antique shop, market street.
- **Story:** Aarav runs from his own future. Flashback: poor and jobless, he finds the shop, laughs at the old man's warning and puts on the glasses. He sees a man about to be hit by a bike, shouts, and saves him.
- **Mood:** Fear, then mystery, then shock.
- **Camera and look:** Side-on running shots with shake, fast push-ins to eyes, slow drift inside the shop, round lens frame with a small time label for every vision.

## Scene 2: The Power of Future

- **Time:** 1:26.09 to 2:34.37, 35 shots
- **Places:** Old room, market street, lottery centre, stock market, new house.
- **Story:** He learns the glasses can show years ahead. He copies a winning lottery number (742), reads the share market, and becomes rich: new house, red car, dark suit.
- **Mood:** Playful, fast, then proud.
- **Camera and look:** Quick cuts, counters and falling money, low angles once he is rich. His clothes change to the dark suit from line 33.

## Scene 3: A Terrifying Vision

- **Time:** 2:34.37 to 3:45.38, 42 shots
- **Places:** Traffic signal at sunset, hospital visions, office tower.
- **Story:** He sees a little girl's future: a happy doctor, then grief in a hospital corridor. Next day he sees a black shadow and death behind the businessman, who smiles and says he can see too.
- **Mood:** Warm, then sad, then frightening.
- **Camera and look:** Shots from the driver's seat, cold blue grade for grief, violet grade and red eyes for the shadow.

## Scene 4: The Secret

- **Time:** 3:45.38 to 4:35.53, 29 shots
- **Places:** Street, old house at night, wall of portraits, time void.
- **Story:** Aarav follows the businessman to a house full of portraits with death dates. The man explains that some futures cannot be changed, and running from them leads back to them.
- **Mood:** Quiet dread.
- **Camera and look:** Slow push-ins, half-lit faces, a circular road with fire as the picture of fate.

## Scene 5: The Biggest Mistake

- **Time:** 4:35.53 to 5:40.11, 39 shots
- **Places:** New house: living room, mirror, and the burning vision of the same room.
- **Story:** Aarav looks at himself through the glasses. He sees the room on fire, a broken clock and his own body. The future Aarav says he has made a very big mistake.
- **Mood:** Silence, then terror.
- **Camera and look:** Mirror shots from behind his shoulder, orange fire light against the blue room. The future Aarav wears the old orange jacket.

## Scene 6: The Loop Closes

- **Time:** 5:40.11 to 7:44.98, 86 shots
- **Places:** New house, night road, kitchen, burning living room, hospital, village road.
- **Story:** He tries to leave the city and meets the shopkeeper again. His mother calls; the house is burning. He saves her, the roof falls on him, and he wakes in hospital. He breaks the glasses and sees a boy wearing the same pair.
- **Mood:** Regret, panic, relief, then unease.
- **Camera and look:** Speed lines on the drive, split screen of vision and reality, eyelid open and close, last push-in on the boy.

## Ending: The Final Question

- **Time:** 7:44.98 to 8:24.89, 16 shots
- **Places:** Rooftop at sunset, time void, park, village road.
- **Story:** The narrator asks whether knowing the future is really a power, and whether you would wear the glasses. Comment and subscribe prompt, then the VINAY ANIME STUDIO end card.
- **Mood:** Thoughtful, calm.
- **Camera and look:** Slow moves and large short titles. The last 8.8 seconds leave space for end-screen videos.

## How the Tavish-style version moves

Breathing, hair, blinking, eye movement, lips following the voice, walking and running, camera, mist, light, fire and smoke are all code in `film.py`. Each shot is written in `shots.py`: line 27 is `L[27]`.

## Opening 22 seconds, Tavish style

13 shots on narration lines 0 to 5. Aarav's running picture is cut into joints (body, pelvis, upper arm, forearm, thigh, shin, foot) and runs with a real step cycle. His face blinks, his eyes move and his mouth follows the voice. The road has drifting mist, depth and moving light. A shadow with red eyes appears, then the glasses with his future in the lens. Pictures used: `02_aarav_front_v1`, `03_glasses_v1`, `04_aarav_poses_v1`, `05_road_v1`.
