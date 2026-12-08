# Free Motion Reel Template (9:16)

Clean motion-graphics reels without After Effects. You change one file (`src/reel.json`), the template handles layout, colours, fonts and animation. Works with any AI coding agent (Google Antigravity, Claude Code, Cursor) or by hand. Ready prompts: `PROMPTS.md`.

Built with [Remotion](https://www.remotion.dev) (free for individuals and teams of up to 3 people; check its license for bigger companies).

## Setup (one time)

1. Install [Node.js](https://nodejs.org) 22 or newer.
2. Open this folder in your editor or AI agent.
3. Run `npm install`.

## Make a reel

1. Edit `src/reel.json` (or ask your AI agent to, see `PROMPTS.md`).
2. Preview: `npm run preview` (opens a browser timeline).
3. Render: `npm run render` → `out/reel.mp4` (1080×1920, 30 fps).

## Scene types

Write `*word*` in any text to put the highlighter on that word.

| type | What it shows | Fields |
|---|---|---|
| `giant` | Huge words sliding in, last line stays centred | `lines` (2–3 short lines) |
| `price` | An invoice card, then a stamp slams on it | `title`, `items` [{label, value}], `total`, `stamp` |
| `versus` | Weak option gets ✕, good option lifts with ✓ | `left` {title, points}, `right` {title, points} |
| `steps` | Cards stack in and tick one by one | `title`, `steps` (3–6) |
| `counter` | A big number rolls up | `value`, `prefix`, `suffix`, `label` |
| `cta` | Keyword types into a comment box, a DM arrives | `keyword`, `dm` |

Every scene also takes `duration` (seconds) and an optional `caption` (small text at the bottom).

## Make it yours

- Colours and fonts: `src/theme.ts` (five colours, two fonts).
- Music: put an mp3 in `public/` and set `"music": "your-file.mp3"` in `reel.json`. Use music you have the rights to.
- New scene types: add a component in `src/scenes.tsx` and register it in `SCENES`.

## Tips

- One idea per scene, 2–4 seconds each. 15–40 seconds total works best for reels.
- Keep the bottom 300 px free; Instagram puts its buttons there.
- If your AI agent's result looks off, tell it exactly what is wrong ("text overlaps on scene 2, make the lines shorter").

License: MIT. Free to use for your own and client reels.
