<!-- status: samples -->
# Effects

## Shutter angle

![A race car crosses a desert road. Bad: every frame is perfectly sharp and the car appears to jump. Good: each frame has directional blur and the car flows.](images/effects/shutter-angle.gif)

**Look at:** the eighth-speed replay. Every sharp frame on the left is a separate jump; the smears on the right nearly join up.

**What it is:** How long the camera collects light during each frame, which sets how much moving things smear.

**When to use it:** Ask for it when fast movement looks cheap, jittery, or like a video game. Go below 90° for harsh, nervous action. Leave it off for interface motion, where text must stay sharp.

**Typical value:**

- **Sourced:** Remotion's `CameraMotionBlur` defaults to 180° with 10 samples per frame ([Remotion](https://www.remotion.dev/docs/motion-blur/camera-motion-blur)).
- **Rule of thumb:** 180° looks like film, 45° to 90° looks harsh, and 360° looks dreamy. Exposure time is angle ÷ 360 ÷ frame rate, so 180° at 25 fps is 1/50 of a second.

**Prompt phrase:**

```text
Render the car pass at 25fps with a 180-degree shutter: true per-frame motion blur along the direction of travel, and rotational blur on the wheels. The background stays sharp because the camera is locked off.
```

**Neighboring words:** *strobing* (visible jumps between sharp frames), *smear frame* (a hand-drawn stretch that fakes blur), *locked off* (a camera that doesn't move)

<sub>[Example source](examples/effects/shutter-angle.tsx)</sub>
