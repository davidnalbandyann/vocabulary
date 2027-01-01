<!-- status: done -->
# Physics and play

<!-- pairs:start -->
## Physics pile

![The footer of a donut shop. Bad: They sink through each other and stop dead. Good: They fall, bump, roll, and pile up.](images/physics-and-play/physics-pile.gif)

**Look at:** one donut on its way down. On the right it hits others, rolls, and finds its own place.

**What it is:** Loose objects that fall under gravity and really collide, so they land in a messy heap.

**When to use it:** Use it in footers, on 404 pages, and for tags or stickers that visitors may throw around.

**Typical value:**

- **Sourced:** in Matter.js, restitution sets the bounce: 0 doesn't bounce at all, and 0.8 keeps about 80% of the energy ([Matter.js, Body](https://brm.io/matter-js/docs/classes/Body.html)).
- **Rule of thumb:** 10 to 40 objects, a bounce of 0.2 to 0.4, and some friction, so the heap settles within 2 to 3 seconds. Put objects to sleep once they're still.

**Prompt phrase:**

```text
Drop 12 donuts into the footer with Matter.js: bounce 0.3, friction 0.1, starting 60 ms
apart. They pile up, visitors can grab and throw them, and the simulation sleeps when
nothing moves.
```

**Neighboring words:** *rigid body* (an object that doesn't bend), *collider* (its invisible collision shape), *restitution* (how much it bounces)

**See it on a real site:** [Donut](https://motionsites.ai/design/donut-folio), [Figgo](https://motionsites.ai/design/toy-crowd) (a crowd of loose toys)

<sub>[Example source](examples/physics-and-play.pairs)</sub>

## Rope simulation

![The page of a speaker at a film festival. Bad: The badge swings like a sign on a stick. Good: The band bends, snaps tight, and calms down.](images/physics-and-play/rope-simulation.gif)

**Look at:** the band, right after the pointer lets go. On the right the curve runs up through it.

**What it is:** A band or cable made of many short links that pull on each other, so it bends and swings by itself.

**When to use it:** Use it for badges on a lanyard, lamps on a cable, tags, and pull cords.

**Typical value:**

- **Rule of thumb:** 10 to 20 links, 8 to 30 passes per frame to keep the length, and 1 to 3% of speed lost each frame. It should hang still after 3 to 4 seconds.

**Prompt phrase:**

```text
Hang the badge on a lanyard made of 14 links with Verlet physics. Visitors can drag it. When
they let go, it swings back, the band bends, and everything is calm after 3 s.
```

**Neighboring words:** *Verlet integration* (the simple method behind it), *constraint* (a rule such as "keep this length"), *damping* (what makes it stop)

**See it on a real site:** [Mizzle](https://motionsites.ai/design/mizzle-raincoat-rail) (coats that swing as you move), [Reelcut](https://motionsites.ai/design/video-editor) (keychain charms)

<sub>[Example source](examples/physics-and-play.pairs)</sub>

## Mesh slicing

![A game on the page of a juice bar. Bad: Any swipe shows the same two halves. Good: It splits exactly where you cut.](images/physics-and-play/mesh-slicing.gif)

**Look at:** the white line of the swipe and the cut. Only on the right do they match.

**What it is:** Cutting a 3D object into real pieces along the line that the visitor draws.

**When to use it:** Use it to show what's inside a product, and for playful food, toy, and packaging pages.

**Typical value:**

- **Rule of thumb:** close the cut with a new surface that shows the inside. Push the pieces 10 to 20% apart, and let them fall with a small turn in 500 to 700 ms.

**Prompt phrase:**

```text
Let visitors slice the melon with a swipe. Cut the mesh along that line, cap both sides with
red flesh and seeds, and let the halves tip apart in 600 ms with a few drops of juice.
```

**Neighboring words:** *cutting plane* (the flat surface that cuts), *cap* (the new surface that closes the hole), *swipe trail* (the line behind the finger)

**See it on a real site:** [Photo Glass](https://motionsites.ai/design/photo-glass) (cakes you can slice), [Briolu](https://motionsites.ai/design/puff-flavour-reveal) (a bun in three slices), [Emberpod Chilli Crisp](https://motionsites.ai/design/emberpod-chilli-crisp)

<sub>[Example source](examples/physics-and-play.pairs)</sub>

## Slot reel

![Draw a free smoothie in a fruit shop. Bad: All three stop at once: it's over too fast. Good: One after another, each with a small bounce.](images/physics-and-play/slot-reel.gif)

**Look at:** the moment between the second and the third stop. That wait is the whole fun.

**What it is:** Columns of pictures that spin like a slot machine and stop one after another.

**When to use it:** Use it for playful choices such as a menu of the day, a discount, or an outfit.

**Typical value:**

- **Rule of thumb:** spin for 1 to 1.5 seconds, then stop the columns 300 to 500 ms apart. Let each one run 5 to 8% too far and spring back. Blur it only while it's fast.

**Prompt phrase:**

```text
Spin three fruit reels. They stop from left to right, 450 ms apart, each running 20 px too
far before it settles. Blur them vertically at full speed, and choose the result before the
spin starts.
```

**Neighboring words:** *anticipation* (the wait before the result), *overshoot* (going slightly too far), *motion blur* (streaks that show speed)

**See it on a real site:** [Slotbag](https://motionsites.ai/design/bag-slots) (a slot machine spins handbags)

<sub>[Example source](examples/physics-and-play.pairs)</sub>

## Attract mode

![A drum machine on the page of a music school. Bad: It waits in silence: nobody knows it's a toy. Good: Left alone, it starts to play by itself.](images/physics-and-play/attract-mode.gif)

**Look at:** what happens after a few quiet seconds. The right one shows how it works.

**What it is:** A short self-playing demo that starts when nobody has touched the page for a while.

**When to use it:** Use it for toys, games, 3D viewers, and screens in shops and museums. The word comes from arcade machines.

**Typical value:**

- **Sourced:** when sound plays by itself for more than three seconds, visitors need a way to stop it or turn it down ([W3C, WCAG 2.2, Audio Control](https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html)). So run the demo without sound.
- **Rule of thumb:** start after 5 to 10 seconds without a touch. Play for 6 to 15 seconds, invite with two or three words, and stop at the first touch.

**Prompt phrase:**

```text
After 8 s without input, let the pads play a four-beat pattern on their own, without sound,
with "Your turn" blinking below. The first touch stops the demo and gives the visitor
control.
```

**Neighboring words:** *idle state* (nobody is doing anything), *ghost cursor* (a pretend hand that shows how), *affordance* (what something invites you to do)

<sub>[Example source](examples/physics-and-play.pairs)</sub>

## Easter egg

![The very serious page of an old private bank. Bad: You type the secret word, and nothing happens. Good: You type DUCK, and it rains ducks.](images/physics-and-play/easter-egg.gif)

**Look at:** the page after the fourth letter.

**What it is:** A hidden joke or feature that only curious visitors find.

**When to use it:** Use it on brands with humor, portfolios, and events. People talk about what they found by themselves.

**Typical value:**

- **Sourced:** a page hears typed letters through the keydown event ([MDN, keydown](https://developer.mozilla.org/en-US/docs/Web/API/Element/keydown_event)).
- **Rule of thumb:** make it harmless, 3 to 6 seconds long, and easy to stop. Never hide anything in it that people need, and don't listen while someone types into a field.

**Prompt phrase:**

```text
When a visitor types DUCK outside of any field, let 40 rubber ducks rain over the page for 4
s. Escape stops them, and reduced motion shows a single duck in the corner.
```

**Neighboring words:** *Konami code* (the famous secret key sequence), *hidden state* (a state without any hint), *delight* (joy beyond usefulness)

**See it on a real site:** [Ocean Phone](https://motionsites.ai/design/ocean-phone) (dialing 3667 on an old phone opens a terminal)

<sub>[Example source](examples/physics-and-play.pairs)</sub>

## Drivable page

![The portfolio of a toy designer. Bad: Three links: clear, and gone in a second. Good: You drive there: the page is a small world.](images/physics-and-play/drivable-page.gif)

**Look at:** the yellow car and the sign next to it. On the right the menu is a place.

**What it is:** A page that you explore by steering a car, robot, or figure to the things you want to open.

**When to use it:** Use it for portfolios and campaigns where playing is the message. Always add a plain menu for everyone else.

**Typical value:**

- **Sourced:** content that depends on single character keys needs a way to turn them off or change them ([W3C, WCAG 2.2, Character Key Shortcuts](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html)). Arrow keys are safer.
- **Rule of thumb:** reach the first sign within 3 seconds, and keep the whole map within 20 to 30 seconds of driving. Support arrow keys, touch, and a plain list of links.

**Prompt phrase:**

```text
Turn the portfolio into a small map. Visitors drive a toy car with the arrow keys, signs pop
up within 80 px, and Enter opens them. A "Just show me the links" button is always visible.
```

**Neighboring words:** *game controller* (how input becomes movement), *proximity trigger* (something that starts when you're near), *level design* (where things stand)

**See it on a real site:** [Halloway](https://motionsites.ai/design/rover-folio) (a tiny robot opens the folders), [Rally Car Showroom](https://motionsites.ai/design/rally-car-showroom), [Torvane](https://motionsites.ai/design/big-wave-rider)

<sub>[Example source](examples/physics-and-play.pairs)</sub>

## Diegetic interface

![The page of a shop for restored radios. Bad: Controls float above: a remote for a picture. Good: The radio's own knob is the control.](images/physics-and-play/diegetic-interface.gif)

**Look at:** the place where the pointer works. On the right it holds the thing itself.

**What it is:** Controls that belong to the world of the page, such as a real knob, switch, or page of a book.

**When to use it:** Use it for products that people touch in real life, and for story worlds. The term comes from film and game studies.

**Typical value:**

- **Sourced:** a custom control still needs a name, a role, and a value that assistive technology can read ([W3C, WCAG 2.2, Name, Role, Value](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)).
- **Rule of thumb:** keep the active area at least 44 px wide, show that it can be grabbed, and react within 100 ms. Add keyboard control, such as arrow keys for the knob.

**Prompt phrase:**

```text
Put the controls into the 3D radio: dragging the large knob moves the needle along the
glowing scale, and the small switch turns it on. No floating panel. Arrow keys turn the knob
as well.
```

**Neighboring words:** *skeuomorphism* (looking like the real thing), *non-diegetic* (outside the world, like a score display), *immersion* (forgetting the screen)

**See it on a real site:** [Isvarn](https://motionsites.ai/design/gear-shift-showroom) (a gear shifter changes the sled), [Dimel](https://motionsites.ai/design/dimel-table-lamps) (click a lamp to light it), [Ocean Phone](https://motionsites.ai/design/ocean-phone) (a phone you dial)

<sub>[Example source](examples/physics-and-play.pairs)</sub>

## Live configurator

![Build your own ice cream. Bad: You choose, and only the list changes. Good: Every choice lands on the product at once.](images/physics-and-play/live-configurator.gif)

**Look at:** the cone after each click.

**What it is:** A product you put together yourself, where each choice shows up in the picture immediately.

**When to use it:** Use it for food, shoes, furniture, and cars with a handful of options.

**Typical value:**

- **Rule of thumb:** 3 to 6 choices for each step, and 2 to 4 steps. Show the change within 100 ms, animate it for 300 to 500 ms, and keep the price in view.

**Prompt phrase:**

```text
Build the cone live: each flavor drops onto the cone with a squash and settles in 400 ms,
and the price counts up. Offer 4 flavors and 3 toppings, and add Undo.
```

**Neighboring words:** *configurator* (the short name), *real-time preview* (seeing it while you choose), *squash and stretch* (why the scoop feels soft)

**See it on a real site:** [Yogurt Cup Builder](https://motionsites.ai/design/yogurt-cup-builder), [Berrybell](https://motionsites.ai/design/parfait-builder), [Protein Snap Shop](https://motionsites.ai/design/protein-snap-shop) (build your own box)

<sub>[Example source](examples/physics-and-play.pairs)</sub>

## Multiplayer cursors

![A shared wall on the page of a street art festival. Bad: You draw alone on an empty wall. Good: Three strangers paint along, each with a name.](images/physics-and-play/multiplayer-cursors.gif)

**Look at:** the named pointers. Each one is a real person at the same moment.

**What it is:** Showing the pointers of other visitors live, often with their names and what they do.

**When to use it:** Use it for shared walls, events, and team tools. Plan for spam and for rude drawings.

**Typical value:**

- **Sourced:** a WebSocket keeps a two-way connection open, so positions arrive without asking the server again and again ([MDN, WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)).
- **Rule of thumb:** send positions 10 to 20 times per second and smooth them in between. Show 10 to 20 people at most, and hide a pointer after 5 to 10 quiet seconds.

**Prompt phrase:**

```text
Show the live pointers of up to 12 visitors, each with a first name or animal name in its
own color. Send positions 15 times per second, smooth them over 100 ms, and fade quiet ones
out after 8 s.
```

**Neighboring words:** *presence* (who's here now), *interpolation* (filling the gaps between two messages), *real time* (no waiting for a reload)

<sub>[Example source](examples/physics-and-play.pairs)</sub>

## Gyroscope control

![A marble maze in a toy maker's shop page. Bad: You tilt the phone, and nothing happens. Good: You tilt the phone, and the marble rolls.](images/physics-and-play/gyroscope-control.gif)

**Look at:** the marble while the phone leans.

**What it is:** Steering a page by tilting the phone, read from its motion sensors.

**When to use it:** Use it for small games, shiny surfaces, and depth effects on phones.

**Typical value:**

- **Sourced:** everything that works by moving the device also needs normal buttons, and people must be able to turn the motion off ([W3C, WCAG 2.2, Motion Actuation](https://www.w3.org/WAI/WCAG22/Understanding/motion-actuation.html)). Some browsers ask visitors for permission first ([MDN, Detecting device orientation](https://developer.mozilla.org/en-US/docs/Web/API/Device_orientation_events/Detecting_device_orientation)).
- **Rule of thumb:** use 15 to 25 degrees of tilt for the full effect, smooth it over about 100 ms, and take the angle at the start as zero, because nobody holds a phone flat.

**Prompt phrase:**

```text
After a tap on "Tilt to play", steer the marble with the phone's tilt: 20 degrees is full
speed, measured from the angle at the start. Add arrow buttons and a switch that turns
tilting off.
```

**Neighboring words:** *accelerometer* (the sensor for movement), *calibration* (setting the zero point), *dead zone* (small tilts that are ignored)

<sub>[Example source](examples/physics-and-play.pairs)</sub>

## Hand tracking

![A planet you can hold, on a museum page. Bad: The camera runs, but you can't see what it sees. Good: Points show your hand, and the pinch grabs it.](images/physics-and-play/hand-tracking.gif)

**Look at:** the thumb and index finger. On the right the planet's size follows the gap between them.

**What it is:** Steering a page with your bare hand in front of the webcam.

**When to use it:** Use it for exhibitions, launches, and toys. It's an extra, never the only way in.

**Typical value:**

- **Sourced:** MediaPipe's Hand Landmarker finds 21 points for each hand in a live camera picture ([Google, Hand Landmarker](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker)).
- **Rule of thumb:** use two or three big gestures such as pinch, open palm, and wave. Smooth the points over 80 to 120 ms, draw them on screen, and say that the picture stays on the device.

**Prompt phrase:**

```text
Ask for the camera only after a click. Draw the 21 points over the hand, let a pinch grab
the planet, and scale it with the distance between thumb and index finger. Keep mouse and
touch working.
```

**Neighboring words:** *landmark* (one tracked point), *pinch* (thumb and index finger meet), *pose estimation* (the same for the whole body)

<sub>[Example source](examples/physics-and-play.pairs)</sub>
<!-- pairs:end -->
