<!-- status: done -->
# Animation and characters

## Skin weights

![An arm mesh bending at the elbow. Bad: Each point follows one bone: the elbow folds. Good: Weights blend over the joint: a smooth bend.](images/animation-and-characters/skin-weights.png)

**Look at:** the elbow and the shoulder. The left folds like paper, the right bends softly.

**What it is:** Numbers that say how strongly each bone pulls each point of a character's surface.

**When to use it:** Use them on every character that bends. Spend the most care on shoulders, hips, and elbows.

**Typical value:**

- **Sourced:** Godot shows weights as white for full pull and black for none ([Godot, 2D skeletons](https://docs.godotengine.org/en/stable/tutorials/animation/2d_skeletons.html)).
- **Rule of thumb:** use up to 4 bones per point, and 8 for faces and shoulders. The weights of one point add up to 1.

**Prompt phrase:**

```text
Give the character smooth skin weights, at most 4 bones per vertex, with 3 edge loops at the elbows and knees.
```

**Neighboring words:** *rigging* (adding bones to a model), *edge loop* (a ring of edges that helps bending), *corrective shape* (a fix for one pose)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Dual quaternion skinning

![A forearm with the wrist turned 170 degrees. Bad: Linear blend: the wrist collapses like candy wrap. Good: Dual quaternions: the wrist keeps its thickness.](images/animation-and-characters/dual-quaternion-skinning.png)

**Look at:** the twisted wrist. The left gets thin like a candy wrapper.

**What it is:** A way to move skin with bones that keeps its thickness when a limb twists.

**When to use it:** Use it for forearms, wrists, and necks. It can bulge at strongly bent joints.

**Typical value:**

- **Rule of thumb:** turn it on only for bones that twist a lot, or add 1 or 2 twist bones instead.

**Prompt phrase:**

```text
Use dual quaternion skinning on the forearms and neck, and normal linear skinning elsewhere.
```

**Neighboring words:** *linear blend skinning* (the common, simpler way), *candy wrapper* (the thin twisted look), *twist bone* (a helper bone that shares the twist)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Inverse kinematics (IK)

![A character reaching for a lever. Bad: Fixed animation: the hand grabs air. Good: IK: elbow and shoulder solve so the hand lands.](images/animation-and-characters/inverse-kinematics.png)

**Look at:** the hand and the red lever. On the right it lands exactly on the knob.

**What it is:** Working out how to bend a whole arm or leg so its end reaches a chosen point.

**When to use it:** Use it for hands on handles, feet on steps, and anything a character must touch.

**Typical value:**

- **Rule of thumb:** fade IK in over 0.1 to 0.2 seconds, and leave the arm slightly bent at full reach.

**Prompt phrase:**

```text
Use two-bone IK to put the left hand on the lantern's handle, with the elbow pointing down and a 0.15 second blend.
```

**Neighboring words:** *forward kinematics* (turning each joint by hand), *pole vector* (where the elbow or knee points), *end effector* (the part that must reach)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Foot IK

![A traveler standing on uneven stone steps. Bad: Flat pose: one foot floats, one sinks in. Good: Foot IK: each foot finds its own step.](images/animation-and-characters/foot-ik.png)

**Look at:** the circled feet. On the right both rest on a step.

**What it is:** Moving each foot onto the real ground and lowering the hips to match.

**When to use it:** Use it on stairs, slopes, and rocks. Turn it off in the air and during fast runs.

**Typical value:**

- **Rule of thumb:** limit the change to about 40 cm, and smooth the hips over 0.1 to 0.2 seconds.

**Prompt phrase:**

```text
Trace down from each foot, place it on the surface with matching angle, and lower the hips to the lower foot, at most 40 cm.
```

**Neighboring words:** *foot sliding* (feet that glide), *pelvis offset* (moving the hips), *foot lock* (keeping a foot in place while it stands)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Full-body IK

![Picking up a coin near the ground. Bad: Arm-only IK: the arm stretches like rubber. Good: Full-body IK: knees, hips, and spine help.](images/animation-and-characters/full-body-ik.png)

**Look at:** the arm. The left stretches it like rubber, the right bends the knees and back.

**What it is:** Reaching a point with the whole body, not only one arm.

**When to use it:** Use it for climbing, picking things up, and pushing.

**Typical value:**

- **Rule of thumb:** let hips and spine carry 30 to 60% of a long reach. Limit how far each joint may turn.

**Prompt phrase:**

```text
Use full-body IK for picking up the crate: hips lower, spine bends up to 40 degrees, and both hands stay on the handles.
```

**Neighboring words:** *solver* (the part that finds the pose), *joint limit* (how far a joint can turn), *balance* (keeping the weight above the feet)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Look-at

![A guard as a bird flies past. Bad: Head locked: the guard looks asleep. Good: Look-at: eyes lead, then the head follows.](images/animation-and-characters/look-at.gif)

**Look at:** the eyes and the head. On the right they follow the bird.

**What it is:** Turning a character's eyes, head, and chest toward something of interest.

**When to use it:** Use it for guards, shopkeepers, and any character near the player.

**Typical value:**

- **Rule of thumb:** eyes first, head after about 0.1 seconds, then the chest. Turn the head at most about 70°.

**Prompt phrase:**

```text
Characters look at the player within 6 m: eyes lead, the head follows 0.1 seconds later, up to 70 degrees, and they look away now and then.
```

**Neighboring words:** *aim offset* (poses for looking in many directions), *saccade* (a quick jump of the eyes), *point of interest* (what is worth looking at)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Motion matching

![Choosing the next animation for a sharp left turn. Bad: Plays the run clip: feet slide around the turn. Good: Searches clips: picks the closest path and pose.](images/animation-and-characters/motion-matching.png)

**Look at:** the marked clip. The left ignores the turn, the right picks the clip whose path fits best.

**What it is:** Picking the best matching moment from a large set of recordings, many times per second.

**When to use it:** Use it for realistic movement with lots of motion capture. Small games do well with blend spaces.

**Typical value:**

- **Sourced:** in Unreal Engine it is a search over recorded poses and can replace state machines or blend spaces ([Epic, Motion Matching](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine)).
- **Rule of thumb:** search about 10 times per second or more, comparing the planned path up to 1 second ahead and the feet.

**Prompt phrase:**

```text
Drive walking and running with motion matching: compare foot positions, hip speed, and the path 1 second ahead. Blend over 0.2 seconds.
```

**Neighboring words:** *trajectory* (where the character plans to go), *pose database* (all recorded poses), *motion capture* (recorded real movement)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Cross-fade

![A runner who stops. Bad: No blend: the pose snaps in one frame. Good: Cross-fade: run melts into idle in 0.25 s.](images/animation-and-characters/cross-fade.gif)

**Look at:** the moment the runner stops. The left jumps to a new pose in one frame.

**What it is:** Mixing out of one animation and into the next over a short time.

**When to use it:** Use it between nearly all animations. Skip it only for hits that should feel sudden.

**Typical value:**

- **Sourced:** Godot's animation nodes let you set the fade time ([Godot, Animation tree](https://docs.godotengine.org/en/stable/tutorials/animation/animation_tree.html)).
- **Rule of thumb:** 0.1 to 0.2 seconds for actions, 0.2 to 0.3 for walking changes. Match the feet first.

**Prompt phrase:**

```text
Cross-fade from run to idle over 0.2 seconds, with feet in step, and from idle to attack over 0.08 seconds.
```

**Neighboring words:** *blend time* (how long the mix lasts), *foot sync* (matching steps of both animations), *inertialization* (a cheaper mix that fades out the old motion)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Blend space

![The same character at rising speed. Bad: Two clips only: walk flips to run at 3 m/s. Good: Blend space: walk and run mix by speed.](images/animation-and-characters/blend-space.png)

**Look at:** the runner between 2 and 5 m per second. The left flips from walk to run, the right changes step by step.

**What it is:** A map that mixes animations by one or two values, such as speed and direction.

**When to use it:** Use it for walk to run, and for moving in eight directions while aiming.

**Typical value:**

- **Sourced:** Godot has 1D and 2D blend spaces. The 2D one mixes three animations ([Godot, Animation tree](https://docs.godotengine.org/en/stable/tutorials/animation/animation_tree.html)).
- **Rule of thumb:** place animations at the speeds they were made for, for example 0, 1.5, 3.5, and 6 m per second.

**Prompt phrase:**

```text
Build a 2D blend space from speed (0 to 6 m per second) and direction (-180 to 180 degrees), with synced feet.
```

**Neighboring words:** *stride length* (how long a step is), *strafe* (moving sideways), *play rate* (how fast an animation runs)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Animation state machine

![Code that decides which animation plays. Bad: Flags pile up: jumping while dead is possible. Good: One state at a time, with named transitions.](images/animation-and-characters/animation-state-machine.png)

**Look at:** the marked lines. The left mixes true and false flags, the right lists what may follow each state.

**What it is:** A chart of moves and rules for changing from one to another.

**When to use it:** Use it for clear states such as idle, jump, and swim. Group them when it passes about 10 states.

**Typical value:**

- **Sourced:** Godot's state machine starts with only a start and an end state ([Godot, Animation tree](https://docs.godotengine.org/en/stable/tutorials/animation/animation_tree.html)).
- **Rule of thumb:** put on-ground, in-air, and in-water in separate groups, with 3 to 6 states in each.

**Prompt phrase:**

```text
Make a state machine with three groups: ground, air, and water. Each has its own small set of states and one way in and out.
```

**Neighboring words:** *transition* (the change between states), *condition* (what allows it), *sub-state machine* (a chart inside a state)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Root motion

![A traveler walking past fence posts. Bad: Moved by code: feet skate on the ground. Good: Root motion: the step moves the body, feet stick.](images/animation-and-characters/root-motion.gif)

**Look at:** the feet and the ground. The left slides, on the right each foot stays where it lands.

**What it is:** Moving the character by the distance stored in the animation itself.

**When to use it:** Use it for attacks, dodges, climbing, and heavy characters. For quick controls, move by code and fit the animation.

**Typical value:**

- **Sourced:** Godot lets you choose one bone as the root motion track ([Godot, Animation tree](https://docs.godotengine.org/en/stable/tutorials/animation/animation_tree.html)).
- **Rule of thumb:** use code for running and jumping, and root motion for attacks and finishing moves.

**Prompt phrase:**

```text
Use root motion for the heavy attack, so the 1.2 m step forward matches the feet. Keep running driven by code.
```

**Neighboring words:** *in-place animation* (moves without going anywhere), *foot sliding* (feet that don't match the speed), *root bone* (the top bone of the skeleton)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Motion warping

![One vault animation, a taller wall. Bad: Played as recorded: the hand misses the edge. Good: Motion warping: the path bends to hit the edge.](images/animation-and-characters/motion-warping.png)

**Look at:** the hands and the circled edge. On the right the path is raised to meet it.

**What it is:** Stretching or turning an animation slightly, so it ends exactly at a target.

**When to use it:** Use it for climbing, vaulting, and finishing moves with varying distance.

**Typical value:**

- **Rule of thumb:** change the distance by at most 20 to 30%. Beyond that, pick another animation.

**Prompt phrase:**

```text
Warp the climb animation so the hands meet the real ledge height, for ledges from 1.8 to 2.4 m. Warp only during the jump.
```

**Neighboring words:** *warp window* (the part of the animation that may change), *alignment point* (where it must end), *vault* (jumping over something with your hands)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Procedural animation

![A robot spider crossing rubble. Bad: Baked walk: legs pass through the rocks. Good: Procedural: each foot steps onto real ground.](images/animation-and-characters/procedural-animation.gif)

**Look at:** the feet. The left ones cut through rock, on the right each one lands on it.

**What it is:** Movement made by rules while the game runs, not by a recorded animation.

**When to use it:** Use it for spiders, robots, tails, and creatures of changing size.

**Typical value:**

- **Rule of thumb:** move a foot when it is more than half a step from its rest point, over 0.1 to 0.2 seconds, with only half the legs in the air at once.

**Prompt phrase:**

```text
Animate the spider by rule: a leg steps when its foot is 40 cm from its rest point, in 0.12 seconds, with two alternating groups of legs.
```

**Neighboring words:** *gait* (the order of the steps), *spring* (soft follow movement), *rest point* (where a foot would like to be)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Additive animation

![A runner hit in the shoulder. Bad: Full hit clip: the run stops for half a second. Good: Additive: the flinch is added onto the run.](images/animation-and-characters/additive-animation.png)

**Look at:** the legs at 0.1 seconds. On the right they keep running while the upper body flinches.

**What it is:** A small movement added on top of whatever is already playing.

**When to use it:** Use it for breathing, recoil, leaning, and hit reactions.

**Typical value:**

- **Rule of thumb:** play breathing at 20 to 50% strength and raise it when the character is tired.

**Prompt phrase:**

```text
Add a breathing layer to all standing poses at 30%, rising to 80% after a sprint, and an additive recoil of 0.1 seconds per shot.
```

**Neighboring words:** *reference pose* (the pose the difference is measured from), *layer* (one level of animation), *lean* (tilting into a turn)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Layered blending

![Reloading a crossbow while running. Bad: Whole-body clip: the legs stop to reload. Good: Split at the spine: legs run, arms reload.](images/animation-and-characters/layered-blending.png)

**Look at:** the legs. On the right they run while the arms reload the bow.

**What it is:** Playing different animations on different parts of the body.

**When to use it:** Use it to reload, wave, or throw while running.

**Typical value:**

- **Sourced:** Godot can filter which tracks are blended ([Godot, Animation tree](https://docs.godotengine.org/en/stable/tutorials/animation/animation_tree.html)).
- **Rule of thumb:** start at the lower spine and spread the change over 2 or 3 bones, so the waist doesn't snap.

**Prompt phrase:**

```text
Play the throw on the upper body from the second spine bone, blended over 3 bones, while the legs keep running.
```

**Neighboring words:** *bone mask* (which bones are used), *upper-body layer* (arms and chest only), *per-bone blend* (a different strength for each bone)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Ragdoll

![A stunt dummy knocked off a crate. Bad: Death clip: falls stiff and ends in midair. Good: Ragdoll: joints go limp and find the ground.](images/animation-and-characters/ragdoll.gif)

**Look at:** how the dummy ends up. The left stops stiff in midair, the right folds on the ground.

**What it is:** Letting physics move a character's body parts, joined at the joints.

**When to use it:** Use it for defeats, falls, and explosions.

**Typical value:**

- **Sourced:** Godot makes one from physical bones, joints, and collision shapes ([Godot, Ragdoll system](https://docs.godotengine.org/en/stable/tutorials/physics/ragdoll_system.html)).
- **Rule of thumb:** use 11 to 15 body parts with joint limits, and turn it off when it has been still for 1 to 2 seconds.

**Prompt phrase:**

```text
On defeat, switch to a 13-part ragdoll with joint limits. It starts with the body's current speed, plus the push of the last hit.
```

**Neighboring words:** *joint limit* (how far a joint may turn), *physical bone* (a body part with weight), *impulse* (a sudden push)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Physical animation

![A guard hit by three thrown sacks. Bad: Animation only: the sacks have no effect. Good: Physical: joints give way, then pull back.](images/animation-and-characters/physical-animation.gif)

**Look at:** the upper body when a sack hits. On the right it gives way, then straightens up.

**What it is:** Physics that tries to follow an animation, so the body can be pushed and still recover.

**When to use it:** Use it for hit reactions, balance, and carrying heavy things.

**Typical value:**

- **Rule of thumb:** use full muscle strength in the legs, 30 to 60% in the hit area, and recover within 0.3 to 0.6 seconds.

**Prompt phrase:**

```text
On hit, blend the struck arm and chest to 40% physics for 0.1 seconds, then return to the animation over 0.4 seconds.
```

**Neighboring words:** *motor* (a joint that pushes toward a pose), *active ragdoll* (a body that moves only by physics), *stiffness* (how hard it follows)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Cloth simulation

![A running hero in a long cape. Bad: Rigid cape: a board glued to the back. Good: Simulated: the cape trails, lifts, and folds.](images/animation-and-characters/cloth-simulation.gif)

**Look at:** the cape. On the right it swings, folds, and falls behind the movement.

**What it is:** Calculating cloth as many small points joined by threads.

**When to use it:** Use it for capes, flags, and skirts. For small parts use spring bones.

**Typical value:**

- **Sourced:** Godot suggests more than 5 steps of simulation precision ([Godot, Soft body](https://docs.godotengine.org/en/stable/tutorials/physics/soft_body.html)).
- **Rule of thumb:** use 200 to 1,000 points per cape, pinned at the shoulders, with a few capsules for the body.

**Prompt phrase:**

```text
Simulate the cape with 400 points pinned at the shoulders, colliding with body capsules, with light wind and enough damping to settle in 1 second.
```

**Neighboring words:** *pinning* (holding points in place), *stiffness* (how little it stretches), *self-collision* (cloth that doesn't pass through itself)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Strand hair

![A long side-parted haircut. Bad: Solid mesh: hair like a plastic helmet. Good: Strands: 2,600 hairs, stray ends, soft shine.](images/animation-and-characters/strand-hair.png)

**Look at:** the edge of the hair. The right has single hairs that catch the light.

**What it is:** Hair made of thousands of thin curves instead of flat cards with a hair picture.

**When to use it:** Use it for main characters seen up close. Use cards for crowds and weak hardware.

**Typical value:**

- **Sourced:** Unity has a line renderer made for hair and fur ([Unity HDRP, High quality line rendering](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/high-quality-line-rendering.md)).
- **Rule of thumb:** use 50,000 to 100,000 strands, simulate only 1 to 5% of them, and let the rest follow.

**Prompt phrase:**

```text
Use 60,000 hair strands for the hero, simulate 1,500 guide hairs, and switch to hair cards beyond 5 m.
```

**Neighboring words:** *guide hair* (a simulated hair that others follow), *hair card* (a flat strip with a hair picture), *groom* (the finished hairstyle)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Blend shapes

![A smile built from blend shapes. Bad: Only the mouth moves: a smile that feels false. Good: Cheeks, lids, and brows join in: a real smile.](images/animation-and-characters/blend-shapes.png)

**Look at:** the eyes and cheeks. On the right they smile too.

**What it is:** Saved versions of a face that are mixed to make expressions.

**When to use it:** Use them for faces and lips, and to fix elbows and shoulders.

**Typical value:**

- **Rule of thumb:** use about 50 shapes for a full face. Move the eyes, brows, and cheeks along with the mouth.

**Prompt phrase:**

```text
Build the face from about 50 blend shapes. A smile raises the cheeks and narrows the eyes, and brows move 0.1 seconds before the mouth.
```

**Neighboring words:** *morph target* (another name), *FACS* (a list of face muscle movements), *viseme* (the mouth shape of a sound), *facial animation* (all movement of a face)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Eye shading

![A close-up of an eye. Bad: Flat texture: a painted ball, no life. Good: Wet highlight, lid shadow, dark rim, depth.](images/animation-and-characters/eye-shading.png)

**Look at:** the iris and the highlight. The right has depth, a wet shine, and a dark ring.

**What it is:** Drawing an eye with a clear bulging front, a deeper iris, and wet edges.

**When to use it:** Use it for any face close to the camera. Eyes without a highlight look dead.

**Typical value:**

- **Sourced:** Unity's eye material has settings for the iris, the cornea, and the dark limbal ring ([Unity HDRP, Eye material](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/eye-material-inspector-reference.md)).
- **Rule of thumb:** always keep one clear highlight, darken the top of the eyeball under the lid, and never make the white pure white.

**Prompt phrase:**

```text
Shade eyes with a refracting cornea, an iris 2 to 3 mm deeper, a soft limbal ring, lid shadow, and one sharp highlight.
```

**Neighboring words:** *cornea* (the clear front), *limbal ring* (the dark ring around the iris), *sclera* (the white part)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Spring bones

![A runner with a ponytail and a pouch. Bad: Ponytail and pouch fixed: a toy figure. Good: Spring bones: they swing late and settle.](images/animation-and-characters/spring-bones.gif)

**Look at:** the ponytail and the pouch. On the right they swing a moment later.

**What it is:** Extra bones that lag behind and swing back, for a cheap soft movement.

**When to use it:** Use them for ponytails, ears, bags, and earrings.

**Typical value:**

- **Rule of thumb:** choose a stiffness that settles in 0.3 to 0.8 seconds, and add one sphere so hair doesn't enter the head.

**Prompt phrase:**

```text
Put spring bones on the ponytail and scarf: they settle in 0.5 seconds, collide with a head and chest sphere, and react to wind.
```

**Neighboring words:** *secondary motion* (movement caused by the main one), *damping* (how fast it calms down), *jiggle bone* (another name)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Animation retargeting

![One sitting clip on a tall and a short character. Bad: Copied angles: the dwarf hovers over the bench. Good: Retargeted: hips and hands fit each body.](images/animation-and-characters/animation-retargeting.png)

**Look at:** the dwarf. The left floats above the bench.

**What it is:** Using an animation on a character with different proportions.

**When to use it:** Use it to share moves between characters. Check hands and feet after each transfer.

**Typical value:**

- **Rule of thumb:** scale the hips' path by leg length, then fix hands and feet with IK.

**Prompt phrase:**

```text
Retarget the human run to the dwarf: scale hip movement by leg length and pin the feet and hands with IK, so nothing slides.
```

**Neighboring words:** *skeleton mapping* (matching bones by name), *proportions* (relative body sizes), *IK goal* (where a hand or foot must be)

<sub>[Example source](examples/animation_and_characters.py)</sub>

## Control rig

![Posing a character for a throw. Bad: Raw skeleton: rotate 11 joints one by one. Good: Control rig: drag 5 handles, the rest follows.](images/animation-and-characters/control-rig.png)

**Look at:** the handles. On the right 5 of them replace 11 joints.

**What it is:** A set of handles that lets an animator move many bones at once.

**When to use it:** Use it to animate by hand, or to fix motion capture inside the engine.

**Typical value:**

- **Rule of thumb:** use 20 to 40 controls for a body, with left and right in different colors.

**Prompt phrase:**

```text
Build a control rig with IK hands and feet, a hip control, 3 spine controls, and foot roll. Left is blue and right is red.
```

**Neighboring words:** *controller* (one handle), *foot roll* (rolling from heel to toe), *space switching* (choosing what a hand follows)

<sub>[Example source](examples/animation_and_characters.py)</sub>
