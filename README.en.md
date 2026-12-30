# NoteBridge

**Look at the work on one web page, leave notes on it, and your AI agent wakes up and fixes them.**
For films and for games. One button does most of it: Note.

[中文說明](README.md)

![NoteBridge: a note on a picture wakes the AI agent](docs/notebridge-cover.jpg)

## The problem it solves

Making a film or a game with an AI agent usually means jumping between VS Code, a terminal, folders and a video player, and describing things in words: "the left hand in the third picture".

NoteBridge puts all of it on one page:

| The usual way | With NoteBridge |
|---|---|
| Pictures, prompts and clips in different folders | Pictures, prompt, clip and final cut of each scene on one page |
| Describe in words what is wrong | Click on it, or drag a box on a picture or video |
| Ten changes, ten messages | Write all notes, and the agent does them in one go |
| Go back to the terminal and type before anything happens | Press "Finish notes" and the agent wakes up by itself |
| Forget which version was approved | "Approve" is recorded, and ends by itself when the content changes |

Keep one terminal or VS Code window open for the agent to work in. You look and decide.

## How it works

![A box around the jacket, with a note about what to change](docs/notebridge-note.en.jpg)

1. **The agent puts its work on the page** and starts listening. The top bar says "Agent is listening".
2. **You press Note**, click a picture, video or sentence, and write what should change. Press "Approve" where it is fine.
3. **You press Finish notes.** The agent wakes up in about a second and reads the scene, file, second and marked area of every note.
4. **The agent answers each note**, the page offers the new version, and you look again.

While it waits, a small program watches a local file. Waiting costs no tokens.

![After Finish notes the page says the agent is reading](docs/notebridge-sent.en.jpg)

## Pick a download

| Package | For | Only this one |
|---|---|---|
| **NoteBridge for films** | Shorts, animation, vlogs, ads, tutorials. Steps: storyboard → prompt → video → final | [ZIP](https://github.com/lovemage/xsheet-studio/releases/latest/download/notebridge-film.zip) |
| **NoteBridge for games** | Browser games, mini games, prototypes. Steps: plan → visuals → build → final | [ZIP](https://github.com/lovemage/xsheet-studio/releases/latest/download/notebridge-game.zip) |
| **Cel animation editor** | Directable animation from AI stills | [ZIP](https://github.com/lovemage/xsheet-studio/releases/latest/download/cel-editor.zip) |
| **All in one** | All three | [ZIP](https://github.com/lovemage/xsheet-studio/releases/latest/download/all-in-one.zip) |

Both NoteBridge packages need only Python 3.9+ and nothing to install. The page is the same; the steps and the instructions for the agent differ.

### With git clone

Run the line you need inside your own project folder:

```bash
# films
git clone -b notebridge-film --single-branch --depth 1 https://github.com/lovemage/xsheet-studio.git .claude/skills/notebridge-film

# games
git clone -b notebridge-game --single-branch --depth 1 https://github.com/lovemage/xsheet-studio.git .claude/skills/notebridge-game

# cel animation editor
git clone -b cel-editor --single-branch --depth 1 https://github.com/lovemage/xsheet-studio.git xsheet-cel-editor

# all in one
git clone --depth 1 https://github.com/lovemage/xsheet-studio.git
```

## Start in three minutes

**1. Give the skill to your agent**

- Claude Code: put it in `.claude/skills/` (the commands above already do) and it is found automatically.
- Codex, Cursor, Antigravity and others: ask the agent to read `SKILL.md` in that folder first.

**2. Tell the agent**

> Film: "Use notebridge-film to make a 60-second short about ___. Put every step on the page for my notes, and go on only after I approve. Ask me before anything that costs money."

> Game: "Use notebridge-game to make a small game: ___. Plan first, then the screens. Write code only after I approve them."

**3. Look, leave notes, press Finish notes**

To see the page first, open the example:

```bash
python .claude/skills/notebridge-film/scripts/board.py serve .claude/skills/notebridge-film/example
```

In the all-in-one package: `python -m xsheet board serve examples/notebridge-film` (or `examples/notebridge-game`).

## How an agent connects

Everything is in the [film SKILL.md](.claude/skills/notebridge-film/SKILL.md) and the [game SKILL.md](.claude/skills/notebridge-game/SKILL.md). The heart of it is one command:

```bash
python board.py wait my-board     # sleeps until you press Finish notes, then prints everything you said
```

| Your agent | How |
|---|---|
| runs commands in the background and is woken when they end (e.g. Claude Code) | Runs `wait` in the background. Finish notes wakes it. |
| runs commands only in the foreground | Runs `wait --timeout 540`, and again if nothing came. |
| neither | Say "notes are done" in the chat; it runs `status`. |

- You can leave notes while the agent is busy. It reads them the next time it waits.
- If no agent is listening, the page says so and asks you to tell it in the chat.
- Approvals without notes reach the agent too, 45 seconds after the last one.

What the agent reads:

```text
NOTE 1 [A2 s02 prompt media/base.jpg area x0.34 y0.55 w0.34 h0.42] Make the jacket dark blue
APPROVED s01/storyboard
WAITING  s01/video, s02/prompt
```

## Features

- **Short codes**: every scene has one, A1, A2, B1. Say "change B1" and the agent knows.
- **Progress at a glance**: an amber eye waits for you, a green tick is approved.
- **Large pictures**: click to enlarge, step left and right, click again for full size.
- **Changed means look again**: an approval ends when the file or the words change.
- **Three languages**: English, Traditional Chinese, Simplified Chinese.
- **Only on your computer**: the page opens on `127.0.0.1` and uploads nothing.

![The game version: plan, visuals, build, final](docs/notebridge-game.en.jpg)

## The cel animation editor

This repository also holds **XSheet Studio**: cel animation made from AI stills that you can direct in detail. Characters, light, weather, movement and lip-sync are all adjustable, with no video to generate again.

![Cel animation editor](docs/editor.jpg)

```bash
pip install -r requirements.txt
python -m xsheet serve examples/milk-tea
```

Full guide: [docs/cel-editor.en.md](docs/cel-editor.en.md)

## License

Code: MIT License (see [LICENSE](LICENSE)). Licences of the example assets are in the [editor guide](docs/cel-editor.en.md#license).
