# Night run: 25 Dec 23:15 to 26 Dec 11:30

Rules: a new subject, palette and layout each time. Print quality (2160x3240). Look at each final two or three times, whole and at 100%. Pinterest drafts only, every field filled, AI switch OFF (Sam does it). CPU only, one Blender at a time (RAM is tight). Never touch the movie render.

| # | Poster (scene file in night/) | Subject | State |
|---|---|---|---|
| 1 | dragon | THE LAST DRAGON, black scales round a red sun | v2 (wider margin) in queue; v1 good |
| 2 | knight | THE LAST KNIGHT, engraved armour, flowers grow through it | v2 in queue |
| 3 | leviathan | FIRST CATCH, kid in a boat over a sea monster | rendering |
| 4 | storm | STORMBORN, white-haired lightning hero | v2 in queue |
| 5 | seraph | DO NOT BE AFRAID, cube-headed angel, rings of eyes | queue |
| 6 | winter | THE WINTER KING, giant with a cabin on his shoulder | queue |
| 7 | oni | THE JADE ONI, laced armour, blossom, gold leaf | queue |
| 8 | armory | CHOOSE ONE, six relic weapons | queue |

Tools: `poster.sh NAME SCALE SAMPLES [EV] [keys]` preview, `final.sh` full size in a queue, `night/kit.py` base, `night/folk.py` people, `night/flora.py` flowers.

Research, 25 Dec: Pinterest rewards one huge monster over one tiny person, blocky knights with real armour, dragon and red moon prints, horned demons, ice and lightning powers. Home prints sell best with one subject and one or two colours.

## Queue from 03:45 AM, 26 December
Finals run in the order of `queue.txt` (started by `queue.sh`, log in `work/night/queue.log`). No new final starts after 10:45 AM.
Order: offduty, king, moth, armory, magma, ronin, storm (v3), oni, moonhang, knight (v2), dragon (v2).
Pin titles, descriptions and alt texts are ready in `night/pintext.py`.
- 09:10 AM: 13 night posters are saved as drafts. Left: magma (lava titan, necklace fixed) and nottoday (school kid holds up a monster foot).

Finished 26 Dec 2026: all 15 night posters rendered, checked and saved as Pinterest drafts. Nothing published or scheduled. AI switch off on all, Sam sets it.

# Batch 2: from 26 Dec 2026, 10:35 AM, until Sam says stop
Sam: "keep on building, don't stop until I say okay, even more crazy ideas". Same rules: drafts only, AI switch off, CPU only, look at every final whole and at 100%. Website drafts do not show in the phone app.
Research: people save one odd idea at giant scale, open-head surreal ideas, cosmic giants, mech and kit posters on flat colour, creatures with a city on the back, swamp and ancient-ruin looks (Pinterest Predicts 2027).
| Scene | Idea | State |
|---|---|---|
| kitbox | SOME ASSEMBLY REQUIRED, fox mech snaps out of his model-kit frame, red | final |
| threeam | 3 AM, head opens like a toy box with a game world inside, purple | final |
| ramen | GALAXY RAMEN, cosmic giant slurps a galaxy | next |
| bogking | THE BOG KING, giant toad king in a swamp | |
| hermit | HERMIT CITY, crab with a town on its back | |
| statue | STILL IN THERE, marble statue cracks, hero inside | |
| vending | POWERS, ONE COIN, vending machine of powers | |

# Batch 3: dark gothic fashion (Sam, 26 Dec 2026, 12:15 PM)
Sam: after Bog King, make dark gothic now-fashion Roblox characters, like the earlier Veil fashion pictures. Research three times. New board for fashion ("fashion sense").
Research: (1) goth subgenres: trad (spikes, leather, fishnet), romantic (lace, velvet, ruffles), Victorian (corset, mourning dress), cyber (PVC, neon), mall (chains, wide jeans, stripes). (2) Now: oversized layers, long knee-length coats, wide pants, fur trims, high-neck lace, corsets, silver hardware; black, charcoal, burgundy; tactical punk and Victorian cyber lead. (3) Pinterest: "Vamp Romantic" and "Opera Aesthetic" are 2026 trends (dark romantic makeup +160%, midnight masquerade +95%, opera outfits +55%). On Roblox an all-black avatar turns into a blob: add pale hair or face plus one deep red or purple accent.
Reference level: VEIL-pins/10-fashion-cover.png.
| Scene | Look | Palette | State |
|---|---|---|---|
| goth1 | MIDNIGHT MASS, cathedral long coat, rose-window back plate, silver crosses avoided, chains, wide pants | black, bone, blood red | draft saved in Pinterest (name NOCTURNE) |
| goth2 | NO SUN CLUB, mall goth: fur coat, striped knit, giant jeans, bat beanie, candle amps | purple | draft saved in Pinterest |
| goth3 | THE SEAMSTRESS, Victorian spider lady with six chrome legs, red thread | black, blue, red | draft saved in Pinterest |
| goth4 | RAVE CRYPT, cyber goth in a neon coffin, tube hair, neon scythe | acid green | draft saved in Pinterest |
| goth5 | CROWN OF CANDLES, portrait: candle crown, gold mask, raven collar | burgundy, gold | draft saved in Pinterest |

# DROP 02: GETAWAY (Sam said start, 26 Dec 2026)
Veil in the DROP 01 outfit leans on his own car at a night petrol station, pink neon, wet ground. His girlfriend (grown woman) sits on the bonnet. One red thread joins their wrists. No face on Veil. CPU only.
- night/getaway_car.py: car model, preview scene getaway1.py. Preview work/view/getaway-car-v1.png
- night/getaway_girl.py: girlfriend model, preview scene getaway2.py. Preview work/view/getaway-girl-v1.png
- Next: Sam judges both previews, then the full scene (Veil comes from drop1.py).

GETAWAY girlfriend: v1 (`night/getaway_girl.py`) was rejected. The current build is v2 in `night/getaway_girl2.py`, previewed with `night/getaway3.py` (`HAIR=black|pink|silver`, `VIEW=full|face`). Sheets sent to Sam: `work/view/getaway-girl-v5-options.png` and `getaway-girl-v5-faces.png`. Waiting for the hair colour choice.

GETAWAY full scene (pink hair chosen by Sam): `night/getaway.py`. Assets are baked first with `bash bake.sh girl|car|veil` (`night/getaway_bake.py`, Veil's lean in `night/getaway_lean.py`). Full size: `bash final.sh getaway 72 .88 sat=1.14 vig=.28 grain=.4 con=.15`. Preview: `work/view/getaway-scene-v1.png`. Not drafted on Pinterest yet: waits for Sam's OK.

GETAWAY v2 (Sam: v1 lacked detail and sharpness, blocky pumps, pasted moon and stars, car looked rusted). New: `night/getaway_station.py` (bake with `bash bake.sh station`), `night/getaway_sky.py` (moon and stars, writes `work/night/getaway/sky.exr`), clean gloss paint in `getaway_car.py`. Final: `bash final.sh getaway 60 .95 sat=1.1 vig=.28 grain=.3 con=.12 bloom=.6 local=1.05`. Preview: `work/view/getaway-scene-v2.png`.

# Batch 4: night run, 26 Dec 22:15 to 27 Dec 11:00 (Sam)
Sam: "research and build like yesterday night, absolutely crazy details, our genre, so cool that people want more". Drafts only, CPU only, AI switch off, never publish. GETAWAY final is done and approved ("pretty cool"): VEIL-pins/40-getaway.png, refs/up/getaway.jpg, draft still to do.
WARNING: two Chrome profiles are connected. "Browser 2" is signed in to another person's Pinterest (sauravdutta0219): never draft there. Drafts only in the account thenixsamstudio.
Research (Pinterest Predicts 2027): Cyber Grime, Hard Copy (retro tech, cassettes), Wing Woman (birds, pigeons), blacksmithing, Moss Boss, Royalberry.
| Scene | Idea | State |
|---|---|---|
| ice | DON'T LOOK DOWN: top view, yellow walker, ship-size dragon koi under clear ice | final done, VEIL-pins/41 |
| starsmith | STARS ARE HANDMADE: night-skinned smith hammers a star, galaxy furnace | full render queued |
| sideb | SIDE B: giant tape player cut open, night city inside | full render queued |
| onecoin | ONE COIN, capsule machine full of heroes and monsters | full render queued |
| lasthour | LAST HOUR, city in an hourglass turns to sand | |
| pigeonking | RENT IS DUE, pigeon king on a rooftop throne | final done, VEIL-pins/44 |
| lasttrain | MIND THE TEETH, last train whose door is a mouth | full render queued |
| level99 | LEVEL 99, sweet grandma is the final boss, knits with swords | full render queued |
| chrome | skipped: Seraph already covers angels | |
| hold | PLEASE HOLD, giant kid from the clouds lifts a house off the street | full render queued |
| moss | 5 MORE MINUTES, sleeping moss giant with a village | final done, VEIL-pins/49, drafted |
| town | IN THIS TOWN, town inside a town, giant kid in the sky | final done, VEIL-pins/50, drafted |
| couple | Veil and his girl in black, string heart window, no text | drafted (42nd) |
| adrift | Veil over Earth, red thread down to one town, no text | drafted (40th) |
| whale | golden field, kid with a giant patchwork whale kite, no text | drafted (41st) |
| ship | storm ship, HOLD FAST, blocky captain and a giant wave | full render queued |
| clock | NOT YET, a kid holds back the hand of a tower clock on New Year's Eve | published 28 Dec 2026 |
| popup | ONE MORE CHAPTER, pop-up book with a paper dragon | drafted (44th) |
| rust | YOU'LL RUST, giant robot and a kid sharing a red umbrella in neon rain | final done, VEIL-pins/57, waiting for a free draft slot |
| treehouse | NO ADULTS, treehouse town, tin-can phone on a red string, cat guard | drafted (45th) |
| claw | PICK ME, claw machine full of plushies catches Veil by the hood | drafted (49th) |
| koi | no text, kid asleep under a quilt on a giant koi, lotus pond, lanterns | tail and quilt patched, drafted (50th) |
| heartfix | UNDER REPAIR, giant cracked heart mended by a tiny crew | drafted (46th), suits Valentine's |
| pawn | EVERY KING WAS ONCE A PAWN, kid with a king shadow | drafted (47th) |
| lostfound | LOST & FOUND, Veil behind the counter, COURAGE jar | drafted (48th) |
| moongate | IT WAS NEVER LOCKED, snowed-in gate to a summer garden | drafted (51st) with the older render; print version with round snowflakes is VEIL-pins/62 |
| teacup | THIS TOO SHALL PASS, storm in a teacup | final done, VEIL-pins/65, waiting for a free draft slot |

State on 27 Dec 2026, 10:45:
- Pinterest allows 50 drafts at most ("Create new" goes grey). The list is full. A slot opens when Sam publishes or deletes one.
- "Roblox GFX Sitting Pose" left the draft list at about 10:25. Claude did not do it; most likely Sam published it.
- 57-youll-rust.png was replaced by the fixed render at 11:27.
- Ship (HOLD FAST): the first full render had spray like rice grains and a headless lookout (backup `work/night/ship/first-final.png`). Both fixed in `night/ship.py`; second full render stopped on 27 Dec because Sam said stop. To finish: queue line `WD=.55 PS=.042 DN=.8 ship 56` (about 50 min), check, export as 54-hold-fast.
- Print version of moongate rendered and exported 13:22.

Text ready for the three pictures that wait for a draft slot (board Roblox Posters and Monsters, usual link and tags, usual ending):
Sam said on 27 Dec: keep these three here, do not draft them for now.
- 65-this-too-shall-pass (`refs/up/teacup.jpg`). Title: This Too Shall Pass, Storm in a Teacup Poster Roblox Style Wall Art. Description: This too shall pass. It feels like an ocean, but it is only a teacup, and the cat is not worried. Alt text: A small blocky sailor in a red hat and a ginger cat ride a paper boat on wild waves inside a giant blue and white teacup, under a storm cloud with lightning. The tea tag reads: This too shall pass.
- 57-youll-rust (`refs/up/rust.jpg`, export the second render first). Title: You'll Rust, Cute Giant Robot in the Rain Poster Roblox Style. Description: You'll rust, she said, and held up the smallest umbrella in the city. Alt text: A giant old robot sits in a rainy neon street and lifts a small blocky girl in a yellow raincoat on its palm. She holds a red umbrella over its head. A cat sits in front.
- 54-hold-fast (`refs/up/ship.jpg`). Title: Hold Fast, Pirate Ship and Giant Wave Poster Roblox Style Wall Art. Description: No wave is taller than nerve. The sea stood up, so the captain stood up too. Alt text: A blocky pirate captain in a red coat raises a cutlass on the bow of a wooden ship with a golden hooded figurehead, under a giant curling turquoise wave at sunset. The title reads: Hold Fast. No wave is taller than nerve.
