---
source_url: https://opencode.ai/docs/console/api/providers/
source_hash: sha256:bc3cb3e0f1072a21d9d5fbb5ae5df095d9bd2dae45a3bb5ef1c4aca810c4a28b
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# Providers API

每个连接到工作区的 [provider](../../providers/index.md) 都通过 Console 网关在各自的 URL 上提供服务。执行 `/connect` 后，OpenCode 会自动使用它；你也可以直接调用该 URL，以便从自己的工具中使用相同的 provider。Console 会在转发前添加 provider 凭据，因此 provider 密钥永远不会离开工作区。

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../chat/completions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4.1-flash",
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

## Provider URL

在 **Providers** 下的 provider 页面中复制 **Console API URL**。

```text
https://opencode.ai/inference/custom/<connection_id>
```

## 认证

将 `<token>` 替换为在 Console 中创建的[服务账号密钥](../index.md#service-accounts)。Console 会在转发前将其替换为该连接的凭据。

```text
Authorization: Bearer <token>
```

Console 还会从 `x-api-key`、`api-key` 或 `x-goog-api-key` 中读取密钥，因此将 provider SDK 指向 Console API URL 后即可工作。

## 端点

将 provider 的 API 路径追加到 Console API URL。Console 会将请求转发到该连接的 base URL，并原样返回 provider 的响应。

| 格式                 | 路径                                |
| -------------------- | --------------------------------- |
| Chat Completions     | `/chat/completions`               |
| Responses API        | `/responses`                      |
| Anthropic Compatible | `/messages`                       |
| Google Generative AI | `/models/<model>:generateContent` |
| Embeddings           | `/embeddings`                     |

按 provider 页面上显示的模型 ID 原样发送。当模型在上游具有不同的 API ID 时，Console 会对其进行重写。对连接上未启用的模型的请求会被拒绝。

### Chat Completions

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../chat/completions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4.1-flash",
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

### Responses API

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../responses" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-6.1-sol",
    "input": "Say hi"
  }'
```

### Anthropic Compatible

`max_tokens` 为必填项。

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../messages" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5-5",
    "max_tokens": 1024,
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

### Google Generative AI

模型和方法是路径的一部分。将 `:generateContent` 替换为 `:streamGenerateContent` 即可流式传输响应。

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../models/gemini-4-argon:generateContent" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{ "parts": [{ "text": "Say hi" }] }]
  }'
```

## 用量

请求会使用为每个模型设置的价格计入 [budgets](../../budgets/index.md)。provider 会就这些 token 向你计费。
