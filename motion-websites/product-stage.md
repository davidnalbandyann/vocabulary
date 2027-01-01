<!-- status: done -->
# Product stage

<!-- pairs:start -->
## Persistent product

![A soda page with three sections. Bad: A new picture of the can in each section. Good: One can travels down the whole page with you.](images/product-stage/persistent-product.gif)

**Look at:** the can. On the right it's always the same one, and it moves to the free side of each section.

**What it is:** One product object that stays on screen and moves from section to section while the texts change around it.

**When to use it:** Use it on pages that sell one thing. With many products, a gallery works better.

**Typical value:**

- **Rule of thumb:** one move for each section, over 60 to 80vh. Move the can to the empty side before the new text arrives.

**Prompt phrase:**

```text
Keep one can fixed on screen for the whole page. As each section enters, move the can to the
side without text, tip it by 12 degrees, and let it rest there.
```

**Neighboring words:** *hero object* (the one thing that gets the stage), *pinned section* (holds a place still), *shared element* (one object in two views)

**See it on a real site:** [Solen Desert Balm](https://motionsites.ai/design/solen-desert-balm) (one jar for the whole scroll), [Isolvie](https://motionsites.ai/design/iris-perfume-turn), [Coconut Water](https://motionsites.ai/design/coconut-water)

<sub>[Example source](examples/product-stage.pairs)</sub>

## Color world

![A soda shop where you switch between four flavors. Bad: Only the can changes in a gray shop. Good: The whole page takes on the new flavor.](images/product-stage/color-world.gif)

**Look at:** the background, the fruit, and the giant word when the can changes.

**What it is:** Changing the background, type, and decorations together with the product, so each variant has its own world.

**When to use it:** Use it for flavors, colorways, and editions with strong colors of their own.

**Typical value:**

- **Sourced:** normal text needs a contrast of at least 4.5 to 1, so check it again in every world ([W3C, WCAG 2.2, Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)).
- **Rule of thumb:** change everything within 500 to 700 ms, with the background first. Each world needs 3 colors: background, big type, and accent.

**Prompt phrase:**

```text
Give each flavor its own world. When the can changes, switch the background, the giant word,
and the floating fruit with it, in 600 ms.
```

**Neighboring words:** *theming* (the system behind it), *colorway* (a set of colors for one product), *color flood* (the new color spreads over the screen)

**See it on a real site:** [Mint Tin](https://motionsites.ai/design/mint-tin) (each flavor in its own color), [Basker Brews](https://motionsites.ai/design/chameleon-tea-switcher), [Fizzbo](https://motionsites.ai/design/soda-fridge), [Fuzzhollow](https://motionsites.ai/design/fuzzhollow-studio)

<sub>[Example source](examples/product-stage.pairs)</sub>

## Scroll explode

![The anatomy of a burger. Bad: Parts fly anywhere: what sits on what?. Good: Parts lift along one line, each with its name.](images/product-stage/scroll-explode.gif)

**Look at:** the order of the layers. On the right you could rebuild the burger from the picture.

**What it is:** Scrolling that pulls a product apart along one line, so its layers and their order become visible.

**When to use it:** Use it when the inside is the reason to buy: watches, shoes, headphones, mattresses, and food.

**Typical value:**

- **Rule of thumb:** one axis only. Leave gaps of 20 to 40% of a layer's height, hold the open state for about 30% of the scroll, and close it again.

**Prompt phrase:**

```text
Over 250vh, lift the six layers straight up until each gap is 30 px. Add one thin line and a
two-word label for each layer, hold, and then close the burger again.
```

**Neighboring words:** *exploded view* (the still picture of it), *stack order* (what lies on what), *callout line* (the line to a label)

**See it on a real site:** [Exploded Sneaker Slider](https://motionsites.ai/design/exploded-sneaker-slider), [Glass Keyboard](https://motionsites.ai/design/glass-keyboard) (it comes apart as you scroll), [Auvane](https://motionsites.ai/design/auvane-hearing-aids)

<sub>[Example source](examples/product-stage.pairs)</sub>

## Ingredient orbit

![Cherry soda surrounded by fruit. Bad: Same size, all in front: flat stickers. Good: Front slices big and soft, back ones small.](images/product-stage/ingredient-orbit.gif)

**Look at:** the fruit passing in front of the can and behind it.

**What it is:** Ingredients that circle around a product in real depth, in front of it and behind it.

**When to use it:** Use it for food, drinks, and cosmetics, where the ingredients explain the taste or the effect.

**Typical value:**

- **Rule of thumb:** 5 to 9 pieces. Front ones are 1.4 to 1.8 times as large and slightly blurred, and back ones are 0.5 times as large. One turn takes 12 to 20 seconds.

**Prompt phrase:**

```text
Let seven pieces of fruit orbit the can on a tilted ring. Scale them from 0.5 behind to 1.7
in front, blur the nearest two by 4 px, and let the can hide the ones at the back.
```

**Neighboring words:** *depth sorting* (who covers whom), *foreground blur* (soft because it's close), *idle motion* (life while nothing happens)

**See it on a real site:** [Brewnight](https://motionsites.ai/design/cold-brew-can-slider) (ice and beans around a can), [Protein Shake](https://motionsites.ai/design/protein-shake), [Scoopa](https://motionsites.ai/design/ice-cream)

<sub>[Example source](examples/product-stage.pairs)</sub>

## Reactive shadow

![A bottle that hovers over a pink shelf. Bad: The shadow never changes: a pasted picture. Good: Higher means wider, softer, and paler.](images/product-stage/reactive-shadow.gif)

**Look at:** the shadow on the floor while the bottle rises and sinks.

**What it is:** A shadow under a floating product that grows, softens, and fades as the product rises.

**When to use it:** Use it wherever a product jumps, floats, lands, or is picked up.

**Typical value:**

- **Rule of thumb:** at rest: dark, tight, and about as wide as the product. At the top: 1.3 times as wide, twice as blurry, and a third as dark.

**Prompt phrase:**

```text
Float the bottle by 40 px. As it rises, widen the floor shadow to 130%, raise its blur from
6 to 20 px, and lower its opacity from 55 to 18%.
```

**Neighboring words:** *contact shadow* (the dark line where things touch), *elevation* (height shown by shadow), *grounding* (making things belong to a floor)

**See it on a real site:** [Isolvie](https://motionsites.ai/design/iris-perfume-turn), [Kicklab](https://motionsites.ai/design/sneaker-colourway-selector)

<sub>[Example source](examples/product-stage.pairs)</sub>

## Product hotspot

![The details of a perfume bottle. Bad: Every fact at once: the bottle disappears. Good: Quiet dots: one fact opens when you ask.](images/product-stage/product-hotspot.gif)

**Look at:** how much of the bottle you can see.

**What it is:** A small dot on a product that opens a short note about that part.

**When to use it:** Use it for three to five details that need their exact place on the product.

**Typical value:**

- **Sourced:** give each dot a click area of at least 24 by 24 CSS px ([W3C, WCAG 2.2, Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)).
- **Rule of thumb:** a 12 px dot with a slow pulse, and one open note at a time. Up to five dots, and up to 12 words for each note.

**Prompt phrase:**

```text
Put three 12 px dots on the cap, the neck, and the label. On hover, focus, or tap, one dot
opens a card beside the bottle with a thin line. The others fade to 40%.
```

**Neighboring words:** *callout* (a note with a line), *tooltip* (a note on a control), *progressive disclosure* (showing details on request)

**See it on a real site:** [Sculpture Gallery](https://motionsites.ai/design/sculpture-gallery) (detail markers), [Museum Tour](https://motionsites.ai/design/museum-tour) (dots for close-ups)

<sub>[Example source](examples/product-stage.pairs)</sub>

## Idle motion

![A soda can that waits for you to act. Bad: It bounces nonstop, like a loading icon. Good: It breathes: 8 px up and down, very slowly.](images/product-stage/idle-motion.gif)

**Look at:** the can while nothing else happens. Could you read next to it?

**What it is:** The tiny movement a product keeps while nobody touches the page, so it feels alive.

**When to use it:** Use it on first screens and in 3D viewers. Stop it while the visitor reads, drags, or scrolls.

**Typical value:**

- **Sourced:** movement that starts by itself, lasts longer than five seconds, and runs next to other content needs a way to pause it ([W3C, WCAG 2.2, Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)).
- **Rule of thumb:** 4 to 10 px up and down, 1 to 3 degrees of turn, and 4 to 7 seconds for one cycle. Use a sine curve, never a bounce.

**Prompt phrase:**

```text
Let the can float 8 px up and down with a 2 degree sway, in a 5 s sine loop. Pause it while
the visitor scrolls, and turn it off for reduced motion.
```

**Neighboring words:** *secondary action* (small motion that supports the main one), *float* (the up and down part), *ambient motion* (movement in the background)

**See it on a real site:** [Honey Lab](https://motionsites.ai/design/honey-lab) (honey that churns slowly), [FinFlow](https://motionsites.ai/design/finflow) (a globe that turns slowly)

<sub>[Example source](examples/product-stage.pairs)</sub>

## Sticky buy bar

![The product page of a perfume on a phone. Bad: Convinced halfway down: where's the button?. Good: The price and button follow in a slim bar.](images/product-stage/sticky-buy-bar.gif)

**Look at:** the bottom of the phone after the big button has scrolled away.

**What it is:** A slim bar with the price and the main button that appears once the original button leaves the screen.

**When to use it:** Use it on long product pages, above all on phones.

**Typical value:**

- **Sourced:** an Intersection Observer tells you when the original button has left the screen ([MDN, Intersection Observer](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)).
- **Rule of thumb:** 56 to 72 px high. Slide it in over 200 to 300 ms, and hide it again when the main button or the footer is visible.

**Prompt phrase:**

```text
When the main buy button leaves the screen, slide in a 64 px bar at the bottom with the
product name, the price, and the same button. Hide it when the main button returns.
```

**Neighboring words:** *sticky footer* (a fixed bottom bar), *call to action* (the button you want pressed), *smart header* (a top bar that hides itself)

**See it on a real site:** [Fieldhouse](https://motionsites.ai/design/model-queue) (an add-to-cart bar), [Emberpod Chilli Crisp](https://motionsites.ai/design/emberpod-chilli-crisp) (a size and quantity picker)

<sub>[Example source](examples/product-stage.pairs)</sub>
<!-- pairs:end -->
