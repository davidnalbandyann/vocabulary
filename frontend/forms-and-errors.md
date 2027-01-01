<!-- status: done -->
# Forms and errors

<!-- pairs:start -->
## Visible label

![A half-filled form for a ferry ticket. Bad: Placeholder gone: which field was this?. Good: The label stays above the field.](images/forms-and-errors/visible-label.png)

**Look at:** the filled fields. What did they ask for?

**What it is:** A text above a field that stays there while people type.

**When to use it:** Use one for every field. Placeholders are only for short examples.

**Typical value:**

- **Sourced:** fields need labels or instructions ([W3C, WCAG 2.2, Labels or Instructions](https://www.w3.org/WAI/WCAG22/Understanding/labels-or-instructions.html)).
- **Rule of thumb:** 1 to 3 words, 6 to 8 px above the field.

**Prompt phrase:**

```text
Put a visible label above every field and connect it with for and id. Don't use placeholders as labels.
```

**Neighboring words:** *placeholder* (gray text that disappears), *floating label* (moves up while typing), *hint* (extra help under the label)

<sub>[Example source](examples/forms-and-errors.pairs)</sub>

## Validation timing

![Someone types an email address. Bad: Red while you're still typing. Good: Checked when you leave the field.](images/forms-and-errors/validation-timing.png)

**Look at:** the state of the field while the cursor is still inside.

**What it is:** The moment when a form tells you that something is wrong.

**When to use it:** Check after people leave a field. Once an error is shown, check again with each key, so it goes away at once.

**Typical value:**

- **Rule of thumb:** first check on blur, then on every input. Empty required fields only after pressing Send.

**Prompt phrase:**

```text
Validate on blur, not while typing. After the first error, revalidate on each keystroke so the message disappears when fixed.
```

**Neighboring words:** *blur* (leaving a field), *inline validation* (messages next to the field), *debounce* (waiting until typing stops)

<sub>[Example source](examples/forms-and-errors.pairs)</sub>

## Error summary

![The top of a long form after sending it. Bad: Two errors far down, out of sight. Good: A list at the top, linked to the fields.](images/forms-and-errors/error-summary.png)

**Look at:** the top of the form.

**What it is:** A box at the top of the page that lists every error and links to its field.

**When to use it:** Use it in long forms, together with a message at each field.

**Typical value:**

- **Sourced:** GOV.UK shows it at the top, moves the focus to it, and uses the same words as next to the field ([GOV.UK Design System, Error summary](https://design-system.service.gov.uk/components/error-summary/)).

**Prompt phrase:**

```text
After a failed submit, show an error summary at the top, move focus to it, and link each message to its field.
```

**Neighboring words:** *inline error* (next to the field), *focus management* (moving the focus by code), *anchor link* (jumps within the page)

<sub>[Example source](examples/forms-and-errors.pairs)</sub>

## Keep the input

![A letter to the editor that couldn't be sent. Bad: Error: and the long text is gone. Good: Error: the text is still there.](images/forms-and-errors/preserve-input.png)

**Look at:** the large text field.

**What it is:** After an error, everything that people typed stays in the form.

**When to use it:** Always, except for passwords and card security codes.

**Typical value:**

- **Rule of thumb:** also save a draft every few seconds for anything that takes more than a minute to write.

**Prompt phrase:**

```text
If sending fails, keep every value, show the reason above the button, and save the draft to localStorage.
```

**Neighboring words:** *draft* (an unfinished text), *autosave* (saving without a button), *idempotency key* (stops double sending on a retry)

<sub>[Example source](examples/forms-and-errors.pairs)</sub>

## Autofill tokens

<table>
<tr><th width="50%">✕ Bad: The browser has to guess</th><th width="50%">✓ Good: Two taps fill the whole form</th></tr>
<tr><td valign="top">

```html
<input name="f1" type="text">
<input name="f2" type="text">
<input name="pw" type="password">
<input name="code" type="text"
       autocomplete="off">
```

</td><td valign="top">

```html
<input name="name" autocomplete="name">
<input name="email" type="email"
       autocomplete="email">
<input name="pw" type="password"
       autocomplete="new-password">
<input name="code" inputmode="numeric"
       autocomplete="one-time-code">
```

</td></tr>
</table>

**Look at:** the autocomplete values.

**What it is:** Standard names that tell browsers and password managers which data belongs in a field.

**When to use it:** Use them for names, addresses, cards, passwords, and one-time codes.

**Typical value:**

- **Sourced:** fields about the user need a purpose that software can read ([W3C, WCAG 2.2, Identify Input Purpose](https://www.w3.org/WAI/WCAG22/Understanding/identify-input-purpose.html)).

**Prompt phrase:**

```text
Add the right autocomplete token to every personal field, including one-time-code and new-password.
```

**Neighboring words:** *password manager* (fills in logins), *one-time code* (the number from a text message), *WCAG 1.3.5* (the rule behind it)

<sub>[Example source](examples/forms-and-errors.pairs)</sub>

## Input mode

![Entering a code from a text message on a phone. Bad: Letters, though only digits are allowed. Good: inputmode="numeric": large number keys.](images/forms-and-errors/inputmode.png)

**Look at:** the keyboard.

**What it is:** Tells a phone which keyboard to open for a field.

**When to use it:** Use numeric for codes, decimal for amounts, tel for phone numbers, and email for addresses.

**Typical value:**

- **Sourced:** inputmode changes only the keyboard, not what's allowed ([MDN, inputmode](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inputmode)).
- **Rule of thumb:** don't use type="number" for codes or card numbers, because it can drop zeros at the start.

**Prompt phrase:**

```text
Use type="text" inputmode="numeric" autocomplete="one-time-code" for the code field.
```

**Neighboring words:** *virtual keyboard* (the one on the screen), *enterkeyhint* (the word on the Enter key), *spinner* (the small arrows of number fields)

<sub>[Example source](examples/forms-and-errors.pairs)</sub>

## Forgiving format

![A phone number typed the way people write it. Bad: "Only digits, no spaces". Good: Takes spaces and dashes, cleans them itself.](images/forms-and-errors/forgiving-format.png)

**Look at:** what happens to the same number.

**What it is:** A field that accepts data in every usual way of writing and tidies it up afterward.

**When to use it:** Use it for phone numbers, card numbers, post codes, dates, and amounts.

**Typical value:**

- **Sourced:** GOV.UK advises letting people enter phone numbers in whatever format is familiar to them ([GOV.UK Design System, Phone numbers](https://design-system.service.gov.uk/patterns/phone-numbers/)).

**Prompt phrase:**

```text
Accept spaces, dashes, dots, and brackets, normalize on the server, and never reject input because of its format.
```

**Neighboring words:** *normalization* (bringing data into one form), *Postel's law* (be generous in what you accept), *input mask* (forces a format while typing)

<sub>[Example source](examples/forms-and-errors.pairs)</sub>

## Required and optional

![A form to adopt a dog. Bad: Red stars everywhere, rule unexplained. Good: Only the rare optional field is marked.](images/forms-and-errors/mark-optional.png)

**Look at:** how many marks there are.

**What it is:** Showing which fields can be left empty.

**When to use it:** Ask for as little as possible, then mark the smaller group.

**Typical value:**

- **Sourced:** GOV.UK asks only for needed information and adds "(optional)" to the labels of optional questions ([GOV.UK Design System, Question pages](https://design-system.service.gov.uk/patterns/question-pages/)).

**Prompt phrase:**

```text
Remove fields we don't need. Mark the remaining optional ones with "(optional)" in the label and drop the red stars.
```

**Neighboring words:** *required attribute* (the HTML switch), *progressive profiling* (asking later), *asterisk* (the star)

<sub>[Example source](examples/forms-and-errors.pairs)</sub>

## Field width as a hint

![An address form. Bad: All fields equally long. Good: The width says how much to type.](images/forms-and-errors/field-width.png)

**Look at:** the field for the post code.

**What it is:** Making a field about as wide as the expected answer.

**When to use it:** Use it for codes, dates, house numbers, and amounts. Keep long fields for names and streets.

**Typical value:**

- **Sourced:** GOV.UK gives fixed-width inputs to content with a known length ([GOV.UK Design System, Text input](https://design-system.service.gov.uk/components/text-input/)).

**Prompt phrase:**

```text
Size each input for its content: post code 8 characters, house number 5, year 4. Street and city stay wide.
```

**Neighboring words:** *affordance* (a shape that shows how to use it), *fixed-width input* (the GOV.UK name), *field grouping* (related fields together)

<sub>[Example source](examples/forms-and-errors.pairs)</sub>

## Radio or select

![Choosing how to get a repaired violin back. Bad: Three options hidden in a menu. Good: All three visible: one tap.](images/forms-and-errors/radio-vs-select.png)

**Look at:** how much you can compare without clicking.

**What it is:** Choosing between visible options and a drop-down list.

**When to use it:** Show options as radio buttons when there are few. Use a select only for long, familiar lists.

**Typical value:**

- **Sourced:** GOV.UK advises using the select component only as a last resort ([GOV.UK Design System, Select](https://design-system.service.gov.uk/components/select/)).
- **Rule of thumb:** up to about 6 options as radios, 7 to 15 as a select, and more with a search field.

**Prompt phrase:**

```text
Replace the three-option dropdown with radio cards that show price and time directly.
```

**Neighboring words:** *combobox* (a list you can search), *segmented control* (for 2 to 4 short options), *radio card* (a radio with details)

<sub>[Example source](examples/forms-and-errors.pairs)</sub>

## Double submit

<table>
<tr><th width="50%">✕ Bad: Impatient clicks: two orders</th><th width="50%">✓ Good: The second click does nothing</th></tr>
<tr><td valign="top">

```tsx
<form onSubmit={async (e) => {
  e.preventDefault();
  await api.post("/orders", order);
  router.push("/thanks");
}}>
  <button>Order</button>
</form>
```

</td><td valign="top">

```tsx
const key = useRef(crypto.randomUUID());
const [pending, setPending] = useState(false);

async function submit(e) {
  e.preventDefault();
  if (pending) return;
  setPending(true);
  try {
    await api.post("/orders", order, {
      headers: { "Idempotency-Key": key.current },
    });
    router.push("/thanks");
  } finally {
    setPending(false);
  }
}
```

</td></tr>
</table>

**Look at:** what happens between the click and the answer.

**What it is:** Protection against sending the same form twice.

**When to use it:** Use it for payments, orders, messages, and everything that creates something.

**Typical value:**

- **Rule of thumb:** protect it in two places: block the button while sending, and give the server a unique key.

**Prompt phrase:**

```text
Disable resubmission while pending, show "Sending…", and send an idempotency key created when the form opened.
```

**Neighboring words:** *pending state* (between click and answer), *idempotency key* (the server's protection), *race condition* (two things at the same time)

<sub>[Example source](examples/forms-and-errors.pairs)</sub>
<!-- pairs:end -->
