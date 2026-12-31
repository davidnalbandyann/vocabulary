<!-- status: samples -->
# Easing

## Ease-out

![A shopping bag panel slides in twice, at real speed and then quarter speed. Bad: it starts slowly and stops abruptly. Good: it starts fast and settles gently.](images/easing/ease-out.gif)

**Look at:** the last moment before the panel stops. The left one hits its edge at full speed; the right one glides into place.

**What it is:** Motion that starts fast and slows down as it arrives.

**When to use it:** Use it for anything entering the screen or answering a tap, because it responds at once. For things leaving the screen, use its opposite, ease-in.

**Typical value:**

- **Sourced:** the CSS keyword `ease-out` equals `cubic-bezier(0, 0, 0.58, 1)` ([CSS Easing Functions](https://www.w3.org/TR/css-easing-1/)).
- **Sourced:** the stronger curve in this example is `cubic-bezier(0, 0, 0.2, 1)`, from [Material's motion tokens](https://github.com/material-components/material-web/blob/main/tokens/versions/v0_192/_md-sys-motion.scss).
- **Rule of thumb:** 200 to 400 ms for panels and dialogs.

**Prompt phrase:**

```text
Slide the bag panel in from the right over 400ms with a strong ease-out, cubic-bezier(0, 0, 0.2, 1). It should move the moment I tap and settle softly.
```

**Neighboring words:** *attack* (how suddenly motion starts), *settle* (the quiet end of a move), *deceleration curve*

<sub>[Example source](examples/easing/ease-out.tsx)</sub>
