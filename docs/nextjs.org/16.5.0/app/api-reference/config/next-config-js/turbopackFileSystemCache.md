---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/turbopackFileSystemCache
source_hash: sha256:a511d93cefac8c50050f6fe179d6bee6c78ef2dca2e34e0b44a6b7921e5455cd
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Turbopack 文件系统缓存

## 用法

Turbopack 文件系统缓存让 Turbopack 在多次 `next dev` 或 `next build` 命令之间减少工作量。启用后，Turbopack 会在多次运行之间于 `.next` 目录下保存并恢复数据，这可以大幅加快后续构建和开发会话。

有两个选项控制该缓存，一个用于 `next dev`，一个用于 `next build`。两者都默认启用：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    turbopackFileSystemCacheForDev: true,
    turbopackFileSystemCacheForBuild: true,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    turbopackFileSystemCacheForDev: true,
    turbopackFileSystemCacheForBuild: true,
  },
}

module.exports = nextConfig
```

## 选项

- **`turbopackFileSystemCacheForDev`**（默认：`true`）：把 `next dev` 下 Turbopack 的工作缓存在 `.next/dev/cache/turbopack`。重启开发服务器会复用上一次的编译结果。
- **`turbopackFileSystemCacheForBuild`**（默认：`true`）：把 `next build` 下 Turbopack 的工作缓存在 `.next/cache/turbopack`。后续构建会热启动。参见[构建环境](#build-environments)。

把任一选项设为 `false` 即可退出。

## 构建环境

构建缓存位于 `.next/cache`。只有在每次构建前恢复该目录，构建才会变快。

- **自托管构建**：在多次构建之间复用同一个工作目录。容器化构建从干净的层开始，除非你显式缓存或挂载 `.next/cache`，否则不会把它带过来。
- **CI 提供商**：为 `.next/cache` [配置构建缓存](../../../guides/ci-build-caching.md)。

如果你的构建环境从不保留 `.next/cache`，请设置 `turbopackFileSystemCacheForBuild: false`，以避免写入一个不会被读取的缓存。

## 版本历史

| 版本      | 变更                                                          |
| --------- | ------------------------------------------------------------- |
| `v16.3.0` | 构建默认启用文件系统缓存                                      |
| `v16.1.0` | 开发默认启用文件系统缓存                                      |
| `v16.0.0` | Beta 版本发布，为构建和开发提供独立的标志                     |
| `v15.5.0` | 持久化缓存在 canary 版本上作为实验性功能发布                  |

- [turbopackGc](./turbopackGc.md)：配置 Turbopack 从内存和持久化缓存中移除不可达的工作。
