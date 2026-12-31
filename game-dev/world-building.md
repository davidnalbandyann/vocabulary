<!-- status: done -->
# World building

## World partition

![A game map from above, player in the center. Bad: One giant level: all 64 cells in memory. Good: Split in cells: only 9 near the player load.](images/world-building/world-partition.png)

**Look at:** the green cells and the memory bar. Only the area near the player is loaded.

**What it is:** Cutting a large world into cells that load and unload as you move.

**When to use it:** Use it for open worlds. Small levels can load all at once.

**Typical value:**

- **Sourced:** in Unreal Engine, streaming goes by distance, and data layers filter it further ([Epic, World Partition](https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine)).
- **Rule of thumb:** cells of 64 to 256 m, loaded 2 to 3 cells ahead. Slowest loading time × top speed must be less than that distance.

**Prompt phrase:**

```text
Split the 4 × 4 km world into 128 m cells, load within 300 m, show simple versions beyond, and start loading in the direction of travel.
```

**Neighboring words:** *streaming* (loading while playing), *cell* (one piece of the map), *HLOD* (one simple model for a whole far area)

<sub>[Example source](examples/world_building.py)</sub>

## Floating origin

![A ship 16 km from the center of the map. Bad: Position numbers run out: the hull zigzags. Good: World shifts back to zero: the hull is smooth.](images/world-building/floating-origin.png)

**Look at:** the hull of the ship. Far from zero it breaks into steps.

**What it is:** Moving the whole world back toward zero when the player gets far away.

**When to use it:** Use it for flying, sailing, and space games, or use double-precision numbers.

**Typical value:**

- **Sourced:** Godot recommends at most 4,096 units for first-person and 8,192 for third-person games with normal precision ([Godot, Large world coordinates](https://docs.godotengine.org/en/stable/tutorials/physics/large_world_coordinates.html)).
- **Rule of thumb:** shift the world each time the camera is 1 to 4 km from zero. Include particles, trails, and physics.

**Prompt phrase:**

```text
When the player is 2,048 m from the origin, shift all objects, particles, and physics back in one frame, and keep the true position in 64-bit.
```

**Neighboring words:** *floating point* (how computers store decimals), *precision* (the smallest step it can store), *camera-relative rendering* (drawing with the camera as zero)

<sub>[Example source](examples/world_building.py)</sub>

## Hydraulic erosion

![A mountain made from noise. Bad: Raw noise: soft lumps, no water ever ran here. Good: Eroded: sharp ridges, valleys, washed-out soil.](images/world-building/hydraulic-erosion.png)

**Look at:** the slopes. On the right water has cut channels and sharp ridges.

**What it is:** Simulating rain that carries soil downhill and drops it in the valleys.

**When to use it:** Use it on every mountain made from noise. Flat land needs little.

**Typical value:**

- **Sourced:** droplet methods follow one drop at a time and need hundreds of thousands of them ([University of Illinois, Erosion](https://cs418.cs.illinois.edu/website/text/erosion.html)).
- **Rule of thumb:** use 100,000 or more drops for a 512 × 512 map, each running 30 to 60 steps.

**Prompt phrase:**

```text
Erode the height map with 200,000 droplets of 50 steps, then save flow and soil maps to place rock, gravel, and grass.
```

**Neighboring words:** *height map* (a picture of heights), *thermal erosion* (loose rock sliding down), *flow map* (where the water ran), *sculpting* (shaping land by hand with brushes)

<sub>[Example source](examples/world_building.py)</sub>

## Procedural content generation

![A village placed by rules. Bad: Random points: houses in the river, on the road. Good: Rules: along the road, off water, facing it.](images/world-building/procedural-content-generation.png)

**Look at:** the houses. On the right each one stands by the road and faces it.

**What it is:** Building parts of the world from rules instead of placing them by hand.

**When to use it:** Use it for forests, villages, and streets. Place the important spots by hand.

**Typical value:**

- **Rule of thumb:** let rules do about 80%, and hand work the 20% players remember. Always save the seed.

**Prompt phrase:**

```text
Generate the village with rules: houses 8 m from the road and facing it, 15 m from water, none on slopes over 12 degrees, seed 5. The square is placed by hand.
```

**Neighboring words:** *seed* (a number that gives the same result again), *constraint* (a rule that must hold), *mask* (an area where rules are off)

<sub>[Example source](examples/world_building.py)</sub>

## Data layers

![The same square before and after a story event. Bad: Two full copies of the level to keep in sync. Good: One level with a layer switched on.](images/world-building/data-layers.png)

**Look at:** the switches. One level shows both versions.

**What it is:** Groups of objects in one level that can be switched on or off.

**When to use it:** Use them for story changes, seasons, and day or night versions.

**Typical value:**

- **Sourced:** in Unreal Engine they can be switched while playing, for quests and events ([Epic, Data Layers](https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-data-layers-in-unreal-engine)).
- **Rule of thumb:** keep 3 to 10 with clear names. Anything shared belongs in the base.

**Prompt phrase:**

```text
Put the peaceful market and the attack in two data layers over one base level. Switch them during the cutscene, when the player can't see.
```

**Neighboring words:** *base layer* (what is always there), *game state* (what has happened so far), *variant* (another version)

<sub>[Example source](examples/world_building.py)</sub>

## Level instances

![Adding a chimney to a house used 6 times. Bad: Copies: the edit reaches only one house. Good: Instances: edit once, all six change.](images/world-building/level-instances.png)

**Look at:** the chimneys. On the right one edit changed all six houses.

**What it is:** One saved group of objects placed many times, where every copy follows the original.

**When to use it:** Use them for houses, camps, and rooms that repeat.

**Typical value:**

- **Sourced:** Unreal Engine lets you place and repeat such a level across the world ([Epic, Level Instancing](https://dev.epicgames.com/documentation/en-us/unreal-engine/level-instancing-in-unreal-engine)).
- **Rule of thumb:** turn a group into an instance on its third use, and allow small changes of color and props per copy.

**Prompt phrase:**

```text
Make the cottage a level instance with 4 roof colors and 3 prop sets, so a fix to the door reaches all 40 cottages.
```

**Neighboring words:** *prefab* (the same idea in Unity), *override* (a change in one copy only), *nested* (an instance inside another)

<sub>[Example source](examples/world_building.py)</sub>

## Spline tool

![A fence along a winding path. Bad: Straight pieces by hand: gaps and overlaps. Good: Spline: posts and rails follow the curve.](images/world-building/spline-tool.png)

**Look at:** the fence. The right follows the path with even spacing.

**What it is:** Placing or bending objects along a smooth curve you can edit.

**When to use it:** Use it for fences, roads, rivers, pipes, and walls.

**Typical value:**

- **Rule of thumb:** one control point per 5 to 15 m. Place posts by real distance along the curve, not by curve steps.

**Prompt phrase:**

```text
Build the fence on a spline: a post every 2.4 m along its length, rails bent between them, and everything set on the ground.
```

**Neighboring words:** *control point* (a point you drag), *tangent* (the direction at a point), *arc length* (real distance along a curve)

<sub>[Example source](examples/world_building.py)</sub>

## Road generation

![A road from the valley to the pass. Bad: Straight up the slope: far too steep to drive. Good: Steep ground costs more: the road winds up.](images/world-building/road-generation.png)

**Look at:** the lines of equal height. The right road crosses them gently.

**What it is:** Finding a road's route by counting steep ground as more expensive.

**When to use it:** Use it for mountain roads, paths, and trails.

**Typical value:**

- **Rule of thumb:** roads up to about 8 to 12% steep and footpaths up to 20%. Flatten the ground 2 to 3 m on each side.

**Prompt phrase:**

```text
Route the road with a cost that rises sharply above 10% slope, allow hairpin turns, then smooth it and cut it into the terrain.
```

**Neighboring words:** *A\** (a way to find the cheapest route), *grade* (steepness in percent), *switchback* (a sharp turn on a slope)

<sub>[Example source](examples/world_building.py)</sub>

## Blockout

![Testing a jump before the art is made. Bad: Art first: the gap is too wide, work is wasted. Good: Blockout: plain boxes prove the jump works.](images/world-building/blockout.png)

**Look at:** the gap. The right was tested with boxes before anyone made art.

**What it is:** A playable level made of plain boxes, to test sizes and flow.

**When to use it:** Use it at the start of every level, until it is fun without art.

**Typical value:**

- **Sourced:** Godot names this prototyping as a main use of its simple solid shapes ([Godot, CSG tools](https://docs.godotengine.org/en/stable/tutorials/3d/csg_tools.html)).
- **Rule of thumb:** draw a 1 m grid on every box. Player 1.8 m, door 2.2 m, corridor at least 2 m.

**Prompt phrase:**

```text
Block out the level with 1 m grid boxes. Test that every jump can be made with 20% to spare before adding any art.
```

**Neighboring words:** *greybox* (another name), *metrics* (fixed sizes for doors, jumps, and cover), *art pass* (replacing boxes with final models)

<sub>[Example source](examples/world_building.py)</sub>

## Landmark

![Standing at a crossroads in the hills. Bad: Every direction looks alike. Good: One tall tower: always know where to go.](images/world-building/landmark.png)

**Look at:** the tower. It shows the way without a map.

**What it is:** A tall, unique object that players can see from far away and use to find their way.

**When to use it:** Use one main landmark per area, and smaller ones for villages and crossings.

**Typical value:**

- **Rule of thumb:** it should be visible from 60 to 70% of the area, at least 3 times taller than what stands around it, with its own shape.

**Prompt phrase:**

```text
Place one lighthouse visible from most of the island, 4 times taller than the trees, and lead the first path straight toward it.
```

**Neighboring words:** *weenie* (Walt Disney's word for it), *vista* (a planned wide view), *orientation* (knowing where you are)

<sub>[Example source](examples/world_building.py)</sub>

## Signposting

![A climbable wall in a canyon. Bad: All rock looks the same: where do I climb?. Good: Pale worn edges mark the way up.](images/world-building/signposting.png)

**Look at:** the pale edges. On the right the way up is easy to find.

**What it is:** Hints built into the world that show where to go and what can be used.

**When to use it:** Use it for climbing, exits, and tools. Keep one sign for one meaning.

**Typical value:**

- **Rule of thumb:** use one color or shape for one action through the whole game, with light and wear before paint.

**Prompt phrase:**

```text
Mark climbable ledges with pale, worn edges and scratches, the same in the whole game. Put a torch at each correct turn.
```

**Neighboring words:** *affordance* (when a thing's look shows its use), *breadcrumbs* (a trail of small rewards), *leading lines* (lines that guide the eye)

<sub>[Example source](examples/world_building.py)</sub>

## Environmental storytelling

![An abandoned camp the player finds. Bad: A note explains it: "A bear attacked us". Good: Torn tent, claw marks, dropped lantern.](images/world-building/environmental-storytelling.png)

**Look at:** the camp. On the right you can work out what happened.

**What it is:** Telling a story through things left in a place, not through text.

**When to use it:** Use it for past events. Players enjoy putting it together themselves.

**Typical value:**

- **Sourced:** a well-known GDC 2010 talk says it works because players join the clues themselves ([Smith and Worch, What Happened Here?](https://www.gdcvault.com/play/1012647)).
- **Rule of thumb:** use 3 to 5 clues that show who, what, and in which direction. One clue should surprise.

**Prompt phrase:**

```text
Show that a bear drove the campers away: torn tent, claw marks at 2 m height, a dropped lantern still lit, and tracks leading into the forest. No text.
```

**Neighboring words:** *vignette* (one small told scene), *prop* (an object placed for meaning), *implied narrative* (a story you conclude)

<sub>[Example source](examples/world_building.py)</sub>

## Set dressing

![A blacksmith workshop. Bad: Only the big pieces: a showroom. Good: Tools, soot, coal, and wear: someone works here.](images/world-building/set-dressing.png)

**Look at:** the workshop. The right has tools, soot, coal, and scraps.

**What it is:** Adding the small objects and marks that make a place look used.

**When to use it:** Use it after the layout is fixed. Put the most where players stop.

**Typical value:**

- **Rule of thumb:** ask who works here, what they did last, and what gets dirty. 60% large shapes, 30% medium, 10% small.

**Prompt phrase:**

```text
Dress the forge as if the smith left a minute ago: a hot blade on the anvil, soot above the fire, coal on the floor, tools hung by size.
```

**Neighboring words:** *hero prop* (the one important object), *wear* (marks of use), *clutter* (small loose things)

<sub>[Example source](examples/world_building.py)</sub>

## Prop clustering

![Barrels and crates in a harbor yard. Bad: Spread evenly: a grid, like a warehouse list. Good: Clusters: big, medium, small, then open floor.](images/world-building/prop-clustering.png)

**Look at:** the crates. The right has groups of different sizes and free floor.

**What it is:** Placing objects in uneven groups of large, medium, and small, with empty space between.

**When to use it:** Use it for crates, rocks, plants, and furniture.

**Typical value:**

- **Rule of thumb:** groups of 3 to 7, touching or overlapping, with at least one group's width of empty floor between them.

**Prompt phrase:**

```text
Group the harbor props: one big crate, two medium, and three small per cluster, turned 5 to 20 degrees, with clear floor for walking.
```

**Neighboring words:** *negative space* (empty area), *rule of odds* (groups of 3 or 5 look natural), *visual rest* (a calm area for the eye)

<sub>[Example source](examples/world_building.py)</sub>

## Value hierarchy

![A knight in front of a castle. Bad: All mid tones: the knight gets lost. Good: Dark hero, mid castle, light sky.](images/world-building/value-hierarchy.png)

**Look at:** squint at both. Only the right still shows the knight.

**What it is:** Keeping light and dark apart, so the most important thing stands out first.

**When to use it:** Check it on every main view by turning the picture gray.

**Typical value:**

- **Rule of thumb:** use three groups: background, middle, and subject, each at least 20 to 25% apart in brightness.

**Prompt phrase:**

```text
Keep three value groups: sky at 85%, castle at 60%, hero at 15%. Check the view in gray at thumbnail size.
```

**Neighboring words:** *value* (how light or dark), *contrast* (the size of the difference), *squint test* (half closing your eyes to check)

<sub>[Example source](examples/world_building.py)</sub>

## Silhouette readability

![Four enemies as black shapes. Bad: Same outline four times: which one is which?. Good: Four outlines: known at a glance.](images/world-building/silhouette-readability.png)

**Look at:** the four black shapes. On the right each has its own outline.

**What it is:** Making characters recognizable by outline alone.

**When to use it:** Use it for enemies, classes, and items seen from far away or in motion.

**Typical value:**

- **Rule of thumb:** test at 32 to 64 px high in black. Change overall shape and pose before details.

**Prompt phrase:**

```text
Give the archer, brute, mage, and wolf outlines you can tell apart in black at 48 px: thin and tall, wide and low, cone, and four legs.
```

**Neighboring words:** *shape language* (round is friendly, pointed is dangerous), *profile* (the side view), *read* (how fast you understand it)

<sub>[Example source](examples/world_building.py)</sub>

## Scale reference

![A stone gate in the desert. Bad: Nothing to compare: it could be 3 m or 60 m. Good: A door, steps, and a traveler: it is huge.](images/world-building/scale-reference.png)

**Look at:** the small door and the traveler. They make the gate huge.

**What it is:** Something of known size placed beside a large object, so its size can be felt.

**When to use it:** Use it for big buildings, monsters, and views.

**Typical value:**

- **Rule of thumb:** use at least two: a person, a door, steps, birds, or trees. Add haze for real distance.

**Prompt phrase:**

```text
Show the gate is 60 m high: a 2 m door at its foot, a traveler on the path, small windows, birds near the top, and light haze.
```

**Neighboring words:** *human scale* (sizes that fit people), *aerial perspective* (far things turn pale), *texel density* (how fine textures are per meter)

<sub>[Example source](examples/world_building.py)</sub>

## Color script

![Five chapters of one adventure. Bad: Same colors in every chapter: no change of mood. Good: Each chapter has its own color and mood.](images/world-building/color-script.png)

**Look at:** the row of chapters. On the right you can feel the story without words.

**What it is:** A row of small pictures that plans the main colors of each part of a story.

**When to use it:** Make it before the final art and lighting, for the whole game.

**Typical value:**

- **Rule of thumb:** 1 main color, 1 second color, and 1 accent per chapter. Save the strongest contrast for the climax.

**Prompt phrase:**

```text
Plan five chapters: home gold, forest green, loss blue-gray, fire red and black, return pink and violet. The red appears only once.
```

**Neighboring words:** *palette* (a chosen set of colors), *mood* (the feeling of a scene), *accent* (a small strong color)

<sub>[Example source](examples/world_building.py)</sub>

## Sightline

![Coming around a corner into a plaza. Bad: A wagon blocks the view of the exit. Good: Clear line of sight to the gate.](images/world-building/sightline.png)

**Look at:** the colored wedge. On the right nothing stands in it.

**What it is:** What the player can see from a certain spot, and what blocks it.

**When to use it:** Check it at doors, corners, and points where players arrive.

**Typical value:**

- **Rule of thumb:** the next goal should be visible within 1 or 2 seconds of entering. In shooting games, few lines should be longer than about 50 m.

**Prompt phrase:**

```text
From the corner, keep a clear view of the lit gate. Move the wagon to the side and leave the fountain out of the line.
```

**Neighboring words:** *framing* (using shapes around a goal), *cover* (things to hide behind), *reveal* (the moment something comes into view)

<sub>[Example source](examples/world_building.py)</sub>

## Navigation mesh

![A guard walks from the door to the fire. Bad: Straight line: the guard gets stuck at a table. Good: Navmesh: walkable area known, path goes around.](images/world-building/navigation-mesh.png)

**Look at:** the pale green floor. It stops short of the tables, and the path stays on it.

**What it is:** A simple map of flat shapes that marks where characters can walk.

**When to use it:** Use it for walking enemies and companions. Flying ones need another method.

**Typical value:**

- **Sourced:** Godot shrinks the mesh by the character's radius, so it has room ([Godot, Navigation meshes](https://docs.godotengine.org/en/stable/tutorials/navigation/navigation_using_navigationmeshes.html)).
- **Rule of thumb:** radius 0.4 to 0.5 m, step height 0.3 to 0.4 m, and slope up to 45°. Rebuild only the parts that change.

**Prompt phrase:**

```text
Bake a navmesh for a 0.45 m radius and 45 degree slopes. Doors are links, and mud costs 3 times more than road.
```

**Neighboring words:** *pathfinding* (finding a route), *agent* (a character that walks), *link* (a jump or ladder between two areas)

<sub>[Example source](examples/world_building.py)</sub>

## Lock and key

![Order of rooms in a small dungeon. Bad: Key first, then the door: no goal, no surprise. Good: Door first: the player remembers it, then returns.](images/world-building/lock-and-key.png)

**Look at:** the order. The right shows the door before the key.

**What it is:** Showing something closed first and giving the way to open it later.

**When to use it:** Use it in dungeons and adventures. A new skill can be the key.

**Typical value:**

- **Rule of thumb:** show the lock at least one room earlier, and keep 1 to 3 open locks in the player's mind.

**Prompt phrase:**

```text
Show the red door in the first hall. The key lies behind two rooms, and a shortcut leads back to the door within 20 seconds.
```

**Neighboring words:** *gating* (stopping players until they have something), *backtracking* (going back), *shortcut* (a quick way that opens later)

<sub>[Example source](examples/world_building.py)</sub>

## Intensity curve

![How tense each minute of a mission is. Bad: Always at maximum: players get numb and tired. Good: Peaks with rests: each peak is higher.](images/world-building/intensity-curve.png)

**Look at:** the peaks and the rests. On the right each peak is higher than the last.

**What it is:** A plan of how tense each minute should be.

**When to use it:** Use it for missions, chapters, and whole games.

**Typical value:**

- **Rule of thumb:** follow 2 to 4 minutes of tension with 0.5 to 1.5 minutes of calm. The first peak comes early, the highest near 85 to 90%.

**Prompt phrase:**

```text
Plan a 20 minute mission: small fight at 5, chase at 10, camp at 14, boss at 17 to 18, and a calm last minute.
```

**Neighboring words:** *beat* (one event), *breather* (a quiet part), *climax* (the highest point)

<sub>[Example source](examples/world_building.py)</sub>
