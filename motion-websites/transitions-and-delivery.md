<!-- status: done -->
# Transitions and delivery

<!-- pairs:start -->
## Page curtain

![Moving from the menu to the kitchen on a ramen bar's site. Bad: The old page blinks out, white, then the new one. Good: A curved sheet covers one page, uncovers the next.](images/transitions-and-delivery/page-curtain.gif)

**Look at:** the moment between the pages. On the left it's an empty white screen.

**What it is:** A colored sheet that slides over the old page and then off the new one, hiding the change.

**When to use it:** Use it between pages that share a strong brand color, when the next page needs a moment to load.

**Typical value:**

- **Sourced:** the View Transition API animates between two pages or states in the browser itself ([MDN, View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)).
- **Rule of thumb:** 400 to 600 ms to cover and the same to uncover. Move on as soon as the page is ready, and never add waiting time for the effect.

**Prompt phrase:**

```text
Cover the page from below with a red sheet whose top edge curves by 90 px. Swap the pages
underneath, then lift the sheet off the top. 500 ms each way, and a plain fade for reduced
motion.
```

**Neighboring words:** *wipe* (a hard edge that moves), *stair wipe* (several sheets), *view transition* (the browser's own tool)

**See it on a real site:** [Skytear](https://motionsites.ai/design/sky-tear) (a torn edge opens the next scene), [Coffee Spiral](https://motionsites.ai/design/coffee-spiral-scroll) (a drop opens the page)

<sub>[Example source](examples/transitions-and-delivery.pairs)</sub>

## Stair wipe

![Two exhibitions on a museum site. Bad: One flat panel crosses: like a slide show. Good: Six strips follow each other like stairs.](images/transitions-and-delivery/stair-wipe.gif)

**Look at:** the edge of the change. On the right it's a staircase that walks across the picture.

**What it is:** A change made of several strips that move one shortly after another.

**When to use it:** Use it between chapters or pages with a graphic, architectural look.

**Typical value:**

- **Rule of thumb:** 5 to 8 strips, each 400 to 500 ms long, starting 50 to 80 ms apart. Keep the whole change under 1 second.

**Prompt phrase:**

```text
Split the screen into 6 columns. Each one rises from the bottom in 450 ms, 60 ms after the
one before it, and carries the next picture. Keep the whole change under 800 ms.
```

**Neighboring words:** *stagger* (the delay between neighbors), *blinds* (strips that turn), *page curtain* (one sheet instead of many)

**See it on a real site:** [Sonu Studio](https://motionsites.ai/design/bento-morph-studio) (tiles that move one after another), [Litho](https://motionsites.ai/design/archviz-studio)

<sub>[Example source](examples/transitions-and-delivery.pairs)</sub>

## Shared image transition

![From a list of houses to one house. Bad: You click a picture, and another page appears. Good: The picture itself grows into the new page.](images/transitions-and-delivery/shared-image-transition.gif)

**Look at:** the picture you click. On the right it never leaves the screen.

**What it is:** A picture that flies from its place on the first page to its place on the next one.

**When to use it:** Use it from a gallery to a detail page, and back again the same way.

**Typical value:**

- **Sourced:** an element keeps its identity through its view-transition-name, which must be unique on the page ([MDN, view-transition-name](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-name)).
- **Rule of thumb:** 400 to 600 ms with an ease-in-out. Show the new text only when the picture has nearly landed.

**Prompt phrase:**

```text
When a card is clicked, morph its picture into the full-width header of the detail page in
500 ms. The other cards fade out in 150 ms, and the text fades in at the end. The back
button plays it in reverse.
```

**Neighboring words:** *view transition* (the browser's own tool), *container transform* (the whole card becomes the page), *FLIP* (the older technique)

**See it on a real site:** [Mira Solene](https://motionsites.ai/design/portfolio-reel-ring) (click a picture and it opens into a wall), [Litho](https://motionsites.ai/design/archviz-studio)

<sub>[Example source](examples/transitions-and-delivery.pairs)</sub>

## Section color shift

![The three harvests of an olive farm. Bad: Hard edges: each section is its own box. Good: The whole page changes color as you arrive.](images/transitions-and-delivery/section-color-shift.gif)

**Look at:** the background at the moment a new section arrives. There's no line on the right.

**What it is:** The background of the whole page fading to a new color when the next section takes over.

**When to use it:** Use it on stories with three to five chapters that have their own mood.

**Typical value:**

- **Sourced:** the Intersection Observer API tells a page when an element enters the screen, without listening to every scroll event ([MDN, Intersection Observer API](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)).
- **Rule of thumb:** fade for 400 to 700 ms when the section reaches the middle. Check the text contrast in every color and halfway between two colors.

**Prompt phrase:**

```text
When a chapter reaches the middle of the screen, fade the color of the page and the text
together over 600 ms: cream, then olive, then night blue. Text stays at 4.5 to 1 or better.
```

**Neighboring words:** *trigger line* (where the change starts), *theme swap* (changing all colors together), *color world* (one product, one palette)

**See it on a real site:** [Coffee Spiral](https://motionsites.ai/design/coffee-spiral-scroll), [Briolu](https://motionsites.ai/design/puff-flavour-reveal) (each flavor brings its own color)

<sub>[Example source](examples/transitions-and-delivery.pairs)</sub>

## Smart header

![A long story in a magazine on a phone. Bad: The header always takes its strip of the screen. Good: It hides on the way down, returns on the way up.](images/transitions-and-delivery/smart-header.gif)

**Look at:** the header at the moment the scrolling turns around.

**What it is:** A header that slides away when you scroll down and comes back as soon as you scroll up.

**When to use it:** Use it on long pages and on phones, where height is precious. Keep it visible while it has keyboard focus.

**Typical value:**

- **Sourced:** a fixed header must not cover the element that has keyboard focus ([W3C, WCAG 2.2, Focus Not Obscured](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html)).
- **Rule of thumb:** hide after 60 to 100 px on the way down, and return after 5 to 10 px on the way up. Move for 200 to 300 ms.

**Prompt phrase:**

```text
Hide the header after 80 px of scrolling down, and bring it back after 8 px of scrolling up,
each in 250 ms. It stays while focus is inside it and always shows at the top of the page.
```

**Neighboring words:** *sticky header* (it always stays), *headroom* (the name of a known script), *scroll direction* (the signal behind it)

**See it on a real site:** [Anchor](https://motionsites.ai/design/anchor-ai), [FinFlow](https://motionsites.ai/design/finflow)

<sub>[Example source](examples/transitions-and-delivery.pairs)</sub>

## Poster frame

![The first screen of a lighthouse hotel on a slow phone. Bad: A black box until the film has loaded. Good: A still picture at once, then it starts to move.](images/transitions-and-delivery/poster-frame.gif)

**Look at:** the first second. Both films start at the same time, but only the right one looks ready.

**What it is:** A still picture that stands in for a film until the film can play.

**When to use it:** Use it on every background film. For reduced motion or saved data, show the poster alone.

**Typical value:**

- **Sourced:** the poster attribute names the picture to show while the video downloads ([MDN, video](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/video)).
- **Rule of thumb:** export the first frame of the film as AVIF or WebP, under 100 to 150 KB, so the film starts without a jump.

**Prompt phrase:**

```text
Give the hero film a poster made from its first frame, under 120 KB as AVIF. Load the poster
first and the film after it, and keep the poster for reduced motion.
```

**Neighboring words:** *first frame* (what the poster should show), *Largest Contentful Paint* (the speed value that the poster improves), *blur-up* (a small blurred preview)

**See it on a real site:** [Vineyard Ops](https://motionsites.ai/design/vineyard-ops), [Savarra](https://motionsites.ai/design/safari-lodge) (films as the first screen)

<sub>[Example source](examples/transitions-and-delivery.pairs)</sub>

## Keyframe interval

![A perfume bottle turned by scrolling through a film. Bad: One full frame in twelve: scrolling stutters. Good: Every frame is complete: it follows your hand.](images/transitions-and-delivery/keyframe-interval.gif)

**Look at:** how the bottle turns while the scrollbar moves evenly. On the left it waits and jumps.

**What it is:** How often a video stores a complete picture, as opposed to only the changes since the last one.

**When to use it:** Ask for it whenever a film is controlled by scrolling. Videos made for normal playing have too few complete frames.

**Typical value:**

- **Sourced:** in FFmpeg the option is called -g, the size of the group of pictures, and its general default is 12 ([FFmpeg Codecs](https://ffmpeg.org/ffmpeg-codecs.html)).
- **Rule of thumb:** 1 for films that are scrubbed, which makes the file 2 to 5 times as large. An image sequence on a canvas is the other way.

**Prompt phrase:**

```text
Encode the scroll film so that every frame is a keyframe (-g 1), 1280 px wide, without
sound, under 8 MB. Seek with currentTime, at most once per animation frame.
```

**Neighboring words:** *GOP* (group of pictures, the distance between complete frames), *scroll scrubbing* (the effect it serves), *image sequence* (single pictures instead of a film)

**See it on a real site:** [Isolvie](https://motionsites.ai/design/iris-perfume-turn) (a bottle that turns as you scroll), [Hushwave](https://motionsites.ai/design/headphone-scroll)

<sub>[Example source](examples/transitions-and-delivery.pairs)</sub>

## Pixel ratio cap

![Two 3D gears on a new phone. Bad: Every pixel of the phone: 9 times the work. Good: Capped at 2: looks the same, runs smoothly.](images/transitions-and-delivery/pixel-ratio-cap.gif)

**Look at:** how the gears turn. Both look equally sharp, but the left ones stutter (slowed down here so you can see it).

**What it is:** A limit on how many real pixels a 3D scene draws for each CSS pixel.

**When to use it:** Set it in every WebGL scene. Phones with a ratio of 3 have to draw nine pixels for each CSS pixel.

**Typical value:**

- **Sourced:** in three.js, setPixelRatio sets this value ([three.js, WebGLRenderer](https://threejs.org/docs/pages/WebGLRenderer.html)).
- **Rule of thumb:** 2 at most, and 1 to 1.5 for scenes with heavy effects. A ratio of 3 means 2.25 times as many pixels as a ratio of 2.

**Prompt phrase:**

```text
Cap the renderer at a pixel ratio of 2. If the scene stays under 50 frames per second for
one second, lower it to 1.5 and then to 1.
```

**Neighboring words:** *device pixel ratio* (real pixels for each CSS pixel), *fill rate* (how many pixels the chip can draw), *adaptive quality* (lowering detail when it's slow)

**See it on a real site:** [Ondel](https://motionsites.ai/design/breathwork-particle-landing), [Kvline](https://motionsites.ai/design/freight-globe) (3D scenes that also run on phones)

<sub>[Example source](examples/transitions-and-delivery.pairs)</sub>

## Offscreen pause

![A page with a 3D hero, and the power it uses. Bad: The 3D scene keeps running where nobody sees it. Good: It stops when it leaves the screen.](images/transitions-and-delivery/offscreen-pause.gif)

**Look at:** the red bar after the scene has left the top of the screen.

**What it is:** Stopping an animation while it's outside the visible screen, and starting it again when it returns.

**When to use it:** Use it for every WebGL scene, looping film, and endless animation.

**Typical value:**

- **Sourced:** browsers pause requestAnimationFrame in background tabs, but not for an element that has only scrolled out of view ([MDN, requestAnimationFrame](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame)).
- **Rule of thumb:** stop when nothing of the scene is visible, and start 100 to 200 px before it comes back, so nobody sees it wake up.

**Prompt phrase:**

```text
Watch each canvas and film with an IntersectionObserver and a margin of 150 px. Outside it,
stop the render loop and pause the film. Continue from the same moment when it returns.
```

**Neighboring words:** *render loop* (drawing again and again), *Intersection Observer* (the tool that reports visibility), *on-demand rendering* (drawing only when something changed)

**See it on a real site:** [Marran](https://motionsites.ai/design/voxel-portfolio), [Kvline](https://motionsites.ai/design/freight-globe) (long pages with live 3D scenes)

<sub>[Example source](examples/transitions-and-delivery.pairs)</sub>

## Footer reveal

![The end of the page of a soap maker. Bad: The footer is pushed in from below. Good: The page lifts like a lid: it was there all along.](images/transitions-and-delivery/footer-reveal.gif)

**Look at:** the big name. On the right it stands still while the page slides up off it.

**What it is:** A footer that lies fixed behind the page and is uncovered when the last section scrolls away.

**When to use it:** Use it to end a brand page with a strong picture, a large name, or a call to action.

**Typical value:**

- **Sourced:** in CSS, position: sticky with bottom: 0 can keep the footer at the lower edge behind the page ([MDN, position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position)).
- **Rule of thumb:** the footer must fit the screen, so keep it at 60 to 100vh and switch the effect off on very low screens. Give the page a shadow or rounded lower corners.

**Prompt phrase:**

```text
Fix the footer behind the page at 80vh. The last section has 32 px rounded lower corners and
slides up to uncover it, while the name in the footer grows from 92 to 100%.
```

**Neighboring words:** *curtain reveal* (another name for it), *stacking cards* (the same idea the other way around), *sticky footer* (always visible, something else)

**See it on a real site:** [Orris](https://motionsites.ai/design/orris-footer) (a moody website ending), [Snow Footer](https://motionsites.ai/design/snow-footer) (a giant 2026 behind a snow ridge)

<sub>[Example source](examples/transitions-and-delivery.pairs)</sub>
<!-- pairs:end -->
