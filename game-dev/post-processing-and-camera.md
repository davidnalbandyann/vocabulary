<!-- status: done -->
# Post-processing and camera

## HDR rendering

![A tavern window and lamp, both very bright. Bad: Clipped at 1.0: window and beam are flat white. Good: HDR: values above 1.0 kept, detail survives.](images/post-processing-and-camera/hdr-rendering.png)

**Look at:** the bright parts. The left burns out to flat white, the right keeps its detail.

**What it is:** Calculating light with values far above 1, and fitting them to the screen only at the end.

**When to use it:** Use it for any scene with sun, lamps, or fire. Bloom and exposure need it.

**Typical value:**

- **Sourced:** Godot describes how it calculates and outputs HDR ([Godot, High dynamic range](https://docs.godotengine.org/en/stable/tutorials/3d/high_dynamic_range.html)).
- **Rule of thumb:** use 16-bit float textures, or the smaller R11G11B10 format on phones.

**Prompt phrase:**

```text
Render to 16-bit float HDR buffers. Keep lamps and sky above 1.0 and compress only in the
final tone mapping step.
```

**Neighboring words:** *clipping* (values cut off at white), *dynamic range* (the span from darkest to brightest), *scene-referred* (values that describe light, not the screen)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Tone mapping

![Neon signs in a dark alley. Bad: Clamp: signs burn into flat blobs of color. Good: Tone mapped: glow rolls off, color stays.](images/post-processing-and-camera/tone-mapping.png)

**Look at:** the lamps and the wall around them. On the right the bright areas keep their color.

**What it is:** Squeezing a wide range of light into what a screen can show.

**When to use it:** Use it on every HDR scene. Leave the interface out, so its colors stay exact.

**Typical value:**

- **Sourced:** Unity offers a neutral curve, ACES, and custom curves ([Unity HDRP, Tonemapping](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Tonemapping.md)).
- **Rule of thumb:** middle gray of 0.18 should land near the middle of the screen's range.

**Prompt phrase:**

```text
Tone map with a neutral filmic curve. Keep 0.18 gray at the middle, roll off highlights
gently, and apply it before the interface.
```

**Neighboring words:** *rolloff* (how softly bright areas fade to white), *middle gray* (18% gray), *Reinhard* (a simple early curve)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Filmic curve

![A ruined temple in hard sun. Bad: Straight line: weak blacks, harsh highlights. Good: Filmic S-curve: soft toe, soft shoulder.](images/post-processing-and-camera/filmic-curve.png)

**Look at:** the graph and the picture. The S shape deepens the shadows and softens the highlights.

**What it is:** A tone curve shaped like an S, with a soft toe in the shadows and a soft shoulder in the highlights.

**When to use it:** Use it for a cinematic look. For cartoons, or art that must match exact colors, use a neutral curve.

**Typical value:**

- **Sourced:** Unity's custom curve has toe and shoulder controls ([Unity HDRP, Tonemapping](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Tonemapping.md)).
- **Rule of thumb:** start with a small toe, about 0.2 of the range, and a long shoulder.

**Prompt phrase:**

```text
Use a filmic curve with a short toe, a straight middle, and a long shoulder, so faces keep
contrast and the sky doesn't burn out.
```

**Neighboring words:** *toe* (the dark end of the curve), *shoulder* (the bright end), *contrast* (how steep the middle is)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## ACES tone mapping

![A blacksmith pulls a sword from the fire. Bad: Reinhard: nothing clips, but all of it looks gray. Good: ACES: deep blacks, rich glow, white-hot core.](images/post-processing-and-camera/aces-tone-mapping.png)

**Look at:** the wall and the blade. On the right the dark parts are truly dark, so the hot metal looks brighter.

**What it is:** A film industry color standard whose output curve gives deep blacks, strong contrast, and soft highlights.

**When to use it:** Use it for a punchy movie look with fire, sun, and night lights. Choose AgX or a neutral curve when exact brand colors matter.

**Typical value:**

- **Sourced:** Unity describes its version as more contrasted than the neutral curve, with an effect on hue and saturation ([Unity URP, Tonemapping](https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@17.0/manual/post-processing-tonemapping.html)).
- **Rule of thumb:** set the exposure after you turn it on, since many scenes need about half a stop more. Check strong blues and reds, which can shift in hue.

**Prompt phrase:**

```text
Tone map the forge with ACES and raise the exposure by half a stop. Keep the walls nearly
black, the sparks orange, and only the blade's core white.
```

**Neighboring words:** *RRT + ODT* (the two steps of the ACES 1 output), *ACEScg* (the color space for rendering), *Reinhard* (a simple, flatter curve)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## AgX

![A neon sign, very bright and very saturated. Bad: ACES: hot red turns orange, blue turns purple. Good: AgX: bright color fades to white, keeps its hue.](images/post-processing-and-camera/agx.png)

**Look at:** the strongest colors. On the left they turn to flat neon. On the right they fade toward white.

**What it is:** A tone mapping method that makes very bright colors pale, as on film.

**When to use it:** Use it for neon, fire, and colored lamps. It looks soft, so add a little contrast after it.

**Typical value:**

- **Sourced:** Godot lists AgX among its tone mapping choices ([Godot, Environment and post-processing](https://docs.godotengine.org/en/stable/tutorials/3d/environment_and_post_processing.html)).
- **Rule of thumb:** add about 10 to 20% contrast and saturation after AgX if it feels flat.

**Prompt phrase:**

```text
Tone map with AgX, then add 15% contrast, so the red and blue neon signs fade toward white
instead of turning into flat color.
```

**Neighboring words:** *hue shift* (a color changing as it gets brighter), *gamut* (the colors a screen can show), *desaturation* (colors losing strength)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Auto-exposure

![Walking out of a dark cellar into the sun. Bad: Exposure locked for indoors: the yard is white. Good: Eye adaptation: exposure settles on the yard.](images/post-processing-and-camera/auto-exposure.png)

**Look at:** the picture while walking from the dark gate into the sun.

**What it is:** A camera that brightens or darkens by itself, like an eye getting used to the light.

**When to use it:** Use it when players move between inside and outside. Limit it, or dark places stop feeling dark.

**Typical value:**

- **Sourced:** Unity can measure with a histogram and set how fast it adapts ([Unity HDRP, Exposure](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Override-Exposure.md)).
- **Rule of thumb:** adapt to brightness in about 0.5 to 1 second and to darkness in 2 to 3 seconds. Limit the range to about 4 stops.

**Prompt phrase:**

```text
Use histogram auto-exposure limited to EV 6 to 13, 0.7 seconds toward bright and 2.5 seconds
toward dark, ignoring the brightest 5%.
```

**Neighboring words:** *eye adaptation* (another name), *histogram* (a count of how many pixels are how bright), *metering* (choosing which part to measure)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Exposure value (EV100)

![A sunny ruin, with real light units. Bad: EV100 8, an indoor setting: seven stops too bright. Good: EV100 15, set for sun: correct at first try.](images/post-processing-and-camera/exposure-value.png)

**Look at:** the three settings and how they change the same place.

**What it is:** One number for how much light a camera expects, where each step of 1 halves or doubles the light.

**When to use it:** Use it to set lights and cameras in the same units as real photography.

**Typical value:**

- **Sourced:** Unity uses EV100 for all its exposure values ([Unity HDRP, Exposure](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Override-Exposure.md)).
- **Rule of thumb:** sunny day about 15, overcast 12 to 13, lit room 5 to 8, street at night 0 to 4.

**Prompt phrase:**

```text
Set the outdoor exposure to EV100 14.5 and the tavern interior to EV100 6, with real light
units for the sun and lamps.
```

**Neighboring words:** *stop* (one step of 1), *aperture* (the size of the lens opening), *ISO* (how sensitive the sensor is)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Local exposure

![A dark tavern with a sunny window. Bad: One exposure: the corners sink into black. Good: Local exposure: corners lift, window holds.](images/post-processing-and-camera/local-exposure.png)

**Look at:** the dark room and the bright doorway. The right shows detail in both.

**What it is:** Brightening dark areas and darkening bright ones separately in the same picture.

**When to use it:** Use it for dark rooms with bright windows. Too much looks like a phone filter.

**Typical value:**

- **Rule of thumb:** reduce highlights by 20 to 40% and lift shadows by 10 to 30%, and keep small-scale contrast.

**Prompt phrase:**

```text
Add local exposure: highlight contrast 0.7, shadow contrast 0.8, keeping fine detail, so
both the room and the garden are readable.
```

**Neighboring words:** *dodge and burn* (the same idea by hand), *halo* (a bright ring when it is too strong), *bilateral grid* (a way to blur light but keep edges)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Bloom

![A neon alley. Bad: Threshold low, amount high: a foggy mess. Good: Only very bright pixels glow, and gently.](images/post-processing-and-camera/bloom.png)

**Look at:** the glow. The left covers everything in haze, the right only the real light sources.

**What it is:** Light that spreads around very bright things, as in a real lens or eye.

**When to use it:** Use it for lamps, sun glints, fire, and magic. Avoid it on plain white walls.

**Typical value:**

- **Sourced:** Unity notes that a threshold above 0 breaks energy conservation, so none is needed with realistic light ([Unity HDRP, Bloom](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Bloom.md)).
- **Rule of thumb:** mix 3 to 8% of a wide blur into the picture. If you can point at the bloom, it is too strong.

**Prompt phrase:**

```text
Add energy-conserving bloom at 5%, no threshold, built from 6 blur sizes, so only lamps and
sun glints glow.
```

**Neighboring words:** *threshold* (the brightness where it starts), *scatter* (how far it spreads), *halation* (a red-orange glow from film)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Lens flare

![A low sun over forest hills. Bad: Loud rings and discs hide half the view. Good: Faint ghosts in one line through the center.](images/post-processing-and-camera/lens-flare.png)

**Look at:** the spots in line with the sun. The left has a rainbow of circles over the subject.

**What it is:** Ghost shapes and streaks from light bouncing inside a lens.

**When to use it:** Use it for a bright light in or near the frame. Fade it when something covers the light.

**Typical value:**

- **Rule of thumb:** use 3 to 5 faint shapes at 5 to 15% strength, on a line from the light through the center.

**Prompt phrase:**

```text
Add a subtle lens flare on the sun: 4 faint ghosts at 10%, on the line through the center,
fading in 0.1 seconds when hidden.
```

**Neighboring words:** *ghost* (one reflected shape), *starburst* (rays around the light), *veiling glare* (haze over the whole picture)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Anamorphic flare

![Headlights on a wet night road. Bad: Round glow: looks like any game. Good: Anamorphic: thin blue streaks, wide-film look.](images/post-processing-and-camera/anamorphic-flare.png)

**Look at:** the headlights. On the right a thin blue line stretches sideways.

**What it is:** A long horizontal streak from bright lights, as made by wide-screen film lenses.

**When to use it:** Use it for headlights, screens, and science fiction. One or two per shot is enough.

**Typical value:**

- **Rule of thumb:** make it 5 to 10 times wider than the light and very thin, in pale blue, under 30% strength.

**Prompt phrase:**

```text
Add thin blue anamorphic streaks to the headlights, 8 times wider than the lamp, 25%
strength, only on values above 5.0.
```

**Neighboring words:** *anamorphic lens* (a lens that squeezes the picture sideways), *streak filter* (a glass filter with lines), *oval bokeh* (the matching stretched blur)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Depth of field

![An apple bowl on a tavern table. Bad: Everything sharp: the eye has no place to rest. Good: Focus on the table, soft background.](images/post-processing-and-camera/depth-of-field.png)

**Look at:** the background. It softens on the right, and the traveler stands out.

**What it is:** Keeping one distance sharp while nearer and farther things blur.

**When to use it:** Use it for dialogue, photo modes, and cutscenes. In play, keep it weak, since players look around.

**Typical value:**

- **Sourced:** Unity can use the physical camera's focus, or separate near and far ranges ([Unity HDRP, Depth of field](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Depth-of-Field.md)).
- **Rule of thumb:** for a portrait use 85 mm at f/2.8. In play, blur only what lies beyond about 50 m.

**Prompt phrase:**

```text
In dialogue, focus on the speaker's near eye with an 85 mm lens at f/2.8, and move focus
over 0.4 seconds when the speaker changes.
```

**Neighboring words:** *focal plane* (the sharp distance), *circle of confusion* (the size of the blur), *rack focus* (moving focus from one thing to another)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Bokeh

![City lights behind a street sign. Bad: Gaussian blur: lights fade into fog. Good: Bokeh: each light becomes a clean disc.](images/post-processing-and-camera/bokeh.png)

**Look at:** the lights in the back. The left is a soft smear, the right has clear round discs.

**What it is:** The shape that out-of-focus lights take, usually discs or polygons.

**When to use it:** Use it when blurred lights are in view, such as a street at night or candles.

**Typical value:**

- **Sourced:** Unity links the shape to the physical camera's blades and curvature ([Unity HDRP, HDRP camera](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/hdrp-camera-component-reference.md)).
- **Rule of thumb:** use a round disc wide open, and 5 to 9 blades when the lens is closed down.

**Prompt phrase:**

```text
Use a gather-based bokeh with 7 blades. Blur in HDR before tone mapping, so street lights
become bright discs.
```

**Neighboring words:** *aperture blades* (the parts that shape the opening), *Gaussian blur* (a soft blur without a shape), *cat-eye bokeh* (discs cut at the edges of the frame)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Motion blur

![A car at 120 km per hour. Bad: No blur: the car could be parked. Good: Blur along the motion: speed in one frame.](images/post-processing-and-camera/motion-blur.png)

**Look at:** the background during a fast turn.

**What it is:** A smear along the path of anything that moves while the picture is being taken.

**When to use it:** Use it for fast turns, racing, and 30 fps games. Always give players a way to turn it off.

**Typical value:**

- **Sourced:** Unity builds it from the per-pixel motion of the scene ([Unity HDRP, Motion blur](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Motion-Blur.md)).
- **Rule of thumb:** use a 180° shutter, which is half a frame, and cap the smear at 2 to 3% of screen width.

**Prompt phrase:**

```text
Add motion blur with a 180 degree shutter and 12 samples, limited to 2.5% of screen width,
with an on/off setting.
```

**Neighboring words:** *velocity buffer* (how far each pixel moved), *tile max* (a trick that lets the smear leave the object), *judder* (visible steps in motion)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Per-object motion blur

![Camera tracks a cyclist as a train passes. Bad: Camera blur only: the fast train stays sharp. Good: Per object: the train streaks, the rider is sharp.](images/post-processing-and-camera/per-object-motion-blur.png)

**Look at:** the moving object and the street behind it.

**What it is:** Motion blur only on the things that move, while a still background stays sharp.

**When to use it:** Use it for swords, wheels, and cars when the camera stands still.

**Typical value:**

- **Sourced:** Unity calculates motion for each object first, then for the camera ([Unity HDRP, Motion vectors](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Motion-Vectors.md)).
- **Rule of thumb:** needs motion vectors for every moving model, including animated characters.

**Prompt phrase:**

```text
Blur moving objects from per-object motion vectors, including skinned characters, and leave
the static street sharp.
```

**Neighboring words:** *camera motion blur* (blur from camera movement only), *skinned mesh* (a model moved by bones), *smear frame* (a drawn version of the same idea)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Chromatic aberration

![A temple view with a game menu. Bad: Strong, over the text: hurts to read. Good: Faint, corners only, drawn under the text.](images/post-processing-and-camera/chromatic-aberration.png)

**Look at:** the edges of the picture. The left has colored outlines everywhere.

**What it is:** Thin red and blue edges, from a lens that bends colors by different amounts.

**When to use it:** Use it lightly for old cameras, or for a moment when the player is hurt. Keep it off text.

**Typical value:**

- **Sourced:** Unity describes it as a lens failing to bring all colors to the same point ([Unity HDRP, Chromatic aberration](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Chromatic-Aberration.md)).
- **Rule of thumb:** 0 in the center and at most 1 to 2 pixels at the corners.

**Prompt phrase:**

```text
Add chromatic aberration only toward the corners, 1.5 px at most. Raise it to 6 px for 0.2
seconds when the player is hit.
```

**Neighboring words:** *fringing* (the colored edges), *lateral* (sideways, toward the corners), *prism* (glass that splits colors)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Vignette

![A traveler in a sunny yard. Bad: Black corners: like looking through a pipe. Good: Corners 25% darker: you just look at the center.](images/post-processing-and-camera/vignette.png)

**Look at:** the corners. The left looks like a tunnel, the right just leads your eye inward.

**What it is:** A slight darkening toward the edges of the picture.

**When to use it:** Use it to pull the eye to the middle, or to show low health. Avoid it in bright, open scenes.

**Typical value:**

- **Sourced:** Unity says it can draw focus to the center ([Unity HDRP, Vignette](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Vignette.md)).
- **Rule of thumb:** darken the corners by 10 to 25%, fading over the outer 40 to 50%.

**Prompt phrase:**

```text
Add a soft vignette: corners 15% darker, starting halfway out, and never pure black.
```

**Neighboring words:** *falloff* (how softly it fades), *cos⁴ law* (why real lenses darken), *edge burn* (the same by hand)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Film grain

![A lamp-lit room at night. Bad: Heavy colored noise over everything. Good: Fine gray grain, strongest in the midtones.](images/post-processing-and-camera/film-grain.png)

**Look at:** the smooth sky. The left has coarse noise on everything, the right fine grain in the mid tones.

**What it is:** Fine moving noise that looks like photographic film.

**When to use it:** Use it for mood and to hide color bands in dark skies.

**Typical value:**

- **Sourced:** Unity describes it as the random texture of particles in film ([Unity HDRP, Film grain](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Film-Grain.md)).
- **Rule of thumb:** use 2 to 5% strength, 1 to 2 px grains, less in white and black areas, changing every frame.

**Prompt phrase:**

```text
Add 3% film grain, strongest in the mid tones, at 1.5 px and changed every frame, after tone
mapping.
```

**Neighboring words:** *banding* (visible steps in a gradient), *dithering* (noise that hides those steps), *response curve* (where the grain is strong)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Lens distortion

![A tiled hall seen through a wide lens. Bad: Strong barrel: straight walls bow like a fishbowl. Good: Slight barrel, 2%: a lens, not a mistake.](images/post-processing-and-camera/lens-distortion.png)

**Look at:** the columns near the edge. The left bends them strongly.

**What it is:** Straight lines that curve because of the lens, outward or inward.

**When to use it:** Use it to match filmed footage, for helmet cameras, or to calm a very wide view.

**Typical value:**

- **Sourced:** Unity also offers Panini projection for wide views, which keeps vertical lines straight ([Unity HDRP, Panini projection](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Panini-Projection.md)).
- **Rule of thumb:** keep it under 5% in play. Scale the picture up slightly to hide empty corners.

**Prompt phrase:**

```text
Add 3% barrel distortion to the helmet camera view and scale it by 1.04, so no black corners
show.
```

**Neighboring words:** *barrel* (lines bow outward), *pincushion* (lines bow inward), *Panini projection* (a gentle way to show a wide view)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Sharpening

![A brick temple wall, close up. Bad: Too strong: white halos around every edge. Good: Light and contrast-aware: crisp, no halos.](images/post-processing-and-camera/sharpening.png)

**Look at:** the stone texture. The left has white outlines, the right is just clear.

**What it is:** Raising contrast between neighboring pixels, so fine detail looks crisper.

**When to use it:** Use it after temporal anti-aliasing or upscaling, which soften the picture.

**Typical value:**

- **Sourced:** Unity warns against its CAS sharpening when the screen percentage is below 50% ([Unity HDRP, Dynamic resolution](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Dynamic-Resolution.md)).
- **Rule of thumb:** start at 0.2 to 0.4 of the scale. White outlines mean it is too strong.

**Prompt phrase:**

```text
Sharpen with contrast-adaptive sharpening at 0.3, after upscaling and before film grain,
with no white halos.
```

**Neighboring words:** *CAS* (sharpening that is weaker where contrast is already high), *halo* (a false bright outline), *unsharp mask* (the classic method)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Focal length

![The same traveler, same size on screen. Bad: 16 mm, very near: the temple shrinks away. Good: 70 mm, far back: the temple looms behind.](images/post-processing-and-camera/focal-length.png)

**Look at:** the temple behind the traveler. They stay the same size, but the background grows.

**What it is:** How strongly a lens magnifies: short shows a wide view, long shows a narrow one.

**When to use it:** Use wide lenses for speed and space, and long ones for faces and to make things loom.

**Typical value:**

- **Sourced:** Unity's camera can be set by focal length and sensor size ([Unity HDRP, HDRP camera](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/hdrp-camera-component-reference.md)).
- **Rule of thumb:** on a 36 mm sensor use 24 mm for places, 35 to 50 mm for talking, and 85 mm for faces.

**Prompt phrase:**

```text
Shoot the reveal at 85 mm from far back, so the temple looms behind the traveler. Use 24 mm
for the run through the halls.
```

**Neighboring words:** *field of view* (the same thing as an angle), *compression* (the background looks closer), *dolly zoom* (moving while changing the lens)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Color LUT

![A cabin by a lake, one LUT over the frame. Bad: LUT at 100%: greens gone, skin and wood too. Good: LUT at 40%: teal shadows, colors still true.](images/post-processing-and-camera/color-lut.png)

**Look at:** the overall color. The same frame turns from plain to a warm evening.

**What it is:** A small table that replaces every color with another one, holding a complete look.

**When to use it:** Use it to apply a finished grade cheaply, or to blend between looks from area to area.

**Typical value:**

- **Sourced:** Unity explains how to make one in Photoshop or DaVinci Resolve ([Unity HDRP, Authoring LUTs](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Authoring-LUTs.md)).
- **Rule of thumb:** use a 32 or 33 step cube, and make it after tone mapping is set.

**Prompt phrase:**

```text
Apply the grade as a 33 × 33 × 33 LUT. Blend from the village LUT to the swamp LUT over 3
seconds at the border.
```

**Neighboring words:** *grading* (choosing the colors of a picture), *cube file* (a common format), *log space* (a way to store HDR in a LUT)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## White balance

![A candle-lit tavern. Bad: Set to daylight 6,500 K: orange over everything. Good: Set to 3,200 K: whites near white, still warm.](images/post-processing-and-camera/white-balance.png)

**Look at:** the white cloth. It is orange on the left and white on the right.

**What it is:** Shifting all colors, so white things look white under warm or cool light.

**When to use it:** Use it to correct lamp-lit rooms, or on purpose to make a scene feel hot or cold.

**Typical value:**

- **Sourced:** in Unity, a higher temperature gives a warmer picture ([Unity HDRP, White balance](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-White-Balance.md)).
- **Rule of thumb:** correct only 50 to 80% of the way, so a candle-lit room still feels warm.

**Prompt phrase:**

```text
Balance the camera to 4300 K inside the 3000 K tavern, so it stays warm but the tablecloth
reads as white.
```

**Neighboring words:** *color temperature* (warm to cool, in kelvin), *tint* (green to magenta), *neutral* (without a color cast)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>

## Post-process order

![Where each effect runs in the frame. Bad: Bloom after tone mapping: nothing left to glow. Good: Linear HDR effects first, display effects last.](images/post-processing-and-camera/post-process-order.png)

**Look at:** the lamps. Blurring after tone mapping turns them gray. Blurring before keeps them bright.

**What it is:** The order in which picture effects run, which changes how they look.

**When to use it:** Check it when bloom looks dull, grain gets blurred, or the interface glows.

**Typical value:**

- **Rule of thumb:** temporal anti-aliasing, depth of field, motion blur, bloom, exposure and tone mapping, LUT, sharpening, grain, then the interface.

**Prompt phrase:**

```text
Run effects in this order: TAA, depth of field, motion blur, and bloom in HDR, then tone
mapping, LUT, and grain. Draw the interface last.
```

**Neighboring words:** *HDR stage* (before tone mapping), *display stage* (after it), *uber pass* (several effects in one shader)

<sub>[Example source](examples/post_processing_and_camera.py)</sub>
