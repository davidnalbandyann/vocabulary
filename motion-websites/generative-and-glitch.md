<!-- status: done -->
# Generative and glitch

<!-- pairs:start -->
## Reaction-diffusion

![The background of a page for a swimwear label. Bad: Random blotches: dirt on the screen. Good: Spots grow, touch, and split like coral.](images/generative-and-glitch/reaction-diffusion.gif)

**Look at:** how the pattern keeps its rhythm while it grows. Every line has nearly the same width.

**What it is:** A simulation of two chemicals that feed on each other and draw coral, leopard, or fingerprint patterns.

**When to use it:** Use it for living backgrounds, packaging, masks between pictures, and fashion or science brands.

**Typical value:**

- **Sourced:** it has two main settings, feed and kill. Small changes to them give spots, stripes, or mazes ([Karl Sims, Reaction-Diffusion Tutorial](https://www.karlsims.com/rd.html)).
- **Rule of thumb:** feed 0.055 and kill 0.062 give coral. Run 8 to 20 small steps for each frame on a 512 px texture, and start from a few dots, a logo, or the pointer.

**Prompt phrase:**

```text
Grow a Gray-Scott reaction-diffusion pattern over the hero in coral and cream, feed 0.055,
kill 0.062. It starts from the letters of the logo, fills the screen in 12 s, and the
pointer leaves new seeds.
```

**Neighboring words:** *Turing pattern* (the name in biology), *Gray-Scott model* (this pair of chemicals), *seed* (the dot where it starts)

<sub>[Example source](examples/generative-and-glitch.pairs)</sub>

## Strange attractor

![The first screen of a weather research lab. Bad: A random scribble: a knot of wire. Good: One endless line that draws two wings.](images/generative-and-glitch/strange-attractor.gif)

**Look at:** the line on the right. It never repeats, and yet it never leaves its shape.

**What it is:** A curve from a few simple formulas that never repeats but always stays within one beautiful form.

**When to use it:** Use it for science, music, and data brands, as a slow drawing or as a path for particles.

**Typical value:**

- **Sourced:** the best-known one, by Lorenz, is often drawn with the values 10, 28, and 8/3 ([Paul Bourke, The Lorenz attractor](https://paulbourke.net/fractals/lorenz/)).
- **Rule of thumb:** 20,000 to 100,000 points, thin lines at 20 to 50% opacity, and one slow turn in 40 to 60 seconds. Color the line by speed.

**Prompt phrase:**

```text
Draw a Lorenz attractor as a glowing line with 40,000 points. A bright head keeps flying
along it, color follows speed from violet to apricot, and the whole shape turns once in 50
s.
```

**Neighboring words:** *chaos theory* (tiny changes with huge results), *butterfly effect* (its famous nickname), *trajectory* (the path that the point takes)

<sub>[Example source](examples/generative-and-glitch.pairs)</sub>

## L-system

![The opening of a spring collection. Bad: A finished tree fades in. Good: It grows: trunk, branches, twigs, then blossom.](images/generative-and-glitch/l-system.gif)

**Look at:** the tips. On the right every branch starts where the one before it ends.

**What it is:** A short drawing rule that is applied again and again, until it becomes a plant.

**When to use it:** Use it for growing plants, cracks, coral, and ornament that should differ for every visitor.

**Typical value:**

- **Sourced:** the method comes from Aristid Lindenmayer. The book "The Algorithmic Beauty of Plants" is free to read ([Algorithmic Botany](http://algorithmicbotany.org/papers/)).
- **Rule of thumb:** 5 to 8 generations, angles of 18 to 30 degrees, and each branch 70 to 85% as long as the last. Add 5 to 15% chance, so that no two branches are equal.

**Prompt phrase:**

```text
Grow a blossoming tree with an L-system: 7 generations, 24 degrees, branches at 78% of the
last length, and 10% chance. It grows from the trunk outward in 4 s, and the blossoms open
last.
```

**Neighboring words:** *recursion* (a rule that calls itself), *fractal* (parts that look like the whole), *generation* (one round of the rule)

**See it on a real site:** [Letterbloom](https://motionsites.ai/design/poppy-type) (words that sprout flowers as you type)

<sub>[Example source](examples/generative-and-glitch.pairs)</sub>

## Moiré

![The poster page of an electronic music night. Bad: One set of rings moves: you see only rings. Good: Two sets overlap, and new waves appear.](images/generative-and-glitch/moire.gif)

**Look at:** the big curved shapes on the right. Nobody drew them. They come from two simple patterns.

**What it is:** Large, moving shapes that appear when two fine, regular patterns lie on top of each other.

**When to use it:** Use it for music, op art posters, and hover effects. Keep it away from text that people read.

**Typical value:**

- **Sourced:** it appears when similar, slightly shifted patterns are laid over each other ([MathWorld, Moiré Pattern](https://mathworld.wolfram.com/MoirePattern.html)).
- **Rule of thumb:** lines of 3 to 6 px with equal gaps, moved by only 1 to 4 gaps against each other, and slowly. Strong line patterns can make people feel sick, so keep the area small and respect reduced motion.

**Prompt phrase:**

```text
Lay two sets of 5 px rings over each other in black on cream. The second set follows the
pointer by 5%, so large waves run through the picture. Stand still for reduced motion.
```

**Neighboring words:** *interference* (two patterns that add up), *op art* (art that tricks the eye), *aliasing* (the unwanted version on screens)

<sub>[Example source](examples/generative-and-glitch.pairs)</sub>

## Pixel sorting

![The cover of an ambient album. Bad: Random blocks: it looks like a broken file. Good: Pixels line up by brightness and run like paint.](images/generative-and-glitch/pixel-sorting.gif)

**Look at:** the direction of the streaks. They start at the edges of real shapes, such as the mountain tops.

**What it is:** A glitch effect that sorts the pixels in each row or column by brightness, so they flow into streaks.

**When to use it:** Use it for music, fashion, and digital art, as a hover effect or a transition between pictures.

**Typical value:**

- **Rule of thumb:** sort only pixels between two brightness limits, such as 25 and 80%, so dark shapes stay whole. Move the limits over 800 to 1500 ms, in one direction only.

**Prompt phrase:**

```text
On hover, sort the photo's pixels downward by brightness, only between 25 and 80%
brightness. The streaks grow over 1.2 s, and the dark mountains stay sharp.
```

**Neighboring words:** *threshold* (the limit that decides what's sorted), *glitch art* (beauty from errors), *smear* (a long pulled trace)

<sub>[Example source](examples/generative-and-glitch.pairs)</sub>

## Datamoshing

![A trailer on the page of a hip-hop label. Bad: A hard cut: one clip, then the next. Good: The new clip drags the old one's pixels along.](images/generative-and-glitch/datamoshing.gif)

**Look at:** the seconds after the cut. On the right the old picture is pushed around by the new movement.

**What it is:** A video glitch in which a new scene moves, but still carries the colors of the scene before it.

**When to use it:** Use it for music videos, streetwear, and wild transitions between two films.

**Typical value:**

- **Rule of thumb:** let the mixture live for 600 to 1200 ms, with blocks of 8 to 16 px, then clean up quickly. Once or twice on a page is enough.

**Prompt phrase:**

```text
Change between the two clips by datamoshing: for 900 ms the second clip's movement drags 16
px blocks of the first picture along, then the real colors come through block by block.
```

**Neighboring words:** *keyframe* (the complete picture that's removed), *motion vector* (where a block moves), *compression artifact* (a visible flaw from saving space)

**See it on a real site:** [Redhood](https://motionsites.ai/design/glitch-pulse) (a rebel look with pixel letters)

<sub>[Example source](examples/generative-and-glitch.pairs)</sub>

## Feedback loop

![The visuals of a DJ's page. Bad: The shape moves and leaves nothing behind. Good: Each frame is drawn into the next: a tunnel.](images/generative-and-glitch/feedback-loop.gif)

**Look at:** the older copies. Each one is a little larger and has the next color.

**What it is:** Drawing the last frame again under the new one, slightly changed, so motion turns into endless trails.

**When to use it:** Use it for music, dance, and drawing toys. It's the trick of filming a screen with a camera that shows itself.

**Typical value:**

- **Sourced:** in WebGL the last picture is kept in a buffer that a later drawing can read, which three.js calls a WebGLRenderTarget ([three.js, WebGLRenderTarget](https://threejs.org/docs/pages/WebGLRenderTarget.html)).
- **Rule of thumb:** scale by 1.01 to 1.04 for each frame, turn by 0.5 to 2 degrees, and keep 92 to 98% of the brightness, or the screen fills up.

**Prompt phrase:**

```text
Draw the dancer into a feedback buffer. Each frame, the old picture is scaled by 1.03,
turned by 1 degree, and shifted in hue by 4 degrees at 96% brightness, so moves become a
tunnel of color.
```

**Neighboring words:** *ping-pong buffer* (two pictures that take turns), *video feedback* (the analog original), *decay* (how quickly the trail fades)

<sub>[Example source](examples/generative-and-glitch.pairs)</sub>

## Smooth union

![The mascot of a candle maker. Bad: Balls push into each other with a hard crease. Good: They melt together like warm wax.](images/generative-and-glitch/smooth-union.gif)

**Look at:** the place where two balls touch.

**What it is:** A math trick that lets two 3D shapes flow into one soft body when they come close.

**When to use it:** Use it for logos, mascots, lava lamps, and loading animations made with a shader.

**Typical value:**

- **Sourced:** the smooth minimum blends two distance values instead of simply taking the smaller one ([Inigo Quilez, smooth minimum](https://iquilezles.org/articles/smin/)).
- **Rule of thumb:** set the blend width to 20 to 50% of a ball's radius. Use 3 to 7 shapes, because every shape is calculated for every pixel, and draw the scene at half size on phones.

**Prompt phrase:**

```text
Draw five wax balls in a shader with signed distance fields and a smooth union of 0.35. They
rise, merge, and split in a 12 s loop, with warm light from the top left and a soft rim.
```

**Neighboring words:** *signed distance field* (a formula that knows the distance to a shape), *ray marching* (walking along a ray until it hits), *metaballs* (the classic soft balls)

**See it on a real site:** [Taskly](https://motionsites.ai/design/taskly-hero) (a wobbly blue 3D blob), [Orbshield](https://motionsites.ai/design/guardnet-demo) (a glowing blob)

<sub>[Example source](examples/generative-and-glitch.pairs)</sub>

## Audio-reactive visuals

![A new track on the page of a house music label. Bad: It wobbles at random, off the beat. Good: Every drum hit pushes the shape outward.](images/generative-and-glitch/audio-reactive-visuals.gif)

**Look at:** the shape each time the white marker passes a drum hit (the red dots).

**What it is:** Pictures that are driven live by the music: volume, bass, and treble move different parts.

**When to use it:** Use it for music, podcasts, and events. Give the page a clear sound button and a good silent state.

**Typical value:**

- **Sourced:** the browser's AnalyserNode delivers live frequency data ([MDN, AnalyserNode](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode)), with a default window of 2048 samples ([MDN, fftSize](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/fftSize)).
- **Rule of thumb:** split the sound into 3 bands. Let bass drive size, mids color, and treble fine details. Rise within 20 ms and fall back over 150 to 300 ms, or it flickers.

**Prompt phrase:**

```text
Connect the blob to the track: bass scales it by up to 25% with a fast rise and a 220 ms
fall, treble adds spikes along the edge, and volume sets the glow. In silence it breathes
slowly.
```

**Neighboring words:** *envelope* (how fast a value rises and falls), *frequency band* (one part of the sound, such as bass), *beat detection* (finding the hits)

**See it on a real site:** [Turntable](https://motionsites.ai/design/turntable) (scrolling lowers the needle and dives into the groove), [Fuzzhollow](https://motionsites.ai/design/fuzzhollow-studio) (a fluffy ring you can stroke)

<sub>[Example source](examples/generative-and-glitch.pairs)</sub>

## Cellular automaton

![The error page of a computer museum. Bad: Cells blink at random: TV noise. Good: Simple rules make machines that shoot gliders.](images/generative-and-glitch/cellular-automaton.gif)

**Look at:** the small shapes that travel down to the right. No one animated them.

**What it is:** A grid of cells that switch on and off by a simple rule about their neighbors, step by step.

**When to use it:** Use it for error pages, loading screens, and technical brands. Let visitors draw their own cells.

**Typical value:**

- **Sourced:** in Conway's Game of Life, a living cell with two or three neighbors survives, and an empty cell with exactly three comes to life ([MathWorld, Game of Life](https://mathworld.wolfram.com/GameofLife.html)).
- **Rule of thumb:** cells of 6 to 12 px and 8 to 15 steps per second. Start from a known pattern, because random starts soon calm down.

**Prompt phrase:**

```text
Fill the 404 page with Conway's Game of Life on a 10 px grid at 10 steps per second. It
starts with a glider gun, and clicks add living cells.
```

**Neighboring words:** *emergence* (complex results from simple rules), *glider* (a pattern that travels), *generation* (one step of the whole grid)

<sub>[Example source](examples/generative-and-glitch.pairs)</sub>

## Phyllotaxis

![The sunflower of an oil press, drawn with numbers. Bad: A rounder angle: the dots fall into arms. Good: 137.5°: the seeds fill the circle evenly.](images/generative-and-glitch/phyllotaxis.gif)

**Look at:** the gaps. On the left there are empty lanes, and on the right there are none.

**What it is:** The way plants place their seeds: each one turns by the same special angle from the last.

**When to use it:** Use it for round layouts of dots, pictures, or people, for loaders, and for logos that grow.

**Typical value:**

- **Sourced:** the angle is the golden angle, about 137.5 degrees ([MathWorld, Phyllotaxis](https://mathworld.wolfram.com/Phyllotaxis.html)).
- **Rule of thumb:** distance from the center = spacing × the square root of the number. 200 to 1,000 dots work well, and a change of 1 degree is enough to break the pattern.

**Prompt phrase:**

```text
Arrange the 400 customer faces like sunflower seeds: dot n sits at n × 137.5° and at 11 px ×
√n from the center. They appear from the center outward over 2 s.
```

**Neighboring words:** *golden angle* (137.5 degrees), *Fibonacci spiral* (the curved rows you see), *Vogel spiral* (the math name of this layout)

**See it on a real site:** [Ostra](https://motionsites.ai/design/photo-globe) (a globe made of dinner photos), [Ellsworth](https://motionsites.ai/design/dot-portrait) (a portrait made of dots)

<sub>[Example source](examples/generative-and-glitch.pairs)</sub>

## Chladni figure

![A page where every ringtone has its own picture. Bad: The sand just shakes: no form. Good: It jumps to the quiet lines and draws the tone.](images/generative-and-glitch/chladni-figure.gif)

**Look at:** the grains after the tone changes. They leave the shaking places and gather where the plate is still.

**What it is:** The pattern that sand forms on a vibrating plate, different for every tone.

**When to use it:** Use it to make sound visible: music players, voice apps, and logos that react to a name.

**Typical value:**

- **Rule of thumb:** 10,000 to 30,000 grains. Change the pattern over 600 to 1000 ms, and choose tones with simple ratios, because high numbers look like noise.

**Prompt phrase:**

```text
Draw each track as a Chladni figure: 20,000 sand grains gather on the still lines of a
square plate. When the track changes, they scatter and settle into the new pattern within
800 ms.
```

**Neighboring words:** *nodal line* (a place that doesn't move), *standing wave* (a wave that stays in place), *cymatics* (making sound visible in general)

<sub>[Example source](examples/generative-and-glitch.pairs)</sub>
<!-- pairs:end -->
