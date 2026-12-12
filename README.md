# Extreme Mutant League Football

A gore and personality update for Mutant League Football (Sega Genesis / Mega Drive) by RetchERezzed.

![Montage](SCREENSHOTS/XMLF_v1.0_montage.gif)

## What's in it

**Gore**
- Explosion deaths throw flesh chunks and bones that land beside the body and stay with the blood pool
- Brutes and trolls bleed when tackled, knocked down and killed; pools grow under the dead
- Every big tackle throws a small spray that flies and lands: blood, dark fluid from robots, bone chips from skeletons
- Blood, oil and bone-dust stains stay on the field where players died, until halftime
- Fire-pit deaths leave charred lumps and rising embers
- Robots leak dark fluid instead of blood; skeletons never bleed
- New debris art drawn at the game's own sprite scale, in its outlined pixel style and in colors that match every team
- Body parts add up: no death shows a second head, extra limbs or extra eyes

**Extreme rules**
- Death Index ANNIHILATION hits twice as hard: about three times as many deaths
- With RESERVES on, each team gets 250 extra reserves every half, so a game never ends in a forfeit

**Death replays**
- When a player or the ref dies, the instant replay runs by itself after the whistle
- About 5 to 6 seconds, slowed down, starting just before the death; any button skips it

**Coaches and refs**
- 89 new lines in each coach's voice for halftime, pre-game, wins, losses, the kill-the-ref advice and the refs
- Fixes an original bug: the "losing badly" halftime speeches never appeared; now they play when you trail by more than 10

**Title screen**
- New EXTREME title logo

Teams, fields, hazards, AI and controls are unchanged.

| | | |
|---|---|---|
| ![](SCREENSHOTS/01_title.png) | ![](SCREENSHOTS/02_team_select.png) | ![](SCREENSHOTS/03_options_annihilation_reserves.png) |
| ![](SCREENSHOTS/04_cemetery_field_intro.png) | ![](SCREENSHOTS/05_coach_line.png) | ![](SCREENSHOTS/06_cemetery_stains.png) |
| ![](SCREENSHOTS/07_cemetery_tackle_spray.png) | ![](SCREENSHOTS/08_ice_troll_death.png) | ![](SCREENSHOTS/09_battle_field_skeleton_death.png) |
| ![](SCREENSHOTS/10_cemetery_auto_replay.png) | ![](SCREENSHOTS/11_ice_bone_dust_stains.png) |  |

## How to apply

Download `XMLF_v1.0.bps` from the release and apply it to a clean ROM with any BPS patcher (Floating IPS, beat or Rom Patcher JS).

- Clean ROM: Mutant League Football (USA, Europe), 1,048,576 bytes, CRC32 `DCE29C9D`
- Result: 4,194,304 bytes, CRC32 `19F8690E`

Set the Death Index to ANNIHILATION and RESERVES to ON for the full carnage.

## Known limits

- Tested in the BlastEm and PicoDrive emulators; not yet tested on real hardware or flash carts
- A reserve that comes in for a fallen player has that player's name and portrait
- Full seasons, playoffs, passwords and 2-player matches have not been played through

No ROMs are included. `SOURCE/build.py` rebuilds the result byte for byte from the clean ROM.
