---
source_url: https://omp.sh/docs/voice
source_hash: sha256:0628bc8d58fda2911d326c027776820962ad14aa56f66fa8a9c6ab2e100c7b25
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 语音

> 和 omp 进行口头对话、用听写代替打字输入提示词，并让回复被朗读出来。

omp 有三个语音功能，彼此独立，想开哪个开哪个。

| 你想做的事 | 使用 | 需要什么 |
| --- | --- | --- |
| 免手操和 omp 交谈 | 实时语音，`/live` | ChatGPT 登录，或你自己的实时语音服务器 |
| 说出提示词而不是打字 | 听写 | `stt.enabled`，以及 omp 会下载一次的语音模型 |
| 听到 omp 的回复 | 语音输出 | `speech.enabled`，以及 omp 会下载一次的小型语音模型 |

听写和语音输出默认在你的机器上本地运行。实时语音会把你的音频发到语音服务。

## 与 omp 实时交谈

输入 `/live` 或按 `Ctrl+L`。输入框被通话面板取代，omp 开始聆听。

```text
/live
```

像打字那样说出你的需求。一个实时语音模型会听并出声回答。当你的请求需要在项目里真正干活时，它会把请求交给你的常规 omp 会话，使用相同的模型、工具和审批，然后告诉你结果。通话期间，omp 用容易说出口的平实句子来写答案，而不是表格或代码。

| 按键 | 通话期间 |
| --- | --- |
| `Space` | 麦克风静音或取消静音 |
| `Esc` 或 `Ctrl+C` | 结束通话 |
| `Ctrl+L` | 结束通话 |

实时语音使用你的 ChatGPT 账号。用 `/login openai-codex` 登录。见 [Provider](providers.md)。

### 更换嗓音

设置 `live.voice`。默认是 `sol`。其他嗓音有 `arbor`、`aube`、`breeze`、`bubbie`、`cove`、`ember`、`haetsal`、`hanul`、`himari`、`juniper`、`leher`、`maple`、`marin`、`miko`、`neer`、`porto`、`rindo`、`rio`、`rivage`、`selva`、`sonna`、`spruce`、`tinta`、`vale` 和 `viola`。

```sh
omp config set live.voice maple
```

### 使用自己的语音服务器

实时语音可以连接任何通过 WebRTC 讲 OpenAI Realtime 协议的服务器。这样不需要 ChatGPT 账号，用本地服务器时还能离线工作。

```yaml
live:
  endpoint: http://127.0.0.1:8080/v1
  apiKey: MY_VOICE_KEY
  voice: alloy
```

`live.apiKey` 可以填 key 本身、环境变量名，或打印 key 的 `!command`。它只发给该端点。使用自定义端点时，`live.voice` 接受服务器认识的任何嗓音名。

## 听写提示词

听写把语音变成输入框里的文本。开启一次即可：

```sh
omp config set stt.enabled true
```

然后在输入框里按住 `Space`。omp 录音时一个麦克风图标取代光标。松开按键，omp 把你说的话转写进草稿。之后照常编辑并按 `Enter`。

轻按一下 `Space` 仍然是输入空格。omp 通过按住按键产生的稳定重复来识别长按，因此你的终端必须发送按键重复。

第一次录音会下载语音模型。要选择模型并提前下载，运行：

```sh
omp setup speech
```

在 [Tern](tern.md) 里，输入框还有一个麦克风按钮，点击即可听写。

### 不按 Enter 也能发送

`stt.submitTrigger` 决定听写是否替你发送提示词。

| 取值 | 行为 |
| --- | --- |
| `never`（默认） | 插入文本，留在输入框。 |
| `release` | 松开按键时发送，前提是你说了两个或更多单词。 |
| `release-complete` | 松开按键时发送，前提是文本以句子标点结尾。 |
| `say-submit` | 以单词 "submit" 结尾时发送，该词会被移除。 |

### 选择听写模型

听写模型是 `dictation` [角色](roles.md)。用 `modelRoles.dictation` 设置：

```yaml
modelRoles:
  dictation: local/parakeet-tdt-0.6b-v2
```

| 模型 | 下载大小 | 适合 |
| --- | --- | --- |
| `local/fluid-speech-pro`（默认） | 约 800 MB | 25 种欧洲语言。房间里有噪音或音乐也能撑住。 |
| `local/parakeet-tdt-0.6b-v2` | 约 650 MB | 最准确的英文听写。 |
| `local/nemotron-streaming-en-0.6b` | 约 630 MB | 英文，你说的时候字词就出现在草稿里。 |
| `local/whisper-large-v3-turbo` | 约 600 MB | 99 种语言。 |
| `local/whisper-small` | 约 190 MB | 多语言，内存占用更轻。 |
| `local/whisper-base` | 约 60 MB | 下载量最小。 |

本地模型让你的音频留在自己的机器上。听写也支持 xAI 的语音转文字模型，例如 `xai-oauth/grok-voice-transcribe-2.0`，这类模型会把录音发给 xAI。

运行 `omp models --kind stt` 可列出可用的听写模型。

### 更换听写键

按住说话和切换录音是两个独立的[快捷键](keybindings.md)。要让 `Space` 不再录音而改用切换键，把下面内容放进 `~/.omp/agent/keybindings.yml`：

```yaml
app.stt.pushToTalk: []
app.stt.toggle: Ctrl+Shift+S
```

## 听回复

开启 `speech.enabled`，omp 会在回复流式生成时朗读它们。

```yaml
speech:
  enabled: true
  mode: yield
  voice: edwin
```

| 设置项 | 默认值 | 作用 |
| --- | --- | --- |
| `speech.enabled` | `false` | 朗读回复。 |
| `speech.mode` | `assistant` | 朗读什么：`assistant`（只读回复）、`all`（回复和思考），或 `yield`（只读每轮的最终回复）。 |
| `speech.voice` | `harper` | 嗓音。 |
| `speech.speed` | `1` | 语速，从 `0.8` 到 `1.3`。 |
| `speech.enhanced` | `false` | 先用一个小模型把每条回复改写成自然的口语，会描述代码并去掉链接和格式。 |
| `speech.cloud` | `false` | 用 `speech` 角色里的云端语音模型朗读，而不是本地嗓音。每段朗读内容都会发给该 provider。 |

本地嗓音有 `harper`、`hadley`、`delia`、`everly`（美式，女声）；`easton`、`preston`、`miles`、`trevor`（美式，男声）；`maeve`、`bryony`（英式，女声）；以及 `edwin`、`hugh`（英式，男声）。本地语音模型说英文，下载约 68 MB。

实时通话期间语音输出会暂停。

## 从 shell 朗读文本

`omp say` 用本地嗓音朗读文本，或写入 WAV 文件。

```sh
omp say "hello world"
omp say --file notes.md --voice edwin --speed 1.2
omp say "hello world" --out /tmp/hello.wav
```

## 让 omp 生成音频文件

开启 `speechgen.enabled`，omp 就获得一个把语音写入音频文件的工具。用日常语言提出即可：

```text
Read the release notes in CHANGELOG.md and save a one-minute spoken summary to summary.wav.
```

该工具使用 `speech` 角色。默认是本地嗓音，写出 WAV 文件。云端语音模型还可以写 MP3。`tts.localVoice` 和 `tts.localSpeed` 为该工具和 `omp say` 设置本地嗓音与语速。

## 设置

| 设置项 | 默认值 | 作用 |
| --- | --- | --- |
| `live.voice` | `sol` | 实时通话的嗓音。 |
| `live.endpoint` | 未设置 | 你自己的实时语音服务器。未设置则用 ChatGPT。 |
| `live.apiKey` | 未设置 | 发送给 `live.endpoint` 的 key。 |
| `stt.enabled` | `false` | 开启听写。 |
| `stt.submitTrigger` | `never` | 听写何时发送提示词。 |
| `stt.language` | `en` | 转写语言。 |
| `speechgen.enabled` | `false` | 允许 omp 把语音写入音频文件。 |
| `tts.localVoice` | `harper` | 音频文件和 `omp say` 使用的本地嗓音。 |
| `tts.localSpeed` | `1` | 音频文件和 `omp say` 的语速，从 `0.8` 到 `1.3`。 |

`speech.*` 相关设置见[听回复](#听回复)。

## 快捷键

| 动作 | 默认按键 | 作用 |
| --- | --- | --- |
| `app.live.toggle` | `Ctrl+L` | 开始或停止实时语音 |
| `app.stt.pushToTalk` | `Space`（按住） | 按住时录音，松开时转写 |
| `app.stt.toggle` | 未绑定 | 开始或停止录音 |

在 omp 里 `Ctrl+L` 不清屏。

## 故障排查

| 症状 | 解决方式 |
| --- | --- |
| **No Codex OAuth credential is available for a live call.** | 用 `/login openai-codex` 登录，或设置 `live.endpoint`。 |
| **Live audio requires the openai-codex session provider or live.endpoint in offline mode.** | 离线模式下实时语音需要 ChatGPT 会话模型或你自己的端点。设置 `live.endpoint`。 |
| **Speech-to-text is disabled. Enable it in settings: stt.enabled** | 开启 `stt.enabled`。 |
| **End live mode before using push-to-talk speech input.** | 先结束通话。听写与实时语音不能同时运行。 |
| 按住 `Space` 只是在输入空格 | 你的终端不发送按键重复。绑定 `app.stt.toggle` 并改用那个键。 |
| **No speech detected.** | 靠近麦克风说话，或检查系统使用的输入设备。 |
| 第一次录音启动很慢 | 语音模型正在加载。之后的录音会立即开始。 |

## 相关

- [Tern](tern.md)：麦克风按钮和通话面板
- [模型与角色](roles.md)：`speech` 和 `dictation` 角色
- [快捷键](keybindings.md)：如何更换按键
- [哪些数据会离开你的机器](privacy.md)：云端语音功能会发送什么
