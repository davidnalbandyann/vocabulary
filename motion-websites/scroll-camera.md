<!-- status: done -->
# Scroll camera

<!-- pairs:start -->
## Scroll walk-in

![The website of a café at dusk. Bad: Outside fades to inside: two separate pictures. Good: You walk up, the doors open, and you're in.](images/scroll-camera/scroll-walk-in.gif)

**Look at:** the doors. On the right you pass between them, so the café feels like a real place.

**What it is:** A first screen where scrolling moves the camera from outside a place to its inside in one take.

**When to use it:** Use it for restaurants, shops, hotels, and showrooms, where being there is the product.

**Typical value:**

- **Rule of thumb:** 200 to 300vh for the walk. Open the door while the camera is still two steps away, and end at eye height, about 1.6 m.

**Prompt phrase:**

```text
Scrub a one-take walk over 250vh: start across the street, open both doors at 40% of the
scroll, pass through them at 60%, and stop in front of the bar.
```

**Neighboring words:** *one-take* (no cuts), *threshold* (the doorway moment), *dolly* (a camera that moves forward), *push-in* (the same move without entering)

**See it on a real site:** [Barbershop Walk-In](https://motionsites.ai/design/barbershop-walk-in), [Paris Bakery](https://motionsites.ai/design/paris-bakery) (from the rooftops to a croissant), [Aeris](https://motionsites.ai/design/infinity-zoom)

<sub>[Example source](examples/scroll-camera.pairs)</sub>

## Camera path

![A scroll flight around a lighthouse island. Bad: Straight lines: the camera turns with a jerk. Good: One curve: the flight never breaks.](images/scroll-camera/camera-path.gif)

**Look at:** the small map, and the moments when the direction changes. On the left the flight breaks at every corner.

**What it is:** The line through the 3D scene that the camera follows while the visitor scrolls.

**When to use it:** Use it for every scroll flight with more than two viewpoints.

**Typical value:**

- **Sourced:** three.js can draw a smooth 3D curve through your points with CatmullRomCurve3 ([three.js, CatmullRomCurve3](https://threejs.org/docs/pages/CatmullRomCurve3.html)).
- **Rule of thumb:** 4 to 7 points. Keep neighboring points at similar distances, and raise or lower the camera slowly.

**Prompt phrase:**

```text
Move the camera along a CatmullRomCurve3 through six points: low over the water, around the
island once, and up to lighthouse height.
```

**Neighboring words:** *spline* (a smooth curve through points), *waypoint* (one point on the path), *camera rail* (the film word)

**See it on a real site:** [Ansae](https://motionsites.ai/design/ringed-planet-flight) (a flight past four planets), [Gym Flythrough](https://motionsites.ai/design/gym-flythrough), [Yacht Charter](https://motionsites.ai/design/yacht-charter)

<sub>[Example source](examples/scroll-camera.pairs)</sub>

## Look-at target

![The same flight, aimed in two ways. Bad: The camera looks where it flies, past the island. Good: The lighthouse stays in view all the way.](images/scroll-camera/look-at-target.gif)

**Look at:** the lighthouse. On the left you hardly see it, although the camera flies around it.

**What it is:** The point that the camera keeps facing while it moves along its path.

**When to use it:** Set one for every flight around a product, a building, or a person.

**Typical value:**

- **Rule of thumb:** move the target too, but slowly: shift it over at least 20% of the scroll, never in one step.

**Prompt phrase:**

```text
Keep the camera aimed at the lamp of the lighthouse for the whole flight. In the last 20% of
the scroll, move the target slowly to the house.
```

**Neighboring words:** *tracking* (keeping the subject in frame), *point of interest* (another name), *orbit* (a path with a fixed target)

**See it on a real site:** [Flower Signal](https://motionsites.ai/design/flower-signal) (the camera flies around a traffic light), [Halcyon Meridian](https://motionsites.ai/design/aircraft-cloth-reveal)

<sub>[Example source](examples/scroll-camera.pairs)</sub>

## Pull-back hero

![An art magazine with a famous hall on the cover. Bad: The picture slides off, and the page begins. Good: The picture shrinks into the page as a card.](images/scroll-camera/pull-back-hero.gif)

**Look at:** the picture. On the right it never leaves. It just takes its place between the texts.

**What it is:** A full-screen first picture that shrinks into a card while you scroll, and becomes part of the layout.

**When to use it:** Use it when the first picture should also be the first item of the content, such as a cover story.

**Typical value:**

- **Rule of thumb:** over 80 to 100vh. Shrink to 50 to 65% of the width, and round the corners from 0 to 20 px on the way.

**Prompt phrase:**

```text
Shrink the full-screen cover to a 60% wide card with 20 px corners over the first 100vh,
while the headline and two columns appear around it.
```

**Neighboring words:** *zoom out* (the camera version), *container transform* (the same idea on a click), *hero* (the first big screen)

**See it on a real site:** [Blood Lab](https://motionsites.ai/design/blood-lab) (the hero zooms out), [Renaissance Film](https://motionsites.ai/design/renaissance-film) (a painting pulls back)

<sub>[Example source](examples/scroll-camera.pairs)</sub>

## Image tunnel

![The portfolio of a photography collective. Bad: A flat wall of pictures: you look at it. Good: Pictures on four walls: you fly through them.](images/scroll-camera/image-tunnel.gif)

**Look at:** the center. On the right every picture starts there, grows, and passes you.

**What it is:** Pictures placed along the inside of an endless tunnel that the camera flies through.

**When to use it:** Use it to show a lot of work at once as a mood. Offer a normal list too, since nobody can study pictures in flight.

**Typical value:**

- **Sourced:** the CSS perspective property sets the distance between you and the flat plane, and the vanishing point sits in the center unless you move it ([MDN, perspective](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/perspective)).
- **Rule of thumb:** perspective of 300 to 600 px. Fade pictures in from the far end over the last 20% of the depth, so none of them pops in.

**Prompt phrase:**

```text
Build an endless tunnel: pictures on all four walls, 14 rows deep, perspective 380 px. It
drifts forward slowly, and scrolling speeds it up.
```

**Neighboring words:** *vanishing point* (where the lines meet), *infinite loop* (rows jump back unseen), *fly-through* (moving through a scene)

**See it on a real site:** [Miro-Vel](https://motionsites.ai/design/fashion-tunnel-grid) (portraits on four walls), [Nord](https://motionsites.ai/design/card-tunnel), [Photo Well](https://motionsites.ai/design/photo-well) (a tunnel that goes down)

<sub>[Example source](examples/scroll-camera.pairs)</sub>

## Pointer parallax

![The first screen of a deep-sea film. Bad: The picture ignores you, or is just a poster. Good: Near things drift more than far ones.](images/scroll-camera/pointer-parallax.gif)

**Look at:** the layers while the pointer crosses the screen. On the right the plants in front move most.

**What it is:** Layers of a picture that shift a little with the pointer, each by a different amount, so it feels deep.

**When to use it:** Use it on first screens that would otherwise stand still. Leave it out where people need to aim at small things.

**Typical value:**

- **Sourced:** movement of this kind can make people with balance disorders dizzy, so turn it off when they ask for less motion ([W3C, WCAG 2.2, Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)).
- **Rule of thumb:** 4 to 8 px for the far layer, and 20 to 35 px for the near one. Follow the pointer with about 10% of the distance per frame.

**Prompt phrase:**

```text
Split the first screen into four layers. Move them against the pointer by 5, 10, 18, and 32
px, eased at 0.08 per frame, and reset them to the center when the pointer leaves.
```

**Neighboring words:** *parallax* (the same depth trick while moving), *mouse parallax* (another name), *gyroscope parallax* (tilting a phone)

**See it on a real site:** [Qelora](https://motionsites.ai/design/layered-depth) (stone, bird, and grass in layers), [Marran](https://motionsites.ai/design/voxel-portfolio) (a grid that moves as you look around)

<sub>[Example source](examples/scroll-camera.pairs)</sub>

## Orbit damping

![A bottle that you can turn with the mouse. Bad: Let go, and it stops dead. Good: Let go, and it turns on and slows down.](images/scroll-camera/orbit-damping.gif)

**Look at:** the bottle after the pointer lets go.

**What it is:** The short glide of a 3D view after you drag it, as if it had weight.

**When to use it:** Use it on every 3D object that people can turn.

**Typical value:**

- **Sourced:** in three.js, enableDamping turns it on, and dampingFactor is 0.05 by default ([three.js, OrbitControls](https://threejs.org/docs/pages/OrbitControls.html)).
- **Rule of thumb:** 0.04 to 0.08. The glide should end within about one second, and a new drag stops it at once.

**Prompt phrase:**

```text
Let visitors drag the bottle to turn it, with damping 0.05. Limit the up and down angle to
25 degrees, and turn off zoom so the page can still scroll.
```

**Neighboring words:** *inertia* (motion that runs on), *momentum projection* (planning where a throw ends), *orbit controls* (drag to look around)

**See it on a real site:** [Maren Asteria](https://motionsites.ai/design/residence-ship-explorer) (a ship you can turn), [Voltmoto](https://motionsites.ai/design/moto-showroom) (drag to spin a bike), [Sculpture Gallery](https://motionsites.ai/design/sculpture-gallery)

<sub>[Example source](examples/scroll-camera.pairs)</sub>

## Arc-length spacing

![A drone route over an archipelago. Bad: Even numbers, uneven speed: it crawls, then races. Good: Even distance: one steady flight.](images/scroll-camera/arc-length-spacing.gif)

**Look at:** the gaps between the dots. Each dot is the same amount of scrolling.

**What it is:** Measuring a path by its real length, so equal scrolling always gives equal distance.

**When to use it:** Use it for every camera path, dashed line, or object on a curve whose points aren't evenly spaced.

**Typical value:**

- **Sourced:** three.js curves offer both: getPoint follows the points you set, and getPointAt follows the arc length ([three.js, Curve](https://threejs.org/docs/pages/Curve.html)).
- **Rule of thumb:** use it by default. Then add speed changes on purpose, with easing.

**Prompt phrase:**

```text
Move the camera with curve.getPointAt(progress), not getPoint, so its speed stays even
between close and distant points.
```

**Neighboring words:** *parameter* (the 0 to 1 value along a curve), *camera path* (the line itself), *speed ramp* (changing speed on purpose)

<sub>[Example source](examples/scroll-camera.pairs)</sub>

## Banking

![A glider flight over a lake, moved by scrolling. Bad: Flat turns: it slides like a drawer. Good: The view leans into each turn.](images/scroll-camera/banking.gif)

**Look at:** the horizon. On the right it tips while the camera turns, and levels out on the straight parts.

**What it is:** Rolling the camera a little toward the inside of a turn, like a plane or a motorbike does.

**When to use it:** Use it for flights, rides, and anything fast. Keep walks and product views level.

**Typical value:**

- **Rule of thumb:** 3 to 8 degrees for a calm flight, and up to 15 for a race. The roll should start just before the turn.

**Prompt phrase:**

```text
Roll the camera into each turn, in proportion to how sharply the path bends, limited to 8
degrees, and smooth it over half a second.
```

**Neighboring words:** *roll* (turning around the viewing direction), *Dutch angle* (a tilt that stays), *horizon line* (the level reference)

**See it on a real site:** [Torvane](https://motionsites.ai/design/big-wave-rider) (a jet ski that leans), [Reef Heron](https://motionsites.ai/design/seaplane-cabin-flight)

<sub>[Example source](examples/scroll-camera.pairs)</sub>
<!-- pairs:end -->
