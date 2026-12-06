---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/turbopackGc
source_hash: sha256:cd58e16c3c3349468170dc33cc8bd685bd7eec79d5e0468e3a1d8c0d4ed03468
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# turbopackGc

> 此功能目前处于实验阶段，可能发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上反馈意见。

`experimental.turbopackGc` 选项控制 Turbopack 内存缓存和[持久化缓存](./turbopackFileSystemCache.md)的垃圾回收。垃圾回收默认启用。要禁用它，请把该选项设为 `false`：

**TypeScript**

```ts highlight={5} title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    turbopackGc: false,
  },
}

export default nextConfig
```

**JavaScript**

```js highlight={4} title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    turbopackGc: false,
  },
}

module.exports = nextConfig
```

## 参考

`turbopackGc` 默认为 `true`，接受布尔值或对象：

| 值                               | 说明                                                     |
| -------------------------------- | -------------------------------------------------------- |
| `false`                          | 禁用垃圾回收。                                           |
| `true`                           | 使用默认时序启用垃圾回收。                               |
| `{ minProgressMs?, rootTtlMs? }` | 启用垃圾回收并覆盖一个或多个默认时序。                   |

启用后，Turbopack 会从内存及其持久化缓存中移除不可达的工作。该选项在使用 Turbopack 的 `next dev` 和 `next build` 中都会生效。

> **Good to know:**
>
> - 垃圾回收需要 [Turbopack 文件系统缓存](./turbopackFileSystemCache.md)。当当前命令的缓存被禁用时，该选项不会产生任何效果。
> - 在长时间运行的读写会话中，当 [`turbopackMemoryEviction`](./turbopackMemoryEviction.md) 设为 `false` 时，Turbopack 会禁用垃圾回收。

### 选项

对象形式接受以下属性：

| 属性            | 类型                  | 默认值                | 说明                                                                              |
| --------------- | --------------------- | --------------------- | --------------------------------------------------------------------------------- |
| `minProgressMs` | 非负 `number`         | `100`                 | 一次垃圾回收在响应中断之前运行的最短时间。                                        |
| `rootTtlMs`     | 非负 `number`         | `259200000`（3 天）   | 一个垃圾回收集合根在 Turbopack 移除它之前可以保持未锚定的时间。                   |

以下配置让一次垃圾回收至少运行 200 毫秒后才让出，并在一天后使未锚定的根过期：

**TypeScript**

```ts highlight={5-8} title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    turbopackGc: {
      minProgressMs: 200,
      rootTtlMs: 24 * 60 * 60 * 1000,
    },
  },
}

export default nextConfig
```

**JavaScript**

```js highlight={4-7} title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    turbopackGc: {
      minProgressMs: 200,
      rootTtlMs: 24 * 60 * 60 * 1000,
    },
  },
}

module.exports = nextConfig
```

## 版本历史

| 版本      | 变更                                                   |
| --------- | ------------------------------------------------------ |
| `v16.5.0` | `experimental.turbopackGc` 默认启用。                  |
| `v16.4.0` | 新增 `experimental.turbopackGc` 配置选项。             |

- [turbopackFileSystemCache](./turbopackFileSystemCache.md)：了解如何为 Turbopack 构建启用和配置文件系统缓存
- [turbopackMemoryEviction](./turbopackMemoryEviction.md)：了解如何控制 Turbopack 针对持久化缓存的内存驱逐策略。
