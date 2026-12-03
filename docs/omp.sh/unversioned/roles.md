---
source_url: https://omp.sh/docs/roles
source_hash: sha256:5709eef0a6b6c00bc613ca72d8d3de47ed4b803144e61d1f95202fd97ca06b45
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 模型与角色

> 挑选模型、调整思考力度、保存预设、通过内置角色路由工作，并配置兜底链。

omp 把**哪个模型来跑请求**和**任务怎么表现**分开：

- **模型**是一个具体的 `provider/model-id`，例如 `anthropic/claude-opus-5-5` 或 `openai-codex/gpt-5.5`。
- **角色**是一个命名的路由槽——例如 `default`、`smol` 或 `slow`——它解析成某个模型。功能和子代理都指向角色，因此改一个角色就更新了所有用到它的地方。
- **预设**是你角色分配和默认思考级别的命名快照，可以用一条命令在它们之间切换。

子代理在角色之上再叠加行为、指令和工具限制；配置专家代理见[子代理](subagents.md)。

你不需要先配置角色才能开始。只要某个 provider 已完成认证，omp 会自动为未分配的内置角色挑选可用模型。当你想要可预期的质量、延迟、成本或 provider 路由时，再把角色钉住。

## 快捷操作

| 操作 | 在会话里 | 从 shell |
|---|---|---|
| 打开模型中心（模型、角色、循环顺序、兜底） | `/model` 或 `Alt+M` | — |
| 仅为本会话切换模型 | `/switch <model>` 或 `Alt+P` | `omp --model <selector>` |
| 在你的角色模型间循环 | `Ctrl+P` / `Shift+Ctrl+P` | — |
| 改变思考力度 | `/effort <level>` 或 `Shift+Tab` | `omp --thinking <level>` |
| 切换已保存的模型预设 | `/modelpreset switch <name>` | `omp --preset <name>` |

## 在会话里切换模型

用 `/switch`（或 `Alt+P`）改变当前对话的激活模型，而不改写你已保存的角色分配。`/switch` 接受精确的 `provider/model-id`、`opus` 这类模糊名称、`@slow` 这类角色别名，以及可选的思考后缀：

```text
/switch openai-codex/gpt-5.5:high
/switch @smol
```

按 `Ctrl+P` 在你的快速循环角色里向前步进（`Shift+Ctrl+P` 向后）。默认循环是 `smol`、`default`、`slow`，跳过任何没有可用模型的角色。在 `/model` 的 **Roles** 里，或在 `~/.omp/agent/config.yml` 里改顺序：

```yaml
cycleOrder:
  - default
  - slow
  - smol
```

想直接在提示词输入框里为某一次委派步骤指定模型或角色，输入 `^` 打开模型标签补全（例如 `^slow` 或 `^opus:high`）。

如果某个模型支持可选启用的更大上下文窗口，用 `/extended-context [on|off|status]` 为本会话切换。

## 设置思考力度

对于支持推理的模型，用 `/effort` 设置 omp 请求多少思考预算，或用 `Shift+Tab` 循环可用级别：

```text
/effort high
/effort off
/effort
```

不带参数运行 `/effort` 会在 TUI 里打开思考级别选择器（或打印当前级别与可用选项）。支持的级别有 `off`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max` 和 `auto`。如果你选了模型不支持的级别，omp 会吸附到该模型接受的最近级别。

你也可以按启动设置力度，或把它钉到某个角色：

- 启动参数：`omp --thinking xhigh`
- 配置默认值：`defaultThinkingLevel`（默认 `high`）
- 角色或选择器后缀：`openai-codex/gpt-5.5:xhigh`

想在不关闭推理的情况下隐藏对话记录里的思考块，传 `--hide-thinking` 或设置 `hideThinkingBlock: true`。

## 分配内置角色

打开 `/model`（或按 `Alt+M`）并进入 **Roles**，可以看到你显式的分配和 omp 的自动选择。

1. 选择一个角色。
2. 从可用目录里挑一个模型（被锁的 provider 会启动 `/login`）。
3. 可选地为该角色挑一个思考级别。

清除显式分配即可让该角色回到自动选择。默认情况下，改动全局保存到 `~/.omp/agent/config.yml`。设置 `modelRoleStorage: project` 可让中心询问每次改动是保存到全局还是当前项目的 `.omp/config.yml`（项目文件里未列出的角色继承全局分配）。

你也可以直接改 YAML 里的 `modelRoles`：

```yaml
modelRoles:
  default: anthropic/claude-opus-5-5
  smol: google-ai-ultra/gemini-3.5-flash-lite
  slow: openai-codex/gpt-5.5:xhigh
  plan: anthropic/claude-opus-5-5:high
  task: "@default"
```

每个角色的值接受：

| 形式 | 含义 | 示例 |
|---|---|---|
| 精确选择器 | 保存配置时优先用 `provider/model-id`，路由就不会漂移。 | `anthropic/claude-opus-5-5` |
| 有序列表 | 逗号分隔的选择器，从左到右尝试，第一个可用的匹配获胜。 | `anthropic/claude-opus-5-5,openai/gpt-5.5` |
| 角色别名 | 复用另一个角色（`@role`；`*` 等同于 `@default`）。 | `commit: "@smol"` |
| 思考后缀 | 每当选中该角色时钉住推理力度。 | `openai-codex/gpt-5.5:high` |

### 为一次启动覆盖角色

CLI 参数和环境变量可以为单次运行覆盖角色，而不改动已保存的配置：

| 目标 | 参数 | 环境变量 | 优先级 |
|---|---|---|---|
| 会话激活模型 | `--model <selector>` | — | 启动参数 |
| `smol` | `--smol <selector>` | `PI_SMOL_MODEL` | 参数，其次环境变量，其次配置/自动 |
| `slow` | `--slow <selector>` | `PI_SLOW_MODEL` | 参数，其次环境变量，其次配置/自动 |
| `plan` | `--plan <selector>` | `PI_PLAN_MODEL` | 参数，其次环境变量，其次配置/自动 |

### 全部内置角色

聊天类角色路由交互式会话、后台工具和子代理：

| 角色 | 什么会路由到它 |
|---|---|
| `default` | 普通交互轮次与主会话默认值。 |
| `smol` | 快速、低成本的工具类工作，以及 [Prewalk](prewalk.md) 的默认交接目标。 |
| `slow` | 困难的推理与审查，可以接受额外延迟。 |
| `vision` | 需要具备视觉能力的模型时做图片检查。 |
| `plan` | [计划模式](plan.md)里的架构与规划。 |
| `commit` | 生成提交信息。 |
| `tiny` | 极小的后台工作，例如标题、记忆辅助和语音清理（未分配时跟随 `smol`）。 |
| `memory` | 记忆提取与整理辅助。 |
| `task` | 智能体未指定其他模型时的通用[子代理](subagents.md)工作。 |
| `advisor` | [Advisor](advisor.md)的独立审查模型（会寻找另一个强模型，而不是继承 `default`）。 |
| `widget` | 为长时间运行的后台任务生成实时状态小部件。 |

专用能力角色路由非聊天模型（它们从已认证的 provider 接受相应种类的模型）：

| 角色 | 什么会路由到它 |
|---|---|
| `image` | 图片生成模型。 |
| `web` | 网页搜索引擎和具备搜索能力的模型。 |
| `speech` | 文字转语音（`tts`）模型。 |
| `dictation` | 语音转文字（`stt`）模型。 |
| `judge` | 快速是/否判定模型，供 `find`、工具拦截器规则和 `eval` 的 `judge()` 使用。 |

扩展和自定义子代理还可以引入自定义角色名。自定义角色一旦在 `modelRoles`、`cycleOrder` 或 `modelTags` 中被引用，就会出现在 `/model` 里。

## 保存与切换模型预设

**模型预设**把整个 `modelRoles` 映射和 `defaultThinkingLevel` 存在一个名字下——在高推理配置、快速省钱配置，或工作/个人 provider 拆分之间切换时很方便。

保存当前配置：

```text
/modelpreset save deep
```

在会话里切换预设（或运行不带参数的 `/modelpreset` 从列表里挑）：

```text
/modelpreset switch deep
/modelpreset list
/modelpreset delete deep
```

要在不改动已保存配置的情况下用一个预设启动一个会话，传 `--preset`：

```sh
omp --preset deep "Audit the migration script"
```

预设名必须以字母开头，且只能包含字母、数字、`-` 或 `_`。`/modelpreset save` 写入全局 `~/.omp/agent/config.yml` 的 `modelPresets`；项目配置也可以为该仓库定义预设。

## 配置重试兜底链

角色分配选择你偏好的模型。**重试兜底链**告诉 omp 在请求失败或撞到配额上限时下一个试哪个模型。

在 `/model` 的 **Roles** 里配置（在某个角色下添加兜底行，或选 **New fallback**），或写进 `~/.omp/agent/config.yml`：

```yaml
retry:
  modelFallback: true
  fallbackOn: any
  fallbackRevertPolicy: cooldown-expiry
  fallbackChains:
    default:
      - openai-codex/gpt-5.5
      - google-ai-ultra/gemini-4-neon
    "google-ai-ultra/*":
      - google/*
      - google-vertex/*
```

条目从上到下尝试；没有有效凭据或目录匹配的条目会被跳过。`default` 链也会覆盖那些自己没有链的其他角色。

| 模式 | 作为链键 | 作为兜底条目 |
|---|---|---|
| 角色名（`default`、`vision`） | 保护该角色选中的模型。 | 不能作为条目；请写具体模型或通配符。 |
| `provider/model-id` | 不论角色，保护该确切模型。 | 切到该确切模型；可选的 `:level` 后缀设置力度（省略则继承该轮力度）。 |
| `provider/*` | 保护该 provider 的任何模型。 | 保留失败的模型 ID，在指定 provider 上尝试它。 |
| `provider/prefix/*` | 保护该 provider 侧前缀下的 ID。 | 给裸模型 ID 重新加前缀（例如 `google/gemini-4-neon` → `openrouter/google/gemini-4-neon`）。 |

默认情况下，omp 在任何 provider 错误时切换（`retry.fallbackOn: any`），并在冷却期结束后回到主模型（`retry.fallbackRevertPolicy: cooldown-expiry`）。若想让 omp 在撞到硬性订阅上限之前就切换，启用 `retry.usageAwareFallback: true`（见[速度、用量与成本](usage.md#跨多账号轮换)）。

## 设置

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `modelRoles` | `{}` | 角色名到模型选择器、逗号列表或 `@role` 别名的映射。 |
| `modelRoleStorage` | `global` | `global` 把中心里的改动保存到当前 profile；`project` 在全局与 `.omp/config.yml` 之间询问。 |
| `defaultThinkingLevel` | `high` | 默认推理力度（`off`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max`、`auto`）。 |
| `cycleOrder` | `[smol, default, slow]` | `Ctrl+P` / `Shift+Ctrl+P` 的角色顺序。 |
| `modelPresets` | `{}` | `modelRoles` 与 `defaultThinkingLevel` 的命名快照，由 `/modelpreset` 管理。 |
| `modelTags` | `{}` | 内置或自定义角色的显示元数据（`name`、`color`、`hidden`）。 |
| `modelProviderOrder` | `[]` | 当裸模型 ID 存在于多个 provider 时的首选 provider 决胜顺序。 |
| `enabledModels` | `[]` | 模型允许清单（支持按路径限定的条目）。 |
| `retry.modelFallback` | `true` | 允许重试恢复沿 `retry.fallbackChains` 移动。 |
| `retry.fallbackChains` | `{}` | 按角色、模型或 provider 通配符配置的有序兜底目标。 |
| `retry.fallbackOn` | `any` | 哪些失败触发兜底：`any`、`usage-limit` 或 `except-usage-limit`。 |
| `retry.fallbackRevertPolicy` | `cooldown-expiry` | `cooldown-expiry` 在冷却后回到主模型；`never` 一直留在兜底上。 |
| `retry.rateLimitWalksChain` | `false` | 为 `true` 时，遇到限流立即沿兜底链走，即使是带模型签名思考块的轮次。 |
| `retry.waitForUsageReset` | `false` | 为 `true` 时越过 `retry.maxDelayMs` 等待报告的配额重置时间（无人值守运行建议关闭）。 |
| `retry.usageAwareFallback` | `false` | 编程套餐接近限额时，主动切换账号或兜底模型。 |
| `retry.usageReservePct` | `10` | `usageAwareFallback` 开启时，被视为预留余量的剩余套餐百分比。 |
| `retry.usageReservePolicy` | `confirm` | 预留余量内的动作：`confirm`、`auto` 或 `fail-closed`。 |
| `providers.anthropic.serverSideFallback` | `false` | 对受支持的 Claude 模型选择启用 Anthropic 的服务端兜底。 |

## 故障排查

| 症状 | 解决方式 |
|---|---|
| `Ctrl+P` 说只有一个角色模型可用 | 打开 `/model` → **Roles**，确保 `cycleOrder` 里至少两个角色解析到已认证的模型。 |
| 某个角色解析到了和 `default` 相同的模型 | 未分配的角色常常自动继承 `default`。如果想让它们用不同模型，在 `/model` → **Roles** 里显式钉住该角色。 |
| 兜底链从不触发 | 确认 `retry.modelFallback` 为 `true`，检查 `retry.fallbackOn`，核对链键是否匹配激活角色或 `provider/model-id`，并确认兜底 provider 凭据有效。 |
| 切换或启动时提示 `Unknown model` | 运行 `omp models find <name>` 查看确切可用的 `provider/model-id` 选择器，或运行 `omp models refresh` 拉取新发布的模型。 |
| 图片检查报告没有视觉模型 | 把 `modelRoles.vision` 分配给支持图片输入的模型；分配纯文本模型不会启用视觉。 |
| 在另一个仓库里角色改动消失了 | 检查 `modelRoleStorage`。设为 `project` 时，保存到 `.omp/config.yml` 的分配只在该仓库内生效。 |

## 相关

- [Provider](providers.md)：登录 provider 并查看哪些模型可用。
- [速度、用量与成本](usage.md)：fast/ultrafast/slow 模式、用量计量、账号轮换和成本控制。
- [Prewalk](prewalk.md)：用强模型规划，并在第一次编辑时自动交给更快的模型。
- [子代理](subagents.md)：配置专家代理和按代理的模型覆盖。
