<!-- status: done -->
# Heroes and type

<!-- pairs:start -->
## Preloader handoff

![The opening of a travel site. Bad: The loader vanishes, then the page pops in. Good: The loading dot turns into the sun of the page.](images/heroes-and-type/preloader-handoff.gif)

**Look at:** the white dot. On the right it never disappears. It becomes part of the first picture.

**What it is:** A loading animation whose last shape becomes the first element of the page.

**When to use it:** Use it on pages that have to load 3D models or films before they can start.

**Typical value:**

- **Sourced:** Google counts a page as good when its largest element shows within 2.5 seconds, so a loader must not hide a page that's ready ([web.dev, Largest Contentful Paint](https://web.dev/articles/lcp)).
- **Rule of thumb:** show a loader only when loading takes longer than about 1 second. The handoff takes 600 to 900 ms, and returning visitors skip it.

**Prompt phrase:**

```text
Load with one pulsing dot. When the assets are ready, grow the dot into the sun of the first
picture in 800 ms, then raise the hills and the headline. Skip it when everything is cached.
```

**Neighboring words:** *preloader* (the screen before the page), *match cut* (one shape becomes another), *skeleton screen* (gray shapes while loading)

**See it on a real site:** [Eveee](https://motionsites.ai/design/mascot-preloader-hero) (a giant cat opens the page), [Coffee Spiral](https://motionsites.ai/design/coffee-spiral-scroll) (a drop opens into the first screen)

<sub>[Example source](examples/heroes-and-type.pairs)</sub>

## Hero intro

![The first second of a lighthouse hotel. Bad: Everything fades in at once: where to look?. Good: Picture, headline, button: one after another.](images/heroes-and-type/hero-intro.gif)

**Look at:** the order. On the right your eye is led from the island to the words and then to the button.

**What it is:** The short sequence in which the parts of the first screen appear.

**When to use it:** Use it once, when the page opens. Don't repeat it when people come back to the first screen.

**Typical value:**

- **Rule of thumb:** 1 to 1.4 seconds in total. Start the next part when the one before is 60% done. The button is usable from the start.

**Prompt phrase:**

```text
Open the first screen in 1.2 s: the picture eases from 112 to 100%, at 300 ms the headline
rises line by line, 90 ms apart, and at 700 ms the button fades in.
```

**Neighboring words:** *choreography* (who moves when), *staging* (one idea at a time), *stagger* (small delays in a group)

**See it on a real site:** [Qasr](https://motionsites.ai/design/oasis-retreat), [Voltline](https://motionsites.ai/design/silent-velocity), [Frostbound](https://motionsites.ai/design/frostbound)

<sub>[Example source](examples/heroes-and-type.pairs)</sub>

## Shrinking wordmark

![The page of a cheese maker. Bad: The big name leaves, and a second logo appears. Good: The big name shrinks into the corner logo.](images/heroes-and-type/shrinking-wordmark.gif)

**Look at:** the name while the page scrolls. On the right there's only one, and it ends up in the header.

**What it is:** A huge brand name on the first screen that shrinks into the header logo while you scroll.

**When to use it:** Use it for short names of up to about 8 letters, on brand pages and portfolios.

**Typical value:**

- **Rule of thumb:** over 60 to 100vh. Scale it with transform, not with font-size, so the letters stay smooth. End at 24 to 32 px in height.

**Prompt phrase:**

```text
Scrub the 190 px wordmark into the 28 px header logo over 80vh with transform: scale from
the top left corner. The header bar fades in over the last 20%.
```

**Neighboring words:** *wordmark* (a logo made of letters), *sticky header* (the bar where it ends), *shared element* (one thing in two places)

**See it on a real site:** [Pendant Lamp](https://motionsites.ai/design/pendant-lamp) (a giant wordmark), [Orsa](https://motionsites.ai/design/crane-lift) (a big logo that gets built)

<sub>[Example source](examples/heroes-and-type.pairs)</sub>

## Split headline

![The opening of an old temple tour. Bad: The title fades, and the picture fades in. Good: The title opens like a gate and lets you in.](images/heroes-and-type/split-headline.gif)

**Look at:** the two halves of the word. They move apart and take the cover with them.

**What it is:** A headline whose halves move apart while you scroll and uncover what lies behind.

**When to use it:** Use it once for each page, for a big entrance: a launch, a film, a place.

**Typical value:**

- **Sourced:** when text is split for an animation, keep the full word readable for screen readers, for example with an aria-label ([GSAP, SplitText](https://gsap.com/docs/v3/Plugins/SplitText/)).
- **Rule of thumb:** over 60 to 90vh. Let the picture behind grow from 90 to 100% at the same time, so you seem to walk forward.

**Prompt phrase:**

```text
Split the title in the middle. Scrolling moves both halves out of the screen over 80vh, each
with its half of the black cover, while the temple behind scales from 90 to 100%.
```

**Neighboring words:** *curtain* (two halves that open), *split text* (cutting text into parts), *reveal* (uncovering something)

**See it on a real site:** [Kerbside](https://motionsites.ai/design/streetwear-drop-landing) (the headline splits on scroll), [Varren Club](https://motionsites.ai/design/unzip-lookbook) (scrolling unzips a jacket)

<sub>[Example source](examples/heroes-and-type.pairs)</sub>

## Picture in type

![The title of a surf film. Bad: Thin letters show too little of the picture. Good: Heavy letters are wide windows to the sea.](images/heroes-and-type/picture-in-type.gif)

**Look at:** how much of the island you recognize inside the letters.

**What it is:** Big letters that act as a window to a moving picture or film.

**When to use it:** Use it for one short, heavy word. It doesn't work for sentences.

**Typical value:**

- **Sourced:** background-clip: text cuts a background to the letters. Check the contrast between the letters and the page around them ([MDN, background-clip](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-clip)).
- **Rule of thumb:** weight 800 or heavier, tight letter spacing, 3 to 6 letters, and at least 20% of the screen height. Choose calm films with large shapes.

**Prompt phrase:**

```text
Play the sea film inside the word "TIDE", set in the heaviest and widest cut with tight
spacing, 40% of the screen high, on a plain cream background.
```

**Neighboring words:** *text mask* (the plain name), *knockout text* (letters cut out of a surface), *background-clip* (the CSS way)

**See it on a real site:** [Savarra](https://motionsites.ai/design/safari-lodge) (big glittering letters), [Hushwave](https://motionsites.ai/design/headphone-scroll) (huge letters behind the product)

<sub>[Example source](examples/heroes-and-type.pairs)</sub>

## Scroll marquee

![A band of words on the page of a noodle bar. Bad: The band runs on, whatever you do. Good: It speeds up with you and turns when you do.](images/heroes-and-type/scroll-marquee.gif)

**Look at:** the moment when the scrolling goes the other way. On the right the band turns around too.

**What it is:** A running line of text that takes its speed and direction from the scrolling.

**When to use it:** Use it between two sections as a playful divider. Don't put anything important in it.

**Typical value:**

- **Sourced:** text that runs by itself for more than five seconds needs a way to pause it ([W3C, WCAG 2.2, Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)).
- **Rule of thumb:** 40 to 80 px per second at rest, and up to 5 times as fast while scrolling. Ease the change over 300 to 500 ms.

**Prompt phrase:**

```text
Let the band run at 60 px per second. Add the scroll velocity, limited to 5 times the base
speed, flip the direction when the visitor scrolls back, and ease back in 400 ms.
```

**Neighboring words:** *marquee* (the running line itself), *velocity* (speed with a direction), *ticker* (the news version)

**See it on a real site:** [Donut](https://motionsites.ai/design/donut-folio) (words that scroll across the bottom), [Stridr](https://motionsites.ai/design/stridr)

<sub>[Example source](examples/heroes-and-type.pairs)</sub>

## Pointer type

![The name of a type studio. Bad: A heading that doesn't notice you. Good: Letters get heavy where you point.](images/heroes-and-type/pointer-type.gif)

**Look at:** the letters closest to the pointer, and how softly the weight falls off.

**What it is:** Letters of a variable font whose weight or width depends on the distance to the pointer.

**When to use it:** Use it on one short title. On phones, run a slow wave through the letters instead.

**Typical value:**

- **Sourced:** a variable font holds all weights in one file, and font-variation-settings or font-weight picks any value between them ([MDN, Variable fonts](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts/Variable_fonts)).
- **Rule of thumb:** from weight 200 far away to 900 right at the pointer, over a radius of 150 to 250 px. Give each letter a fixed cell, so the line doesn't shake.

**Prompt phrase:**

```text
Set the title in a variable font. Each letter changes its weight from 200 to 900 with the
distance to the pointer, over a radius of 200 px, eased at 0.15 per frame. Keep the total
width stable.
```

**Neighboring words:** *variable axis* (one setting of the font), *falloff* (how the effect fades with distance), *proximity effect* (reacting to what's near)

**See it on a real site:** [Arden](https://motionsites.ai/design/photo-room) (big letters as the main act), [KernelCode](https://motionsites.ai/design/kernel-code)

<sub>[Example source](examples/heroes-and-type.pairs)</sub>

## Seamless hero loop

![A jellyfish as the background of a calm app. Bad: The film jumps back every two seconds. Good: The last frame flows into the first.](images/heroes-and-type/seamless-hero-loop.gif)

**Look at:** the moment when the film starts again. On the left the jellyfish jumps.

**What it is:** A background film that ends exactly where it begins, so nobody sees the restart.

**When to use it:** Use it for every background film. Without a clean loop, a still picture is better.

**Typical value:**

- **Sourced:** the loop attribute makes a video start again at its end, but it doesn't hide the cut ([MDN, video](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/video)).
- **Rule of thumb:** 6 to 12 seconds long. If the film has no natural loop, fade its last second into its first one. Muted, and without fast movement.

**Prompt phrase:**

```text
Make the background film an 8 s seamless loop: the last second cross-fades into the first.
Muted, autoplay, playsinline, with a poster picture, and paused for reduced motion.
```

**Neighboring words:** *loop point* (where end meets start), *cinemagraph* (a photo in which one thing moves), *cross-fade* (two pictures overlap)

**See it on a real site:** [Vineyard Ops](https://motionsites.ai/design/vineyard-ops) (a moving aerial map), [Ondel](https://motionsites.ai/design/breathwork-particle-landing) (a jellyfish as the hero), [Planara](https://motionsites.ai/design/halo-sound)

<sub>[Example source](examples/heroes-and-type.pairs)</sub>
<!-- pairs:end -->
