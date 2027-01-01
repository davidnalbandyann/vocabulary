<!-- status: done -->
# Transitions

## Container transform

![A vacation rental card is tapped. Bad: a detail page fades in over the grid. Good: the tapped card itself grows until it becomes the detail page.](images/transitions/container-transform.gif)

**Look at:** the orange card after the tap. On the right you can follow it all the way to the full page.

**What it is:** A transition where the element you tapped changes size and shape until it becomes the next screen.

**When to use it:** Use it when a card, list row, or button opens into its own detail view. Reverse it on the way back so people know where they came from.

**Typical value:**

- **Sourced:** 300 ms to open and 250 ms to close are the defaults in [Material Components for Android](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md#container-transform).
- **Rule of thumb:** go up to 450 ms when the element covers a large distance, as in this example.

**Prompt phrase:**

```text
When I tap a card, use a container transform: the card's bounds and photo expand into the
detail page over 450ms with cubic-bezier(0.2, 0, 0, 1), and the detail text fades in partway
through. Reverse it on back.
```

**Neighboring words:** *shared element* (one item that exists on both screens), *fade through* (old fades out before new fades in), *spatial continuity*

<sub>[Example source](examples/transitions/container-transform.tsx)</sub>

## Graphic match

![A moon cuts to a cup of coffee. Bad: the cup is small and off to one side. Good: the cup lands exactly where the moon was, at the same size.](images/transitions/graphic-match.gif)

**Look at:** the exact moment of the cut. On the right your eye doesn't have to move.

**What it is:** A cut between two different shots whose main shapes line up in position and size, so one seems to become the other.

**When to use it:** Use it to link two ideas, places, or times without a fade, or to open a video with something surprising. It works best with simple shapes such as circles, doors, and horizons.

**Typical value:**

- **Sourced:** film scholar David Bordwell says he and Kristin Thompson coined the term, and that it isn't the same thing as a “match cut” ([Bordwell's blog](https://www.davidbordwell.net/blog/2011/05/25/graphic-content-ahead/)).
- **Rule of thumb:** match the shape's center and size to within about 2% of the frame width, and keep the camera moving the same way across the cut.

**Prompt phrase:**

```text
Hard cut from the moon to a top-down coffee cup as a graphic match: the cup's rim lands on
the moon's exact center and radius. Continue the same slow push-in across the cut. No
dissolve.
```

**Neighboring words:** *eye trace* (where the viewer is looking), *match on action* (cutting mid-movement), *smash cut* (a deliberately jarring cut)

<sub>[Example source](examples/transitions/graphic-match.tsx)</sub>

<!-- pairs:start -->
## Match on action

![A key turns, then a steering wheel turns. Bad: Cut while nothing connects the shots. Good: The turn goes on after the cut.](images/transitions/match-on-action.gif)

**Look at:** the direction and speed of the turn before and after the cut.

**What it is:** A cut in the middle of a movement that continues in the next picture.

**When to use it:** Use it to join two scenes so smoothly that nobody notices the cut.

**Typical value:**

- **Rule of thumb:** cut at about the middle of the movement, with the same direction, speed, and place in the picture.

**Prompt phrase:**

```text
Cut from the turning key to the steering wheel halfway through the turn. Keep the center,
direction, and speed the same.
```

**Neighboring words:** *graphic match* (same shape, not same motion), *invisible cut* (hidden from the viewer), *continuity editing* (the whole craft)

<sub>[Example source](examples/transitions.pairs)</sub>

## Wipe

![From the desert to the lake. Bad: Hard cut: did the place change?. Good: A moving line uncovers the new place.](images/transitions/wipe.gif)

**Look at:** the line between the two pictures.

**What it is:** A line that crosses the picture and uncovers the next one.

**When to use it:** Use it for before and after, travel, retro films, and sports.

**Typical value:**

- **Rule of thumb:** 0.4 to 0.8 s, in the direction of the story or of the movement in the picture.

**Prompt phrase:**

```text
Change the scene with a diagonal wipe from left to right over 600 ms, with a soft 20 px
edge.
```

**Neighboring words:** *iris wipe* (a circle opens), *push* (both pictures move), *clock wipe* (a line turns like a hand)

<sub>[Example source](examples/transitions.pairs)</sub>

## Iris

![The last shot of a cartoon with a snail. Bad: The end just stops. Good: The circle closes on the last joke.](images/transitions/iris.gif)

**Look at:** where the circle closes.

**What it is:** A circle that opens or closes the picture around one point.

**When to use it:** Use it for retro, comic, and playful endings, and to point at one detail.

**Typical value:**

- **Rule of thumb:** close in 0.8 to 1.2 s, stop for 0.4 s around the detail, then close fully.

**Prompt phrase:**

```text
End with an iris out: the circle closes on the snail's face, holds for 400 ms at 60 px, then
shuts.
```

**Neighboring words:** *iris in* (opening), *iris out* (closing), *vignette* (only dark edges)

<sub>[Example source](examples/transitions.pairs)</sub>

## Morph

![The main button of a podcast player. Bad: Play vanishes, pause appears. Good: The same shape becomes the other.](images/transitions/shape-morph.gif)

**Look at:** the two halves of the triangle.

**What it is:** One shape turning into another without a cut.

**When to use it:** Use it for icons with two states, and for logos. The shapes need the same number of points.

**Typical value:**

- **Sourced:** CSS can animate clip-path between shapes with the same number of points ([MDN, clip-path](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/clip-path)).
- **Rule of thumb:** 200 to 300 ms for icons, 500 to 900 ms for large shapes.

**Prompt phrase:**

```text
Morph the play triangle into the pause bars in 250 ms: split it down the middle and
straighten both halves.
```

**Neighboring words:** *shape tween* (another name), *point matching* (which corner goes where), *container transform* (the same for whole cards)

<sub>[Example source](examples/transitions.pairs)</sub>

## Whip pan

![From the inventor to her machine. Bad: Slow turn past an empty wall. Good: A blur of 6 frames hides the cut.](images/transitions/whip-pan.gif)

**Look at:** the short streak between the two people.

**What it is:** Turning the camera so fast that the picture smears, and cutting inside the smear.

**When to use it:** Use it for comedy, energy, and linking two places.

**Typical value:**

- **Rule of thumb:** 4 to 8 frames of blur, the same direction before and after the cut.

**Prompt phrase:**

```text
Join the shots with a whip pan to the right: 3 frames of rising blur, cut, 3 frames of
falling blur, then a tiny overshoot.
```

**Neighboring words:** *swish pan* (another name), *motion blur* (the streaks), *hidden cut* (a cut nobody sees)

<sub>[Example source](examples/transitions.pairs)</sub>

## Object wipe

![A street by day turns to night. Bad: Cross-fade: soft, but without a reason. Good: A passing tram hides the change.](images/transitions/object-wipe.gif)

**Look at:** the tram. Behind it the city changes.

**What it is:** A thing passes close to the camera, and the scene changes behind it.

**When to use it:** Use it for time jumps and hidden cuts.

**Typical value:**

- **Rule of thumb:** the object must cover the whole height for at least one frame. It passes in 0.6 to 1 s.

**Prompt phrase:**

```text
Let a tram pass in front of the camera from left to right. Behind it, day becomes night at
its rear edge.
```

**Neighboring words:** *natural wipe* (another name), *hidden cut* (the effect), *foreground* (what's closest to the camera)

<sub>[Example source](examples/transitions.pairs)</sub>

## Zoom through

![From a door into the room behind it. Bad: Two rooms with no connection. Good: Fly through the keyhole into the room.](images/transitions/zoom-through.gif)

**Look at:** the keyhole.

**What it is:** Moving into a small opening until the next scene fills the picture.

**When to use it:** Use it to go deeper: from the outside in, from the map to the place, from a detail to its story.

**Typical value:**

- **Rule of thumb:** 0.7 to 1.2 s, with exponential zoom, and the opening exactly at the center of the zoom.

**Prompt phrase:**

```text
Zoom into the keyhole with an exponential ease over 900 ms. The next room is already visible
inside it.
```

**Neighboring words:** *exponential zoom* (the even speed), *Droste effect* (a picture inside itself), *dive transition* (another name)

<sub>[Example source](examples/transitions.pairs)</sub>

## Dip to color

![From a dark tavern to a morning lake. Bad: Jump from funeral to party. Good: Through white: a breath between scenes.](images/transitions/dip-to-color.gif)

**Look at:** the moment between the two scenes.

**What it is:** Fading to one color and then from that color into the next scene.

**When to use it:** Use it for a new chapter, a memory, a dream, or a jump in time.

**Typical value:**

- **Rule of thumb:** 300 to 500 ms down, 100 ms hold, 300 to 700 ms up. Black feels like an ending, white like a memory or waking up.

**Prompt phrase:**

```text
Dip to white between the tavern and the lake: 350 ms up, 100 ms hold, 600 ms into the new
scene.
```

**Neighboring words:** *fade to black* (the most common one), *cross dissolve* (without a color between), *act break* (where it belongs)

<sub>[Example source](examples/transitions.pairs)</sub>

## Layout animation

![A shelf of plants sorted by height. Bad: Items teleport to new places. Good: Each item travels to its new place.](images/transitions/layout-animation.gif)

**Look at:** follow the cactus.

**What it is:** Animating things from their old place to their new one when a layout changes.

**When to use it:** Use it for sorting, filtering, adding, and removing.

**Typical value:**

- **Sourced:** browsers offer this with the View Transition API ([MDN, View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)).
- **Rule of thumb:** 250 to 400 ms with ease-in-out. Nothing appears where something else is still leaving.

**Prompt phrase:**

```text
When the order changes, animate every plant from its old to its new position in 350 ms (FLIP
technique).
```

**Neighboring words:** *FLIP* (first, last, invert, play), *reordering* (changing the order), *object permanence* (knowing it's the same thing)

<sub>[Example source](examples/transitions.pairs)</sub>

## Skeleton-to-content swap

![A bird guide finishes loading. Bad: Placeholders blink away, all jumps. Good: Same places, soft change.](images/transitions/content-swap.gif)

**Look at:** the positions of the picture and the text during the change.

**What it is:** Changing from placeholders to real content without moving anything.

**When to use it:** Use it for every loading state with known sizes.

**Typical value:**

- **Rule of thumb:** cross-fade in 150 to 250 ms. Placeholder and content have the same size to the pixel.

**Prompt phrase:**

```text
Reserve exact sizes for the picture and text, then cross-fade the skeleton into the content
in 200 ms. Nothing moves.
```

**Neighboring words:** *layout shift* (things that jump), *skeleton screen* (the placeholders), *progressive loading* (blurry first, sharp later)

<sub>[Example source](examples/transitions.pairs)</sub>
<!-- pairs:end -->
