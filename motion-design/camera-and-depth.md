<!-- status: samples -->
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
