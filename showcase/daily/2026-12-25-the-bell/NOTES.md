# THE BELL: notes

## Idea

Three ideas were weighed (two lines each: first second, unseen power, last frame):

1. **THE BELL** (chosen). A cracked bronze bell is already falling down a stone tower. Veil, on a balcony, throws one chain that bites its crown, gets dragged to the edge, and the chain locks with the lip a hand above the setts. Last frame: he looks up at the empty arch it fell from, which is where the reel begins.
2. **IRON STEP.** Only his boots in a puddle that starts to tremble. The camera rises: he is holding a cracked dam wall shut with one palm. Last frame: the puddle again.
3. **THE KEY.** A tiny key drops into black water. A chained gate rises out of a lake. Last frame: the key back in his hand.

THE BELL was chosen because hard surfaces (bronze, stone, iron) show the realism points best in Cycles on this machine, and the physics of a heavy fall can be made exact.

## Shots (8.0 s, 192 frames, 1080 x 1920, 24 fps, silent)

| Shot | Time | Lens | What happens |
|---|---|---|---|
| 1 | 0.00 to 1.30 | 16 mm on the setts, shadow side | The bell tumbles out of the belfry, stone chips around it; his chain whips up and bites the crown at 0.95 |
| 2 | 1.30 to 1.80 | 35 mm drone off his right side | He is dragged toward the edge, leaning back like a man on a rope |
| 3 | 1.80 to 4.60 | 40 mm on a slider at knee height, into the low sun | The bell slams in and the chain locks at 1.91: it stops a hand above the stones, springs back, swings; the balcony stones land around it at 3.4 |
| 4 | 4.60 to 6.20 | 70 mm close, shallow focus | The worn lip, sun through the gap, chips in the foreground |
| 5 | 6.20 to 8.00 | Drone off the balcony | He straightens, still holding the chain, and looks up; the camera tilts to the empty belfry arch (loops to shot 1) |

## The 15 realism points

| # | How it is met |
|---|---|
| 1 Uneven colour | Two or three noise sizes on stone, setts, bronze and oak |
| 2 Small bumps | Mortar, grit, sett domes, bronze casting texture, Veil's weave (engine) |
| 3 Changing roughness | Setts: dry, damp patches and shallow puddles (never below .29). Bronze: rubbed lip and strike band, rough patina. Stone: wetter rain streaks |
| 4 Contact shadows | Real shadows from one sun and the sky; the bell's own shadow under the lip; joints in the setts packed with dirt |
| 5 Soft shadows | Sun of 1.6 degrees, sky light from the Nishita sky |
| 6 Skin | Not seen (his face is never shown) |
| 7 Reflections | Puddles and damp setts reflect the bell and the low sun |
| 8 Water light | Not in this reel (no water near the action) |
| 9 Edge light | Low sun behind the bell and behind him in shots 2 to 5 |
| 10 Glow | Only the sun and a few warm windows glow |
| 11 Film response | SKYBREAK's print: halation, soft shoulder, split tone, vignette, grain |
| 12 Dirt and wear | Verdigris in the bronze hollows and drips, one crack climbing from the lip, rain streaks and splash grime on the tower, grit in the joints |
| 13 Weight | Real gravity (a 20 m fall in about 2 s), three-bite brake, lock at speed, spring-back, slow 6 s pendulum swing; stones from the balcony land 1.5 s after the lock |
| 14 Camera | Lens heights a person or a drone could hold; motion blur at half shutter; a shake that decays after the bite and the lock |
| 15 Light with a source | The sun, the sky, and two soft lamps standing in for light bounced off the sunlit balcony stone and the open sky |

## Seconds per frame

About 93 s on average (shot 1 about 40 s, shots 3 and 4 about 100 to 113 s, shot 5 about 60 s, shot 2 about 85 s) at 16 samples with motion blur and the OpenImageDenoise denoiser. Whole reel about 4.8 hours.

## Checks passed

- `tools/check.py frames`: no frozen, missing or broken frames; hard cuts only at the four planned cuts.
- `tools/check.py film`: see the delivery message.
- Looked at full size: first frame, the lock, the last frame and a frame per second.

## Faults that remain

- Veil's pose in shots 2 and 5 is still stiff and blocky: the body leans as one piece and the arms are straight. The fight engine's bending joints were not used.
- Shot 4 is soft and dark: the gap and the chips read, but the bronze above them is out of focus.
- The houses across the square are plain boxes with windows; the haze hides most of it, not all.
- The setts read as smooth flagstones close to the lens.
- Veil is not visible in shot 1 (he is hidden on the balcony from below), so the chain appears without him.
