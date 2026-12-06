---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/turbopackPluginRuntimeStrategy
source_hash: sha256:6be98425324d4ee7102e10f3508e240c99f2260fe2b1253c9d385de27dcdd3d9
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# turbopackPluginRuntimeStrategy

> 此功能目前处于实验阶段，可能发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上反馈意见。

`experimental.turbopackPluginRuntimeStrategy` 选项决定 Turbopack 是在子进程还是在 worker 线程中运行 Node.js 求值。

**TypeScript**

```ts highlight={5} title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    turbopackPluginRuntimeStrategy: 'workerThreads',
  },
}

export default nextConfig
```

**JavaScript**

```js highlight={4} title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    turbopackPluginRuntimeStrategy: 'workerThreads',
  },
}

module.exports = nextConfig
```

该运行时负责执行基于 Node.js 的工具，包括 [webpack loader](./turbopack.md#configuring-webpack-loaders)、Babel 和 PostCSS。

## 参考

| 值                     | 默认 | 说明                                                                                                                                                   |
| ---------------------- | ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `'childProcesses'`     | 是   | 在子进程池中运行 Node.js 求值，并通过 socket 与它们通信。                                                                                              |
| `'workerThreads'`      | 否   | 在 Next.js 进程内的 worker 线程中运行 Node.js 求值。与子进程池相比，这可以减少内存和 CPU 开销。                                                        |
| `'forceWorkerThreads'` | 否   | 即使当前 Node.js 版本受下文所述的 worker 线程拆卸问题影响，也使用 worker 线程。这可能导致进程中止。                                                   |

## Node.js 兼容性

在 Node.js 24.13.1 及更高版本上，当 worker 退出时如果某个原生插件还有活跃的 Node-API 线程安全函数，一个 [Node.js worker 线程拆卸问题](https://github.com/nodejs/node/issues/65100)可能导致进程中止。

在受影响的 Node.js 版本上把 `turbopackPluginRuntimeStrategy` 设为 `'workerThreads'` 时，Next.js 会打印一条警告并回退到 `'childProcesses'`。设置 `'forceWorkerThreads'` 可以绕过该回退，但存在进程中止的风险。

## 版本历史

| 版本      | 变更                                                                      |
| --------- | ------------------------------------------------------------------------- |
| `v16.4.0` | 新增 `experimental.turbopackPluginRuntimeStrategy` 配置选项。             |

- [turbopack](./turbopack.md)：使用 Turbopack 特有的选项配置 Next.js
