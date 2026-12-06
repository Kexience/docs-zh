---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/turbopackMemoryEviction
source_hash: sha256:138f7cc1ae0d7b67599c4601d6c13e4bd27204879251a581b93b37229a41a1a3
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Turbopack 内存驱逐

## 用法

`turbopackMemoryEviction` 控制 Turbopack 在启用持久化（文件系统）缓存时是否回收内存。在 Turbopack 把缓存快照写入磁盘后，它可以把这些数据的内存副本“驱逐”出去，并在需要时从磁盘重新加载。

目前有三个选项：

- `false`：从不驱逐。缓存数据会在进程的整个生命周期内保留在内存中。
- `'auto'`（默认）：只有在自上次驱逐以来已分配足够多的内存、值得这样做时，才在快照后驱逐。它借助阈值和操作系统反馈的内存压力来决策。
- `'full'`：每次写入磁盘时都把尽可能多的数据从内存中驱逐出去。

> **Good to know:**
>
> 该选项仅在启用[文件系统缓存](./turbopackFileSystemCache.md)的 `next dev` 会话中生效，因为驱逐依赖数据已持久化到磁盘。它属于实验性功能，正在积极开发中。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    turbopackMemoryEviction: 'auto',
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    turbopackMemoryEviction: 'auto',
  },
}

module.exports = nextConfig
```

## 版本变更

| 版本      | 变更                                                |
| --------- | --------------------------------------------------- |
| `v16.3.0` | `turbopackMemoryEviction` 作为实验性功能发布。      |
