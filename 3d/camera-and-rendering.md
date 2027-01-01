<!-- status: done -->
# Camera and rendering

## Tilt-shift miniature

![A toy town seen from above. Bad: Normal lens: a city street from a tower. Good: Tilt-shift blur: the same city becomes a toy.](images/camera-and-rendering/tilt-shift.png)

**Look at:** the front and the back of the town. Both blur, so your eye reads the houses as toys.

**What it is:** Blurring the top and bottom of a wide scene so it looks like a small model.

**When to use it:** Use it on cities, factories, maps, and explainer shots seen from above.

**Typical value:**

- **Sourced:** the blur imitates the shallow focus of close-up photography ([Wikipedia, Miniature faking](https://en.wikipedia.org/wiki/Miniature_faking)).
- **Rule of thumb:** look down at 30 to 45 degrees, keep about a fifth of the frame sharp, and raise the color strength slightly.

**Prompt phrase:**

```text
Render the city as a tilt-shift miniature: camera 40 degrees down, one sharp band through
the main square, strong blur in front and behind.
```

**Neighboring words:** *miniature faking* (the formal name), *focus plane* (the sharp layer), *diorama* (a small model scene)

<sub>[Example source](examples/camera_and_rendering.py)</sub>

## Two-point perspective

![A concrete tower for an architecture firm. Bad: Camera tilted up: the walls fall backward. Good: Lens shifted up: every vertical stays vertical.](images/camera-and-rendering/two-point-perspective.png)

**Look at:** the edges of the tower. On the left they lean together. On the right they stand straight.

**What it is:** Keeping the camera level and sliding the lens, so all vertical lines stay vertical.

**When to use it:** Use it for buildings, rooms, shelves, and product fronts.

**Typical value:**

- **Sourced:** a tall building seems to fall away when you tilt the camera up. Shift lenses fix that ([Wikipedia, Perspective control](https://en.wikipedia.org/wiki/Perspective_control)).
- **Rule of thumb:** place the camera at 1.5 m with zero tilt, and frame with lens shift only.

**Prompt phrase:**

```text
Render the tower in two-point perspective: camera level at eye height, lens shifted up,
every vertical edge parallel to the frame.
```

**Neighboring words:** *lens shift* (sliding the picture on the sensor), *keystone* (walls that lean in), *vanishing point* (where parallel lines meet)

<sub>[Example source](examples/camera_and_rendering.py)</sub>

## Orthographic camera

![A tiny room for an app illustration. Bad: Wide lens: near corner swells, walls splay out. Good: Orthographic: parallel edges stay parallel.](images/camera-and-rendering/orthographic-camera.png)

**Look at:** the two walls and the floor. On the right, opposite edges run parallel.

**What it is:** A camera with no perspective, so size does not change with distance.

**When to use it:** Use it for isometric icons, app illustrations, game maps, and technical views.

**Typical value:**

- **Sourced:** in this mode parallel lines look parallel and don't meet ([Blender Manual, Cameras](https://docs.blender.org/manual/en/latest/render/cameras.html)).
- **Rule of thumb:** for a true isometric view, turn the camera 45 degrees and tilt it down 35.3 degrees.

**Prompt phrase:**

```text
Render the room with an orthographic camera, turned 45 degrees and tilted down 35.3 degrees.
Keep the same angle for every icon in the set.
```

**Neighboring words:** *isometric* (all three axes look equally long), *perspective camera* (far things look smaller), *axonometric* (the whole family of such views)

<sub>[Example source](examples/camera_and_rendering.py)</sub>

## Macro depth of field

![A ladybug on a leaf, 7 mm long. Bad: Everything sharp: it looks as big as a car. Good: Thin focus: now it reads as tiny.](images/camera-and-rendering/macro-depth-of-field.png)

**Look at:** the back of the shell and the leaf. On the right only the ladybug's head is sharp.

**What it is:** Very thin focus, as in photos of very small things.

**When to use it:** Use it to make a subject look a few millimeters wide.

**Typical value:**

- **Sourced:** limited depth of field is an important limit in macro photography ([Wikipedia, Macro photography](https://en.wikipedia.org/wiki/Macro_photography)).
- **Rule of thumb:** keep only 5% to 20% of the subject sharp, and put the focus on the nearest eye.

**Prompt phrase:**

```text
Render it as a macro photo: 100 mm lens, focus on the ladybug's head, sharp zone about 2 mm
deep, and the flowers melted into color.
```

**Neighboring words:** *bokeh* (the look of the blur), *aperture* (the opening that controls it), *focus stacking* (joining many sharp slices)

<sub>[Example source](examples/camera_and_rendering.py)</sub>

## Hero angle

![A small robot toy on a box cover. Bad: Camera from above: a toy on a table. Good: Camera at its feet, wide lens: a giant.](images/camera-and-rendering/hero-angle.png)

**Look at:** the legs and the head. The same toy towers over you on the right.

**What it is:** A low camera with a wide lens that makes a subject look large and powerful.

**When to use it:** Use it for covers, shoes, cars, robots, and game characters.

**Typical value:**

- **Rule of thumb:** put the camera at 5% to 20% of the subject's height, with a 20 to 28 mm lens.

**Prompt phrase:**

```text
Shoot the robot from ankle height with a 24 mm lens, close to its feet, so the head sits
high in the frame against the sky.
```

**Neighboring words:** *low angle* (a camera looking up), *forced perspective* (using distance to fake size), *foreshortening* (near parts look larger)

<sub>[Example source](examples/camera_and_rendering.py)</sub>

## Light bounces

![An attic room. The sun comes through one window. Bad: 0 bounces: black wherever the sun doesn't hit. Good: 8 bounces: light fills the room from the floor.](images/camera-and-rendering/light-bounces.png)

**Look at:** the ceiling and the back wall. Without bounces they stay almost black.

**What it is:** How many times a ray of light may hit a surface and go on.

**When to use it:** Raise it for white rooms, glass, and mirrors. Lower it to save time outdoors.

**Typical value:**

- **Sourced:** Blender lets you limit diffuse, glossy, and transmission bounces separately ([Blender Manual, Light Paths](https://docs.blender.org/manual/en/latest/render/cycles/render_settings/light_paths.html)).
- **Rule of thumb:** 4 for outdoor scenes, 8 for rooms, and 12 or more for stacked glass.

**Prompt phrase:**

```text
Use 8 diffuse bounces for the attic so the sun patch on the floor lights the ceiling. Keep
glossy at 4.
```

**Neighboring words:** *global illumination* (light that bounces around), *indirect light* (light after the first hit), *ambient light* (a flat fake for it)

<sub>[Example source](examples/camera_and_rendering.py)</sub>

## Noise threshold

![The same attic room, two render settings. Bad: Few samples: grain crawls over the walls. Good: Renders until noise is below the threshold.](images/camera-and-rendering/noise-threshold.png)

**Look at:** the walls and the sofa. The grain on the left comes from too few light samples.

**What it is:** A limit that tells the renderer to work on each area until it is clean enough.

**When to use it:** Use it instead of guessing one sample number for the whole picture.

**Typical value:**

- **Sourced:** with the threshold on, Cycles uses adaptive sampling ([Blender Manual, Sampling](https://docs.blender.org/manual/en/latest/render/cycles/render_settings/sampling.html)).
- **Rule of thumb:** 0.1 for previews, 0.01 for final pictures, and a cap of 1,000 to 4,000 samples.

**Prompt phrase:**

```text
Set the noise threshold to 0.01 with a cap of 2,000 samples, then denoise. Dark corners
should get the most samples.
```

**Neighboring words:** *samples* (light rays per pixel), *adaptive sampling* (more rays where needed), *fireflies* (single very bright dots)

<sub>[Example source](examples/camera_and_rendering.py)</sub>

## Over-denoising

![A teddy and a letter, cleaned by the denoiser. Bad: 1 sample, denoised: fur and text turn to paint. Good: 400 samples, denoised: every thread survives.](images/camera-and-rendering/over-denoising.png)

**Look at:** the letter and the fur. On the left the words are smeared, and the fur looks painted.

**What it is:** Cleaning a picture that has too little information, so the cleaner invents smooth shapes.

**When to use it:** Check it on text, hair, fabric, and grain before the final render.

**Typical value:**

- **Sourced:** denoising gives a less noisy picture without more samples ([Blender Manual, Sampling](https://docs.blender.org/manual/en/latest/render/cycles/render_settings/sampling.html)).
- **Rule of thumb:** the picture should already be readable before denoising. Below about 64 samples, fine texture is at risk.

**Prompt phrase:**

```text
Render 400 samples before denoising, give the denoiser the color and normal passes, and
compare the letter at 100% zoom.
```

**Neighboring words:** *denoiser* (the cleaning tool), *albedo pass* (a flat color guide), *smearing* (detail wiped away)

<sub>[Example source](examples/camera_and_rendering.py)</sub>

## Shadow catcher

![A 3D armchair placed on a tiled floor. Bad: No shadow: the chair floats like a sticker. Good: Shadow catcher: only its shadow shows.](images/camera-and-rendering/shadow-catcher.png)

**Look at:** the floor under the chair. Without the shadow you can't tell where it stands.

**What it is:** An invisible floor that keeps only the shadow that falls on it.

**When to use it:** Use it to place 3D products into photos and videos, or to export a product with a soft shadow.

**Typical value:**

- **Sourced:** in Blender it is an object setting, and a render pass can store the shadow separately ([Blender Manual, Object Data](https://docs.blender.org/manual/en/latest/render/cycles/object_settings/object_data.html)).
- **Rule of thumb:** match the direction and softness of the shadows that are already in the photo.

**Prompt phrase:**

```text
Add a shadow catcher under the chair, and match the sun direction and the shadow softness of
the floor photo.
```

**Neighboring words:** *contact shadow* (the dark line where things touch), *holdout* (an object that cuts a hole), *compositing* (joining pictures in layers)

<sub>[Example source](examples/camera_and_rendering.py)</sub>

## Overscan

![A hand-held shot of a lighthouse, stabilized later. Bad: No spare pixels: black wedges after the rotation. Good: Rendered 16% larger: the crop stays full.](images/camera-and-rendering/frame-overscan.png)

**Look at:** the corners. After the shot is turned straight, the left one has nothing left to show.

**What it is:** Rendering a little more than the final frame, so there is spare picture at the edges.

**When to use it:** Use it before stabilizing, camera shake, lens distortion, or reframing.

**Typical value:**

- **Rule of thumb:** 5% to 10% extra on each axis. Use more when the camera moves a lot.

**Prompt phrase:**

```text
Render with 10% overscan on all sides. Apply the shake and the lens distortion in
compositing, then crop to 1920 by 1080.
```

**Neighboring words:** *crop* (cutting the edges), *safe area* (the part everyone sees), *handles* (spare frames before and after a shot)

<sub>[Example source](examples/camera_and_rendering.py)</sub>

## Cryptomatte

![Red balloon to blue: one change after the render. Bad: Color key: other reds turn blue, edges stay ragged. Good: Cryptomatte: an exact mask of that one balloon.](images/camera-and-rendering/cryptomatte.png)

**Look at:** the striped balloon and the hills. On the left they turn blue too.

**What it is:** A render layer that stores an exact mask for every object.

**When to use it:** Turn it on for every final render, so that you can recolor or fix one thing later.

**Typical value:**

- **Sourced:** it makes masks for single objects or materials, with support for motion blur and depth of field ([Wikipedia, Cryptomatte](https://en.wikipedia.org/wiki/Cryptomatte)).
- **Rule of thumb:** save object and material masks. Use clear object names, because you pick by name later.

**Prompt phrase:**

```text
Export Cryptomatte passes for objects and materials, then turn only the front balloon blue
in compositing.
```

**Neighboring words:** *matte* (a black and white mask), *ID pass* (an older version with rough edges), *color key* (a mask made from a color)

<sub>[Example source](examples/camera_and_rendering.py)</sub>

## Light groups

![The client wants the lamp dimmer, after the render. Bad: One flat file: dimming darkens the whole room. Good: Light groups: only the lamp goes down.](images/camera-and-rendering/render-in-layers.png)

**Look at:** the screen and the mug. On the right they keep their brightness when the lamp goes down.

**What it is:** Saving the light of each lamp in its own layer, so you can mix them after the render.

**When to use it:** Use it when a client may ask for a mood change, or for a day and a night version.

**Typical value:**

- **Sourced:** Blender can change the color and strength of single lights this way without a new render ([Blender Manual, Passes](https://docs.blender.org/manual/en/latest/render/layers/passes.html)).
- **Rule of thumb:** three to five groups are enough: key, practical lights, screens, sky.

**Prompt phrase:**

```text
Put the lamp, the screen, and the window in separate light groups, so I can dim the lamp by
two stops without a new render.
```

**Neighboring words:** *render pass* (any separate layer of a render), *relighting* (changing light later), *stop* (doubling or halving the light)

<sub>[Example source](examples/camera_and_rendering.py)</sub>
