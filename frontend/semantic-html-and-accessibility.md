<!-- status: done -->
# Semantic HTML and accessibility

<!-- pairs:start -->
## Accessible name

![The controls of a video call, with the spoken words. Bad: Screen reader: "button, button, button". Good: "Mute, button. Leave call, button.".](images/semantic-html-and-accessibility/accessible-name.png)

**Look at:** the spoken line under each button.

**What it is:** The text that a screen reader says for a control.

**When to use it:** Give one to every icon button, field, and link. Visible text is best, aria-label is the second choice.

**Typical value:**

- **Sourced:** each control needs a name that software can read ([W3C, WCAG 2.2, Name, Role, Value](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)).
- **Rule of thumb:** 1 to 3 words that say what happens: "Mute", not "Microphone icon".

**Prompt phrase:**

```text
Give every icon-only button an accessible name with aria-label, and hide the SVG with
aria-hidden="true".
```

**Neighboring words:** *role* (what kind of control it is), *aria-label* (a name nobody sees), *accessibility tree* (what screen readers receive)

<sub>[Example source](examples/semantic-html-and-accessibility.pairs)</sub>

## Alternative text

![A dark photo in an article, with the spoken words. Bad: "IMG 4471 dot J P G". Good: Says what the picture tells you.](images/semantic-html-and-accessibility/alt-text.png)

**Look at:** the yellow line that the screen reader speaks.

**What it is:** Words that take the place of a picture for people who can't see it.

**When to use it:** Describe what the picture adds to the page. Use alt="" for pure decoration.

**Typical value:**

- **Sourced:** all content that isn't text needs a text alternative with the same purpose ([W3C, WCAG 2.2, Non-text Content](https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html)).
- **Rule of thumb:** one sentence, up to about 125 characters, without "picture of".

**Prompt phrase:**

```text
Write alt text that says what matters for this article, in under 125 characters. Use alt=""
for decorative pictures.
```

**Neighboring words:** *decorative image* (adds nothing, gets an empty alt), *long description* (for charts), *caption* (text for everyone)

<sub>[Example source](examples/semantic-html-and-accessibility.pairs)</sub>

## Heading outline

![A first aid page with its heading levels. Bad: Chosen by size: H1, H4, H2, H5. Good: Chosen by meaning: a real table of contents.](images/semantic-html-and-accessibility/heading-outline.png)

**Look at:** the small numbers and their order.

**What it is:** Headings that form a table of contents, where each level means "part of the one above".

**When to use it:** Choose the level by structure, then set the size with CSS. Screen reader users jump from heading to heading.

**Typical value:**

- **Sourced:** structure that people can see must also be readable by software ([W3C, WCAG 2.2, Info and Relationships](https://www.w3.org/WAI/WCAG22/Understanding/info-and-relationships.html)).
- **Rule of thumb:** one H1 per page, and don't skip a level on the way down.

**Prompt phrase:**

```text
Fix the heading levels so they form an outline: one h1, h2 for sections, h3 inside them.
Keep the sizes with CSS classes.
```

**Neighboring words:** *document outline* (the list of headings), *landmark* (the big regions of a page), *screen reader* (software that reads aloud)

<sub>[Example source](examples/semantic-html-and-accessibility.pairs)</sub>

## Landmark regions

![The regions of a train website. Bad: Five divs: "group, group, group". Good: Header, nav, main, aside, footer.](images/semantic-html-and-accessibility/landmarks.png)

**Look at:** the labels of the regions.

**What it is:** The big named parts of a page that screen reader users can jump to directly.

**When to use it:** Use the HTML elements header, nav, main, aside, and footer. Put all content inside one of them.

**Typical value:**

- **Sourced:** these elements have matching landmark roles, and two regions of the same kind need different labels ([MDN, landmark role](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/landmark_role)).
- **Rule of thumb:** exactly one main per page, and at most about 7 landmarks.

**Prompt phrase:**

```text
Replace the layout divs with header, nav, main, aside, and footer, and label the second nav
with aria-label="Footer".
```

**Neighboring words:** *main* (the unique content), *aria-label* (names a region), *skip link* (the keyboard shortcut to main)

<sub>[Example source](examples/semantic-html-and-accessibility.pairs)</sub>

## Skip link

![A news page used with the keyboard. Bad: 31 Tab presses before the article. Good: First Tab: "Skip to content".](images/semantic-html-and-accessibility/skip-link.png)

**Look at:** the top left corner.

**What it is:** A link that is the first thing the Tab key reaches and jumps over the menu.

**When to use it:** Use it on every page with more than a few links before the content.

**Typical value:**

- **Sourced:** there must be a way to skip blocks that repeat on many pages ([W3C, WCAG 2.2, Bypass Blocks](https://www.w3.org/WAI/WCAG22/Understanding/bypass-blocks.html)).

**Prompt phrase:**

```text
Add a skip link as the first focusable element, hidden until focused, that moves focus to
<main tabindex="-1" id="main">.
```

**Neighboring words:** *visually hidden* (off screen but still read), *focus order* (the way of the Tab key), *bypass block* (the WCAG term)

<sub>[Example source](examples/semantic-html-and-accessibility.pairs)</sub>

## Button or link

<table>
<tr><th width="50%">✕ Bad: A div that only a mouse can use</th><th width="50%">✓ Good: Real elements with built-in keyboard use</th></tr>
<tr><td valign="top">

```html
<div class="btn" onclick="save()">
  Save recipe
</div>

<div class="link"
     onclick="location = '/soups'">
  All soups
</div>
```

</td><td valign="top">

```html
<button type="button" onclick="save()">
  Save recipe
</button>

<a href="/soups">
  All soups
</a>
```

</td></tr>
</table>

**Look at:** which element is used for going somewhere and which for doing something.

**What it is:** Links go somewhere, buttons do something, and both bring keyboard, focus, and role for free.

**When to use it:** Ask "does the address change?" Yes: a link. No: a button.

**Typical value:**

- **Sourced:** a click handler on a div gives no role, no focus, and no Enter or Space key ([MDN, button](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button)).

**Prompt phrase:**

```text
Replace clickable divs with <button type="button"> for actions and <a href> for navigation.
Keep the look.
```

**Neighboring words:** *native element* (brings its behavior along), *role* (what a screen reader calls it), *progressive enhancement* (works before JavaScript)

<sub>[Example source](examples/semantic-html-and-accessibility.pairs)</sub>

## Live region

<table>
<tr><th width="50%">✕ Bad: "Added" appears, and nobody hears it</th><th width="50%">✓ Good: The screen reader says it at once</th></tr>
<tr><td valign="top">

```html
<button onclick="add()">Add</button>

<script>
  function add() {
    document.body.insertAdjacentHTML(
      "beforeend",
      "<div class='toast'>Added</div>"
    );
  }
</script>
```

</td><td valign="top">

```html
<button onclick="add()">Add</button>
<div role="status" id="msg"></div>

<script>
  function add() {
    const msg =
      document.getElementById("msg");
    msg.textContent = "Added to basket";
  }
</script>
```

</td></tr>
</table>

**Look at:** the role="status" line, which is there before the message.

**What it is:** A part of the page whose changes are read aloud without moving the focus.

**When to use it:** Use it for "Saved", search result counts, and errors after sending.

**Typical value:**

- **Sourced:** status messages must reach screen readers without getting focus ([W3C, WCAG 2.2, Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)).
- **Rule of thumb:** polite for almost everything, assertive only for urgent errors. The empty element must exist before its text changes.

**Prompt phrase:**

```text
Put an empty <div role="status"> in the page from the start and write "3 books found" into
it after each search.
```

**Neighboring words:** *aria-live* (the attribute behind it), *role="alert"* (interrupts at once), *toast* (the visible message)

<sub>[Example source](examples/semantic-html-and-accessibility.pairs)</sub>

## Focus order

![A form for a library card, with the order of the Tab key. Bad: Tab jumps: 1 top, 2 bottom, 3 middle. Good: Tab follows the reading order.](images/semantic-html-and-accessibility/focus-order.png)

**Look at:** the numbers and the line between them.

**What it is:** The path that the Tab key takes through the page.

**When to use it:** Keep the HTML in the same order as the picture. Be careful with flex order, grid placement, and positive tabindex.

**Typical value:**

- **Sourced:** focus must move in an order that keeps the meaning ([W3C, WCAG 2.2, Focus Order](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html)).
- **Rule of thumb:** only use tabindex 0 and -1, never a higher number.

**Prompt phrase:**

```text
Make the DOM order match the visual order and remove all positive tabindex values.
```

**Neighboring words:** *tabindex* (puts something into the order), *DOM order* (the order in the HTML), *roving tabindex* (one stop for a whole group)

<sub>[Example source](examples/semantic-html-and-accessibility.pairs)</sub>

## Roving tabindex

<table>
<tr><th width="50%">✕ Bad: Twelve Tab stops for one toolbar</th><th width="50%">✓ Good: One Tab stop, arrows move inside</th></tr>
<tr><td valign="top">

```js
// Every button is a Tab stop
buttons.forEach((b) => {
  b.tabIndex = 0;
});
```

</td><td valign="top">

```js
buttons.forEach((b, i) => {
  b.tabIndex = i === 0 ? 0 : -1;
});

toolbar.addEventListener("keydown", (e) => {
  const step = { ArrowRight: 1, ArrowLeft: -1 };
  if (!(e.key in step)) return;
  const i = buttons.indexOf(e.target);
  const n = buttons.length;
  const next = buttons[(i + step[e.key] + n) % n];
  e.target.tabIndex = -1;
  next.tabIndex = 0;
  next.focus();
});
```

</td></tr>
</table>

**Look at:** the tabindex values. Only one button has 0.

**What it is:** A group of controls takes one stop of the Tab key, and arrow keys move inside it.

**When to use it:** Use it for toolbars, tabs, radio groups, menus, and grids.

**Typical value:**

- **Sourced:** the ARIA guide describes it: the active item gets tabindex="0", all others get -1 ([W3C, Developing a Keyboard Interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/)).

**Prompt phrase:**

```text
Make the toolbar one Tab stop with a roving tabindex: left and right arrows move, Home and
End jump to the edges.
```

**Neighboring words:** *aria-activedescendant* (the same idea without moving focus), *composite widget* (a control made of controls), *arrow-key navigation* (moving inside)

<sub>[Example source](examples/semantic-html-and-accessibility.pairs)</sub>

## Target size

![The actions of a message, with a thumb. Bad: 18 px icons, side by side. Good: 44 px targets with space between.](images/semantic-html-and-accessibility/target-size.png)

**Look at:** how many icons lie under the thumb.

**What it is:** The area that reacts to a tap, which may be larger than the icon you see.

**When to use it:** Check it for icon buttons, checkboxes, close buttons, and links in lists.

**Typical value:**

- **Sourced:** at least 24 by 24 CSS px, or enough space around it ([W3C, WCAG 2.2, Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)). The strict level asks for 44 by 44 ([W3C, WCAG 2.2, Target Size (Enhanced)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html)).

**Prompt phrase:**

```text
Give every icon button a 44 by 44 px target with padding, and keep the icon itself at 20 px.
```

**Neighboring words:** *hit area* (another name), *touch target* (the same for fingers), *fat-finger error* (hitting the neighbor)

<sub>[Example source](examples/semantic-html-and-accessibility.pairs)</sub>

## Inert background

<table>
<tr><th width="50%">✕ Bad: Tab wanders behind the open dialog</th><th width="50%">✓ Good: Everything behind it is switched off</th></tr>
<tr><td valign="top">

```html
<div class="overlay" id="ask">
  Delete the album?
  <button>Delete</button>
</div>

<script>
  ask.style.display = "block";
  // Tab still reaches the page behind
</script>
```

</td><td valign="top">

```html
<dialog id="ask" aria-labelledby="t">
  <h2 id="t">Delete the album?</h2>
  <form method="dialog">
    <button value="no">Keep it</button>
    <button value="yes">Delete</button>
  </form>
</dialog>

<script>
  ask.showModal();
</script>
```

</td></tr>
</table>

**Look at:** how the dialog is opened.

**What it is:** Content that can't be clicked, focused, or read aloud while something else is in front.

**When to use it:** Use it behind dialogs and for panels that are off the screen. A real modal dialog does it for you.

**Typical value:**

- **Sourced:** showModal() makes the rest of the page inert ([MDN, showModal()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/showModal)).

**Prompt phrase:**

```text
Use <dialog> with showModal() and return the focus to the button that opened it. Don't build
a focus trap by hand.
```

**Neighboring words:** *focus trap* (the hand-made version), *backdrop* (the dark layer), *aria-modal* (only tells, doesn't block)

<sub>[Example source](examples/semantic-html-and-accessibility.pairs)</sub>

## Forced colors

![Shoe sizes in Windows contrast mode. Bad: The chosen size exists only as a color. Good: A border and a tick survive.](images/semantic-html-and-accessibility/forced-colors.png)

**Look at:** which size is chosen.

**What it is:** A mode where people replace all colors of a page with their own few colors.

**When to use it:** Test it for everything that is shown only by background color or shadow.

**Typical value:**

- **Sourced:** backgrounds and shadows are overridden, and system colors such as Highlight are available ([MDN, forced-colors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/forced-colors)).

**Prompt phrase:**

```text
Add a transparent 2 px border to every button that relies on a background, and use Highlight
for the selected one in forced-colors mode.
```

**Neighboring words:** *system colors* (names like ButtonText), *contrast theme* (the Windows setting), *use of color* (the rule against color alone)

<sub>[Example source](examples/semantic-html-and-accessibility.pairs)</sub>

## Language attribute

<table>
<tr><th width="50%">✕ Bad: French read with English sounds</th><th width="50%">✓ Good: Each language with its own voice</th></tr>
<tr><td valign="top">

```html
<html>
  <body>
    <p>Today's special:</p>
    <p>Crème brûlée à la lavande</p>
  </body>
</html>
```

</td><td valign="top">

```html
<html lang="en">
  <body>
    <p>Today's special:</p>
    <p lang="fr">
      Crème brûlée à la lavande
    </p>
  </body>
</html>
```

</td></tr>
</table>

**Look at:** the two lang attributes.

**What it is:** Tells software in which language a page or a word is written.

**When to use it:** Put it on the html element, and again on longer parts in another language.

**Typical value:**

- **Sourced:** the language of the page must be readable by software ([W3C, WCAG 2.2, Language of Page](https://www.w3.org/WAI/WCAG22/Understanding/language-of-page.html)).

**Prompt phrase:**

```text
Set lang on <html>, and mark foreign quotes and names of dishes with their own lang
attribute.
```

**Neighboring words:** *hyphenation* (needs the right language), *BCP 47* (the standard for codes like pt-BR), *dir* (the reading direction)

<sub>[Example source](examples/semantic-html-and-accessibility.pairs)</sub>

## Table semantics

<table>
<tr><th width="50%">✕ Bad: "47": a number without a meaning</th><th width="50%">✓ Good: "Thursday, high tide, 4.7 meters"</th></tr>
<tr><td valign="top">

```html
<div class="row">
  <div>Day</div>
  <div>High tide</div>
</div>
<div class="row">
  <div>Thursday</div>
  <div>4.7 m</div>
</div>
```

</td><td valign="top">

```html
<table>
  <caption>Tides in Cancale</caption>
  <tr>
    <th scope="col">Day</th>
    <th scope="col">High tide</th>
  </tr>
  <tr>
    <th scope="row">Thursday</th>
    <td>4.7 m</td>
  </tr>
</table>
```

</td></tr>
</table>

**Look at:** the th elements and their scope.

**What it is:** Table markup that ties each value to its row and its column.

**When to use it:** Use real tables for data, and never for layout.

**Typical value:**

- **Sourced:** scope says whether a header belongs to its row or its column ([MDN, th](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/th)).

**Prompt phrase:**

```text
Build it as a real <table> with a caption, <th scope="col"> for columns, and <th
scope="row"> for the first cell of each row.
```

**Neighboring words:** *caption* (the table's title), *scope* (row or column), *data grid* (a table you can edit with arrow keys)

<sub>[Example source](examples/semantic-html-and-accessibility.pairs)</sub>
<!-- pairs:end -->
