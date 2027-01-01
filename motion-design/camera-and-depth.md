<!-- status: done -->
# Camera and depth

## Dolly zoom

![A woman in a yellow coat stands in a hotel hallway. Bad: the camera moves in and she fills the frame. Good: she stays the same size while the hallway stretches away behind her.](images/camera-and-depth/dolly-zoom.gif)

**Look at:** the hallway behind her. The camera makes the same move in both versions; only the lens changes.

**What it is:** Moving the camera toward someone while zooming out by the same amount, so they stay the same size while the space around them warps.

**When to use it:** Use it once, at the moment of dread, vertigo, or sudden realization. Used often, it becomes a gimmick.

**Typical value:**

- **Sourced:** it works in two directions: dolly in while zooming out, or dolly out while zooming in ([Adobe](https://www.adobe.com/creativecloud/video/production/cinematography/camera-shots-and-angles/dolly-zoom-shot.html)). It's also called the Vertigo effect ([StudioBinder](https://www.studiobinder.com/blog/what-is-the-vertigo-effect/)).
- **Rule of thumb:** keep focal length ÷ distance constant. Here distance falls from 8 m to 2.2 m, so focal length drops to 27.5% of where it started.

**Prompt phrase:**

```text
Dolly zoom on her realization: dolly in from 8m to 2.2m while widening the lens to keep her exactly the same size in frame, over 1.9 seconds with a slow ease-in-out. The hallway should stretch away behind her.
```

**Neighboring words:** *parallax* (near things move more than far ones), *compression* (long lenses flatten depth), *push-in* (a plain move toward the subject)

<sub>[Example source](examples/camera-and-depth/dolly-zoom.tsx)</sub>

## Droste effect

![The camera zooms into a painting on a living room wall. Bad: the painting is a landscape, so the zoom ends and jumps back. Good: the painting shows the same room, so the zoom never ends.](images/camera-and-depth/droste-effect.gif)

**Look at:** the moment the loop restarts. On the left the picture jumps. On the right the last frame matches the first one.

**What it is:** A picture that contains a smaller copy of itself, which contains another copy, and so on.

**When to use it:** Use it for endless zoom loops, album covers, and stories about repetition. It works best when the inner frame is a natural object, such as a painting, screen, or box.

**Typical value:**

- **Sourced:** the name comes from a Dutch cocoa tin that shows a nurse carrying a box with the same picture on it ([Adobe](https://www.adobe.com/creativecloud/photography/discover/droste-effect.html)).
- **Rule of thumb:** zoom by exactly 1 divided by the size of the inner copy, and multiply the scale by the same amount each frame. Here the copy is 26% of the size, so each loop zooms 3.85 times.

**Prompt phrase:**

```text
Create a seamless Droste loop: the painting on the wall shows this same room at 26% scale. Zoom into it for 3.6 s at a constant exponential rate, ending on a frame identical to the first.
```

**Neighboring words:** *mise en abyme* (the art-history name for an image inside itself), *match loop* (a loop whose end equals its start), *fixed point* (the one spot that does not move during the zoom)

<sub>[Example source](examples/camera-and-depth/droste-effect.tsx)</sub>

<!-- pairs:start -->
## Parallax

![A ride past hills at dusk. Bad: All layers move alike: a flat poster. Good: Near moves fast, far moves slowly.](images/camera-and-depth/parallax.gif)

**Look at:** the moon, the hills, and the bushes in front.

**What it is:** Things near the camera cross the picture faster than things far away.

**When to use it:** Use it for landscapes, title pages, and side-scrolling scenes.

**Typical value:**

- **Rule of thumb:** 3 to 5 layers. Each layer moves at about half the speed of the one in front of it.

**Prompt phrase:**

```text
Split the scene into 4 layers and move them at 100, 50, 25, and 8% of the camera speed.
```

**Neighboring words:** *multiplane camera* (the film device for it), *depth cue* (a sign of distance), *scroll parallax* (tied to scrolling)

<sub>[Example source](examples/camera-and-depth.pairs)</sub>

## Push-in

![A lonely castle door. Bad: The camera stands far away. Good: Slowly closer: something is up.](images/camera-and-depth/push-in.gif)

**Look at:** the size of the door at the beginning and end.

**What it is:** The camera moves slowly toward the subject.

**When to use it:** Use it when a feeling grows, a decision is near, or a detail matters.

**Typical value:**

- **Rule of thumb:** 3 to 10% larger over 4 to 8 s for unease, 20 to 40% for a reveal. Start and stop softly.

**Prompt phrase:**

```text
Push in slowly on the castle door, 12% over 6 s, ease in and out, with the door in the center.
```

**Neighboring words:** *dolly in* (the camera rolls forward), *zoom* (only the lens changes), *Ken Burns effect* (for photos)

<sub>[Example source](examples/camera-and-depth.pairs)</sub>

## Ken Burns effect

![An old village in a documentary. Bad: A still photo: a slide show. Good: A slow drift tells you where to look.](images/camera-and-depth/ken-burns.gif)

**Look at:** how the picture moves toward the houses at the back.

**What it is:** Slowly moving and zooming over a still photo.

**When to use it:** Use it for photos in films and for title pictures.

**Typical value:**

- **Rule of thumb:** 5 to 15% change in size over 4 to 8 s, ending on the important part, and the next photo moves in another direction.

**Prompt phrase:**

```text
Drift from the whole village to the purple houses, 100 to 118% over 6 s, linear, with a cross-fade to the next photo.
```

**Neighboring words:** *pan and zoom* (another name), *push-in* (toward one point), *rostrum camera* (the old device for it)

<sub>[Example source](examples/camera-and-depth.pairs)</sub>

## Orbit shot

![A model of a small house. Bad: From the front it's just a square. Good: The camera circles: it's a house.](images/camera-and-depth/orbit.gif)

**Look at:** when you understand the shape.

**What it is:** The camera moves in a circle around the subject.

**When to use it:** Use it to show the form of a product, a building, or a hero.

**Typical value:**

- **Rule of thumb:** 15 to 40 degrees in 3 to 6 s for products, a full circle in 8 to 12 s, always at one distance.

**Prompt phrase:**

```text
Orbit the model by 360 degrees in 8 s at a height of 25 degrees, constant speed, looping.
```

**Neighboring words:** *arc shot* (part of a circle), *turntable* (the object turns instead), *parallax* (what makes the depth visible)

<sub>[Example source](examples/camera-and-depth.pairs)</sub>

## Rack focus

![A cup in front, a door behind it. Bad: Everything sharp: who matters?. Good: Focus moves from the cup to the door.](images/camera-and-depth/rack-focus.gif)

**Look at:** which thing is sharp at the start and at the end.

**What it is:** Moving the sharp area from one thing to another during the shot.

**When to use it:** Use it to lead the eye without a cut, for example from a letter to the person behind it.

**Typical value:**

- **Rule of thumb:** 0.5 to 1.5 s, in time with a look or a word. Fast feels alarming, slow feels thoughtful.

**Prompt phrase:**

```text
Rack focus from the cup in the foreground to the door in the background over 1 s, just when the light goes on.
```

**Neighboring words:** *focus pull* (the camera crew's word), *depth of field* (how deep the sharp area is), *bokeh* (the look of the blur)

<sub>[Example source](examples/camera-and-depth.pairs)</sub>

## Handheld camera

![A search with a flashlight in a night forest. Bad: Jitter without a pattern: broken video. Good: Slow sway, small tremor: a person holds it.](images/camera-and-depth/handheld.gif)

**Look at:** the rhythm of the shaking.

**What it is:** Small, uneven camera movement, as if someone were holding the camera.

**When to use it:** Use it for documentary looks, tension, and scenes from a character's view.

**Typical value:**

- **Rule of thumb:** smooth noise at 0.3 to 1 Hz for the sway, about 10% of that at 6 to 10 Hz, and at most 1% of the picture width.

**Prompt phrase:**

```text
Add handheld motion from smooth noise: 6 px sway at 0.5 Hz plus 0.6 px tremor at 8 Hz, and 0.4 degrees of roll.
```

**Neighboring words:** *camera shake* (a short hit), *Perlin noise* (the usual tool), *gimbal* (what removes the shaking)

<sub>[Example source](examples/camera-and-depth.pairs)</sub>

## Tilt

![A very high clock tower. Bad: The whole tower at once, tiny. Good: From the feet up: how tall is it?.](images/camera-and-depth/tilt.gif)

**Look at:** when you see the top.

**What it is:** The camera stays in place and turns up or down.

**When to use it:** Use it to show height, or to reveal something at the end of the move.

**Typical value:**

- **Rule of thumb:** 2 to 4 s, soft start and end, and hold for 1 s at the end.

**Prompt phrase:**

```text
Start at the small person at the bottom, tilt up along the tower for 2.5 s, and end at the clock.
```

**Neighboring words:** *pan* (the same to the side), *pedestal* (the whole camera rises), *reveal* (showing at the end)

<sub>[Example source](examples/camera-and-depth.pairs)</sub>

## Crane shot

![A market behind which a city lies. Bad: Stays at eye level: only one market stall. Good: Rises and shows the whole city.](images/camera-and-depth/crane-shot.gif)

**Look at:** the horizon and everything that appears behind the stalls.

**What it is:** The camera rises or sinks through the air during the shot.

**When to use it:** Use it at the beginning or end of a scene, to go from one person to the whole place.

**Typical value:**

- **Rule of thumb:** 4 to 8 s for a big rise. Keep the main person in the picture until halfway.

**Prompt phrase:**

```text
Start close on the fruit stall and crane up over 5 s until the whole city and the sea can be seen.
```

**Neighboring words:** *boom shot* (a smaller crane), *drone shot* (the free version), *establishing shot* (showing the place)

<sub>[Example source](examples/camera-and-depth.pairs)</sub>

## Depth sorting

![A moon circles a planet. Bad: The planet's moon always stays in front. Good: Passes in front, then behind.](images/camera-and-depth/z-order.gif)

**Look at:** the moon on the far side of its path.

**What it is:** Drawing near things over far things, and changing that order when they move.

**When to use it:** Use it for orbits, card stacks, and flat layers that pretend to be 3D.

**Typical value:**

- **Rule of thumb:** change the order at the moment when both don't overlap. Scale by 10 to 30% between near and far.

**Prompt phrase:**

```text
Let the moon pass behind the planet on the far half of its orbit, and shrink it by 30% there.
```

**Neighboring words:** *z-index* (the CSS word), *occlusion* (near things cover far ones), *painter's algorithm* (drawing from back to front)

<sub>[Example source](examples/camera-and-depth.pairs)</sub>

## 3D flip

![A tarot card is turned over. Bad: No perspective: it only gets narrow. Good: Perspective: the near edge grows.](images/camera-and-depth/card-flip.gif)

**Look at:** the height of the left and right edge during the turn.

**What it is:** Turning a flat thing around an axis with a vanishing point.

**When to use it:** Use it for cards with two sides, games, and learning cards.

**Typical value:**

- **Sourced:** perspective sets the distance between the viewer and the flat plane. A smaller value gives a stronger effect ([MDN, perspective](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/perspective)).
- **Rule of thumb:** perspective of 800 to 1,200 px for cards, 400 to 700 ms, and swap the sides exactly at 90 degrees.

**Prompt phrase:**

```text
Flip the card around its vertical axis in 600 ms with perspective 700 px, ease-in-out, lifting it by 6% in the middle.
```

**Neighboring words:** *backface visibility* (hiding the back side), *vanishing point* (where lines meet), *foreshortening* (things get shorter in depth)

<sub>[Example source](examples/camera-and-depth.pairs)</sub>
<!-- pairs:end -->
