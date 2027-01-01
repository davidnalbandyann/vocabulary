<!-- status: done -->
# Lighting

## Global illumination (GI)

![A tavern with one sunlit window. Bad: Direct light only: most of the room is black. Good: Global illumination: bounced sun fills the room.](images/lighting/global-illumination.png)

**Look at:** the barrels and the back wall. Only the window lets light in, so everything you see there is sunlight that bounced.

**What it is:** Light that reaches a surface after bouncing off other surfaces, not straight from a lamp or the sun.

**When to use it:** Use it for any realistic interior, cave, or alley. Skip it for flat, stylized games where you want full control of every shadow.

**Typical value:**

- **Sourced:** Godot offers it baked (LightmapGI), semi-real-time (VoxelGI, SDFGI), and per screen (SSIL), each with a different cost ([Godot, Introduction to global illumination](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html)).
- **Rule of thumb:** a still scene can use baked GI. Moving suns, doors, and destruction need real-time GI.

**Prompt phrase:**

```text
Light the tavern with one sunbeam through the left window and real global illumination, so
the floor patch bounces warm light onto the barrels, ceiling beams, and back wall. No hidden
fill lights.
```

**Neighboring words:** *direct light* (straight from the source), *Lumen* (Unreal's hybrid GI), *surfel GI* (GI stored on small surface discs)

<sub>[Example source](examples/lighting.py)</sub>

## Color bleeding

![A white marble urn beside a red velvet curtain. Bad: Gray bounce light: the urn ignores the curtain. Good: Color bleeding: red light spills onto the urn.](images/lighting/color-bleeding.png)

**Look at:** the left side of the urn and the floor by the curtain. The curtain is equally red on both sides.

**What it is:** Colored light that spills from one surface onto its neighbor when light bounces.

**When to use it:** Use it to seat an object in its place. Strong colors near white or gray show it best.

**Typical value:**

- **Rule of thumb:** the effect is strongest within about one object's width of the colored surface, then fades quickly.

**Prompt phrase:**

```text
White marble urn next to a saturated red velvet curtain in hard sun. Show clear color
bleeding: red bounce light on the shadow side of the marble and on the floor near the hem.
```

**Neighboring words:** *albedo* (a surface's own color), *indirect diffuse* (soft bounced light), *radiosity* (an early method for computing it)

<sub>[Example source](examples/lighting.py)</sub>

## Multi-bounce indirect light

![A tavern lit only by its window. Bad: One bounce: corners and ceiling go dead. Good: Eight bounces: light reaches every corner.](images/lighting/multi-bounce-indirect-light.png)

**Look at:** the ceiling and the right wall. They need a second bounce to receive any light.

**What it is:** Following light through several bounces instead of stopping after the first one.

**When to use it:** Use it for interiors with small windows and pale walls. Outdoors, one bounce is often enough.

**Typical value:**

- **Sourced:** in Godot's lightmapper, more bounces give brighter, more natural interiors but take longer to bake ([Godot, Using Lightmap GI](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html)).
- **Rule of thumb:** use 2 to 4 bounces for most rooms. After that, each one adds very little.

**Prompt phrase:**

```text
Compute at least 4 light bounces so the ceiling and far corners get soft light from the
single window. Don't fake it with a constant ambient color.
```

**Neighboring words:** *infinite bounce* (reusing last frame's light to keep bouncing), *energy loss* (light absorbed at each hit), *ambient term* (a flat stand-in for bounces)

<sub>[Example source](examples/lighting.py)</sub>

## Lightmap texel density

![Sunlight and shadow on a temple floor. Bad: 2 texels per meter: blocky, stair-stepped light. Good: 32 texels per meter: clean baked shadows.](images/lighting/lightmap-texel-density.png)

**Look at:** the shadow edges on the fallen column and the wall. Large squares mean too few light pixels.

**What it is:** How many pixels of baked light cover each meter of a surface.

**When to use it:** Set it when light is baked into textures. Give more to surfaces that catch crisp shadows near the player.

**Typical value:**

- **Sourced:** a smaller texel size gives more detail, but takes more baking time and memory ([Godot, Using Lightmap GI](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html)).
- **Rule of thumb:** start near 10 to 20 texels per meter for floors and walls, 40 or more for close-up props, and 2 to 5 for distant scenery.

**Prompt phrase:**

```text
Bake lightmaps at 20 texels per meter for the hall floor and walls and 5 for the roof. Keep
the density consistent between neighboring pieces so no seam shows.
```

**Neighboring words:** *baked GI* (bounced light saved ahead of time), *lightmap UV* (the second unwrap that holds it), *shadowmask* (baked shadows for a live light)

<sub>[Example source](examples/lighting.py)</sub>

## Light probe

![A traveler standing in the shade of a temple wall. Bad: No probe nearby: lit as if still in the sun. Good: Light probe: takes the shade of the spot.](images/lighting/light-probe.png)

**Look at:** the traveler, not the temple. On the left, they glow as if the sun could reach them.

**What it is:** A saved sample of the light at one point in space, used to light moving objects that lightmaps can't cover.

**When to use it:** Use probes for characters, doors, and props in a level with baked light. Place extra ones where light changes sharply, such as doorways.

**Typical value:**

- **Sourced:** Unity stores this as Adaptive Probe Volumes, which place probes automatically by geometry density ([Unity HDRP, Adaptive Probe Volumes](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/probevolumes-concept.md)).
- **Rule of thumb:** one probe every 1 to 3 m where people walk, and denser across shadow edges.

**Prompt phrase:**

```text
Light the character from probes near their feet and chest, blended as they walk, so they
darken when they step out of the sun and into the shade of the wall.
```

**Neighboring words:** *irradiance volume* (a 3D grid of probes), *DDGI* (probes updated live with ray tracing), *probe relocation* (moving probes out of walls)

<sub>[Example source](examples/lighting.py)</sub>

## Light leaking

![A dark tavern floor at dusk. Bad: Light leaking: glow slips between the boards. Good: Sealed: a solid slab under the floor blocks it.](images/lighting/light-leaking.png)

**Look at:** the floor. The bright lines are sky light coming through gaps between the planks.

**What it is:** A bug where light shows up inside a sealed space because the geometry is too thin or has gaps.

**When to use it:** Check for it in dark rooms with a bright outside, along wall bases, and at ceiling corners.

**Typical value:**

- **Sourced:** with voxel GI, make walls and floors at least as thick as one voxel ([Godot, Introduction to global illumination](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html)).
- **Rule of thumb:** make outer walls 20 cm or thicker, overlap corners, and close the outside with simple blocker boxes.

**Prompt phrase:**

```text
Fix the light leaking along the floor: add a solid blocker slab under the planks, overlap
wall corners by 10 cm, and make the outer walls at least 20 cm thick.
```

**Neighboring words:** *blocker mesh* (an unseen shape that stops light), *shadow leaking* (the opposite: dark stains), *visibility test* (checking that a probe can see the surface)

<sub>[Example source](examples/lighting.py)</sub>

## Screen-space GI (SSGI)

![The urn again, with the red curtain just outside the frame. Bad: Screen-space GI: red bounce gone, curtain unseen. Good: With an off-screen fallback: red bounce stays.](images/lighting/screen-space-gi.png)

**Look at:** the shaded wall. The curtain is just off screen to the left, so the screen-only method can't know it's red.

**What it is:** Bounced light worked out only from what is already visible on the screen.

**When to use it:** Use it as a cheap detail layer on top of another GI method. Don't rely on it alone, because light changes as the camera turns.

**Typical value:**

- **Sourced:** Unity can fall back to reflection probes or the sky when a screen-space ray finds nothing ([Unity HDRP, Screen Space Global Illumination](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-screen-space-global-illumination.md)).
- **Rule of thumb:** if turning the camera changes the room's brightness, too much light depends on the screen.

**Prompt phrase:**

```text
Use screen-space GI for small contact bounce only, with probe or ray-traced fallback for
anything off screen, so the red bounce doesn't pop when the curtain leaves the frame.
```

**Neighboring words:** *ray miss* (a ray that finds nothing), *fallback* (the second-best source used then), *disocclusion* (area newly revealed by movement)

<sub>[Example source](examples/lighting.py)</sub>

## Real-time GI

![A tavern while the window shutter closes. Bad: Baked GI: bounced light stays after the sun goes. Good: Real-time GI: the bounce fades with the sun.](images/lighting/real-time-gi.gif)

**Look at:** the walls when the sun patch disappears. Bounced light must leave with its source.

**What it is:** Bounced light that is recalculated while the game runs.

**When to use it:** Use it when lights, doors, or walls change during play. For a fixed room, baked light looks better for less cost.

**Typical value:**

- **Sourced:** Godot's SDFGI and VoxelGI react to changing lights without baking lightmaps ([Godot, Introduction to global illumination](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html)).
- **Rule of thumb:** letting GI lag by 0.2 to 0.5 seconds is hard to notice, and it lets the engine spread the work over many frames.

**Prompt phrase:**

```text
Use real-time GI: when the shutter closes, the sun patch and the bounced light on the walls
should fade together within about 0.3 seconds, leaving only the lantern.
```

**Neighboring words:** *radiance cache* (saved light reused by many rays), *voxel GI* (GI on a grid of cubes), *temporal lag* (light arriving late)

<sub>[Example source](examples/lighting.py)</sub>

## Sky light

![A sunlit temple under an open sky. Bad: Sun only: shadows are black, like on the Moon. Good: Sky light: blue sky fills the shadows.](images/lighting/sky-light.png)

**Look at:** the shadows. The sun is identical on both sides.

**What it is:** Soft light that comes from the whole sky rather than from the sun.

**When to use it:** Use it in every outdoor scene on a planet with air. Remove it for the Moon, deep space, or a harsh graphic style.

**Typical value:**

- **Sourced:** midday blue sky gives about 20,000 lux, next to about 110,000 lux for bright sun ([Unity HDRP, Physical light units](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Physical-Light-Units.md)).
- **Rule of thumb:** sunny shadows look right when they are roughly 3 stops darker than the lit side and slightly blue.

**Prompt phrase:**

```text
Add sky light at about one fifth of the sun's strength, cool blue, so the shaded columns
keep visible stone detail and the sun side stays warm.
```

**Neighboring words:** *ambient light* (light with no clear direction), *hemisphere light* (one color from above, one from below), *fill* (light that softens shadows)

<sub>[Example source](examples/lighting.py)</sub>

## Skylight occlusion

![The covered side of a temple. Bad: Flat ambient: every shadow is equally bright. Good: Occluded skylight: covered corners go darker.](images/lighting/skylight-occlusion.png)

**Look at:** the wall behind the columns. On the right it gets darker where the sky is blocked.

**What it is:** Darkening places that can't see much of the sky.

**When to use it:** Use it for arcades, alleys, forests, and doorways. Without it, covered areas look foggy.

**Typical value:**

- **Sourced:** Unity can bake sky occlusion into its probe volumes, so it still works when the sky changes ([Unity HDRP, Sky occlusion](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/probevolumes-skyocclusion.md)).
- **Rule of thumb:** a spot that sees half the sky should get about half its light.

**Prompt phrase:**

```text
Occlude the skylight under the colonnade: the open floor gets full blue sky light, falling
to about 20% against the back wall, with no flat ambient color.
```

**Neighboring words:** *bent normal* (the average open direction at a point), *distance field AO* (large-scale occlusion from a 3D distance map), *sky visibility* (how much sky a point sees)

<sub>[Example source](examples/lighting.py)</sub>

## Spherical harmonics (SH) lighting

![A traveler between a warm sunset and a blue sky. Bad: One flat ambient color: the figure looks cut out. Good: SH ambient: warm left, blue top, dark below.](images/lighting/spherical-harmonics.png)

**Look at:** the two sides of the cloak. The left side catches sunset orange and the top catches blue.

**What it is:** A compact way to store soft light from every direction in a handful of numbers.

**When to use it:** Use it for ambient light on characters and small props. It can't hold sharp shadows or crisp reflections.

**Typical value:**

- **Sourced:** three bands, or 9 numbers per color, are enough for soft diffuse light ([Google Filament, Spherical harmonics section](https://google.github.io/filament/Filament.md.html)).
- **Rule of thumb:** use 4 numbers per color for cheap mobile probes and 9 for hero characters.

**Prompt phrase:**

```text
Light the character's ambient with second-order spherical harmonics taken from the sunset
sky: warm orange from the west, blue from above, dark brown from the ground.
```

**Neighboring words:** *irradiance* (all light arriving at a point), *L1 and L2* (4-number and 9-number versions), *ringing* (dark or negative spots around a strong light)

<sub>[Example source](examples/lighting.py)</sub>

## Image-based lighting (IBL)

![A gold cup, a chalk ball, and a chrome ball outdoors. Bad: Plain gray surroundings: the metal looks like clay. Good: Image-based lighting: the valley lights it all.](images/lighting/image-based-lighting.png)

**Look at:** the chrome ball, then the gold cup. Metal has almost no color of its own, so it needs something to reflect.

**What it is:** Lighting a scene with a 360° picture of its surroundings.

**When to use it:** Use it for product shots, vehicles, armor, and any scene with metal or glass.

**Typical value:**

- **Sourced:** the picture is prefiltered into a blurry version for diffuse light and a set of roughness levels for reflections ([Google Filament, Image based lights section](https://google.github.io/filament/Filament.md.html)).
- **Rule of thumb:** pick a picture with one bright area and some dark areas. An even one gives flat metal.

**Prompt phrase:**

```text
Light the gold cup with image-based lighting from an outdoor mountain-lake environment, so
it shows a clear horizon line, bright sky above, and dark trees below.
```

**Neighboring words:** *prefiltered map* (reflections blurred for each roughness), *skybox* (the visible background picture), *reflection capture* (a local version taken inside the level)

<sub>[Example source](examples/lighting.py)</sub>

## HDRI environment

![The same still life, lit by a photo of the sky. Bad: Clipped 8-bit photo: no sun power, no shadow. Good: True HDRI: the sun stays bright, casts a shadow.](images/lighting/hdri-environment.png)

**Look at:** the ground beside the cup and ball. Only the version with the full-power sun casts a shadow.

**What it is:** A 360° photo that keeps true brightness, so its sun can be thousands of times brighter than its sky.

**When to use it:** Use it to light a scene from one picture. A normal photo looks similar as a background but can't cast light properly.

**Typical value:**

- **Rule of thumb:** a clear-sky HDRI needs about 14 or more stops of range. If shadows look faint, the sun was probably clipped.
- **Sourced:** Unity's HDRI Sky can set the picture's strength in EV100 or in lux ([Unity HDRP, HDRI Sky](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/hdri-sky-volume-override-reference.md)).

**Prompt phrase:**

```text
Light the still life with an unclipped HDRI of a clear valley morning. The sun in the image
must be strong enough to cast one crisp shadow to the right.
```

**Neighboring words:** *clipping* (brightness cut off at white), *stops* (doublings of light), *equirectangular* (the flat, stretched layout of a 360° image)

<sub>[Example source](examples/lighting.py)</sub>

## Physical sun and sky

![A log cabin by a mountain lake. Bad: Flat blue backdrop and a separate white sun. Good: Physical sky: sun height sets every color.](images/lighting/physical-sun-and-sky.png)

**Look at:** the color of the light on the snow and the grass. With a physical sky, a low sun turns everything warm by itself.

**What it is:** A sky computed from how air scatters sunlight, so sun, sky, and haze always match.

**When to use it:** Use it for outdoor scenes with changing time or weather. Use a painted sky for stylized worlds.

**Typical value:**

- **Sourced:** the sun's color is about 2,000 to 3,000 K at sunrise and 5,000 to 5,400 K at noon ([Google Filament, Color temperature table](https://google.github.io/filament/Filament.md.html)).
- **Rule of thumb:** only change the sun's height. If you also tint the sky by hand, the two stop agreeing.

**Prompt phrase:**

```text
Use a physical atmosphere with the sun 7 degrees above the horizon. Let it set the sun
color, sky gradient, and haze together, and don't tint any of them by hand.
```

**Neighboring words:** *Rayleigh scattering* (why the sky is blue), *turbidity* (how dusty the air is), *solar disc* (the visible sun)

<sub>[Example source](examples/lighting.py)</sub>

## Time-of-day lighting

![The same valley at two times of day. Bad: Noon: short shadows and flat slopes. Good: Golden hour: long shadows reveal the land.](images/lighting/time-of-day-lighting.png)

**Look at:** the length of the tree shadows and the shape of the slopes. The land is the same.

**What it is:** Choosing the sun's height and color to suit the mood and show the land's shape.

**When to use it:** Pick one hour for every outdoor scene, even in a still image. Low sun gives shape; high sun gives heat and exposure.

**Typical value:**

- **Rule of thumb:** golden hour is a sun 4° to 10° up, with shadows 6 to 14 times as long as the object is tall. Noon is above 60°.

**Prompt phrase:**

```text
Set the sun 9 degrees above the horizon, raking across the valley from the left, so pines
cast long shadows over the meadow and every ridge has a lit side and a dark side.
```

**Neighboring words:** *golden hour* (just after sunrise or before sunset), *blue hour* (sun just below the horizon), *day-night cycle* (the hour moves during play)

<sub>[Example source](examples/lighting.py)</sub>

## Area light

![A cargo bay with three long tube lights. Bad: Point lights: small round glints on the floor. Good: Area lights: long reflections match the tubes.](images/lighting/area-light.png)

**Look at:** the floor. A long tube should leave a long reflection, not a dot.

**What it is:** A light with real width and height, instead of a single point.

**When to use it:** Use it for windows, screens, light tubes, and softboxes, and above all over shiny floors, cars, and skin.

**Typical value:**

- **Sourced:** linearly transformed cosines (LTC), from a 2016 paper by Heitz and others, made accurate area lights fast enough for games ([SIGGRAPH, Real-time polygonal-light shading](https://history.siggraph.org/?p=102764)).
- **Rule of thumb:** the larger the light and the closer it is, the softer its shadow.

**Prompt phrase:**

```text
Light the cargo bay with three 3.4 m tube area lights. Their reflections should appear as
long, slightly broken streaks on the worn concrete, matching the visible tubes.
```

**Neighboring words:** *rect light* (a rectangular area light), *softbox* (a studio light behind cloth), *LTC* (fast math for area light highlights), *point light* (shines in all directions from one spot), *spot light* (shines in a cone)

<sub>[Example source](examples/lighting.py)</sub>

## IES light profile

![A brick wall with three wall lamps. Bad: Plain cone lights: even, computer-made circles. Good: IES profiles: real beam shapes with scallops.](images/lighting/ies-light-profile.png)

**Look at:** the shape of each pool of light. Real lamps have a hot center, rings, and faint outer spill.

**What it is:** A measured file that says how strongly a real lamp shines in each direction.

**When to use it:** Use it for wall washers, street lamps, car headlights, and any lamp close to a wall.

**Typical value:**

- **Sourced:** lamp makers publish these files, so the shape matches a real product, and you don't have to paint it ([Unity HDRP, IES light profiles](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/IES-Profile.md)).
- **Rule of thumb:** aim the lamp 20 to 40 cm from the wall to get the classic scalloped edge.

**Prompt phrase:**

```text
Use IES profiles on the three wall lamps: a narrow hot center, one soft ring, and scalloped
spill down the brick. 2,700 K, 30 cm from the wall.
```

**Neighboring words:** *scallop* (the curved pool on a wall), *candela* (brightness in one direction), *beam angle* (width of the main cone)

<sub>[Example source](examples/lighting.py)</sub>

## Light cookie (gobo)

![A temple courtyard in full sun. Bad: Bare sun: a large empty patch of light. Good: Light cookie: leaf shadows break up the sun.](images/lighting/light-cookie.png)

**Look at:** the sunny part of the floor and columns. The leaves themselves never appear in the frame.

**What it is:** A pattern placed in front of a light to shape it, such as leaves, blinds, or a window frame.

**When to use it:** Use it to break up empty floors and walls, and to hint at things off screen.

**Typical value:**

- **Sourced:** IES files and cookies both work by multiplying the light with a pattern ([Unity HDRP, IES light profiles](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/IES-Profile.md)).
- **Rule of thumb:** make the pattern softer the farther the object casting it would be, and keep about half the light.

**Prompt phrase:**

```text
Add a light cookie to the sun: soft dappled leaf shadows covering about half of the
courtyard floor, swaying slowly, as if a large tree stands just outside the frame.
```

**Neighboring words:** *gobo* (the stage and film word), *dappled light* (sun through leaves), *light function* (a cookie that can animate)

<sub>[Example source](examples/lighting.py)</sub>

## Emissive lighting

![A wet alley with neon signs. Bad: Glowing texture only: signs light nothing. Good: Emissive lighting: signs color walls and street.](images/lighting/emissive-lighting.png)

**Look at:** the brick walls and wet ground near the signs. A real neon sign paints everything around it.

**What it is:** Making a glowing surface light its surroundings, not just look bright.

**When to use it:** Use it for neon, screens, lava, and magic. A tiny LED can stay a glowing texture with no real light.

**Typical value:**

- **Sourced:** baked lightmaps can include emissive surfaces as light sources ([Godot, Using Lightmap GI](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html)).
- **Rule of thumb:** if your engine doesn't spread emissive light, place a soft area light of the same color just in front of the sign.

**Prompt phrase:**

```text
Make the neon signs true light sources: pink from RAMEN on the left wall, cyan from HOTEL on
the right, both mixing to purple in the puddles. Signs brighter than white, with a soft
bloom.
```

**Neighboring words:** *bloom* (glow around bright things), *neon spill* (colored light on walls), *mesh light* (a shape that emits light)

<sub>[Example source](examples/lighting.py)</sub>

## Practical light

![A tavern at night. Bad: No visible source: gray light from nowhere. Good: Practicals: the lantern and candle do the work.](images/lighting/practical-light.png)

**Look at:** where your eye goes first. On the right, the lantern and candle explain the light and pull you in.

**What it is:** A lamp that is visible in the scene and really lights it.

**When to use it:** Use it for interiors, streets, and camps. Start with practicals, then add hidden lights only where you need them.

**Typical value:**

- **Sourced:** a candle gives about 12.6 lumens, and a ceiling lamp for a normal room 400 to 800 ([Unity HDRP, Physical light units](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Physical-Light-Units.md)).
- **Rule of thumb:** let the brightest practical sit near the thing you want the player to notice.

**Prompt phrase:**

```text
Light the tavern at night with practicals only: one hanging lantern at the left and one
candle on the table. Everything beyond their reach falls into warm darkness.
```

**Neighboring words:** *key light* (the main light), *hidden fill* (a soft light the viewer can't see), *hotspot* (an area that's too bright)

<sub>[Example source](examples/lighting.py)</sub>

## Motivated lighting

![A traveler beside a lantern. Bad: Key light comes from the wrong side. Good: Motivated: the light comes from the lantern.](images/lighting/motivated-lighting.png)

**Look at:** which side of the cloak is bright. The only lamp in view is on the right.

**What it is:** Lighting that seems to come from a source the viewer can see or guess.

**When to use it:** Use it whenever you add extra lights. Match the visible source's side, height, and color.

**Typical value:**

- **Rule of thumb:** keep the added light within about 30° of the direction of the visible source.
- **Sourced:** a flame belongs at about 1,850 to 1,930 K, so a cool white key next to a lantern looks false ([Google Filament, Color temperature table](https://google.github.io/filament/Filament.md.html)).

**Prompt phrase:**

```text
Motivate the key light from the lantern at frame right: warm 1,900 K, chest height, falling
off fast, with the far side of the cloak dropping into shadow.
```

**Neighboring words:** *key side* (the lit side), *cheat* (moving a light for a better look), *falloff* (how fast light fades)

<sub>[Example source](examples/lighting.py)</sub>

## Rim light

![A dark-cloaked traveler against dark wood. Bad: No rim: the hood melts into the background. Good: Rim light: a cool edge separates the figure.](images/lighting/rim-light.png)

**Look at:** the outline of the hood and shoulders. The front lighting is the same.

**What it is:** A light from behind that draws a bright edge around a figure.

**When to use it:** Use it when a dark character stands in front of a dark background, for bosses, stealth scenes, and key art.

**Typical value:**

- **Rule of thumb:** place it behind and above, at 1 to 2 times the brightness of the key, and use a different color.
- **Sourced:** Unity's Light Anchor tool places lights around a subject by angle, so a rim stays put as the camera moves ([Unity HDRP, Light Anchor](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/light-anchor.md)).

**Prompt phrase:**

```text
Add a cool blue rim light from behind left and above, about 1.5 times the key, catching only
the hood, shoulder, and pack, so the traveler separates from the dark timber.
```

**Neighboring words:** *kicker* (a rim from low and to the side), *hair light* (a rim from above), *separation* (subject standing out from the background)

<sub>[Example source](examples/lighting.py)</sub>

## Bounce card

![A traveler lit hard from one side. Bad: Key only: half of the figure is lost. Good: Bounce card: soft fill opens the dark side.](images/lighting/bounce-card.png)

**Look at:** the dark side of the face and cloak. It should be darker, not empty.

**What it is:** A pale surface, real or faked with a soft light, that sends some key light back into the shadows.

**When to use it:** Use it when shadows hide something important. Leave it out for menace or mystery.

**Typical value:**

- **Rule of thumb:** a fill at half the key's brightness looks friendly, a quarter looks dramatic, and a sixteenth looks like film noir.
- **Sourced:** area lights are the usual digital stand-in, since they light softly from a surface ([Unity HDRP, Light component](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-light-component.md)).

**Prompt phrase:**

```text
Key from hard right. On the left, add a large soft bounce at one quarter of the key,
slightly warm, with no visible second shadow.
```

**Neighboring words:** *key-to-fill ratio* (how different the two sides are), *negative fill* (a black card that deepens shadow), *three-point lighting* (key, fill, and rim together)

<sub>[Example source](examples/lighting.py)</sub>

## Light portal

![A room lit through one small window, 12 samples per pixel. Bad: No portal: rays miss the window, so heavy noise. Good: Light portal: rays aim at the window, less noise.](images/lighting/light-portal.png)

**Look at:** the speckles on the walls. Both sides used the same number of samples.

**What it is:** A marker on a window that tells the renderer where outside light comes in.

**When to use it:** Use it for baking or path tracing rooms lit through small openings. It isn't needed outdoors.

**Typical value:**

- **Rule of thumb:** put one portal on each opening, sized to fit it, facing the room.
- **Sourced:** portals help sample the light from outside and cut noise a lot in interiors. They don't help in open outdoor scenes ([Blender manual, Light settings](https://docs.blender.org/manual/en/4.5/render/cycles/light_settings.html)).

**Prompt phrase:**

```text
Place a light portal over the window opening, exactly its size and facing inward, so the
bake sends its rays there and the walls come out clean at the same sample count.
```

**Neighboring words:** *samples per pixel* (rays spent on each pixel), *importance sampling* (aiming rays where light is), *fireflies* (stray bright pixels)

<sub>[Example source](examples/lighting.py)</sub>

## Clustered lighting

![A temple with 200 small lamps, colored by lights tested per pixel. Bad: Every pixel tests all 200 lights. Good: Clustered: each pixel tests only nearby lights.](images/lighting/clustered-lighting.png)

**Look at:** the color. Red means the pixel checks all 200 lamps. Blue and green mean only a few.

**What it is:** Splitting the view into small 3D cells and listing which lights touch each one.

**When to use it:** Use it when a scene has dozens or hundreds of small lights. A scene with one sun and two lamps gains nothing.

**Typical value:**

- **Sourced:** Godot's Forward+ renderer uses clustered lighting, with a default limit of 512 elements in view, where lights, decals, and probes share the total ([Godot, 3D lights and shadows](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html)).
- **Rule of thumb:** keep each light's reach as short as looks right. Range, not count, is what fills up cells.

**Prompt phrase:**

```text
Use clustered forward lighting for the 200 lanterns. Give each a 1.7 m radius so the average
pixel evaluates fewer than 10 lights.
```

**Neighboring words:** *tiled lighting* (the same idea with flat screen tiles), *froxel* (one 3D cell of the view), *deferred shading* (lighting done after geometry)

<sub>[Example source](examples/lighting.py)</sub>

## ReSTIR

![A temple lit by 300 lamps, 1 shadow ray per pixel. Bad: Picking a light at random: mostly noise. Good: ReSTIR: reuses good picks from neighbors.](images/lighting/restir.png)

**Look at:** the grain. Each side spends only one shadow ray per pixel on 300 lamps.

**What it is:** A way to choose which light to test by sharing good choices between neighboring pixels and frames.

**When to use it:** Use it for ray-traced scenes with hundreds or thousands of lights. For a few lamps, just test them all.

**Typical value:**

- **Sourced:** the name means reservoir-based spatiotemporal importance resampling, from Bitterli and others in 2020 ([NVIDIA Research, ReSTIR](https://research.nvidia.com/labs/rtr/publication/bitterli2020spatiotemporal)).
- **Rule of thumb:** a common setup tries 32 candidates per pixel, then borrows from about 5 neighbors. This example does that, three times over.

**Prompt phrase:**

```text
Use ReSTIR for direct light from the 300 lanterns: 32 candidates per pixel, 5 spatial
neighbors, and temporal reuse, then a light denoise. One shadow ray per pixel.
```

**Neighboring words:** *MegaLights* (Unreal's many-light system), *reservoir* (the small record of the best light so far), *stochastic* (based on random picks)

<sub>[Example source](examples/lighting.py)</sub>

## Physical light units

![A candle and lantern in a sunlit tavern. Bad: Made-up numbers: a candle outshines the sun. Good: Real units: 12.6 lumen candle, 100,000 lux sun.](images/lighting/physical-light-units.png)

**Look at:** the table and walls. A candle should disappear next to direct sun, not win.

**What it is:** Setting light strength in real units, such as lux for the sun and lumens for lamps.

**When to use it:** Use it for realistic games, with auto exposure or a set camera exposure. Skip it for stylized worlds that you balance by eye.

**Typical value:**

- **Sourced:** a candle is about 12.57 lumens, a normal ceiling lamp 400 to 800, and bright sun about 110,000 lux ([Unity HDRP, Physical light units](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Physical-Light-Units.md)).
- **Rule of thumb:** if a lamp needs 50,000 lumens to be visible, your exposure is wrong, not the lamp.

**Prompt phrase:**

```text
Use physical light units: sun 100,000 lux, lantern 400 lumens, candle 12.6 lumens. Expose
for the sunlit floor so the candle is only just visible.
```

**Neighboring words:** *lux* (light landing on a surface), *candela* (light in one direction), *nits* (how bright a screen or surface looks)

<sub>[Example source](examples/lighting.py)</sub>

## Color temperature

![A tavern at sunset. Bad: Every light at 6,500 K: clean but lifeless. Good: 1,900 K flames against 6,500 K window light.](images/lighting/color-temperature.png)

**Look at:** the flame light against the window light. The contrast between warm and cool gives the picture depth.

**What it is:** How warm or cool a white light is, measured in kelvin. Lower is more orange.

**When to use it:** Give every light one. Mix two temperatures in a scene, and let one of them clearly lead.

**Typical value:**

- **Sourced:** candle flame 1,850 to 1,930 K, household bulb 2,500 to 2,900 K, noon sun 5,000 to 5,400 K, overcast sky 6,000 to 7,500 K ([Google Filament, Color temperature table](https://google.github.io/filament/Filament.md.html)).
- **Rule of thumb:** 2,000 K or more between the two lights reads as a clear warm and cool contrast.

**Prompt phrase:**

```text
Set flames to 1,900 K and the evening window light to 7,000 K, with white balance fixed at
4,500 K so the room reads amber against blue.
```

**Neighboring words:** *white balance* (which white the camera treats as neutral), *mired* (a unit for even color steps), *gel* (a colored sheet over a lamp)

<sub>[Example source](examples/lighting.py)</sub>

## Light function

![A tavern at night, lit by flame. Bad: Constant light: the flame looks like a bulb. Good: Light function: brightness flickers unevenly.](images/lighting/light-function.gif)

**Look at:** the brightness of the walls over time. The flame shape never changes.

**What it is:** A small program that changes a light's strength, color, or pattern over time.

**When to use it:** Use it for fire, broken tubes, TV glow, and alarms. Keep strong flashing rare, and offer a setting to turn it off.

**Typical value:**

- **Rule of thumb:** build flicker from 3 or 4 slow waves at unrelated speeds, varying brightness by 10% to 30%. Pure random noise looks electrical.
- **Sourced:** content should not flash more than three times in one second, to protect people with photosensitive epilepsy ([W3C, Three flashes](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)).

**Prompt phrase:**

```text
Add a light function to the lantern: layered smooth noise between 1 and 6 Hz, brightness
varying by about 20%, position drifting 1 cm, so shadows breathe like real fire.
```

**Neighboring words:** *flicker* (uneven brightness), *strobe* (hard on-off flashing), *animated cookie* (a moving light pattern)

<sub>[Example source](examples/lighting.py)</sub>
