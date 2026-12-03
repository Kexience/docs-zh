---
source_url: https://zed.dev/docs/ai/skills
source_hash: sha256:7da0574013036d7ee20ca599db82608c4b9b5c6382a18235b46002f0d322fbf2
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 技能 {#skills}

技能是可复用的指令包，为智能体提供针对特定任务的专门知识：测试驱动开发工作流、文档处理、数据库集成，或你团队的内部编码规范。

一个技能就是一个包含 `SKILL.md` 文件的文件夹，该文件含有元数据和指令。智能体会看到所有已安装技能的目录，并按需加载其中一个；你也可以在消息编辑器中用斜杠命令直接调用任何技能。

## 添加技能 {#adding-skills}

### 创建你自己的技能 {#create-your-own}

Zed 内置了一个 `create-skill` 技能——用 `/create-skill` 调用它，智能体会引导你完成整个过程。

你也可以在智能体面板中用 <kbd class="keybinding">cmd-alt-l&#124;ctrl-alt-l</kbd> 打开技能管理器，或点击 `...` 并选择 **Skills**。在面板之外，可从命令面板使用 <code class="hljs">agent: open skill creator</code> 操作，或点击 **AI > Skills** 设置页上的 **Create Skill**。创建器会作为设置窗口中的一个页面打开，你可以在其中填写技能的名称、描述、正文，并可选地切换 `disable-model-invocation`。技能会保存到设置窗口中所选设置文件的范围内——**User** 标签页创建全局技能，而 **Project** 标签页创建项目本地技能——表单会明确显示文件将被写入的位置。

最后，也可以通过从已有的 GitHub Markdown 文件导入来添加技能。打开命令面板并查找 <code class="hljs">agent: create skill from url</code> 操作。如果你的剪贴板中包含受支持的 GitHub `.md` URL，Zed 会自动预填并抓取它。

完整的格式参考见下文[技能格式](#skill-format)。

### 从 skills.sh 仓库获取 {#from-the-registry}

[skills.sh](https://skills.sh) 是一个社区的开源技能仓库。你会找到针对流行框架、工具、工作流等的技能：

- [`find-skills`](https://skills.sh/vercel-labs/skills/find-skills)：从开放生态中发现并安装技能
- [`frontend-design`](https://skills.sh/anthropics/skills/frontend-design)：带设计打磨的生产级前端界面
- [`pdf`](https://skills.sh/anthropics/skills/pdf)：PDF 文本提取、合并、拆分、表单填写与 OCR

要安装技能，把技能的文件夹复制到 `~/.agents/skills/` 以供全局使用，或复制到项目的 `.agents/skills/` 文件夹以供项目本地使用。

## 管理技能 {#managing-skills}

打开设置编辑器（macOS 上 `Cmd+,`，Linux/Windows 上 `Ctrl+,`）并导航到 **AI > Skills**，或直接前往 [agent.skills](zed://settings/agent.skills)。

**User** 标签页显示你的全局技能，每个 **Project** 标签页显示该项目的技能。

对于每个技能，你可以：

- **Copy Share Link** — 复制一个内嵌该技能的 `zed://skill` 链接，可直接发给他人（见[共享技能](#sharing-skills)）
- **Open** — 在编辑器中打开该技能的 `SKILL.md` 文件
- **Delete** — 从磁盘删除该技能文件夹

在技能页面中，你会看到一个 **Create Skill** 按钮，它打开设置窗口，让你可以直接通过 UI 创建技能。

## 共享技能 {#sharing-skills}

你可以把技能交给队友，而无需把它托管在任何地方。在技能设置页面中，点击技能行上的 **link** 图标，即可把一个 `zed://skill?data=…` 链接复制到剪贴板。
该链接是自包含的：它内嵌了完整的 `SKILL.md` 内容（base64url 编码），因此接收方无需访问你的项目或任何仓库。

当有人打开该链接时（例如把它粘贴到浏览器中，或在聊天中点击它），Zed 会在设置窗口中打开“Create Skill”页面，并预填共享的技能。
接收方可以查看名称、描述和完整正文，通过选择 **User** 标签页（全局）或某个 **Project** 标签页来选择范围，然后点击 **Save** 安装它。
在他们明确保存之前，不会向磁盘写入任何内容，因此共享链接永远不会悄无声息地把指令装进别人的智能体。

## 使用技能 {#using-skills}

默认情况下，智能体会自主使用技能。它会在系统提示词中看到每个已安装技能的目录（名称与描述），并在任务与某个技能的描述匹配时调用 `skill` 工具。

当智能体调用你创建或安装的技能时，Zed 会提示你允许或拒绝，使用与其他工具相同的权限流程。Zed 内置的技能不会提示。你可以在[工具权限](./tool-permissions.md)中为每个技能设置默认值，这样对于你始终信任的技能就不会再被提示。

### 手动调用 {#manual-invocation}

你也可以手动加载技能：

- **斜杠命令**：在消息编辑器中输入 `/`，然后按名称选择一个技能
- **@ 提及**：在消息编辑器中输入 `@skill`，然后从补全菜单中选择一个技能

两者都会把技能的指令作为上下文注入。已加载的技能会作为会话中的一个折角按钮出现，点击它即可打开技能文件。

### 阻止自主调用 {#disable-model-invocation}

在技能的前置元数据中添加 `disable-model-invocation: true`，即可阻止智能体自主使用它。
该技能仍会作为斜杠命令出现，因此何时运行由你掌控。

这对于你不希望智能体自动触发的工作流很有用，比如部署或发布流程。

```yaml
---
name: deploy
description: Deploy the current branch to production.
disable-model-invocation: true
---
```

## 技能格式 {#skill-format}

### 文件夹结构 {#folder-structure}

一个技能就是一个命名的文件夹，其中包含一个 `SKILL.md` 文件：

```
my-skill/
├── SKILL.md          # Required: metadata and instructions
├── scripts/          # Optional: scripts the agent can run
├── references/       # Optional: additional documentation
└── assets/           # Optional: templates and static files
```

按照惯例，文件夹名应与 `SKILL.md` 中的 `name` 字段一致。

### SKILL.md 格式 {#skill-md-format}

`SKILL.md` 以 YAML 前置元数据开头，随后是 Markdown 指令。

**最小示例：**

```markdown
---
name: my-skill
description: What this skill does and when to use it.
---

## Instructions

Step-by-step instructions for the agent...
```

#### 前置元数据字段 {#frontmatter-fields}

| 字段                      | 是否必需 | 说明                                                                                                                                    |
| -------------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `name`                     | 是       | 仅限小写字母、数字和连字符。最多 64 个字符。应与文件夹名一致。                                                                         |
| `description`              | 是       | 技能做什么以及何时使用。请控制在 1024 个字符以内；描述更长的技能仍会加载，但会给出警告。                                              |
| `disable-model-invocation` | 否       | 设为 `true` 可将其从智能体的目录中隐藏（仅可通过斜杠命令或 @ 提及调用）。                                                                |

> **提示：** 编写有助于智能体判断技能何时相关的描述。包含具体任务类型和触发短语："Use when handling PDFs, extracting text, or filling forms" 就比 "Helps with PDFs." 更好。

我们计划在不久的将来支持 [Agent Skills 规范](https://agentskills.io/specification)所提倡的其他字段。

#### 名称校验 {#name-validation}

`name` 字段必须：

- 仅包含小写字母（`a-z`）、数字和连字符
- 不以连字符开头或结尾
- 不包含连续连字符（`--`）
- 长度为 1 到 64 个字符

名称无效的技能无法加载，并会在 UI 中显示错误。

### 捆绑资源 {#bundled-resources}

把 `SKILL.md` 的正文控制在 500 行以内。把详细材料移到参考文件中，并从正文链接到它们：

```markdown
See [reference guide](references/REFERENCE.md) for complete API details.

Run the extraction script:
scripts/extract.py
```

智能体会使用 `read_file` 和 `list_directory` 工具按需加载这些文件。`~/.agents/skills/` 下的全局技能即使位于你的项目之外，智能体也能访问。

### 编写有效的指令 {#writing-instructions}

技能采用[渐进式披露](https://agentskills.io/specification#progressive-disclosure)：在激活技能之前，智能体只能看到名称和描述，激活后才会加载完整正文。请据此组织你的技能：

- 把最重要的指令放在正文靠近顶部的位置
- 把 `SKILL.md` 控制在 500 行以内；把详细参考移到 `references/`
- 智能体需要运行的脚本放在 `scripts/`

完整格式参考见 [Agent Skills 规范](https://agentskills.io/specification)。

## 技能的存放位置 {#where-skills-live}

Zed 从两个位置加载技能：

| 范围     | 路径                         | 何时生效           |
| ------------- | ---------------------------- | ------------------------ |
| 全局          | `~/.agents/skills/`          | 每个项目                 |
| 项目本地      | `<worktree>/.agents/skills/` | 仅当前项目               |

每个技能都是技能根目录的直接子项。不支持把技能嵌套在子文件夹中。

### 远程项目 {#remote-projects}

在远程项目（SSH、WSL 或开发容器）中，全局技能来自远程机器上的 `~/.agents/skills/`，而不是你本地的。技能页面的 **User** 标签页会在远程机器上列出、创建和删除技能。智能体也会在那里读取、创建和编辑全局技能。

[从 Rules 迁移](./instructions.md#migrating-from-rules)过来的技能位于你的本地机器上，因此在远程项目中不可用。把它们复制到远程的 `~/.agents/skills/` 即可在那里使用。

### 项目本地技能与信任 {#project-local-trust}

项目本地技能只会从[受信任的工作树](../worktree-trust.md)加载。来自刚克隆或不受信任的项目的技能会被排除在目录和斜杠命令之外，直到你授予信任。

这可以防止恶意项目在你审阅项目所附带的内容之前，就把指令注入到智能体的系统提示词中。

### 覆盖行为 {#override-behavior}

如果全局技能和项目本地技能同名，项目本地技能优先。这让项目可以为其自身上下文自定义或替换某个全局技能。

### 编辑技能文件 {#editing-skill-files}

即使是在受信任的项目中，未经你的明确授权，智能体也无法编辑 `SKILL.md` 文件或其捆绑资源。这可以防止被攻破的会话修改那些支配未来会话的技能。

## 智能体路径边界 {#agent-path-boundaries}

Zed 技能适用于 Zed 智能体。[外部智能体](./external-agents.md)和终端会话可能有各自原生的技能、提示词或指令系统。请在外部智能体或 CLI 中配置它们。

## 限制 {#limitations}

- **仅支持扁平布局。** 技能必须是技能根目录的直接子项。像 `~/.agents/skills/group/my-skill/` 这样的嵌套文件夹不会被发现。
- **目录预算 50KB。** 所有技能名称与描述的总大小上限为 50KB。放不下的技能会从目录中移除，并在 UI 中给出警告。请保持描述简洁。
- **没有远程仓库。** Zed 不会在运行时从远程位置发现或加载技能，也不支持自定义搜索路径。（你仍可以从 GitHub URL 导入一次技能——见[创建你自己的技能](#create-your-own)。）技能只从 `~/.agents/skills/` 和 `<worktree>/.agents/skills/` 加载。如果你需要指向其他位置，请使用符号链接。
- **实时重载。** 添加、删除或编辑 `SKILL.md` 会立即生效，无需重启会话。修改技能的 `name` 或 `description` 会使当前会话的模型提示词缓存失效。

## 另见

- [智能体面板](./agent-panel.md)
- [工具权限](./tool-permissions.md)
- [Agent Skills 规范](https://agentskills.io/specification)
