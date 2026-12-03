---
source_url: https://orca.dev/docs/agents/glm-agent
source_hash: sha256:d20fdc03a96b661396f4c493c35742f3e6696b3f75457c7c14ec6855874e89bd
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 如何在 Orca ADE 中使用 GLM-5.2

配置 Claude Code 以及其他 CLI 智能体外壳，让它们运行在 Orca 工作区里的 GLM-5.2 上。

GLM-5.2 通过你已经在用的智能体外壳在 Orca 中工作。在 Claude Code、OpenCode、Cline、Kilo Code、Roo Code、Droid、OpenClaw 或其他 CLI 智能体中配置好 GLM-5.2，然后从 Orca 的选择器里启动那个智能体。

Orca 提供隔离的工作区、终端窗格、浏览器标签页、审查流程和会话管理。模型访问由你的 [Z.ai CodePlan 订阅](https://z.ai/subscribe)和智能体配置提供。

> **前提条件**
>
> 在智能体外壳中配置 GLM-5.2 之前，你需要一个可用的 [Z.ai CodePlan 订阅](https://z.ai/subscribe)，并具备 GLM Coding Plan 访问权限。OpenAI 兼容的外壳还需要一个 Z.ai API key。Orca 不包含、也不转售 GLM 访问权限。

> **来源**
>
> 以下设置遵循 [Z.ai 最新的模型指南](https://docs.z.ai/devpack/latest-model)。provider 侧的最新细节请以那一页为准。

## Claude Code

Claude Code 从 `~/.claude/settings.json` 读取模型覆盖项。要在 Orca 中使用 GLM-5.2：

1. 打开 `~/.claude/settings.json`。
2. 添加或更新下面的 `env` 块。
3. 重启 Orca 中的 Claude Code 会话，加载新的环境。
4. 在 Claude Code 里运行 `/status`，确认当前生效的模型。

```
{
  "env": {
    "CLAUDE_CODE_AUTO_COMPACT_WINDOW": "1000000",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "glm-4.5-air",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "glm-5.2[1m]",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "glm-5.2[1m]"
  }
}
```

想用 GLM-5.2 的 1M 上下文变体时就加上 `[1m]` 后缀，并把 `CLAUDE_CODE_AUTO_COMPACT_WINDOW` 保持为 `1000000`，让 Claude Code 的压缩窗口与该上下文大小匹配。如果 Claude Code 提示 `[1m]` 模型不存在，请先更新 Claude Code 再试。

对于编码任务，Z.ai 建议用 `/effort` 把 Claude Code 的 effort 设为 `max`。Claude Code 较低的 effort 设置会映射到 GLM-5.2 的 high effort，而 `xhigh`、`max` 和 `ultracode` 映射到 GLM-5.2 的 max effort。

## OpenCode、Cline、Kilo Code、Roo Code 与 Droid

对于提供 OpenAI 兼容 provider 的智能体外壳：

1. 在 Orca 外部或内部打开该外壳的设置。
2. 选择 OpenAI 兼容的 provider 选项，如果外壳提供 Z.ai provider 选项则选它。
3. 把 base URL 设为 `https://api.z.ai/api/coding/paas/v4`。
4. 填入你的 Z.ai API key。
5. 把自定义模型名设为 `glm-5.2`。
6. 如果外壳提供上下文窗口字段，设为 `1000000`。
7. 除非该外壳明确说明这条 provider 路径支持图片，否则关闭图片支持。

保存后，从 Orca 的智能体选择器启动该外壳。Orca 会在选中的工作区里运行同样配置好命令的 CLI。

## OpenClaw

如果 OpenClaw 无法直接从它的 provider 模型列表中选择 GLM-5.2，就在 `~/.openclaw/openclaw.json` 里手动添加该模型。

把 `glm-5.2` 加入 `models.providers.zai.models`：

```
{
  "id": "glm-5.2",
  "name": "GLM-5.2",
  "reasoning": true,
  "input": ["text"],
  "cost": {
    "input": 0,
    "output": 0,
    "cacheRead": 0,
    "cacheWrite": 0
  },
  "contextWindow": 1000000,
  "maxTokens": 131072
}
```

然后设置默认的主模型：

```
{
  "model": {
    "primary": "zai/glm-5.2",
    "fallbacks": ["zai/glm-4.7"]
  }
}
```

并在 `agents.defaults.models` 下添加该模型：

```
{
  "models": {
    "zai/glm-5.2": { "alias": "GLM" },
    "zai/glm-4.7": {}
  }
}
```

重启 OpenClaw 网关：

```
openclaw gateway restart
```

然后从 Orca 启动 OpenClaw，或在 Orca 终端里运行 `openclaw tui`，确认 GLM-5.2 已生效。

关键规则很简单：在外壳存放 provider / 模型设置的地方配置 GLM-5.2，然后让 Orca 在正确的工作区里启动那个外壳。
