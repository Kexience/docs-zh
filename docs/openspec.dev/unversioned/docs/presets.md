---
source_url: https://openspec.dev/docs/presets
source_hash: sha256:85d8b22d38cd9a3ad5cc1e208cfc7cc0b3a4ce391e54a9e740a378ce0da13dc7
translated_at: 2026-12-13T10:35:42+08:00
translation_version: 1
---

# 预设 [#presets]

预设是一个 YAML 文件，装着一次完整的 OpenSpec 配置：一个 schema，外加任意 context、rules、操作指引和生命周期动作。你把预设集中放在一处，称为预设集合（preset collection），再由每个使用它们的项目去链接。

所有在该项目中工作的人（以及它的 CI）都必须先[更新 OpenSpec](./installation.md)，才能链接预设。旧版本会忽略该链接且不给任何警告。

## 创建预设 [#create-a-preset]

如果项目里已有你想要的那套配置，就把它变成预设；否则自己写一个。

### 用项目现有的配置 [#use-your-projects-setup]

在项目中运行，给出预设名称和预设集合所在的文件夹：

```text
openspec preset extract strict-tdd ../openspec-presets
```

OpenSpec 会做三件事：

- 把你的 `rules`、`operations`、`lifecycle` 和默认 schema 移进预设。
- 把预设链接到你的项目。
- 把进行中的变更切换到该预设（如果它们用的就是这个 schema）。

你的 `context` 留在项目里。

### 自己写一个 [#write-one-yourself]

1. 创建预设集合。它是一个文件夹，预设放在其中的 `presets/` 里：

```text
openspec-presets/
├── presets/
│   └── strict-tdd.yaml
└── schemas/
    └── tdd/
        ├── schema.yaml
        └── templates/
            └── ...
```

只有当预设用到你自己的 schema 时，才需要 `schemas/`。

2. 写预设。格式与 config.yaml 相同：

```text
schema: spec-driven

rules:
  tasks:
    - Write a failing test before each implementation task
```

文件名就是预设的名字，用 kebab-case。每个预设都必须设置 `schema`。

## 链接预设 [#link-a-preset]

链接之前先读一遍预设。你的 agent 会遵循其中的指令，并在不询问你的情况下执行它的自动生命周期动作。

在项目中运行，给出预设名称和预设集合的仓库：

```text
openspec preset add strict-tdd https://github.com/acme/openspec-presets
```

这会把预设加入 `openspec/config.yaml`，指向仓库的最新提交：

```text
presets:
  - repo: https://github.com/acme/openspec-presets
    sha: 3f9c2e1a7b5d4c0e9f8a1b2c3d4e5f6a7b8c9d0e
    use: [strict-tdd]
```

提交该文件。项目中的每个人都会拿到同一版本的预设。

各字段的含义见配置文件参考。

## 分享前先试用 [#try-a-preset-before-you-share-it]

从你机器上的文件夹链接它：

```text
openspec preset add strict-tdd ../openspec-presets
```

对预设的修改在下一条命令时生效。

`config.yaml` 会得到该文件夹相对于自身所在文件夹的路径，例如 `../../openspec-presets`。若你给的是绝对路径，则直接用它。

预设准备好后，把预设集合推到 git 仓库，再用仓库 URL 重新运行 `openspec preset add`，这样队友的链接也能用。

## 更新预设 [#update-presets]

把项目移到其预设的最新版本：

```text
openspec preset update
```

它会更新 `openspec/config.yaml`，并打印改了什么，方便你写进 PR。进行中的变更也会使用新版本。

在你链接某个预设之后，若该预设是后来才加入预设集合的，请先更新再链接：`openspec preset add` 只会在你项目已链接的那个提交里查找预设。

## 在其他机器上获取预设 [#get-presets-on-another-machine]

OpenSpec 会替你下载预设。队友拉取你的项目后，他们的下一条 OpenSpec 命令就会下载项目链接的预设集合。

- 私有仓库：OpenSpec 使用你现有的 Git 凭据。
- CI：如果预设集合是私有的，给该作业读取权限，例如用 deploy key。
- 沙箱中的 agent：如果 agent 无法联网，在你自己的终端里运行 `openspec list` 来下载预设。
- 无网络：改为链接仓库的本地克隆文件夹。

## 为变更选择预设 [#choose-a-preset-for-a-change]

新变更使用你链接的第一个预设：

```text
openspec new change add-login
```

要用另一个，就点名它：

```text
openspec new change add-login --preset lightweight-tdd
```

不用预设，则改为指定 schema：

```text
openspec new change add-login --schema spec-driven
```

变更加入归档之前一直保留其预设。要查看它用的是哪个，运行 `openspec status --change add-login`：

```text
Change: add-login
Schema: spec-driven
Preset: strict-tdd
```

不要在变更使用某个预设时取消链接。针对该变更的命令会一直停住，直到你重新链接该预设。

## 预设与项目设置如何合并 [#combine-a-preset-with-your-projects-settings]

变更会同时取用预设的设置和项目的设置：

| 设置         | 变更得到的内容                  |
| ------------ | ------------------------------- |
| `schema`     | 预设的                          |
| `context`    | 预设的，其次是项目的            |
| `rules`      | 预设的，其次是项目的            |
| `operations` | 预设的，其次是项目的            |
| `lifecycle`  | 预设的动作，其次是项目的动作    |

没有预设的变更只使用项目的设置。

每个生命周期动作都要有各自的名字。如果预设和项目用了同一个名字，你的 agent 会停下并告诉你。要查看所有动作，运行 `openspec lifecycle actions`。

## 停止使用预设 [#stop-using-presets]

1. 保留 schema。如果进行中的变更使用了预设集合里的 schema，把该 schema 的文件夹复制到项目的 `openspec/schemas/` 下。

2. 切换你的变更。在每个进行中变更的 `.openspec.yaml` 里，把 `preset` 换成 `schema`：

```text
schema: spec-driven
```

3. 取消链接预设。从 `openspec/config.yaml` 中移除 `presets`。要保留预设的其他设置，把它们复制进该文件。
