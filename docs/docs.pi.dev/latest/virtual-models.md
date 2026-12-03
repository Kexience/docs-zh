---
source_url: https://docs.pi.dev/latest/virtual-models
source_hash: sha256:5ab04dee3b3712b317522bb0784e28a3fef2e6b7fe1aeb1c1ca27778685a38f7
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 虚拟模型 [#virtual-models]

虚拟模型是一种可选择的模型，它为每个请求挑选一个物理模型。可以用它按任务、成本或对话状态路由。例如，路由器可以把简单问题发给小模型、把难题发给大模型，而用户只需选择一个模型。

虚拟模型由[扩展](extensions.md)注册。它们像其他模型一样出现在 `/model`、`--model`、作用域模型和设置中。虚拟模型可以列在任何提供商之下，包括拥有物理模型的提供商，例如 `openai-codex/auto`。

## 选择与分发 [#selection-and-dispatch]

虚拟模型选择一个模型和一个思考级别。路由器在每次请求时把该组合映射为物理组合：

```
selected (virtual model, virtual level)  ->  dispatched (physical model, physical level)
jev/auto:low                             ->  anthropic/claude-sonnet-4-5:high
```

虚拟思考级别是路由器的输入，其含义由路由器决定，不必对应某个推理预算。

Pi 把两个组合分开保存：

| | 选择 | 分发 |
|---|---|---|
| 记录于 | `model_change` 和 `thinking_level_change` 条目 | 每条助手消息：`provider`、`api`、`model`、`thinkingLevel` |
| 可见为 | `ctx.model`、`ctx.thinkingLevel`、`PI_MODEL`、`PI_REASONING_LEVEL`、`/model` | 每次回复的助手消息 |

提供商只会收到物理模型。助手消息记录物理模型，因此在不同的物理模型之间重放对话，效果与手动切换模型后相同。恢复会话时，Pi 从最新的 `model_change` 条目恢复虚拟选择。如果该虚拟模型已不再注册，Pi 回退到最近作答的物理模型。

在交互模式中，页脚会在选择项旁显示路由后的模型，例如 `auto • high → gpt-5.6-luna • medium`。`/session` 列出每个物理模型的费用。

上下文用量使用产生最新回复的物理模型的限制，即使该回复发生在切换到虚拟模型之前。若没有这样的回复，则使用虚拟模型声明的限制（如果有）。压缩检查相同的限制，并再次检查每个请求被路由到的模型的限制。如果该模型的上下文窗口对当前对话太小，Pi 会在发送请求前压缩；路由保持路由器所选的结果。

## 注册虚拟模型 [#register-a-virtual-model]

```typescript
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

export default function (pi: ExtensionAPI) {
  pi.registerVirtualModel({
    provider: "router",
    id: "auto",
    name: "Auto",
    thinkingLevels: ["low", "high"],
    route(request, ctx) {
      // Tool follow-ups and retries stay on the model that handled the turn.
      const sticky = request.failed ?? request.previous;
      if (request.reason !== "user" && sticky) {
        return { model: sticky.model, thinkingLevel: sticky.thinkingLevel ?? "medium" };
      }
      const id = request.thinkingLevel === "high" ? "claude-sonnet-4-5" : "claude-haiku-4-5";
      return { model: ctx.modelRegistry.find("anthropic", id)!, thinkingLevel: "medium" };
    },
  });
}
```

- `provider` 是该模型列在其下的提供商，可以是任意提供商 ID。一个提供商可以在其物理模型旁列出多个虚拟模型。在物理提供商上，当该提供商拥有凭据时虚拟模型可用；在没有任何提供商使用的 ID 下，它始终可用。
- `id` 不得是该提供商物理模型的 ID。如果目录刷新之后添加了同 ID 的物理模型，虚拟模型会隐藏它。
- `thinkingLevels` 列出可供选择的级别，默认为 `["off"]`。
- `contextWindow` 和 `maxTokens` 会在首次回复之前显示。未设置的限制为未知。
- `input` 列出可供选择的输入类型，默认是文本和图片；不支持图片的物理模型会收到占位符。

注册遵循与 `pi.registerProvider()` 相同的排队和重载规则。再次注册相同的提供商和 ID 会替换该虚拟模型。`pi.unregisterVirtualModel(provider, id)` 移除它；`pi.unregisterProvider()` 不会。SDK 代码无需扩展即可注册：`modelRuntime.registerVirtualModel(definition)`。

## 路由请求 [#route-requests]

`route(request, ctx)` 在使用虚拟模型的每个请求之前运行，返回 `{ model, thinkingLevel }`。模型可以是目录中任意物理模型，只要其提供商拥有凭据；用 `ctx.modelRegistry` 查找它。虚拟模型不能路由到另一个虚拟模型。Pi 会把思考级别钳制到返回模型的支持范围。

| 字段 | 含义 |
|---|---|
| `model`、`thinkingLevel` | 所选的虚拟模型及其级别 |
| `reason` | 发起请求的原因，见下文 |
| `previous` | `messages` 中最近一次成功回复的物理模型和思考级别 |
| `failed` | 对 `retry`：失败请求的物理模型、思考级别和助手 `message`，后者已不在 `messages` 中。消息携带 `stopReason` 和 `errorMessage`。路由本身失败时不存在 |
| `state` | 该会话分支上最近一次返回的路由器状态，见下文 |
| `messages` | 本次请求的对话，包括系统消息 |
| `signal` | 请求的中止信号 |

| `reason` | 请求 |
|---|---|
| `user` | 用户写下消息后的第一个请求，包括引导消息和后续消息 |
| `continuation` | 智能体循环中的其他请求，例如工具结果或扩展消息之后 |
| `retry` | 失败请求后的自动重试，包括因上下文溢出而压缩之后 |
| `direct` | 智能体循环之外的请求，例如压缩摘要或扩展调用 `ctx.modelRegistry.streamSimple()` |

对 `continuation` 返回 `previous`、对 `retry` 返回 `failed`，可保持提示词缓存和思考签名有效。允许在轮次之间切换模型，但会丢失提示词缓存。重试也可以切到另一个模型，例如当 `failed.message.errorMessage` 报告提供商过载或上下文溢出时。

如果 `route()` 抛出异常，或返回虚拟模型或没有凭据的模型，请求会以错误回复结束。

## 保存路由状态 [#keep-routing-state]

`route()` 可以在模型旁返回 `state`。Pi 把它存放在会话分支上，并在之后的请求中作为 `request.state` 传回。可用于转录未记录的决定，例如分类器结果或路由阶段：

```typescript
pi.registerVirtualModel<{ phase: "plan" | "build" }>({
  provider: "router",
  id: "phased",
  name: "Phased",
  route(request, ctx) {
    const state = request.state ?? { phase: "plan" };
    const id = state.phase === "plan" ? "claude-opus-4-5" : "claude-haiku-4-5";
    return { model: ctx.modelRegistry.find("anthropic", id)!, thinkingLevel: "medium", state };
  },
});
```

- 状态必须可 JSON 序列化。返回 `undefined` 或 `request.state` 本身会保持当前状态。
- Pi 会把返回的其他任何对象作为新状态保存，且发生在请求发送之前，即使它与当前状态相同。只在状态变化时返回新对象。若请求之后失败，状态仍保持已保存。
- 状态跟随会话树，因此分叉和 `/tree` 导航看到的是各自分支的状态。它能在压缩后保留。
- `direct` 请求没有状态，Pi 会忽略它们返回的状态。

转录已经记录了选择项和每个被分发的模型，`ctx.sessionManager.getBranch()` 可暴露两者。

路由器可以通过 `ctx.modelRegistry` 调用其他模型，例如用 `ctx.modelRegistry.findOfType("classifier", provider, id)` 得到的分类器模型调用 `ctx.modelRegistry.classify()`。该调用会增加本轮首个令牌之前的延迟。

完整路由示例见 [`jev-router.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/jev-router.ts)。它用 Jev 分类器选择的强大 OpenAI Codex 模型做规划，让该模型完成第一次编辑，然后切换到更便宜的模型一次，接受一次提示词缓存未命中。它把阶段保存为路由器状态。
