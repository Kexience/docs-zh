---
source_url: https://omp.sh/docs/skills
source_hash: sha256:d0ff5c7ef0112d55c7dc6a23edbaa88fed1177c4854ba0a3a14b13aef7e151ac
translated_at: 2026-12-03T10:51:55+08:00
translation_version: 1
---

# 技能

> 使用、安装并编写技能，让 omp 为每一类任务照着正确的操作手册办事。

技能是一个含 `SKILL.md` 文件的文件夹：针对某一类工作的操作手册，例如审查一次数据库迁移或发一次版。omp 向模型显示每个技能的名称和描述。你的请求匹配时，模型在开始之前读取完整手册。

技能不同于[上下文文件](context-files.md)——后者每次请求都全文发送。技能的正文在用到之前不花任何成本。它也不同于[提示词模板](prompt-templates.md)——后者只在你输入其命令时运行。

## 使用技能

用日常语言提出任务。如果某个技能的描述匹配，omp 就会用它：

```text
Review migrations/042_add_status.sql for locking and rollback risks.
```

要确保使用某个特定技能，用 `/skill:<name>` 点名：

```text
/skill:postgres Review migrations/042_add_status.sql for lock risk.
```

该 token 也可以用在句子中间：`Review this migration with /skill:postgres and propose a safer rollout.` 输入 `/skill:` 可查看可用名称。

命令行里的提示词也可以以技能开头：

```sh
omp "/skill:postgres review migrations/042_add_status.sql"
```

## 编写技能

在项目里创建 `.omp/skills/release-check/SKILL.md`：

```md
---
name: release-check
description: Use when preparing or reviewing a release. Checks the version, changelog, and build artifacts.
---

# Release check

1. Find the version and the release tag.
2. Confirm the changelog describes what shipped.
3. Check the build artifacts before publishing.
4. Report blockers before you change a tag or publish.
```

这就是一个完整技能。用 `/skill:release-check` 调用它，或让 omp 准备一次发布并让描述自己匹配。

### Frontmatter

| 字段 | 作用 |
|---|---|
| `description` | 告诉模型何时使用该技能。`.omp/skills/` 里的技能必需。 |
| `name` | `/skill:<name>` 里用的名字。默认为文件夹名。 |
| `hide: true` | 让该技能不出现在模型看到的列表里。你仍可以用 `/skill:<name>` 调用它。 |
| `disable-model-invocation: true` | 与 `hide: true` 效果相同，是其他智能体用的拼法。 |
| `enabled: false` | 关闭技能但不删除它。 |

描述决定技能是否会被用到，所以要写得具体。写明动作、作用对象和边界：

```yaml
description: Use when adding or reviewing Vitest tests in src/importer. Covers fixtures, snapshots, and integration setup.
```

### 支撑文件

把脚本、模板和较长的参考材料放在 `SKILL.md` 旁边，并在手册里用相对路径提到它们：

```text
release-check/
├── SKILL.md
├── references/
│   └── registry-checks.md
└── scripts/
    └── verify-artifacts.sh
```

用 `/skill:<name>` 调用技能时，omp 会告诉模型该技能所在的文件夹，因此相对路径能解析。模型也可以按其地址读取文件：`skill://release-check/references/registry-checks.md`。支撑文件不会自动加载或运行；手册必须说明何时使用它们。

## 在哪里找到技能

每个技能是 skills 目录下直接的一个文件夹。`skills/postgres/SKILL.md` 能被找到；`skills/databases/postgres/SKILL.md` 不能。

| 位置 | 作用域 | 说明 |
|---|---|---|
| `.omp/skills/` | 项目 | 在你启动 omp 的目录及上溯到仓库根的各级目录检查。 |
| `~/.omp/agent/skills/` | 用户 | 每个项目都可用。 |
| `.claude/skills/` | 项目 | 上溯到仓库根检查。 |
| `.agents/skills/` 或 `.agent/skills/` | 项目 | 上溯到仓库根检查。 |
| `~/.agents/skills/` 或 `~/.agent/skills/` | 用户 | 每个项目都可用。 |
| `.codex/skills/`、`.opencode/skills/` | 项目 | 只在你启动 omp 的目录检查。 |
| 已安装的插件 | 两者皆可 | 插件可以捆绑技能。见[插件与市场](plugins.md)。 |
| `skills.customDirectories` 里的文件夹 | 两者皆可 | 你在设置里列出的任何其他文件夹。 |

omp 不读取其他智能体家目录里的技能，例如 `~/.claude/skills/` 或 `~/.codex/skills/`。把你要的复制到 `~/.omp/agent/skills/`。

两个不同的技能同名时，一个保留简单名字，另一个以 `<namespace>/<name>` 形式仍可访问，例如 `/skill:my-plugin/postgres`。你写的技能优先于从注册表安装的技能，`skills.customDirectories` 里的技能优先于默认位置。omp 会打印一条点名两个路径的警告。

> **警告：** 项目技能是仓库的一部分，所以你克隆的仓库可能带来指令。依赖某个技能之前先读它和它的脚本。技能以你会话已有的权限运行。

## 从注册表安装技能

omp 在 `https://skills.omp.sh` 有公开的技能注册表。在会话里搜索并安装：

```text
/skills search postgres
/skills install @alice/pdf-tools
/skills installed
/skills update
```

| 命令 | 作用 |
|---|---|
| `/skills search <query>` | 搜索注册表。 |
| `/skills install <@scope/name>` | 安装到本项目。加 `-g` 为用户安装。加 `@<range>` 钉住版本范围。 |
| `/skills installed` | 列出已安装的注册表技能。 |
| `/skills update` | 在其版本范围内更新已安装技能。指定包名则只更新那些。 |

项目安装记录在 `.omp/skills.json`。提交该文件后，队友运行不带参数的 `omp skill install` 就能得到相同的技能。

如果技能带有脚本，omp 在安装前会问 **Install skill with scripts?**。

同样的操作在 shell 里也可用：

```sh
omp skill search "pdf" --sort downloads
omp skill install @alice/pdf-tools
omp skill install -g @alice/pdf-tools@^1.2
omp skill update
omp skill uninstall @alice/pdf-tools
omp skill list
```

`omp skill list` 打印当前目录下的会话会加载的技能，以及任何警告。不带参数运行 `omp skill` 可得完整的操作列表，其中包括用于分享自己技能的 `publish`。

## 学到的技能

开启自动学习后，omp 可以给自己写技能。智能体结束后，omp 会提示它把学到的东西记下来，这可能创建新技能或改进已有技能。自动学习是实验性的，默认关闭。在 `/settings` 里用 **Auto-Learn (experimental)** 打开，或：

```sh
omp config set autolearn.enabled true
```

学到的技能存在 `~/.omp/agent/managed-skills/`，与你写的技能分开。omp 创建时会给出提示。你写的技能总是优先于同名的学到技能。

| 命令 | 作用 |
|---|---|
| `/skills learned` | 列出学到的技能，含各自创建与更新时间，以及来自哪些会话和项目。 |
| `/skills forget <name>` | 删除一个学到的技能。 |

## 控制加载哪些技能

| 你想做的事 | 这样做 |
|---|---|
| 本会话不再向模型列出技能 | `/skillful off`。用 `/skillful on` 打开。 |
| 默认不再列出技能 | 把 `skillful` 设为 `false`。 |
| 单次运行不带技能 | `omp --no-skills` |
| 单次运行只带部分技能 | `omp --skills 'git-*,postgres'` |
| 关闭一个技能 | 在 `/extensions` 里关闭它，或把 `skill:<name>` 加到 `disabledExtensions` 设置。 |
| 保留第三方技能但只手工调用 | 把它的名字加到 `skills.manualSkills`。 |

关闭列表后，模型不知道有哪些技能，这能省上下文。`/skill:<name>` 仍可用。

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `skillful` | `true` | 在系统提示词里列出可用技能。 |
| `skills.enabled` | `true` | 完全开关技能加载。 |
| `skills.enableSkillCommands` | `true` | 把每个技能注册为 `/skill:<name>` 命令。 |
| `skills.includeSkills` | `[]` | 要加载的名称模式。空表示全部。 |
| `skills.ignoredSkills` | `[]` | 要排除的名称模式。 |
| `skills.manualSkills` | `[]` | 要加载但对模型隐藏的名称模式。 |
| `skills.customDirectories` | `[]` | 额外扫描技能的文件夹。 |
| `autolearn.enabled` | `false` | 允许 omp 创建和改进学到的技能。 |

## 改动何时生效

omp 每次使用技能时都从磁盘读它的正文，所以对手册的编辑会在下次运行时生效。

会话期间新增的技能，第一次按名字调用时就能找到。要刷新模型看到的列表和 `/skill:` 补全，运行 `/reload-plugins` 或开新会话。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| 技能从不自行触发 | 重写它的 `description`，用你的说法点明任务。检查 `/skillful` 是否开着，以及该技能是否设了 `hide: true`。 |
| `.omp/skills/` 里的技能找不到 | 在 frontmatter 里加 `description`。检查 `SKILL.md` 是否只有一层文件夹深。 |
| 没提供 `/skill:<name>` | 运行 `/reload-plugins`。检查 `skills.enableSkillCommands` 为 `true`，且该技能在 `/extensions` 里开着。 |
| 来自 `~/.claude/skills/` 的技能缺失 | omp 不读那个文件夹。把技能复制到 `~/.omp/agent/skills/`。 |
| 两个技能同名 | 警告会点名两个路径。重命名一个，或用第二个的 `<namespace>/<name>` 形式调用。 |
| `/skills install` 以 **This directory is not a project root; pass --global to install for your user.** 失败 | 在项目里运行，或加 `-g`。 |

## 相关

- [上下文文件](context-files.md)：作用于每个任务的指令
- [提示词模板与关键词](prompt-templates.md)：输入命令即可运行的提示词
- [插件与市场](plugins.md)：安装包含技能的打包内容
- [记忆](memory.md)：omp 跨会话还能记住什么
