---
source_url: https://opencode.ai/docs/console/api/ai-sdk/
source_hash: sha256:5c693c6de4f9e23ef80d5ef15c82bd942b023ff762ccce0f240bfaba1ab95fce
translated_at: 2026-12-13T10:35:32+08:00
translation_version: 1
---

# AI SDK

[`@opencode/ai-sdk-provider`](https://www.npmjs.com/package/@opencode/ai-sdk-provider) 让你在 [AI SDK](https://ai-sdk.dev) 中调用 OpenCode 的模型。它按每个模型自己的 API 发送请求，并返回该请求的花费。

```bash
npm install @opencode/ai-sdk-provider ai
```

```ts
import { opencode } from "@opencode/ai-sdk-provider"
import { generateText } from "ai"

const { text } = await generateText({
  model: opencode("kimi-k3"),
  prompt: "Say hi",
})
```

## 认证

该 provider 从 `OPENCODE_API_KEY` 读取[个人 API key](../index.md#personal-api-keys)或[服务账号 key](../index.md#service-accounts)。要自己传入，用 `createOpenCode` 创建 provider。

```ts
import { createOpenCode } from "@opencode/ai-sdk-provider"

const opencode = createOpenCode({ apiKey: process.env.MY_OPENCODE_KEY })
```

## 模型

`opencode(model)` 接受[模型列表](../models/index.md)中的任意模型 ID。该包对 Claude 模型走 Messages，对 GPT 模型走 Responses，对 Gemini 模型走 `generateContent`，其余模型走 Chat Completions，也就是你手动调用时的同一批[端点](../inference/index.md#endpoints)。

```ts
opencode("glm-5.3")
opencode("deepseek-v4.1-flash")
opencode("claude-sonnet-5-5")
```

Embedding、图像和决策模型各有自己的方法。

```ts
opencode.embeddingModel("qwen3-embedding-8b")
opencode.imageModel("gemini-nano-banana-2.1")
opencode.decisionModel("jev-1.14")
```

## Go

`opencode.go(model)` 调用 [Go](../go/index.md) 模型并计入你的 Go 订阅。Go 要求每次对话带会话 ID：通过 `sessionId` 传入。

```ts
await generateText({
  model: opencode.go("glm-5.3"),
  prompt: "Say hi",
  providerOptions: { opencode: { sessionId: conversationID } },
})
```

要给所有请求用同一个会话 ID，把它传给 `createOpenCode({ sessionId })`。

## 已连接的 provider

`opencode.connection(id)` 用某个已[连接](../providers/index.md)的 provider 的 key 调用它的模型。连接 ID（`conn_...`）在该 provider 的 Console 页面上。

```ts
const openrouter = opencode.connection("conn_...")

await generateText({ model: openrouter("moonshotai/kimi-k3"), prompt: "Say hi" })
```

## 用量

每个响应都在 `providerMetadata.opencode.usage` 中带上该请求的花费，字段与 [Inference API 的成本](../inference/index.md#cost)相同，用 camelCase。流式响应在结束时给出。

```ts
const { providerMetadata } = await generateText({ model: opencode("kimi-k3"), prompt: "Say hi" })

providerMetadata?.opencode?.usage
// { cost: 0.00041, listCost: 0.00041, billingSource: "balance", tokens: { input: 12, output: 24, ... } }
```

`providerMetadata.opencode.requestId` 是 OpenCode 记录该请求时使用的 ID。联系支持时请一并提供。
