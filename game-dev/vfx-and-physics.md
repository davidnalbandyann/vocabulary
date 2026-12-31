<!-- status: done -->
# Effects and physics

## Particle system

![A campfire at night. Bad: One particle type: orange balls floating up. Good: Flames, embers, and smoke, each with its own life.](images/vfx-and-physics/particle-system.gif)

**Look at:** the layers. The left has one kind of dot, the right has flames, embers, and smoke.

**What it is:** Many tiny pictures that are born, move, change, and die by rules.

**When to use it:** Use it for fire, smoke, dust, rain, and magic.

**Typical value:**

- **Sourced:** in Godot, each particle has a lifetime, and curves can change its values over time ([Godot, Particle properties](https://docs.godotengine.org/en/stable/tutorials/3d/particles/properties.html)).
- **Rule of thumb:** build an effect from 3 to 5 layers. A campfire: flames 0.6 seconds, embers 2 seconds, smoke 4 seconds.

**Prompt phrase:**

```text
Make a campfire from 4 emitters: flames (0.6 s), embers (2 s, with turbulence), smoke (4 s, growing and fading), and a flickering light.
```

**Neighboring words:** *emitter* (the source of the particles), *lifetime* (how long one lives), *spawn rate* (how many per second)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## GPU particles

![Code that moves 200,000 snowflakes. Bad: CPU loop: 200,000 updates sent every frame. Good: Compute shader: data never leaves the GPU.](images/vfx-and-physics/gpu-particles.png)

**Look at:** the marked lines. The left updates and uploads everything each frame, the right keeps it on the graphics card.

**What it is:** Particles that are moved and drawn on the graphics card, without the processor.

**When to use it:** Use them for thousands to millions of particles. Use CPU particles when the game must know where each one is.

**Typical value:**

- **Sourced:** Godot says moving the work to the GPU brings a massive gain in speed ([Godot, 3D particle system](https://docs.godotengine.org/en/stable/tutorials/3d/particles/creating_a_3d_particle_system.html)).
- **Rule of thumb:** under about 1,000 simple particles, either way is fine.

**Prompt phrase:**

```text
Simulate 200,000 snowflakes in a compute shader and draw them straight from the buffer. Collide with the depth buffer.
```

**Neighboring words:** *compute shader* (a program for general work on the GPU), *dispatch* (starting it), *readback* (sending results to the CPU, which is slow)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Flipbook texture

![An explosion made of one sprite. Bad: One still picture: it only grows and fades. Good: Flipbook: 24 drawn frames play in order.](images/vfx-and-physics/flipbook-texture.gif)

**Look at:** the shape of the blast. The left only grows and fades. The right rolls and turns into smoke.

**What it is:** One picture that holds many animation frames, played one after another.

**When to use it:** Use it for explosions, smoke, and splashes that would be too slow to simulate live.

**Typical value:**

- **Rule of thumb:** use 8 × 8 frames in a 2048 px texture, and blend between frames with motion vectors.

**Prompt phrase:**

```text
Play an 8 × 8 flipbook of a simulated explosion over 1.2 seconds, with motion-vector blending, a random start angle, and heat from a color ramp.
```

**Neighboring words:** *sprite sheet* (another name), *frame blending* (mixing two frames), *color ramp* (colors chosen by a value such as heat)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Soft particles

![Dust rolling through a ruined temple. Bad: Hard cut where each dust card meets the stone. Good: Soft particles: dust fades out near surfaces.](images/vfx-and-physics/soft-particles.png)

**Look at:** the line where the dust meets the floor and the columns.

**What it is:** Particles that fade out where they come close to a solid surface.

**When to use it:** Use them for smoke, dust, and fog. Sparks and rain don't need them.

**Typical value:**

- **Sourced:** Godot calls this proximity fade ([Godot, Standard material 3D](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html)).
- **Rule of thumb:** fade over 0.3 to 1 m, about a quarter of the particle's size.

**Prompt phrase:**

```text
Fade dust particles over 0.6 m where they touch scene depth, and also within 1 m of the camera.
```

**Neighboring words:** *depth fade* (another name), *hard edge* (the cut you want to avoid), *camera fade* (fading near the lens)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Particle lighting

![Smoke drifting past a lamp. Bad: Unlit smoke: gray fog, the lamp has no effect. Good: Lit smoke: warm on the lamp side, dark behind.](images/vfx-and-physics/particle-lighting.png)

**Look at:** the smoke near the lamp. On the right it is warm on one side and dark on the other.

**What it is:** Smoke and dust that react to the lights and shadows around them.

**When to use it:** Use it for smoke, steam, and dust. Fire and sparks make their own light.

**Typical value:**

- **Rule of thumb:** use six pre-made light directions for thick smoke, and simple per-particle light for thin dust.

**Prompt phrase:**

```text
Light the smoke with six-way lightmaps, so it picks up the lamp's warm side and a dark far side, and let it receive shadows.
```

**Neighboring words:** *six-way lighting* (smoke pictures lit from six sides), *normal map* (fakes roundness on a flat card), *self-shadowing* (smoke that darkens itself)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Premultiplied alpha

![A torch flame with smoke, in daylight. Bad: All additive: the smoke glows like a ghost. Good: Premultiplied: flame adds light, smoke blocks.](images/vfx-and-physics/premultiplied-alpha.png)

**Look at:** the smoke against the sky. The left glows, the right is dark as it should be.

**What it is:** A way to blend that lets one material both add light and cover what is behind.

**When to use it:** Use it when fire and smoke share one effect or one texture.

**Typical value:**

- **Rule of thumb:** color is multiplied by alpha beforehand. Alpha 0 adds light like fire, alpha 1 covers like smoke.

**Prompt phrase:**

```text
Use one premultiplied-alpha material for the torch: flames output alpha 0, smoke outputs alpha up to 0.8, and the change follows age.
```

**Neighboring words:** *additive* (only adds light), *alpha blend* (only covers), *sorting* (drawing far particles first)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Ribbon trail

![A sword swing, one frame. Bad: Sword only: the swing is hard to follow. Good: Ribbon trail: the whole arc is visible.](images/vfx-and-physics/ribbon-trail.png)

**Look at:** the path of the sword. On the right one frame shows the whole swing.

**What it is:** A strip that follows a moving point and fades behind it.

**When to use it:** Use it for swords, arrows, tire marks, and dashes.

**Typical value:**

- **Sourced:** Godot has ribbon trails for particles ([Godot, Particle trails](https://docs.godotengine.org/en/stable/tutorials/3d/particles/trails.html)).
- **Rule of thumb:** keep it 0.1 to 0.2 seconds long, brightest at the blade, and only during the strike.

**Prompt phrase:**

```text
Add a ribbon trail to the sword during the strike frames only: 0.12 seconds long, white at the blade, fading to blue.
```

**Neighboring words:** *afterimage* (faded copies of a character), *tessellation* (extra points so curves stay smooth), *smear* (stretching the object itself)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Attack and decay

![Brightness of a hit spark, over 0.4 seconds. Bad: Slow rise, even fade: a lamp, not a hit. Good: Full in 1 frame, then a fast fall and long tail.](images/vfx-and-physics/attack-and-decay.png)

**Look at:** the first frame. The right is at full strength at once.

**What it is:** How fast an effect reaches full strength, and how slowly it fades away.

**When to use it:** Use it for hits, shots, flashes, and explosions. Magic that charges up needs a slow start.

**Typical value:**

- **Rule of thumb:** impacts start within 1 or 2 frames, lose most of their strength in 0.1 seconds, and leave a faint tail of 0.3 to 1 second.

**Prompt phrase:**

```text
Hit spark: full size on frame 1, down to 30% by 0.1 seconds, gone at 0.4 seconds. Smoke stays 1 second longer.
```

**Neighboring words:** *envelope* (the whole curve), *sustain* (the time it stays strong), *impact frame* (the single strongest frame)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Fluid simulation

![Smoke from a cottage chimney. Bad: Scrolling noise: smoke slides up like wallpaper. Good: Simulated: hot smoke rolls, curls, and spreads.](images/vfx-and-physics/fluid-simulation.gif)

**Look at:** the smoke's edges. The right curls and rolls, the left slides like wallpaper.

**What it is:** Calculating how smoke, fire, or water flows, by moving speed and density through a grid.

**When to use it:** Use it live for a small hero effect. Otherwise simulate it beforehand and play it as a flipbook.

**Typical value:**

- **Rule of thumb:** a 2D grid of 256 × 256 with 20 to 40 pressure steps runs live. Add some vorticity to keep the curls.

**Prompt phrase:**

```text
Simulate the chimney smoke on a 128 × 256 2D grid with rising heat and vorticity, so it curls and spreads.
```

**Neighboring words:** *advection* (carrying things along the flow), *vorticity* (the amount of swirl), *divergence* (flow that appears or vanishes, which must be removed)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Voronoi fracture

![A cannonball hits a stone wall. Bad: Pre-cut squares: the wall turns into toy blocks. Good: Voronoi: small shards at the hit, big ones away.](images/vfx-and-physics/voronoi-fracture.gif)

**Look at:** the pieces. The right has small shards near the hit and big ones far away.

**What it is:** Breaking an object into natural-looking pieces, built around scattered points.

**When to use it:** Use it for stone, glass, and concrete. Wood needs long splinters instead.

**Typical value:**

- **Rule of thumb:** put 60 to 70% of the points near the hit. Use 30 to 80 pieces, and give the inside its own material.

**Prompt phrase:**

```text
Pre-break the wall into 60 Voronoi pieces, 65% of them within 1 m of the hit point, with a rough stone material inside.
```

**Neighboring words:** *cell* (one piece), *cluster* (pieces that hold together until pushed harder), *interior material* (the look of the broken side)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Damage states

![A crate taking four hits. Bad: Looks new until it vanishes. Good: Cracks, then holes, then a pile of planks.](images/vfx-and-physics/damage-states.png)

**Look at:** the four crates. On the right you can see how much damage is left to do.

**What it is:** Swapping an object for more broken versions as it takes hits.

**When to use it:** Use it for crates, cars, and walls when full physics breaking costs too much.

**Typical value:**

- **Rule of thumb:** use 3 or 4 states, for example at 66, 33, and 0% health, and hide each swap with a puff and a sound.

**Prompt phrase:**

```text
Give the crate 4 states at 100, 66, 33, and 0% health. Each change has splinters and a crack sound, and the last leaves a pile.
```

**Neighboring words:** *swap* (replacing one model with another), *debris* (loose pieces), *health threshold* (the value that triggers a change)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Restitution

![A bowling ball, a tennis ball, and a beach ball. Bad: Same bounce for all: they feel identical. Good: Each has its own bounce, spin, and weight.](images/vfx-and-physics/restitution.gif)

**Look at:** the bounces. On the right the bowling ball stays down and the tennis ball jumps up.

**What it is:** How much speed an object keeps when it bounces, from 0 to 1.

**When to use it:** Set it for every material, together with friction and mass.

**Typical value:**

- **Rule of thumb:** bowling ball 0.1, wood 0.3 to 0.5, tennis ball 0.7 to 0.75, rubber ball 0.8 to 0.9.

**Prompt phrase:**

```text
Set bounce by material: iron 0.1, wood 0.4, tennis ball 0.72. The beach ball also gets strong air drag, so it falls slowly.
```

**Neighboring words:** *friction* (how much surfaces grip), *drag* (air slowing things down), *physics material* (a saved set of these values)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Continuous collision detection

![An arrow at 90 m per second and a thin door. Bad: Checked once per step: the arrow skips the door. Good: Continuous: the whole path is checked.](images/vfx-and-physics/continuous-collision.png)

**Look at:** the arrow and the door. On the left no step lands inside the door.

**What it is:** Checking the whole path of a fast object, not only where it is at each step.

**When to use it:** Use it for arrows, bullets, and fast balls. It costs more, so not for everything.

**Typical value:**

- **Sourced:** Godot calls the problem tunneling, and offers Continuous CD on rigid bodies ([Godot, Troubleshooting physics](https://docs.godotengine.org/en/stable/tutorials/physics/troubleshooting_physics_issues.html)).
- **Rule of thumb:** turn it on when an object moves more than half its own size per step. For bullets, use a ray instead.

**Prompt phrase:**

```text
Use continuous collision for arrows. For bullets, cast a ray from the last to the current position in every physics step.
```

**Neighboring words:** *tunneling* (passing through a wall), *sweep test* (checking along the path), *raycast* (checking along a line)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Fixed timestep

![The same jump at 30 and 144 frames per second. Bad: Moved per frame: a faster PC jumps higher. Good: Fixed 60 Hz steps: same jump on every machine.](images/vfx-and-physics/fixed-timestep.png)

**Look at:** the two jump arcs. On the right both computers jump the same.

**What it is:** Running physics in equal steps of time, no matter how fast the picture is drawn.

**When to use it:** Use it for all physics and movement rules. Never tie a jump to the frame rate.

**Typical value:**

- **Sourced:** Godot's physics runs 60 steps per second by default ([Godot, Physics introduction](https://docs.godotengine.org/en/stable/tutorials/physics/physics_introduction.html)). The classic explanation is Glenn Fiedler's article ([Fix Your Timestep](https://gafferongames.com/post/fix_your_timestep/)).
- **Rule of thumb:** use 50 or 60 steps per second, 120 for racing, and at most 4 or 5 catch-up steps per frame.

**Prompt phrase:**

```text
Run physics at a fixed 60 Hz with an accumulator, interpolate the drawing between steps, and allow at most 5 steps per frame.
```

**Neighboring words:** *delta time* (the time since the last frame), *interpolation* (drawing between two steps), *accumulator* (saved-up time not yet simulated)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Vehicle suspension

![A pickup on a bumpy farm road. Bad: Fixed axles: the body copies every bump. Good: Suspension: wheels follow, the body stays calm.](images/vfx-and-physics/suspension.gif)

**Look at:** the body of the truck. The wheels jump, the body stays calm.

**What it is:** Springs and dampers between the wheels and the body of a vehicle.

**When to use it:** Use it for all cars and trucks. Most games use a ray or a sphere per wheel.

**Typical value:**

- **Rule of thumb:** a natural frequency of 1 to 1.5 Hz feels like a family car, 2 to 3 Hz like a sports car. Damping is 0.3 to 0.5 of critical.

**Prompt phrase:**

```text
Give the pickup soft suspension: 1.3 Hz springs, 25 cm of travel, and damping of 0.35, so the wheels follow the bumps and the body barely moves.
```

**Neighboring words:** *damper* (the part that calms the spring), *travel* (how far a wheel can move), *raycast wheel* (a wheel tested with a line)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Center of mass

![A delivery van in a fast left turn. Bad: Center left in the middle: the van tips over. Good: Center moved low: it leans but stays down.](images/vfx-and-physics/center-of-mass.png)

**Look at:** the black and white mark. A low one keeps the van from tipping over.

**What it is:** The point where an object's weight balances.

**When to use it:** Set it by hand for vehicles, tall objects, and thrown weapons.

**Typical value:**

- **Sourced:** in Godot, moving a body's shapes also changes its center of mass ([Godot, Rigid body](https://docs.godotengine.org/en/stable/tutorials/physics/rigid_body.html)).
- **Rule of thumb:** for arcade cars place it at or slightly below the height of the axles.

**Prompt phrase:**

```text
Lower the van's center of mass to axle height, 10 cm forward of the middle, so it leans in turns but doesn't roll over.
```

**Neighboring words:** *inertia* (how hard it is to turn something), *rollover* (tipping onto the side), *downforce* (air pushing a car down)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Soft body

![A slime jumping off a ledge. Bad: Rigid ball: it lands like a billiard ball. Good: Soft body: it squashes, wobbles, and settles.](images/vfx-and-physics/soft-body.gif)

**Look at:** the slime when it lands. The right squashes, wobbles, and settles.

**What it is:** An object that changes shape when pushed and then returns.

**When to use it:** Use it for slimes, jelly, balloons, and cushions. One or two on screen is plenty.

**Typical value:**

- **Sourced:** Godot says soft bodies work more reliably with Jolt Physics than with its own engine ([Godot, Soft body](https://docs.godotengine.org/en/stable/tutorials/physics/soft_body.html)).
- **Rule of thumb:** in 2D, 16 to 24 points with inner pressure are enough. In 3D, simulate a simple cage around the model.

**Prompt phrase:**

```text
Make the slime a soft body: 22 points on a ring with stiff edges and inner pressure, settling within 1 second after landing.
```

**Neighboring words:** *pressure* (what keeps the volume), *shape matching* (pulling back to the original form), *cage* (a simple shell that moves the model)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Surface impact effects

![Arrows hitting wood, metal, and water. Bad: One gray puff for every surface. Good: Splinters, sparks, and a splash.](images/vfx-and-physics/surface-impact-effects.png)

**Look at:** the three impacts. On the right you can tell the material without the label.

**What it is:** Choosing the spark, dust, mark, and sound from the material that was hit.

**When to use it:** Use it for shots, steps, tires, and swords.

**Typical value:**

- **Rule of thumb:** start with 6 surfaces: stone, metal, wood, dirt, water, and body. Give each particles, a decal, and a sound.

**Prompt phrase:**

```text
Pick impact effects by surface type: wood gives splinters, metal gives sparks, water gives a splash, each with its own sound and mark.
```

**Neighboring words:** *physical material* (a label on a surface), *decal* (a mark laid on a surface), *lookup table* (a list that maps one to the other)

<sub>[Example source](examples/vfx_and_physics.py)</sub>

## Screen overlay effect

![A player walking through a blizzard. Bad: Frost over everything: the path is hidden. Good: Frost at the edges only: cold, still playable.](images/vfx-and-physics/screen-overlay-effect.png)

**Look at:** the middle of the picture. The right keeps it clear.

**What it is:** Frost, rain, or blood drawn on the screen itself, as if on a lens.

**When to use it:** Use it for weather and low health. Always leave the center clear.

**Typical value:**

- **Rule of thumb:** keep the middle 60% free, use at most 50% strength at the edges, and offer a way to turn it off.

**Prompt phrase:**

```text
Add frost at the screen edges when the player is cold, growing over 5 seconds, never covering the middle 60%.
```

**Neighboring words:** *vignette* (dark edges), *lens drops* (water on the camera), *full-screen pass* (a shader over the whole picture)

<sub>[Example source](examples/vfx_and_physics.py)</sub>
