# Extreme Mutant League Football

A gore and personality update for Mutant League Football (Sega Genesis / Mega Drive) by RetchERezzed.

![Montage](SCREENSHOTS/XMLF_v1.0_montage.gif)

## What's in it

**Gore**
- Explosion deaths throw brain matter, loops of intestine, flesh chunks and bones that land beside the body and stay with the blood pool
- Brutes and trolls bleed when tackled, knocked down and killed; pools grow under the dead
- Hard tackles draw blood: spray when a body is sent tumbling, then a pool and drops on the ground where it lands; dark fluid from robots, bone chips from skeletons
- Blood, guts, oil and bone stains stay on the field where players died, until halftime: up to 128 per half; every other flesh death leaves a heap of intestines in the blood
- Bones and skulls on the field get kicked around: a player or ref who runs through one knocks it two steps along the turf; the two most recent kicks tumble through the air before they land
- In crowded tackles the gore gives way to the players: added blood and bone pieces draw behind bodies, and when a line holds more sprites than the console can show, a gore piece drops out instead of part of a player
- Robots leak dark fluid instead of blood; skeletons never bleed
- New debris art drawn at the game's own sprite scale, in its outlined pixel style and in colors that match every team
- Body parts add up: no death shows a second head, extra limbs or extra eyes

**Extreme rules**
- Death Index ANNIHILATION hits harder: about a third more deaths than the original
- With RESERVES on, each team gets 250 extra reserves every half, so a game never ends in a forfeit; each reserve comes in under a new name
- New defense Nasty Audible APOCALYPSE, the same on every team: at the line press A, then C for Nasty, then C again; the word APOCALYPSE comes up, and for about 5 seconds after the snap every player on both teams goes after the nearest opponent and tackles them (only the ball carrier and the players you control are left alone); deaths don't stop the play, and when the brawl ends everyone chases the ball and the down ends the normal way; like every Nasty Audible it is used up when called and comes back when the game refills the audibles; it takes the place of Kill Ref on defense, and Kill Ref is still Nasty Audible C on offense

**Death replays**
- When a player or the ref dies, the instant replay runs by itself after the whistle
- About 5 to 6 seconds, slowed down, starting just before the death; any button skips it

**Coaches and refs**
- 89 new lines in each coach's voice for halftime, pre-game, wins, losses, the kill-the-ref advice and the refs
- Fixes an original bug: the "losing badly" halftime speeches never appeared; now they play when you trail by more than 10

**Title screen**
- New EXTREME title logo
- The setup menu says BLOODBOWL and RESUME BLOODBOWL in place of PLAYOFFS and CONTINUE PLAYOFFS

Teams, fields, hazards and controls are unchanged, and so is the AI outside an APOCALYPSE down.

| | | |
|---|---|---|
| ![](SCREENSHOTS/01_title.png) | ![](SCREENSHOTS/16_bloodbowl_menu.png) | ![](SCREENSHOTS/03_options_annihilation_reserves.png) |
| ![](SCREENSHOTS/04_cemetery_field_intro.png) | ![](SCREENSHOTS/05_monster_field_pile_deaths.png) | ![](SCREENSHOTS/06_hump_dome_deaths.png) |
| ![](SCREENSHOTS/07_hump_dome_stains_late_half.png) | ![](SCREENSHOTS/08_ice_field_deaths.png) | ![](SCREENSHOTS/09_monster_field_tackle_spray.png) |
| ![](SCREENSHOTS/10_hump_dome_auto_replay.png) | ![](SCREENSHOTS/11_reserve_kill_message.png) | ![](SCREENSHOTS/12_substitution_page_reserve.png) |

**Deaths**

| | |
|---|---|
| ![](SCREENSHOTS/XMLF_v1.0_death.gif) | ![](SCREENSHOTS/XMLF_v1.0_bloody_death.gif) |

**APOCALYPSE** (defense Nasty Audible: A, C, C at the line)

| | |
|---|---|
| ![](SCREENSHOTS/15_apocalypse_audible.png) | ![](SCREENSHOTS/XMLF_v1.0_apocalypse.gif) |

**Kicked bones** (a skull and bone knocked along as players run through)

![](SCREENSHOTS/13_kicked_bones.png)

**Gore behind bodies in tackles** (before / after)

![](SCREENSHOTS/14_tackle_gore_behind_bodies.png)

## How to apply

Download `XMLF_v1.0.bps` from the release and apply it to a clean ROM with any BPS patcher (Floating IPS, beat or Rom Patcher JS).

- Clean ROM: Mutant League Football (USA, Europe), 1,048,576 bytes, CRC32 `DCE29C9D`
- Result: 4,194,304 bytes, CRC32 `B25296B8`

Set the Death Index to ANNIHILATION and RESERVES to ON for the full carnage.

## Known limits

- Tested in the BlastEm, PicoDrive and Genesis Plus GX emulators; not yet tested on real hardware or flash carts
- Reserve names repeat after 60 reserves on one team
- Playoffs, passwords, 2-player games and the APOCALYPSE audible were tested in emulators with scripted input, not by hand

No ROMs are included. `SOURCE/build.py` rebuilds the result byte for byte from the clean ROM.

---

Unofficial fan project. Ownership, reuse and warranty: [legal notice](LEGAL.md)
