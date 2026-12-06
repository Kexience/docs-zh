---
source_url: https://nextjs.org/docs/app/api-reference/adapters/implementing-ppr-in-an-adapter
source_hash: sha256:af77bcef430dc00625d39bcca87ef0842efd6dd6604530fa1a6854007b997bd3
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 在适配器中实现 PPR

对于部分预渲染的应用路由，`onBuildComplete` 会提供你所需的数据来填充并恢复 PPR：

- `outputs.prerenders[].fallback.filePath`：生成的 fallback 外壳的路径（例如 HTML）
- `outputs.prerenders[].fallback.postponedState`：用于恢复渲染的序列化 postponed 状态

## 1. 在构建时填充外壳 + postponed 状态

```ts title="my-adapter.ts"
import { readFile } from 'node:fs/promises'

async function seedPprEntries(outputs: AdapterOutputs) {
  for (const prerender of outputs.prerenders) {
    const fallback = prerender.fallback
    if (!fallback?.filePath || !fallback.postponedState) continue

    const shell = await readFile(fallback.filePath, 'utf8')
    await platformCache.set(prerender.pathname, {
      shell,
      postponedState: fallback.postponedState,
      initialHeaders: fallback.initialHeaders,
      initialStatus: fallback.initialStatus,
      initialRevalidate: fallback.initialRevalidate,
      initialExpiration: fallback.initialExpiration,
    })
  }
}
```

## 2. 运行时流程：提供缓存外壳并在后台恢复渲染

在处理请求时，你可以流式返回单个响应，它由以下两部分拼接而成：

1. 缓存的 HTML 外壳流
2. 恢复后的渲染流（在使用 postponed 状态调用 `handler` 之后生成）

```text
Client
  | GET /ppr-route
  v
Adapter Router
  |
  |-- read cached shell + postponedState ---> Platform Cache
  |<------------- cache hit -----------------|
  |
  |-- create responseStream = concat(shellStream, resumedStream)
  |
  |-- start piping shellStream ------------> Client (first bytes)
  |
  |-- invoke handler(req, res, { requestMeta: { postponed } })
  |   -------------------------------------> Entrypoint (handler)
  |   <------------------------------------- resumed chunks/cache entry
  |
  |-- append resumed chunks to resumedStream
  |
  '-- client receives one HTTP response:
      [shell bytes........][resumed bytes........]
```

## 3. 使用 `requestMeta.onCacheEntryV2` 更新缓存

当查找或生成响应缓存条目时会调用 `requestMeta.onCacheEntryV2`。可使用它持久化更新后的外壳/postponed 数据。

> **Note:**
>
> - `requestMeta.onCacheEntry` 仍然可用，但已弃用。
> - 优先使用 `requestMeta.onCacheEntryV2`。
> - 如果你的适配器使用了内部的 `onCacheCallback` 抽象，请将其接到 `requestMeta.onCacheEntryV2`。

```ts title="my-adapter.ts"
await handler(req, res, {
  waitUntil,
  requestMeta: {
    postponed: cachedPprEntry?.postponedState,
    onCacheEntryV2: async (cacheEntry, meta) => {
      if (cacheEntry.value?.kind === 'APP_PAGE') {
        const html =
          cacheEntry.value.html &&
          typeof cacheEntry.value.html.toUnchunkedString === 'function'
            ? cacheEntry.value.html.toUnchunkedString()
            : null

        await platformCache.set(meta.url || req.url || '/', {
          shell: html,
          postponedState: cacheEntry.value.postponed,
          headers: cacheEntry.value.headers,
          status: cacheEntry.value.status,
          cacheControl: cacheEntry.cacheControl,
        })
      }

      // Return true only if your adapter already wrote the response itself.
      return false
    },
  },
})
```

```text
Entrypoint (handler)
  | onCacheEntryV2(cacheEntry, { url })
  v
requestMeta.onCacheEntryV2 callback
  |
  |-- if APP_PAGE ---> persist html + postponedState + headers ---> Platform Cache
  |
  '-- return false: continue normal Next.js response flow
      return true:  adapter already handled response (short-circuit)
```
