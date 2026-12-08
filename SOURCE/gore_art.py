#!/usr/bin/env python3
"""XMLF/XMLH v1.1-dev: new gore debris art, drawn for these games.

Eight 8x8 sprite tiles in the games' own style (1-pixel black outline,
3-step grey shading, flat reds), drawn only with palette indices that are
identical for every team on the player palette line (verified from in-game
CRAM dumps of all teams, re/palettes/ml?_teams/):

  Hockey line 1:   15 black, 12 white, 13 grey, 14 dark grey, 10 red, 1 dark red, 4 brown
  Football line 1: 15 black, 12 white, 13 grey, 14 dark grey, 11 dark red-black,
                   10 blood red (black on the one team whose line holds black there,
                   the same as the game's own blood sprites)

Anatomy: eyeball and flesh only for species with flesh and eyes; bones and
skull chips for flesh and skeletons; bolt, plate and spring only for robots.

Trajectory: debris leaves the body centre on an arc and comes to rest on the
ice/turf beside the body, where it stays for the rest of the death animation.
"""

ART = {
    'eye': [
        '..KKKK..',
        '.KWWWWK.',
        'KWWKKWWK',
        'KWWKKWGK',
        'KWWWWWGK',
        '.KWWGGKR',
        '..KKKKrR',
        '.....rR.'],
    'flesh': [
        '...KK...',
        '.KKRRK..',
        'KRRRRrK.',
        'KRWRRrrK',
        '.KRRrrRK',
        '.KrRRrK.',
        '..KKrK..',
        '....K...'],
    'bone': [
        '.KK.....',
        'KWWK....',
        'KWGWK...',
        '.KWWWK..',
        '..KWGWK.',
        '...KWWWK',
        '....KWGK',
        '.....KK.'],
    'rib': [
        '........',
        '.KKKK...',
        'KWWWWKK.',
        'KGKKWWWK',
        '.K..KKGK',
        '......KK',
        '........',
        '........'],
    'chip': [
        '........',
        '..KKKK..',
        '.KWWWWK.',
        'KWWGWWGK',
        'KWKKWGK.',
        '.KK.KK..',
        '........',
        '........'],
    'bolt': [
        '..KKKK..',
        '.KGWWGK.',
        'KGWDDWGK',
        'KWDKKDWK',
        'KWDKKDGK',
        'KGWDDGDK',
        '.KGGGDK.',
        '..KKKK..'],
    'plate': [
        '.K.KK.K.',
        'KGKGGKGK',
        '.KGWWGK.',
        'KGWDDGGK',
        'KGWDDGDK',
        '.KGGGDK.',
        'KDKDDKDK',
        '.K.KK.K.'],
    'spring': [
        '....KK..',
        '...KGGK.',
        '..KDKKGK',
        '...KGGK.',
        '..KDKKGK',
        '...KGGK.',
        '..KDKK..',
        '...KK...'],
    # fire-pit death (Football $D4698, any body type): charred lumps and embers only
    'char': [
        '........',
        '..KKK...',
        '.KDDDKK.',
        'KDKRDDDK',
        'KDDDKRDK',
        '.KDKDDK.',
        '..KKKK..',
        '........'],
    'ember': [
        '........',
        '...R....',
        '..RrR...',
        '...R..R.',
        '......r.',
        '.R......',
        '.r..R...',
        '........'],
}
ORDER = ['eye', 'flesh', 'bone', 'rib', 'chip', 'bolt', 'plate', 'spring']
PAL = {
    'hockey':   {'.': 0, 'K': 15, 'W': 12, 'G': 13, 'D': 14, 'R': 10, 'r': 1},
    'football': {'.': 0, 'K': 15, 'W': 12, 'G': 13, 'D': 14, 'R': 10, 'r': 11},
}
KINDS = {  # which debris each body type may shed
    'flesh':    ['eye', 'flesh', 'bone', 'flesh', 'rib', 'eye', 'chip', 'flesh'],
    'skeleton': ['bone', 'rib', 'chip', 'bone', 'rib', 'chip', 'bone', 'rib'],
    'robot':    ['bolt', 'plate', 'spring', 'bolt', 'plate', 'spring', 'bolt', 'plate'],
}


def tile(name, game):
    """One 8x8 4bpp tile, rows of 4 bytes, high nibble = left pixel."""
    m = PAL[game]; rows = ART[name]
    assert len(rows) == 8 and all(len(r) == 8 for r in rows), name
    out = bytearray()
    for r in rows:
        for x in range(0, 8, 2):
            out.append((m[r[x]] << 4) | m[r[x + 1]])
    return bytes(out)


def all_tiles(game):
    return b''.join(tile(n, game) for n in ORDER)


def used_indices(game):
    return {PAL[game][c] for n in ORDER for r in ART[n] for c in r} - {0}


# Flight: (vx, vy) per debris slot, in pixels per animation step; gravity 2
# (lands in 4-7 steps; pass a large t for debris already at rest).
VEL = [(-5, -8), (5, -9), (-7, -6), (6, -7), (-4, -10), (4, -8), (-6, -9), (7, -6)]   # wide, high arcs (user: parts should fly more)


def debris_pos(slot, t, box):
    """Top-left of debris `slot` t steps after the burst, relative to the
    sprite origin, given the body's bounding box. Rests on the ground line."""
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    vx, vy = VEL[slot % len(VEL)]
    ground = y1 - 6 + (slot % 3) * 2 - 2
    x, y = cx - 4, cy - 4
    for _ in range(t):
        if y >= ground:
            y = ground
            break
        x += vx; y += vy; vy += 2
    y = min(y, ground)
    return max(-128, min(127, x)), max(-128, min(127, y))


# 16x16 debris clusters (one sprite = several gibs), for frames with little
# sprite room (Hockey's per-frame cap). Items are placed at 8x8 offsets.
CLUSTERS = {
    'flesh':    [('eye', 0, 0), ('flesh', 8, 6), ('bone', 1, 8)],
    'skeleton': [('bone', 0, 0), ('rib', 7, 5), ('chip', 1, 9)],
    'robot':    [('bolt', 0, 1), ('plate', 8, 6), ('spring', 2, 8)],
}


def cluster_tiles(kind, game):
    """16x16 cluster as 4 tiles in VDP order (column-major: TL, BL, TR, BR)."""
    m = PAL[game]; px = [[0] * 16 for _ in range(16)]
    for name, ox, oy in CLUSTERS[kind]:
        for y, row in enumerate(ART[name]):
            for x, c in enumerate(row):
                if c != '.' and 0 <= ox + x < 16 and 0 <= oy + y < 16:
                    px[oy + y][ox + x] = m[c]
    out = bytearray()
    for tx in range(2):
        for ty in range(2):
            for y in range(8):
                r = px[ty * 8 + y][tx * 8: tx * 8 + 8]
                for x in range(0, 8, 2):
                    out.append((r[x] << 4) | r[x + 1])
    return bytes(out)
