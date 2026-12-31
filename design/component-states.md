<!-- status: done -->
# Component states

<!-- pairs:start -->
## Interaction states

![The same button in three moments. Bad: Three states that look the same. Good: Each state answers the finger or mouse.](images/component-states/interaction-states.png)

**Look at:** the second and third button.

**What it is:** The set of looks a control has while it waits, is pointed at, and is pushed.

**When to use it:** Design all of them for every button, link, and row. Touch screens have no hover, so never hide anything there.

**Typical value:**

- **Rule of thumb:** hover 8% darker, pressed 12 to 16% darker and 1 px lower or 2% smaller.

**Prompt phrase:**

```text
Give every button resting, hover (8% darker), pressed (14% darker, scale 0.98), focus, disabled, and loading states.
```

**Neighboring words:** *active* (the CSS word for pressed), *feedback* (showing that something was noticed), *state layer* (a see-through color on top)

<sub>[Example source](examples/component-states.pairs)</sub>

## Focus ring

![A ticket form controlled with the keyboard. Bad: Outline removed: keyboard users are lost. Good: 3 px ring with a gap: "you are here".](images/component-states/focus-ring.png)

**Look at:** which field will receive your typing.

**What it is:** A clear outline around the element the keyboard currently controls.

**When to use it:** Show it for everyone who uses the Tab key. Never remove it without a better one.

**Typical value:**

- **Sourced:** WCAG's strictest level asks for an indicator at least as large as a 2 px outline, with 3:1 contrast to the look without focus ([W3C, WCAG 2.2, Focus Appearance](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html)).
- **Rule of thumb:** 2 to 3 px thick with a 2 px gap, in a color that works on all backgrounds.

**Prompt phrase:**

```text
Add a focus ring with :focus-visible: 3 px solid #1d4ed8, offset 2 px, on all controls. On dark areas use white.
```

**Neighboring words:** *focus-visible* (shows the ring only when it's useful), *tab order* (the order of the Tab key), *focus trap* (keeping focus inside a dialog)

<sub>[Example source](examples/component-states.pairs)</sub>

## Indeterminate checkbox

![A list of folders to back up. Bad: Parent empty, though two are chosen. Good: A dash says "some of them".](images/component-states/indeterminate-checkbox.png)

**Look at:** the box beside “Voyages”.

**What it is:** A third look of a checkbox, a dash, which means that only some of the items below are chosen.

**When to use it:** Use it for “select all” boxes in lists, tables, and folder trees.

**Typical value:**

- **Sourced:** for screen readers the state is aria-checked set to mixed ([W3C, ARIA patterns, Checkbox pattern](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/)).
- **Rule of thumb:** a click on the dash should choose everything. A second click clears everything.

**Prompt phrase:**

```text
Add an indeterminate state to the parent checkbox when some but not all children are checked. Clicking it selects all.
```

**Neighboring words:** *tri-state* (another name), *select all* (the usual parent box), *mixed* (the accessibility word)

<sub>[Example source](examples/component-states.pairs)</sub>

## Skeleton screen

![A news feed while it loads. Bad: A spinner on an empty page. Good: The page's shape appears first.](images/component-states/skeleton-screen.png)

**Look at:** how much you already know about the page.

**What it is:** Pale placeholder shapes shown where text and pictures will appear.

**When to use it:** Use it when the layout is known and loading takes more than about half a second. For quick actions show nothing, for long tasks a progress bar.

**Typical value:**

- **Rule of thumb:** match the real sizes, so nothing jumps. Move a soft shine across them every 1.5 s.

**Prompt phrase:**

```text
Show a skeleton with the exact sizes of the final cards: round avatar, two text bars at 60% and 90% width, and one image block, with a slow shimmer.
```

**Neighboring words:** *spinner* (a turning circle), *layout shift* (content that jumps), *perceived performance* (how fast it feels)

<sub>[Example source](examples/component-states.pairs)</sub>

## Determinate progress

![A map download. Bad: "Please wait": for how long?. Good: Percent, size, and time left.](images/component-states/determinate-progress.png)

**Look at:** whether you could decide to make tea.

**What it is:** A progress display that shows how much is done and how much is left.

**When to use it:** Use it when a task takes more than a few seconds and you can measure it.

**Typical value:**

- **Rule of thumb:** for tasks over 10 s, show time left. Round it: “about 2 minutes”, not “1:47”.

**Prompt phrase:**

```text
Show a determinate progress bar with percent, "312 of 480 MB", "about 2 minutes left", and a Cancel button.
```

**Neighboring words:** *indeterminate* (progress of unknown length), *optimistic UI* (showing the result before it's done), *stepper* (progress in named steps)

<sub>[Example source](examples/component-states.pairs)</sub>

## Loading button

![A donation form right after the button was pressed. Bad: Nothing changes: people press again. Good: Same width, spinner, new words.](images/component-states/loading-button.png)

**Look at:** the button.

**What it is:** A button that shows it's working and can't be pressed twice.

**When to use it:** Use it for every action that needs the network and takes over about 0.3 s.

**Typical value:**

- **Rule of thumb:** keep the width, so nothing jumps. Change the words to say what's happening.

**Prompt phrase:**

```text
On press, lock the button's width, disable it, show a 16 px spinner and "Sending €25…", then a check mark for 1 s.
```

**Neighboring words:** *double submit* (sending the same thing twice), *optimistic UI* (acting as if it worked), *idempotency* (the backend side of this problem)

<sub>[Example source](examples/component-states.pairs)</sub>

## Disabled with a reason

![A form for a boat license. Bad: A gray button and no explanation. Good: Says exactly what's missing.](images/component-states/disabled-with-reason.png)

**Look at:** whether you know what to do next.

**What it is:** Telling people why a control can't be used and how to change that.

**When to use it:** Use it whenever a button is disabled. Often it's better to leave it active and show what's missing after pressing.

**Typical value:**

- **Sourced:** a disabled control isn't required to meet contrast rules, which makes explaining it even more important ([W3C, WCAG 2.2, Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)).
- **Rule of thumb:** put the reason right beside the button, in normal contrast.

**Prompt phrase:**

```text
Beside the disabled button write what's missing: "Add your birth date to continue". Enable the button as soon as it's filled in.
```

**Neighboring words:** *read-only* (can be seen and copied, not changed), *hidden* (not shown at all), *inline validation* (checking while people fill in)

<sub>[Example source](examples/component-states.pairs)</sub>

## Helpful error

![An email field in a booking form. Bad: Red text that blames. Good: What's wrong and how to fix it.](images/component-states/helpful-error.png)

**Look at:** the text below the field.

**What it is:** An error text beside the field that says what went wrong and how to repair it.

**When to use it:** Use it for every field that can fail.

**Typical value:**

- **Sourced:** errors must be described to the user in text ([W3C, WCAG 2.2, Error Identification](https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html)).
- **Rule of thumb:** one sentence, no “invalid”, no “oops”. Keep what the person typed.

**Prompt phrase:**

```text
Write errors as problem plus repair, such as "The address is missing its ending, for example .com". Place it under the field with an icon.
```

**Neighboring words:** *inline error* (shown at the field), *error summary* (a list at the top), *blame-free wording* (never "you failed")

<sub>[Example source](examples/component-states.pairs)</sub>

## Selected versus focused

![A list of messages in which two are chosen. Bad: One look for both: what will be deleted?. Good: Fill means chosen, ring means "here".](images/component-states/selected-vs-focused.png)

**Look at:** how many messages are chosen.

**What it is:** Giving “this is chosen” and “the keyboard is here” two looks that can appear together.

**When to use it:** Use it in lists, tables, calendars, and grids.

**Typical value:**

- **Rule of thumb:** fill plus check mark for chosen, ring for focus.

**Prompt phrase:**

```text
Use a blue fill and a check mark for selected rows and a 3 px ring for the focused row. Both must work together.
```

**Neighboring words:** *current* (the page or item you're on), *multi-select* (choosing several), *roving tabindex* (moving focus with arrow keys)

<sub>[Example source](examples/component-states.pairs)</sub>

## Toggle clarity

![Settings of an alarm clock app. Bad: Color only: is gray on or off?. Good: Position, color, check, and a word.](images/component-states/toggle-clarity.png)

**Look at:** whether you could tell on from off in a black-and-white print.

**What it is:** Making a switch show its state in more than one way.

**When to use it:** Use it for settings that take effect at once. With a Save button, use checkboxes.

**Typical value:**

- **Rule of thumb:** name the setting, not the action: “Snooze”, not “Turn on snooze”.

**Prompt phrase:**

```text
Design switches with four signs of the on state: knob at the right, filled track, check mark on the knob, and the word On.
```

**Neighboring words:** *switch* (another name), *checkbox* (for choices saved later), *use of color* (why color alone isn't enough)

<sub>[Example source](examples/component-states.pairs)</sub>

## Drop target

![A list being sorted by dragging. Bad: Where will it land?. Good: A marked gap at the new place.](images/component-states/drop-target.png)

**Look at:** the space between the rows.

**What it is:** A clear mark that shows where a dragged item will land.

**When to use it:** Use it for sorting, file upload, and moving cards.

**Typical value:**

- **Sourced:** everything that works by dragging must also work with simple clicks ([W3C, WCAG 2.2, Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)).
- **Rule of thumb:** lift the item with a shadow, leave a dashed gap of the same size, and mark the place with a 3 px line.

**Prompt phrase:**

```text
While dragging, tilt the row by 2 degrees with a large shadow, open a dashed gap at the landing place, and add Move up and Move down buttons.
```

**Neighboring words:** *drag handle* (the dots you grab), *ghost* (the see-through copy), *dropzone* (an area that accepts files)

<sub>[Example source](examples/component-states.pairs)</sub>

## Undo instead of confirm

![A photo app after pressing delete. Bad: "Are you sure?" every single time. Good: Done at once, with a way back.](images/component-states/undo-over-confirm.png)

**Look at:** how many clicks a normal delete needs.

**What it is:** Doing the action at once and offering a short time to take it back, instead of asking first.

**When to use it:** Use it for actions that can be reversed, such as delete, archive, and move. Ask first only if there's no way back.

**Typical value:**

- **Rule of thumb:** keep Undo visible for 5 to 10 s, and keep the item in a trash for 30 days.

**Prompt phrase:**

```text
Delete at once and show "3 photos deleted. Undo" for 8 s. Keep them in the trash for 30 days. No confirmation dialog.
```

**Neighboring words:** *toast* (the small message), *soft delete* (hidden, not removed), *destructive action* (one that removes things)

<sub>[Example source](examples/component-states.pairs)</sub>

## Destructive action

![A dialog about deleting a boat log. Bad: Delete is the big inviting one. Good: Delete is red, named, and set apart.](images/component-states/destructive-action.png)

**Look at:** which button a hurried person would press.

**What it is:** Making actions that remove things look different and harder to press by mistake.

**When to use it:** Use it for deleting, resetting, and leaving. Name what will be lost.

**Typical value:**

- **Rule of thumb:** use the verb and the thing on the button, such as “Delete log”, never “OK”. The safe choice gets the focus first.

**Prompt phrase:**

```text
Style the delete button in red with the label "Delete log", place it apart from Keep, and focus Keep first. Say what is lost.
```

**Neighboring words:** *confirmation dialog* (asking first), *typed confirmation* (typing the name to go on), *undo* (often better than asking)

<sub>[Example source](examples/component-states.pairs)</sub>

## Current page marker

![The side menu of a harbor app. Bad: Which page am I on?. Good: Bar, weight, and color mark the place.](images/component-states/current-page-marker.png)

**Look at:** the menu.

**What it is:** A clear sign in the menu that shows the page you're on.

**When to use it:** Use it in every menu, tab bar, and step list.

**Typical value:**

- **Rule of thumb:** use at least two signs, such as a bar and bold text. For screen readers add aria-current="page".

**Prompt phrase:**

```text
Mark the current menu item with a 4 px bar on the left, bold text, and a pale fill, and set aria-current="page".
```

**Neighboring words:** *selected* (chosen by the user), *breadcrumb* (the path to the page), *wayfinding* (helping people know where they are)

<sub>[Example source](examples/component-states.pairs)</sub>

## Unread state

![A message list. Bad: Bold everywhere: what's new?. Good: Dot and weight only on new ones.](images/component-states/unread-state.png)

**Look at:** which two messages are new.

**What it is:** Marking what a person hasn't seen yet and clearing the mark once they have.

**When to use it:** Use it for messages, news, and tasks.

**Typical value:**

- **Rule of thumb:** a dot of 8 to 10 px plus a heavier title. Clear it when the item was really seen for about 1 s.

**Prompt phrase:**

```text
Mark unread messages with a 9 px blue dot and weight 700. Read ones use weight 400 and gray text.
```

**Neighboring words:** *badge* (a small number on an icon), *mark as read* (clearing by hand), *notification fatigue* (when everything is marked)

<sub>[Example source](examples/component-states.pairs)</sub>

## Offline state

![A tide app without a network. Bad: A dead end with an error code. Good: Old data, its age, and what still works.](images/component-states/offline-state.png)

**Look at:** whether the app is still useful.

**What it is:** Showing what's stored on the device, how old it is, and what can't be done right now.

**When to use it:** Use it for maps, tickets, notes, and everything used outdoors or underground.

**Typical value:**

- **Rule of thumb:** say the age of the data, keep saved things usable, and send changes later by yourself.

**Prompt phrase:**

```text
When offline, show the stored tides with a gray bar "Offline, from 07:30", keep notes editable, and sync them when the network returns.
```

**Neighboring words:** *cache* (the stored copy), *stale data* (data that may be old), *sync* (matching both sides later)

<sub>[Example source](examples/component-states.pairs)</sub>

## Long content state

![Contact cards with long names. Bad: Real names break the layout. Good: Cut with …, or wrapped to two lines.](images/component-states/long-content-state.png)

**Look at:** the edges of the cards.

**What it is:** Designing for text that is much longer than in the mock-up.

**When to use it:** Test every card, button, and table with the longest real data and with German.

**Typical value:**

- **Rule of thumb:** plan for 2 to 3 times the length for short labels. Cut in the middle for file names, at the end for titles.

**Prompt phrase:**

```text
Test with a 48-character name. Let titles wrap to 2 lines and then cut with an ellipsis. Show the full text on focus and hover.
```

**Neighboring words:** *truncation* (cutting with …), *line clamp* (a limit of lines), *text expansion* (translations getting longer)

<sub>[Example source](examples/component-states.pairs)</sub>

## Partial failure

![Three files being uploaded. Bad: "Upload failed": all of it?. Good: 2 of 3 done, one with a way out.](images/component-states/partial-failure.png)

**Look at:** whether you know what to do about each file.

**What it is:** Showing which parts of a task worked, which didn't, and how to repeat only the rest.

**When to use it:** Use it for uploads, bulk changes, and payments with several steps.

**Typical value:**

- **Rule of thumb:** say the numbers first, then list the failed items with a reason and a retry button.

**Prompt phrase:**

```text
After the upload show "2 of 3 files uploaded", and mark the failed one with its reason and its own Try again button.
```

**Neighboring words:** *bulk action* (one action for many items), *retry* (trying again), *rollback* (undoing everything instead)

<sub>[Example source](examples/component-states.pairs)</sub>

## Success with a next step

![The page after booking a ferry. Bad: "Success!" and then?. Good: What happened, proof, what comes next.](images/component-states/success-next-step.png)

**Look at:** what questions stay open.

**What it is:** A final screen that confirms the result, gives proof, and shows what happens next.

**When to use it:** Use it after paying, booking, sending, and signing up.

**Typical value:**

- **Sourced:** GOV.UK's confirmation page asks for a reference number and details of what happens next ([GOV.UK Design System, Confirmation pages](https://design-system.service.gov.uk/patterns/confirmation-pages/)).
- **Rule of thumb:** put the result in the title, a number to copy, and 1 to 3 next steps.

**Prompt phrase:**

```text
Confirmation screen: "Your seats to Hvar are booked", reference HV-7731, a calendar button, and when to be at the pier.
```

**Neighboring words:** *confirmation* (proof that it worked), *receipt* (the document), *peak-end rule* (people remember the ending)

<sub>[Example source](examples/component-states.pairs)</sub>
<!-- pairs:end -->
