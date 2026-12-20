# Shots that work

## Shape of a 30 s reel
| Time | Beat | Job |
|---|---|---|
| 0-1 s | Hook | Already in motion, scale is clear, one question |
| 1-6 s | Detail, then launch | One close-up that proves realism, then the first hit |
| 6-14 s | The long take | Speed or power rises four or five times with no cut |
| 14-15 s | Breath | Quiet, wide, small hero. The threat is a spark |
| 15-22 s | The big one | Catch, lift or face something hundreds of times his size |
| 22-25 s | Release | It breaks, light drops |
| 25-30 s | Return | One physical move that ends where the film began |

Shorter reel: cut beats, not the breath.

## Cameras
- **Chase from behind**, low, 66 to 80 degrees wide. Let the hero pull away by 10 to 20 percent on each surge, then catch up.
- **Orbit on the hit.** 180 degrees in about 0.7 s to look back at the damage he left.
- **Look up from under** for lift and for the catch. It gives weight.
- **Far wide** with the hero under a tenth of the frame height, for scale. Two seconds at most.
- **Macro**, 36 degrees with shallow focus, on wrist, cloth or eye. Keep the object inside the safe middle of the frame.
- Add hand-held shake only with energy. Roll 5 to 14 degrees in turns. Widen the lens 8 to 24 degrees on a surge and let it settle.

## Poses (arm = pitch forward, spread; see `P_` in flight.py)
Rocket punch 21, double fist 22, swept wings 23, falcon 24, dive 25, air sprint 26, flying kick 27, air drift 28. Change pose with `snap()`: 0.16 s wind-up the wrong way, 0.22 s whip, overshoot, legs 0.05 s late. `alive()` keeps small motion on every held pose.

## Timing
- Hit on frame 1 to 3, never eased in slowly. Follow with a decaying shake.
- Colour negative: once per film, 3 or 4 frames.
- White-out: 4 to 8 frames, and something new is there when it clears.
- A hold needs cloth, cloud or camera still moving.

## Powers not used yet
Gravity turned sideways so a sea stands up as a wall. Time stopped in a rainstorm, with him walking through hanging drops. A storm folded into his palm. A city block of rock assembled into armour. The night pulled over the day like a sheet. Lightning caught and bent into a bow. A shadow that does the fighting. A sun lit by hand at the bottom of the sea.
