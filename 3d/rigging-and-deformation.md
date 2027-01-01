<!-- status: done -->
# Rigging and deformation

## Weight painting

![A dragon tail on five bones. Color shows who owns each point. Bad: Hard weights: every point has one bone, so it kinks. Good: Blended weights: bones share points, so it curves.](images/rigging-and-deformation/weight-painting.png)

**Look at:** the color borders. Hard borders make corners. Soft blends make a curve.

**What it is:** Deciding how strongly each bone moves each point of the model.

**When to use it:** Do it after the bones are in place, and test every joint at its limit.

**Typical value:**

- **Sourced:** in Blender blue means no influence, and red means full influence ([Blender Manual, Weight Paint](https://docs.blender.org/manual/en/latest/sculpt_paint/weight_paint/introduction.html)).
- **Rule of thumb:** blend over about half a bone on each side for tails, and over a much shorter zone for elbows.

**Prompt phrase:**

```text
Smooth the tail weights so each point is shared by two neighboring bones, with no hard
border between colors.
```

**Neighboring words:** *skinning* (binding a mesh to bones), *influence* (one bone's share), *normalize* (make all shares add up to 1)

<sub>[Example source](examples/rigging_and_deformation.py)</sub>

## Joint placement

![A finger bends. The bones are drawn beside it. Bad: Joints off the knuckles: it bends like rubber. Good: Joints at the knuckles: clear, flat segments.](images/rigging-and-deformation/joint-placement.png)

**Look at:** the bends next to the dots. On the left the finger bends where there is no knuckle.

**What it is:** Putting each bone's pivot exactly where the real joint turns.

**When to use it:** Check it before you paint weights. Weights can't fix a wrong pivot.

**Typical value:**

- **Rule of thumb:** in a finger the first segment is the longest. Place each joint slightly toward the back of the finger, not in the middle.

**Prompt phrase:**

```text
Move the finger joints to the knuckles: 44% and 74% of the length. Keep the segments
straight when it bends.
```

**Neighboring words:** *pivot* (the point of rotation), *bone roll* (how a bone is turned on its own axis), *bind pose* (the pose in which bones are attached)

<sub>[Example source](examples/rigging_and_deformation.py)</sub>

## Corrective shape

![A strong arm bends at the elbow. Bad: Skinning alone: the elbow sinks in like a hose. Good: Corrective shape: sharp elbow, full biceps.](images/rigging-and-deformation/corrective-shape.png)

**Look at:** the elbow and the upper arm. On the right there is a sharp bone and a full muscle.

**What it is:** A sculpted fix that fades in when a joint reaches a certain angle.

**When to use it:** Use it on elbows, knees, shoulders, hips, and fists.

**Typical value:**

- **Sourced:** Blender's shape keys are meant for facial expressions and for corrective poses ([Blender Manual, Shape Keys](https://docs.blender.org/manual/en/latest/animation/shape_keys/introduction.html)).
- **Rule of thumb:** sculpt the fix at 90 degrees and at the limit of the joint, and drive it with the joint's angle.

**Prompt phrase:**

```text
Add a corrective shape for the elbow that fades in from 60 to 120 degrees: push the elbow
bone out and swell the biceps.
```

**Neighboring words:** *shape key* (a stored version of a mesh), *pose space deformation* (shapes driven by pose), *driver* (one value that controls another)

<sub>[Example source](examples/rigging_and_deformation.py)</sub>

## Candy wrapper

![A forearm turns 170 degrees to show the palm. Bad: One bone does the whole twist: the wrist collapses. Good: Four twist bones share it: the arm keeps its volume.](images/rigging-and-deformation/candy-wrapper.png)

**Look at:** the wrist and the blue lines. On the left the whole turn happens in one place, and the arm pinches shut.

**What it is:** The ugly pinch when a limb turns on its own axis and only one joint carries the turn.

**When to use it:** Look for it on wrists, forearms, upper arms, and necks.

**Typical value:**

- **Sourced:** without volume preservation, a joint can shrink to almost nothing at 180 degrees ([Blender Manual, Armature Modifier](https://docs.blender.org/manual/en/latest/modeling/modifiers/deform/armature.html)).
- **Rule of thumb:** share the turn over two to four extra bones along the forearm.

**Prompt phrase:**

```text
Add four twist bones to the forearm. At the wrist use 100% of the turn, then 75%, 50%, and
25% toward the elbow.
```

**Neighboring words:** *twist bone* (a helper that takes part of a turn), *linear skinning* (the simple method that causes this), *dual quaternion* (a method that keeps volume)

<sub>[Example source](examples/rigging_and_deformation.py)</sub>

## Pole vector

![A robot crouches. Hips and feet are in the same place. Bad: No pole target: the knees fold inward. Good: Pole target in front: knees point over the toes.](images/rigging-and-deformation/pole-vector.png)

**Look at:** the knees. The pink dots on the right show where they must point.

**What it is:** A target point that tells a bent leg or arm which way its knee or elbow should face.

**When to use it:** Use it on every arm or leg that is moved by its hand or foot.

**Typical value:**

- **Sourced:** the pole target decides how the arm is rotated, after its end point fixes the position of the hand ([Blender Manual, Inverse Kinematics](https://docs.blender.org/manual/en/latest/animation/constraints/tracking/ik_solver.html)).
- **Rule of thumb:** place it at about one leg length in front of the knee, and let it follow the foot.

**Prompt phrase:**

```text
Add pole targets in front of both knees so they point over the toes in the crouch. Keep hips
and feet where they are.
```

**Neighboring words:** *inverse kinematics* (moving a limb from its end), *pole angle* (a correction for the direction), *knee pop* (a sudden jump when a leg gets straight)

<sub>[Example source](examples/rigging_and_deformation.py)</sub>

## Volume preservation

![A rubber ball hits the floor in a cartoon rig. Bad: Squash only: the ball loses half of itself. Good: Flatter means wider: the amount of rubber stays.](images/rigging-and-deformation/volume-preservation.png)

**Look at:** the width of the ball. On the left it only got flatter, so rubber has vanished.

**What it is:** Making a shape wider when it gets flatter, so that it keeps the same amount of material.

**When to use it:** Use it on balls, bellies, cheeks, tails, and jelly.

**Typical value:**

- **Sourced:** old animators found that shapes must keep their overall volume when they squash and stretch ([Wikipedia, Squash and stretch](https://en.wikipedia.org/wiki/Squash_and_stretch)).
- **Rule of thumb:** when the height is multiplied by s, multiply the width and the depth by 1 divided by the square root of s.

**Prompt phrase:**

```text
Squash the ball to 52% of its height on impact and widen it to 139%, so the volume stays the
same.
```

**Neighboring words:** *squash and stretch* (the animation principle), *jiggle* (soft movement after a hit), *scale constraint* (a rule that links two sizes)

<sub>[Example source](examples/rigging_and_deformation.py)</sub>

## Control shapes

![The rig that an animator has to grab. Bad: Bare bones: 40 tiny targets that look the same. Good: Control shapes: big, colored, and on the outside.](images/rigging-and-deformation/control-shape.png)

**Look at:** the boxes and rings. On the right you can tell what each one moves without a label.

**What it is:** Simple outlines around a character that the animator grabs instead of the bones.

**When to use it:** Use them on any rig that another person has to animate.

**Typical value:**

- **Sourced:** Blender can draw a bone as any object you choose ([Blender Manual, Bone Display](https://docs.blender.org/manual/en/latest/animation/armatures/bones/properties/display.html)).
- **Rule of thumb:** one color for each side of the body, and one for the center. Keep every shape outside the skin.

**Prompt phrase:**

```text
Give the rig control shapes: yellow rings for the spine, blue boxes for the left hand and
foot, red for the right, and one white circle on the floor.
```

**Neighboring words:** *rig* (bones plus controls), *master control* (moves everything), *locked channel* (a setting that nobody should change)

<sub>[Example source](examples/rigging_and_deformation.py)</sub>

## Facial action units

![The same face, two kinds of smile. Bad: Only the mouth moves: a polite, empty smile. Good: Cheeks push up and eyes narrow: a real smile.](images/rigging-and-deformation/facs.png)

**Look at:** the eyes and the cheeks. Cover the mouths. Only the right face still smiles.

**What it is:** Numbered basic movements of the face that build every expression.

**When to use it:** Use them to direct a face with precision instead of writing "happy".

**Typical value:**

- **Sourced:** in this system AU6 raises the cheeks, and a sincere smile joins it with the smile muscle of the mouth ([Wikipedia, Facial Action Coding System](https://en.wikipedia.org/wiki/Facial_Action_Coding_System)).
- **Rule of thumb:** combine two to four units for each expression, and make one side slightly stronger.

**Prompt phrase:**

```text
Make the smile sincere: AU12 at 70% and AU6 at 60%, with raised cheeks, narrowed eyes, and
small wrinkles at the outer corners.
```

**Neighboring words:** *blend shape* (a stored face shape), *Duchenne smile* (a smile that reaches the eyes), *micro-expression* (a very short one)

<sub>[Example source](examples/rigging_and_deformation.py)</sub>
