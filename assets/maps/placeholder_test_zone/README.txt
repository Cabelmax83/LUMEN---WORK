Forest Ground Lite, 32 px (free sample)
=======================================

A free sample of the top-down forest set "Forest Ground and Nature, 32 px": grass, a dirt path with its edge tiles, two trees, a bush, a rock and a few small decals, at 32 x 32 px a tile.
The pictures are plain PNG files and work in any engine. The Tiled tilesets (.tsx) and the example map (.tmx) are an extra for Tiled users.
The full pack adds dark grass and flagstone ground, more trees, bushes and rocks, a traveller's camp with its props, more decals, the very old elder tree and two more maps.

Where the files are
  ground_fills.png, ground_edges.png   the ground tiles (32 x 32 px each, in a grid; ground_edges.png is 8 tiles wide and 3 tall)
  nature/                              every piece and decal as its own PNG, and a NAME_shadow.png for each piece (the shadow is a separate soft picture; decals have none)
  nature_shadowed/                     the same pieces with their shadow already baked into the picture (ready to place), and the decals
  ground_fills.tsx, ground_edges.tsx, nature.tsx, nature_shadowed.tsx   Tiled tilesets for the pictures above
  forest_path_map.tmx                  example map for Tiled
  previews/                            pictures of the map, at 1:1 and enlarged 3 times

What is in the pack
  Ground, 32 x 32 px tiles
    ground_fills.tsx      Grass, four tiles that fit together in any order. Lay them everywhere as the base; dirt goes on top of it.
    ground_edges.tsx      Dirt with 14 edge shapes and four fill variants, one terrain set ("Dirt edge"). In Tiled, pick the terrain and paint with the Terrain Brush: the edges draw themselves.
                          The edges are soft (a fade of one or two pixels), so the layers need normal alpha blending.
  Standing pieces (object layers), size in pixels
    Trees: oak_1 (84 x 88), pine (68 x 93).   Bush: bush_round (32 x 28).   Rock: rock_medium (30 x 23).
  Decals (small pictures with no shadow; place them on the ground with their bottom centre on the spot)
    tuft_1 (20 x 12), tuft_2 (14 x 13), flowers_yellow (26 x 18) (grass); pebbles_1 (16 x 9) (for the dirt path).
  Example map for Tiled (24 x 16 tiles, 768 x 512 px): forest_path_map.tmx, a winding dirt path through a forest. Open it and everything is already set up.
    The map uses the adjustable set (nature.tsx): each piece's shadow is on its own Shadows layer, which you can hide or fade.

Ground edge layout (for engines other than Tiled, or to place edges by hand)
  ground_edges.png is 8 tiles wide and 3 tall (256 x 96 px): one overlay ground (dirt) of 24 slots, numbered 0 to 23.
  A slot's position in the picture: column = slot mod 8, row = slot div 8 (both counted from 0), tile size 32 x 32 px.
    0            empty (nothing is drawn)
    1 to 14      edge shapes (dirt on some corners of the tile, the grass underneath on the others)
    15 to 18     four full dirt tiles: use them for the inside of a patch, in any order
    19 to 23     empty
  Which edge shape: look at the tile's four corners (the points where four tiles meet). Add 1 if the top left corner is dirt, 2 for the top right,
  4 for the bottom left, 8 for the bottom right. The sum is the slot number: for example 3 is the top edge (top left + top right are dirt), 12 is the bottom edge,
  5 is the left edge, 10 is the right edge, 15 is full (use slots 15 to 18). Slots 1, 2, 4 and 8 are the outer corners (one corner only); 7, 11, 13 and 14 are the inner corners.

Two ways to place trees, bushes and rocks (object layers, Insert Tile, key T)

  1. Ready to place: nature_shadowed.tsx
     Each picture already has its shadow in it. Drag one onto the map and you are done.
     Placement: put the picture's bottom centre 16 px (half a tile) below where the foot should stand.
     Example: for a tree to stand on tile column C, row R, place it at x = C * 32 + 16, y = (R + 1) * 32 + 16.
     The shadow cannot be turned off or recoloured. The light comes from the upper left.

  2. Adjustable: nature.tsx
     The plain pieces and the separate *_shadow pictures. Place the piece with its foot on the point where it stands:
     x = C * 32 + 16, y = (R + 1) * 32. Every picture is anchored at the middle of its bottom edge, so snapping puts the foot there.
     Then place the piece's shadow in a Shadows layer under the pieces (a separate object layer drawn first), with its bottom centre at x = the piece's foot x,
     y = the piece's foot y + 4/3 + H / 4, where H is the height of the shadow picture in pixels (round to a whole pixel). The easiest way is to copy a piece and its shadow
     from forest_path_map.tmx together.
     Pieces drawn in "Top Down" order sort by their foot, so overlapping trees are drawn in the right order.
     The Shadows layer can be hidden, faded or replaced for your own lighting. nature.tsx also holds the decals.

  Snapping: turn on View > Snap to Fine Grid and, in Preferences > Interface, set Fine grid divisions to 2. Objects then snap to tile middles and tile corners.

Sizes: keep the pieces at their own size
  These are pixel-size pictures. Place every piece at 100%. Resizing one piece by a part of a whole (for example 70%) smears its pixels; scaling a single piece by 2 or 3
  makes its pixels bigger than the ground's. If you want the game bigger on screen, scale the whole view by a whole number (2 or 3) with nearest filtering.
  Do not flip a picture: the light comes from the upper left.

Recommended setup
  Tile size 32 x 32 px. Use nearest (point) texture filtering and a whole-number zoom.

Tips
  Do not place trees in rows. Trees look natural in groups and gaps, with their crowns overlapping. Put bushes and tufts at the foot of trees. Trees, bushes and rocks stand on grass,
  not on dirt. Put flowers in small clumps; pebbles go on dirt.

Licence
  See LICENSE.txt. Author: judgemon21, https://judgemon21.itch.io
