---
source_url: https://omp.sh/docs/usage
source_hash: sha256:8576172e861eba71f69ffdc9ab6c982807a68afadddeb212945a3baeebb94e63
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 速度、用量与成本

> 用服务层级调整响应速度、跟踪套餐限额与已存的重置次数、在多个账号间轮换，并监控支出。

omp 让你直接控制 provider 以多快速度服务请求、订阅额度怎么花，以及一个会话花多少钱。速度开关对当前会话立即生效；持久化的层级设置、账号轮换和支出上限在交互式和自动化里都有效。

可以立刻运行的常用命令：

```text
/fast            # toggle faster priority serving for the active model
/slow            # toggle lower-cost flex serving (or Anthropic low priority)
/usage           # view current plan limits and reset timers
```

从 shell：

```sh
omp usage
omp --warn-cost 5 --max-cost 15 "Refactor the test suite"
```

## 用 `/fast`、`/ultrafast` 和 `/slow` 改变速度

速度命令为当前会话切换 provider 的服务层级，不改动你已保存的设置。不带参数运行会切换该模式；传 `on` 或 `off` 显式设置（`/slow` 还接受 `status`）。

| 命令 | 通俗效果 | 支持的 provider |
|---|---|---|
| `/fast [on\|off]` | 请求 provider 的优先/快速通道。响应更快，token 价格更高或套餐消耗更快。 | OpenAI / Codex（`priority`）、直连 Anthropic（受支持的 Claude 模型上 `speed: "fast"`；Bedrock/Vertex 上忽略）、Google Gemini API 与 Vertex（`priority`）、Devin 快速通道 |
| `/ultrafast [on\|off]` | 在宣传支持时请求最低延迟的服务层级。旧的 `/fast ultra` 也会打开它。 | 受支持的 OpenAI API 预览模型和 Codex/中继模型 |
| `/slow [on\|off\|status]` | 用延迟换更低的成本或更长的可用性。 | OpenAI 与 Google（`flex` 层级：更便宜、更慢）；Anthropic 订阅（在 Anthropic 提供时，撞到会话限额后以低优先级继续） |

如果服务某轮的 OpenAI/Codex 账号拒绝更快的层级，omp 会用标准速度重试该轮，而不是失败。

### 用通俗的话讲服务层级

你可以在 `/settings` 或 `~/.omp/agent/config.yml` 里为每个 provider 系列设置默认服务层级，让新会话自动从该层级开始：

| 层级值 | 含义 | 适用于 |
|---|---|---|
| `none` | 省略服务层级参数（provider 标准行为）。 | 所有系列（默认） |
| `auto` | 让 provider 挑它的默认层级。 | OpenAI |
| `default` | 标准优先级处理。 | OpenAI |
| `flex` | 有闲置容量时成本更低、延迟更高。 | OpenAI、Google |
| `scale` | 有额度时使用 OpenAI Scale Tier 额度。 | OpenAI |
| `priority` | 处理更快，成本更高或配额消耗更快。 | OpenAI、Anthropic、Google、Devin |
| `ultrafast` | 在可用时提供最低延迟服务。 | OpenAI |

配置示例：

```yaml
tier:
  openai: priority
  google: flex
  subagent: inherit   # tracks the main session's live /fast state
  advisor: none       # keep advisor calls on standard speed
```

对 OpenAI 模型的单次启动，传 `--service-tier <value>`（例如 `omp --service-tier flex`）。

### Anthropic 慢速模式

在 Claude 订阅上，`/slow on` 会设置 `providers.anthropic.slowMode: auto`。当你的会话撞到 5 小时限额且 Anthropic 提供低优先级通道时，omp 会在短暂的收尾额度之后自动切过去。你的每周限额仍然生效，响应可能在等待空闲容量时暂停。运行 `/slow off` 回到标准行为。

## 查看用量限额与历史

在会话里运行 `/usage`（或 `/usage show`）查看已认证账号的实时配额窗口、剩余额度、套餐层级和重置倒计时（例如 Claude 的 5 小时/每周/额外用量计量、ChatGPT/Codex 的 5 小时/每周/Spark 计量、Kiro 的月度/赠送/加购额度、ClinePass 窗口、GitHub Copilot 和 LiteLLM）。

从 shell 里，`omp usage` 打印同样的明细，并有额外的报告选项：

```sh
omp usage                         # live breakdown across all providers
omp usage --provider anthropic    # filter to one provider
omp usage --redact                # shorten emails/IDs for sharing screenshots
omp usage --json                  # machine-readable output
omp usage --history --days 30     # recorded hourly usage-limit snapshots
omp usage clients --days 30       # per-machine / per-app token burn (broker/gateway)
omp usage accounts                # OAuth identity keys for account pools (no tokens)
omp usage invalidate              # clear cached usage reports
```

> **注意：** 用量报告取决于各 provider 暴露了什么。不公布配额数字的 provider——例如 Google AI Ultra——不会出现在 `/usage` 里。

## 消耗已保存的限流重置

当你的 ChatGPT（Codex）或 Claude 订阅有已保存的限流重置额度时，可以在会话里或 shell 里列出或兑换它们：

```sh
omp usage reset                # list saved resets with each account's <provider>/<id>
omp usage reset codex/3        # spend one saved reset on account 3
```

在会话里运行 `/usage reset` 打开选择器，或运行 `/usage reset <provider>/active` 在当前账号上消耗一次重置。

你也可以让 omp 在账号因长时间等待被阻塞时自动兑换已存重置，或抢救即将过期的额度。Codex（`codexResets.*`）和 Claude（`claudeResets.*`）分别独立配置，每个窗口（`autoRedeem5h`、`autoRedeemWeekly`，以及 `claudeResets.autoRedeemFable`）默认都是 `unset`：

- `unset` —— 交互式运行前先询问；无头运行中绝不消耗。
- `yes` —— 不需要询问，自动消耗符合条件的重置。
- `no` —— 该窗口从不消耗重置。

## 跨多账号轮换

如果你在同一个 provider 上持有多个订阅、组织或工作区——例如个人 Claude Max 账号加一个 Team 席位，或两个 ChatGPT 工作区——再运行一次 `/login <provider>` 并逐个登录。

omp 会自动：

- 把需要特定套餐的模型（例如 Pro 上的 Codex `-spark` 模型）路由到有资格的账号；
- 按剩余额度在账号间分摊负载；以及
- 某个账号撞到限流时轮换到下一个健康账号。

若想在撞到硬性上限*之前*就切换账号（然后切换配置的兜底模型），启用用量感知兜底：

```yaml
retry:
  usageAwareFallback: true
  usageReservePct: 10
  usageReservePolicy: confirm   # confirm | auto | fail-closed
```

当你希望某些子代理只使用一部分 OAuth 账号时，把它们在 `task.agentAccountPools` 里列出的身份键（来自 `omp usage accounts`）填进去：

```yaml
task:
  agentAccountPools:
    reviewer:
      anthropic:
        - "email:you@company.com|org:org-team"
```

被限定的 provider 对该智能体只使用列出的账号，绝不回退到 API key。

## 跟踪并限制成本

omp 在主会话及其子代理上跟踪 token 用量和实测成本：

- **状态栏：** 内置的 `cost` 片段显示正在运行的会话支出（包含在默认状态栏预设里；自定义片段见[主题与状态栏](themes.md)）。
- **智能体中心（`Alt+A`）：** 显示每个子代理的 token、请求数、活跃时长和实测成本。
- **本地统计仪表板：** 在会话里运行 `/stats`（或从 shell 运行 `omp stats`），打开一个本地网页仪表板，汇总你已保存会话的 token 用量和成本。
- **支出上限：** 传 `--warn-cost <usd>` 在会话总支出（含子代理）达到阈值时警告一次，传 `--max-cost <usd>` 在达到上限后停止发送新的模型请求（已在飞行中的请求会完成；`--print` 模式以退出码 `3` 退出）。

```sh
omp --print --warn-cost 2 --max-cost 5 "Update the API client and run tests"
```

### 提示词缓存与缓存预热

提示词缓存能降低长会话的延迟和 token 成本。有两个设置控制 omp 在受支持的 provider（Anthropic、Bedrock、OpenRouter、OpenAI）上如何管理缓存生命周期：

- `providers.cacheRetention`（默认 `auto`，可选 `short`、`long`、`none`）：`auto` 使用 provider 默认值（Anthropic OAuth 订阅 1 小时，API key 5 分钟）；`long` 在支持处请求更长 TTL；`none` 关闭提示词缓存。
- `providers.cacheWarming`（默认 `idle`，可选 `streaming`、`off`）：在热提示词前缀过期前不久刷新它，这样多步工具运行或短暂停顿不必再付完整的缓存写入成本。如果你完全不想在轮次之间发后台保活请求，设为 `off`。

## 设置

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `tier.openai` | `none` | OpenAI / Codex 默认服务层级（`none`、`auto`、`default`、`flex`、`scale`、`priority`、`ultrafast`）。 |
| `tier.anthropic` | `none` | 直连 Anthropic 的默认层级（`none`、`priority`）。 |
| `tier.google` | `none` | Gemini API / Vertex 默认层级（`none`、`flex`、`priority`）。 |
| `tier.devin` | `none` | Devin 默认层级（`none`、`priority`）。 |
| `tier.subagent` | `inherit` | 子代理的服务层级（`inherit` 跟随主会话的实时层级）。 |
| `tier.advisor` | `none` | advisor 模型的服务层级。 |
| `providers.anthropic.slowMode` | `off` | `auto` 在会话限额时启用 Anthropic 低优先级继续（由 `/slow` 切换）。 |
| `codexResets.autoRedeem5h` / `autoRedeemWeekly` | `unset` | 已保存 Codex 重置的自动兑换同意（`unset`、`yes`、`no`）。 |
| `codexResets.minBlockedMinutes` | `60` | 自动兑换 Codex 重置前的最短等待分钟数。 |
| `codexResets.keepCredits` | `0` | 保留在储备中的最少已存 Codex 重置数。 |
| `codexResets.expirySalvage` | `true` | 在 Codex 重置失效前消耗它们（在 `codexResets.salvageHorizonHours` 内，默认 `12`）。 |
| `claudeResets.autoRedeem5h` / `autoRedeemWeekly` / `autoRedeemFable` | `unset` | 已保存 Claude 重置的自动兑换同意（`unset`、`yes`、`no`）。 |
| `claudeResets.minBlockedMinutes` | `60` | 自动兑换 Claude 重置前的最短等待分钟数。 |
| `claudeResets.keepCredits` | `0` | 保留在储备中的最少已存 Claude 重置数（抢救视野 `claudeResets.salvageHorizonHours`，默认 `12`）。 |
| `providers.cacheRetention` | `auto` | 提示词缓存保留策略（`auto`、`short`、`long`、`none`）。 |
| `providers.cacheWarming` | `idle` | 后台提示词缓存刷新模式（`idle`、`streaming`、`off`）。 |
| `task.agentAccountPools` | `{}` | 把指定子代理限制到特定 OAuth 账号身份键。 |

## 故障排查

| 症状 | 解决方式 |
|---|---|
| `Fast mode is unavailable for the current model.` | 当前模型或 provider 路线不支持优先/快速服务（例如 Bedrock 或 Vertex 上的 Claude）。换个模型，或以标准速度运行。 |
| `/usage` 里缺少你已登录的某个 provider | 该 provider 不暴露配额 API（比如 Google AI Ultra 或标准按量付费 API key）。若受支持的 provider 显示过期数字，运行 `omp usage invalidate`。 |
| 某个模型的成本显示 `$0` | 标记为 **included** 的订阅套餐，或没有定价元数据的自定义模型，不会报告按 token 的美元计费。 |
| `omp --max-cost` 结束时略高于上限 | 越过上限时已在飞行中的请求会被允许完成，之后 omp 才停止发送新请求。 |

## 相关

- [模型与角色](roles.md)：配置兜底链和 `retry.usageAwareFallback`。
- [Provider](providers.md)：连接多个账号并查看各 provider 的套餐限额。
- [凭据与密钥](secrets.md)：管理已保存账号，并用 auth broker 集中跟踪用量。
- [主题与状态栏](themes.md)：在底部显示或隐藏 `cost` 与 `usage` 片段。
