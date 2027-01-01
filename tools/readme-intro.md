# Vocabulary

Precise terms that senior practitioners use, so a prompt can say "ease-out, 300 ms, 50 ms stagger" instead of "make it pop".

## How to use it

1. Open the area that matches what feels wrong.
2. Scan the bad and good pairs until you recognize your problem.
3. Copy the prompt phrase and change the specifics to match your work.

Each value is marked **Sourced**, with a link, or **Rule of thumb**, which means common practice with no single authority behind it.

## Index

{{INDEX}}
## Use it with Claude

This repo includes a small skill, so Claude opens the right file when you ask for this kind of work. Clone the repo to `~/vocabulary`, then install the skill:

```bash
mkdir -p ~/.claude/skills && cp -r ~/vocabulary/tools/skill/vocabulary ~/.claude/skills/
```

## Rebuilding the images

Design and motion design use Node. Game dev and 3D use Python, with Blender for the scenes (see below).

Still pairs are HTML files and motion pairs are [Remotion](https://www.remotion.dev) scenes. Both draw one piece of content twice, so the term is the only thing that can differ.

```bash
npm install
```

Most examples live in `.pairs` files, one per area. This command renders the changed ones and rewrites the area's text:

```bash
node tools/pairs.cjs video-content/lighting
```

The first examples of design and motion design have a file each:

```bash
npm run render:stills -- typography
```

```bash
npm run render:motion -- easing
```

Motion websites works the same way. Its terms come from techniques seen on [MotionSites](https://motionsites.ai), and each one links to designs there that use it. The examples are our own: no picture, film, or prompt was copied. Their 3D scenes come from `motion-websites/examples/assets.py`, which runs in Blender.

You need Chrome and `ffmpeg`. Set `BROWSER_PATH` if Chrome isn't found. Remotion is free for individuals and small teams; check its license before using it at a larger company.

Game dev and 3D pictures are made with real algorithms in Python, and with 3D scenes rendered in Blender. The first run takes a while because it renders every scene.

```bash
uv venv --python 3.13 .venv && uv pip install --python .venv/bin/python -r tools/game/requirements.txt
```

```bash
.venv/bin/python tools/render-game.py hit-stop
```
