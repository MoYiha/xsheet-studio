---
name: film-review-board
description: Talk with the user about a film or a game on one local HTML page instead of long chat messages. Shows every scene with its storyboard, prompt, video and final cut (for a game: plan, visuals, build, final), lets the user approve a step or drop a note on the exact picture, second or sentence, and lets the agent read that back. Use when making a film, short, animation, ad or game with a user who reviews, when they ask to see the storyboard, prompts or clips, or when they say they left notes. Triggers - 做遊戲, 遊戲計畫, 審片, 分鏡表, 註記, 給我看, 開 html, 審核, review board, storyboard page, leave notes, approve.
---

# Film review board

The user reviews, you make. Pictures, prompts and clips are hard to discuss in chat, so put them on one page
and let the user point at things. Python 3.9+ is enough; nothing to install.

```bash
# inside xsheet-studio. In any other project: python .claude/skills/film-review-board/scripts/board.py ...
python -m xsheet board new    my-film          # add --game for a game: steps plan, visual, build, final
python -m xsheet board serve  my-film          # http://127.0.0.1:8770/ ; run it in the background and leave it running
python -m xsheet board check  my-film          # missing files, wrong step names
python -m xsheet board status my-film          # what the user said: open notes, new approvals, what still waits
python -m xsheet board reply  my-film 3 "Hair is dark now"    # answer note 3 and mark it done
```

`serve` takes `--port` when 8770 is in use, and `--no-browser` when you start it again. `status` takes `--json`; positions in a
note run from 0 to 1, from the top left corner of the picture.

## The loop

1. Write or change `board.json` and the files it points to. Run `check`.
2. Set the step you want looked at to `review`. Tell the user in one or two sentences what is new and give the
   link to that scene: `http://127.0.0.1:8770/#<scene id>`.
3. When the user says they are done (or before you start anything new), run `status`.
4. Do every open note. Each one names the scene, step, file, second and area. `reply` to each with what you did.
5. When `APPROVED` lists a step, write `"ok"` for it in `board.json`. Then start the next step.

An approval belongs to exactly what the user saw. Change that picture, clip or text and the step waits for review
again by itself, even after you wrote `"ok"`. So never carry an old approval over to a new version.

**A tick on the board is about quality. It is not permission to spend.** Before anything that costs credits or
money, or that publishes, ask in chat with the amount, and wait for the answer.

## board.json

```json
{
  "title": {"en": "Night bus", "zh-TW": "夜班公車", "zh-CN": "夜班公交"},
  "lang": "en",
  "scenes": [{
    "id": "s01", "title": {"en": "The last stop", "zh-TW": "最後一站"}, "sec": 12, "thumb": "media/s01.jpg",
    "steps": {"storyboard": "ok", "prompt": "review", "video": "todo"},
    "blocks": [
      {"type": "text",   "step": "storyboard", "text": "She wakes up. The bus is empty."},
      {"type": "images", "step": "prompt", "items": [{"src": "media/anna.jpg", "caption": "Anna"}]},
      {"type": "prompt", "step": "prompt", "file": "prompts/s01.txt", "open": true},
      {"type": "video",  "step": "video", "src": "media/s01.mp4", "title": "Take 2"}
    ]
  }]
}
```

- Steps: `storyboard`, `prompt`, `video`, `final`. Change them with a top-level `"steps": [...]`, and name new ones in
  `"stepNames": {"music": {"en": "Music", "zh-TW": "音樂"}}`.
- States: `todo`, `work` (you are on it), `review` (the user's turn), `ok`.
- Blocks: `text` (`text`, `**bold**` works), `images` (`items` with `src` and `caption`), `video` and `audio` (`src`), `prompt` (`file` or
  `text`; `"open": true` shows it unfolded), `table` (`rows`, first row is the head), `link` (`href` with http, `text`). Any block can have a `title`.
  A block with `step` shows only on that tab. A block without it shows on all.
- Any text can be one string or `{"en", "zh-TW", "zh-CN"}`. The buttons of the page are already in all three.
- `"groups": [{"title": "Act 1", "scenes": ["s01", "s02"]}]` puts headings in the list on the left.
- Things for the whole film (style picture, character sheets, places) go in a first scene of their own, for example `"id": "look"`.
- Paths are relative to the folder of `board.json`. Files outside it are never served.
- `board.state.json` holds the notes and approvals. The page writes it. Never edit or delete it.

## A board for a game

Same page, same loop, other steps: `plan` (rules in a short table), `visual` (pictures of the real screen, start screen and controls included),
`build` (screenshots of the running game and how to open it), `final`. Example: `examples/review-board-game`.

- One entry per thing the player meets: core loop, each level, title screen, controls, sound.
- Agree on the plan and the pictures before writing code. The approved pictures are then the target of the build.
- Put new screenshots on the board after every round, taken from the running game, never mock-ups.
- The page cannot run the game. Give the user the address or the file to open, next to the screenshots.

## What makes a board easy to review

- **Scenes come first.** One entry per scene, in film order, each with a `thumb`. No "what is new" section: the amber
  eye already shows where to look.
- **Update the scene itself.** A new clip replaces the old one in its own scene. If the old clip is still there, the user will
  watch the old one.
- **Show, then say.** Picture or clip first, at most two short sentences. No history of what you tried.
- **The full prompt sits next to its reference pictures**, so the user can see whether they match before you send it.
- **Pictures open large on a click**, so save them at full size. The page scales them down.
- **Watch every clip before you put it up**: a contact sheet for the pictures, speech-to-text for the lines. Say what is still wrong.
- **Never say a clip is on the page without checking.** Run `check`, then look at the page.
