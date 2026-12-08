# Extreme Mutant League Football

A gore and personality update for Mutant League Football (Sega Genesis / Mega Drive) by RetchERezzed.

![Montage](SCREENSHOTS/XMLF_v1.1_montage.gif)

## What's in it

**Gore**
- Explosion deaths throw gibs (eyeballs, flesh, bones) that land beside the body and stay with the blood pool
- Brutes and trolls bleed when tackled, knocked down and killed; pools grow under the dead
- Fire-pit deaths leave charred lumps and rising embers
- Robots leak dark fluid instead of blood; skeletons never bleed

**Death replays**
- When a player or the ref dies, the instant replay runs by itself after the whistle
- About 5 to 6 seconds, slowed down, starting just before the death; any button skips it

**Coaches and refs**
- 89 new lines in each coach's voice for halftime, pre-game, wins, losses, the kill-the-ref advice and the refs
- Fixes an original bug: the "losing badly" halftime speeches never appeared; now they play when you trail by more than 10

**Title screen**
- New EXTREME title logo

Sports rules, teams, fields, hazards, AI and controls are unchanged.

| | | |
|---|---|---|
| ![](SCREENSHOTS/01_title.png) | ![](SCREENSHOTS/02_explosion_gibs.png) | ![](SCREENSHOTS/03_blood_pool.png) |
| ![](SCREENSHOTS/04_open_field.png) | ![](SCREENSHOTS/05_auto_replay.png) | ![](SCREENSHOTS/06_coach_halftime.png) |

## How to apply

Download `XMLF_v1.1.bps` from the release and apply it to a clean ROM with any BPS patcher (Floating IPS, beat or Rom Patcher JS).

- Clean ROM: Mutant League Football (USA, Europe), 1,048,576 bytes, CRC32 `DCE29C9D`
- Result: 4,194,304 bytes, CRC32 `1236142A`

Raise the Death Index in the options menu to see the gore more often.

## Performance

- No sprite flicker: at most 41 of 80 sprites and 16 of 20 on one line
- Normal play is unchanged at the game's own 30 frames per second limit
- The busiest explosions cost at most 4 extra frames over about 2 seconds; the original game already slows down there

## Known limits

- Tested in the BlastEm and PicoDrive emulators; not yet tested on real hardware or flash carts
- Fire-pit and super-human deaths were checked from the animation data; natural examples happened off screen in testing
- Full seasons, playoffs, passwords and 2-player matches have not been played through

No ROMs are included. `SOURCE/build_v11.py` rebuilds the result byte for byte from the clean ROM.
