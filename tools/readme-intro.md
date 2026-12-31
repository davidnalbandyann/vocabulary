# Vocabulary

Precise terms that senior practitioners use, so a prompt can say "ease-out, 300 ms, 50 ms stagger" instead of "make it pop".

## How to use it

1. Open the area that matches what feels wrong.
2. Scan the bad and good pairs until you recognize your problem.
3. Copy the prompt phrase and change the specifics to match your work.

Each value is marked **Sourced**, with a link, or **Rule of thumb**, which means common practice with no single authority behind it.

## Index

{{INDEX}}
## Rebuilding the images

Still pairs are HTML files and motion pairs are [Remotion](https://www.remotion.dev) scenes. Both draw one piece of content twice, so the term is the only thing that can differ.

```bash
npm install
```

```bash
npm run render:stills -- typography
```

```bash
npm run render:motion -- easing
```

You need Chrome and `ffmpeg`. Set `BROWSER_PATH` if Chrome isn't found. Remotion is free for individuals and small teams; check its license before using it at a larger company.
