# h-link

**Review your AI agent's work on one web page, leave notes on it, and the agent wakes up to make the changes.**
For films and games. One button handles most of the review: Note.

[中文說明](README.md)

![h-link: a note on an image wakes the AI agent](docs/h-link-cover.jpg)

## h-link or XSheet Studio: which one do you need?

This repository contains two tools. Each works on its own:

- **h-link** is a review page. The AI agent posts its work there, you leave notes on it, and the agent reads them and makes the changes.
- **XSheet Studio** is an animation editor. You bring AI stills, adjust the characters, lighting, movement, and lip-sync yourself or have an agent do it, and export an MP4.

| | h-link | XSheet Studio |
|---|---|---|
| Who makes the changes | The AI agent, based on your notes | You, directly in the editor, or an agent on your behalf |
| What it handles | Images, prompts, videos, and game screens made with any tool | Cel animation built from still images |
| What you get | Work approved scene by scene, with a record of it | An MP4 animation |
| What you need | Python 3.9 or later | Python 3.9 or later, ffmpeg, and the packages in `requirements.txt` |

**When to use which**

| Your situation | Use |
|---|---|
| An agent is making a film, and you want to review the storyboard, prompts, and clips scene by scene | h-link for films |
| An agent is making a game, and you want to compare visual drafts with the actual game | h-link for games |
| You have stills of characters and backgrounds and want them to move and talk | XSheet Studio |
| You want to change the weather, movement, or dialogue without regenerating the video | XSheet Studio |
| You are animating in XSheet Studio and also want to review scene by scene | Both: make it in XSheet Studio, then put the exported video on h-link for notes |

![h-link for games in use: actual game screens next to a visual draft, with a UI note being written on level 1](docs/h-link-board.jpg)

*h-link for games in use (Traditional Chinese interface). Green "Game" labels mark actual game screens, the yellow label marks a visual draft, and a note is being written in the middle.*

## Start with one sentence

Once the [download](#pick-a-download) is in place, tell your AI agent:

| You want to make | Say this |
|---|---|
| A film | "Use h-link to make this film for me. It is about ___." |
| A game | "Use h-link to make this game for me. You play by ___." |
| A 2D animation | "Use XSheet to make this 2D animation for me. It is about ___." |

Fill in the blank with your idea, and the agent asks for whatever is missing. If it does not recognize h-link, ask it to read `SKILL.md` in the h-link folder first. If it does not recognize XSheet, ask it to read `AGENTS.md` in the XSheet Studio folder first.

## The problem it solves

Making a film or game with an AI agent usually means jumping between VS Code, a terminal, folders, and a video player, and describing visual issues in words: "the left hand in the third image."

h-link puts everything on one page:

| The usual way | With h-link |
|---|---|
| Images, prompts, and clips in separate folders | Each scene's images, prompt, clip, and final cut on one page |
| Describe what is wrong in words | Click the item, or drag a box on an image or video |
| Ten changes, ten messages | Leave all your notes, and the agent handles them in one go |
| Switch back to the terminal and type before anything happens | Click "Finish notes" and the agent wakes up on its own |
| Lose track of which version was approved | Approvals are recorded and clear automatically when the content changes |

Keep one terminal or VS Code window open for the agent to work in. You review and decide.

## How it works

![A box around the jacket, with a note about what to change](docs/h-link-note.en.jpg)

1. **The agent posts its work to the page** and starts listening. The top bar says "Agent is listening".
2. **You click Note**, select an image, video, or sentence, and write what should change. Click "Approve" when it looks good.
3. **You click Finish notes.** The agent wakes up in about a second and reads the scene, file, timestamp, and marked area for every note.
4. **The agent responds to each note**, the page shows "New version", and you review again.

While the agent waits, a small program watches a local file. Waiting costs no tokens. An agent that can only wait in the foreground uses a few tokens each time it has to start waiting again.

![After clicking Finish notes, the page shows that the agent is reading](docs/h-link-sent.en.jpg)

## Pick a download

| Package | Best for | Download |
|---|---|---|
| **h-link for films** | Shorts, animation, vlogs, ads, and tutorials. Steps: storyboard → prompt → video → final | [ZIP](https://github.com/lovemage/xsheet-studio/releases/latest/download/h-link-film.zip) |
| **h-link for games** | Browser games, mini-games, and prototypes. Steps: plan → visuals → build → final | [ZIP](https://github.com/lovemage/xsheet-studio/releases/latest/download/h-link-game.zip) |
| **Cel animation editor (XSheet Studio)** | Directable animation from AI stills | [ZIP](https://github.com/lovemage/xsheet-studio/releases/latest/download/cel-editor.zip) |
| **All-in-one** | All three | [ZIP](https://github.com/lovemage/xsheet-studio/releases/latest/download/all-in-one.zip) |

Both h-link packages need only Python 3.9+, with no extra packages to install. The page is the same; only the steps and the agent instructions differ.

### With git clone

Run the film or game command inside your project folder. The cel animation editor and the all-in-one package are projects of their own, so clone them wherever you want to keep them. You only need one line:

```bash
# films
git clone -b h-link-film --single-branch --depth 1 https://github.com/lovemage/xsheet-studio.git .claude/skills/h-link-film

# games
git clone -b h-link-game --single-branch --depth 1 https://github.com/lovemage/xsheet-studio.git .claude/skills/h-link-game

# cel animation editor
git clone -b cel-editor --single-branch --depth 1 https://github.com/lovemage/xsheet-studio.git xsheet-cel-editor

# all in one
git clone --depth 1 https://github.com/lovemage/xsheet-studio.git
```

## Start in three minutes

**1. Give the skill to your agent**

- Claude Code: put the film or game package in your project's `.claude/skills/` folder (the commands above already do this), and Claude Code finds it automatically. If you downloaded a ZIP, it unpacks to a folder named `h-link-film` or `h-link-game`. Put that whole folder there.
- All-in-one package: the skills are already in `xsheet-studio/.claude/skills/`, so open your agent in the `xsheet-studio` folder (the ZIP unpacks to `all-in-one`).
- Codex, Cursor, Antigravity, and other agents: ask the agent to read `SKILL.md` in the h-link folder first.

**2. Tell the agent what to make**

One short sentence is enough. To settle reviews and costs up front, say it like this:

> Film: "Use h-link-film to make a 60-second short about ___. Post every step to the page for my notes, and move on only after I approve. Ask me before doing anything that costs money."

> Game: "Use h-link-game to make a small game: ___. Plan first, then design the screens. Write code only after I approve them."

> 2D animation: "Use XSheet to make a 30-second 2D animation: ___. Tell me first which pictures and voices you need. Open the editor to show me the result, and export the MP4 after I approve. Ask me before doing anything that costs money."

**3. Review, leave notes, and click Finish notes**

With h-link, the agent starts the page and gives you the link. To preview it first, run the example yourself, and your browser opens by itself:

```bash
python .claude/skills/h-link-film/scripts/board.py serve .claude/skills/h-link-film/example
```

In the all-in-one package: `python -m xsheet board serve examples/h-link-film` (or `examples/h-link-game`).

## How an agent connects

Everything is in the [film SKILL.md](.claude/skills/h-link-film/SKILL.md) and [game SKILL.md](.claude/skills/h-link-game/SKILL.md). The core of it is one command, where `my-board` is the folder that holds this piece of work:

```bash
python board.py wait my-board     # sleeps until you press Finish notes, then prints everything you said
```

| Your agent | How it connects |
|---|---|
| Runs commands in the background and wakes when they finish (e.g., Claude Code) | Runs `wait` in the background; clicking "Finish notes" wakes it. |
| Runs commands only in the foreground | Runs `wait --timeout 540`, and repeats if nothing arrives. |
| Neither | Say "notes are done" in chat, and it runs `status`. |

- You can leave notes while the agent is busy. It reads them the next time it waits.
- If no agent is listening, the page lets you know and asks you to tell the agent in chat.
- Approvals without notes reach the agent too, 45 seconds after the last approval.

What the agent reads:

```text
NOTE 1 [A2 s02 prompt media/base.jpg area x0.34 y0.55 w0.34 h0.42] Make the jacket dark blue
APPROVED s01/storyboard
WAITING  s01/video, s02/prompt
```

## Features

- **Short codes**: every scene has one, such as A1, A2, or B1. Say "change B1" and the agent knows which one you mean.
- **Progress at a glance**: an amber eye marks items waiting for your review, and a green checkmark marks approved items.
- **Large images**: click to enlarge, step left and right, and click again for full size.
- **Changes reset approval**: an approval clears when the file or text changes.
- **Three languages**: English, Traditional Chinese, and Simplified Chinese.
- **The page stays on your computer**: it runs on `127.0.0.1` and uploads nothing itself. Your AI agent still handles any notes and images it reads through its own service.

![The game version: plan, visuals, build, final](docs/h-link-game.en.jpg)

## The cel animation editor

This repository also includes **XSheet Studio**, an editor for cel animation made from AI stills that you can direct in detail. Characters, lighting, weather, movement, and lip-sync are all adjustable without regenerating video. An agent can operate it too; see [AGENTS.md](AGENTS.md).

![Cel animation editor](docs/editor.jpg)

Install [ffmpeg](https://ffmpeg.org/) first, then run this in the editor's folder:

```bash
pip install -r requirements.txt
python -m xsheet serve examples/milk-tea
```

Full guide: [docs/cel-editor.en.md](docs/cel-editor.en.md)

## License

Code: MIT License (see [LICENSE](LICENSE)).

## Give us a star

If h-link or XSheet Studio helps you make films or games, please give it a ⭐ Star at the top right of the [project page](https://github.com/lovemage/xsheet-studio). It is a small encouragement that means a lot to us.
