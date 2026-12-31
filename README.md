# h-link

**在一個網頁上看圖、寫註記，AI Agent 自己醒來修改。**
做影片、做遊戲都能用。整個過程只需要一個「註記」按鈕。

[English README](README.en.md)

![h-link：在畫面上放一個註記，AI Agent 就醒來工作](docs/h-link-cover.jpg)

## h-link 和 XSheet 有什麼不同

這個 repo 裡有兩個工具，可以分開使用：

- **h-link** 是「審稿和溝通」的網頁。AI Agent 把作品放上來，你在畫面上寫註記，它讀完就去修改。
- **XSheet Studio** 是「做動畫」的編輯器。你把 AI 生成的靜態圖放進去，自己調整角色、光線、走位和對嘴，再匯出 MP4。

| | h-link | XSheet Studio |
|---|---|---|
| 誰動手修改 | AI Agent 依照你的註記修改 | 你在編輯器裡直接調整，也可以請 Agent 調整 |
| 處理什麼內容 | 圖片、提示詞、影片、遊戲畫面，用什麼工具做的都可以 | 用靜態圖組成的賽璐珞動畫 |
| 最後得到什麼 | 每一段都經過你確認的作品和審核紀錄 | 一支 MP4 動畫 |
| 需要安裝 | Python 3.9 以上 | Python 3.9 以上、ffmpeg 和 `requirements.txt` 裡的套件 |

**什麼情況用哪一個**

| 你的情況 | 用這個 |
|---|---|
| 請 AI Agent 做影片，想逐段確認分鏡、提示詞和成片 | h-link 影片版 |
| 請 AI Agent 做遊戲，想對照視覺草稿和實際的遊戲畫面 | h-link 遊戲版 |
| 手上有角色和背景的靜態圖，想讓它們動起來、說話 | XSheet Studio |
| 想改天氣、走位或台詞，但是不想重新生成影片 | XSheet Studio |
| 用 XSheet 做動畫，同時想逐段審稿 | 兩個一起用：在 XSheet 製作，把匯出的影片放到 h-link 註記 |

![h-link 遊戲版的實際畫面：對照遊戲畫面和視覺草稿，直接在第 1 關寫下要改的 UI](docs/h-link-board.jpg)

*h-link 遊戲版的實際使用畫面。綠色「Game」是真實的遊戲畫面，黃色「視覺」是視覺草稿，中間正在寫一則註記。*

## 它解決什麼問題

跟 AI Agent 做影片或遊戲時，你通常要在 VS Code、終端機、資料夾和播放器之間一直切換，還要用文字描述「第三張圖左邊那隻手」。

h-link 把這些全部放進一個網頁：

| 平常的做法 | 用 h-link |
|---|---|
| 圖片、提示詞、影片散在不同資料夾 | 每一段的圖片、提示詞、影片、定稿都在同一頁 |
| 用文字描述哪裡要改 | 直接點在畫面上，圖片和影片可以拖曳框選 |
| 改十個地方，就要來回說十次 | 一次註記完，Agent 一次全部修改 |
| 回到終端機打字，Agent 才會繼續 | 按「結束註記」，Agent 自己醒來 |
| 忘記哪一版已經確認過 | 按「通過」留下紀錄，內容改過就自動變回待審核 |

終端機或 VS Code 只要開一個，讓 Agent 在裡面工作就好。你負責看和決定。

## 怎麼運作

![在圖片上框選外套，寫下要改的地方](docs/h-link-note.jpg)

1. **Agent 把作品放上網頁**，然後開始等你。右上角會顯示「Agent 等你註記」。
2. **你按「註記」**，點圖片、影片或文字，寫下要改什麼。沒有問題的地方就按「通過」。
3. **你按「結束註記」**，Agent 大約一秒內就會醒來，讀到每一則註記的段落、檔案、秒數和框選範圍。
4. **Agent 改好以後回覆每一則註記**，網頁出現「有新版」，你再看一次。

等待的時候，Agent 只是讓一個小程式看著本機的檔案，不會消耗 token。

![按下結束註記以後，網頁顯示已送出，Agent 開始讀](docs/h-link-sent.jpg)

## 選一個下載

| 套件 | 適合 | 只下載這一個 |
|---|---|---|
| **h-link 影片版** | 短片、動畫、Vlog、廣告、教學影片。步驟：分鏡 → 提示詞 → 影片 → 定稿 | [下載 ZIP](https://github.com/lovemage/xsheet-studio/releases/latest/download/h-link-film.zip) |
| **h-link 遊戲版** | 網頁遊戲、小遊戲、原型。步驟：計畫 → 畫面 → 製作 → 定稿 | [下載 ZIP](https://github.com/lovemage/xsheet-studio/releases/latest/download/h-link-game.zip) |
| **賽璐珞動畫編輯器** | 用 AI 靜態圖做可以精細調整的動畫 | [下載 ZIP](https://github.com/lovemage/xsheet-studio/releases/latest/download/cel-editor.zip) |
| **三合一** | 三個都要 | [下載 ZIP](https://github.com/lovemage/xsheet-studio/releases/latest/download/all-in-one.zip) |

兩個 h-link 只需要 Python 3.9 以上，不用安裝其他套件。影片版和遊戲版的網頁相同，差別在步驟和教 Agent 的說明。

### 用 git clone

在你的專案資料夾裡執行，選你需要的那一行：

```bash
# 影片版
git clone -b h-link-film --single-branch --depth 1 https://github.com/lovemage/xsheet-studio.git .claude/skills/h-link-film

# 遊戲版
git clone -b h-link-game --single-branch --depth 1 https://github.com/lovemage/xsheet-studio.git .claude/skills/h-link-game

# 賽璐珞動畫編輯器
git clone -b cel-editor --single-branch --depth 1 https://github.com/lovemage/xsheet-studio.git xsheet-cel-editor

# 三合一
git clone --depth 1 https://github.com/lovemage/xsheet-studio.git
```

## 三分鐘開始

**1. 把 skill 交給你的 Agent**

- Claude Code：放在 `.claude/skills/`（上面的指令已經放好），它會自動讀到。
- Codex、Cursor、Antigravity 等其他 Agent：請它先讀資料夾裡的 `SKILL.md`。

**2. 對 Agent 說**

> 影片：「用 h-link-film 幫我做一支 60 秒的短片，主題是＿＿。每一步都放到網頁讓我註記，我通過以後才做下一步。需要花錢的先問我。」

> 遊戲：「用 h-link-game 幫我做一個小遊戲：＿＿。先寫計畫，再出畫面，我通過以後才開始寫程式。」

**3. 看網頁、寫註記、按「結束註記」**

想先看看長什麼樣子，可以打開範例：

```bash
python .claude/skills/h-link-film/scripts/board.py serve .claude/skills/h-link-film/example
```

三合一版本請用 `python -m xsheet board serve examples/h-link-film`（遊戲是 `examples/h-link-game`）。

## Agent 怎麼接上這個網頁

完整說明寫在 [影片版 SKILL.md](.claude/skills/h-link-film/SKILL.md) 和 [遊戲版 SKILL.md](.claude/skills/h-link-game/SKILL.md)，Agent 讀完就會用。重點只有一個指令：

```bash
python board.py wait my-board     # 一直等到你按「結束註記」，再把你說的全部印出來
```

| 你的 Agent | 接法 |
|---|---|
| 可以在背景執行指令，結束時會被叫醒（例如 Claude Code） | 在背景執行 `wait`。你按「結束註記」，它就醒來。 |
| 只能在前景執行指令 | 執行 `wait --timeout 540`。時間到了還沒有消息，就再執行一次。 |
| 都不行 | 你在對話裡說「註記好了」，它再執行 `status`。 |

- Agent 正在忙的時候，你一樣可以註記。它下一次等待時會馬上讀到。
- 沒有 Agent 在等的時候，網頁會老實告訴你，提醒你回對話說一聲。
- 只按「通過」、沒有寫註記，停下來 45 秒以後也會通知 Agent。

Agent 讀到的內容長這樣：

```text
NOTE 1 [A2 s02 prompt media/base.jpg area x0.34 y0.55 w0.34 h0.42] 外套換成深藍色
APPROVED s01/storyboard
WAITING  s01/video, s02/prompt
```

## 功能

- **編號**：每一段都有 A1、A2、B1 這種短編號，你說「B1 要改」，Agent 就知道是哪一段。
- **一眼看出進度**：琥珀色眼睛代表等你審核，綠色打勾代表通過。
- **放大看圖**：點圖片就放大，可以左右切換，再點一次看原尺寸。
- **改過就要重看**：檔案或文字一有變動，舊的「通過」自動失效。
- **三種語言**：繁體中文、簡體中文、English。
- **只在你的電腦上**：網頁只開在 `127.0.0.1`，不會上傳任何內容。

![遊戲版：計畫、畫面、製作、定稿](docs/h-link-game.jpg)

## 賽璐珞動畫編輯器

同一個 repo 裡還有 **XSheet Studio**：用 AI 生成的靜態圖做出可以精細調整的賽璐珞動畫。角色、光線、天氣、走位、對嘴都能調整，改幾次都不用再生成影片。

![賽璐珞動畫編輯器](docs/editor.jpg)

```bash
pip install -r requirements.txt
python -m xsheet serve examples/milk-tea
```

完整教學：[docs/cel-editor.md](docs/cel-editor.md)

## 授權

程式碼採用 MIT License（見 [LICENSE](LICENSE)）。範例素材的授權寫在 [編輯器說明](docs/cel-editor.md#授權)。
