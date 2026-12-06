---
source_url: https://nextjs.org/docs/app/guides/instrumentation
source_hash: sha256:4ce50f21e7cb074129e53d7551edcf7bde90ebfe19b4f3f851c5340c6f4b3c00
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何设置 instrumentation

instrumentation 是指用代码把监控和日志工具集成到应用中的过程。这让你可以跟踪应用的性能和运行行为，并在生产环境中调试问题。

## 约定

要设置 instrumentation，请在项目的**根目录**（如果使用 [`src`](../api-reference/file-conventions/src-folder.md)文件夹，则放在其中）创建 `instrumentation.ts|js` 文件。

然后，在该文件中导出一个 `register` 函数。当新的 Next.js 服务器实例启动时，这个函数会被调用**一次**，并且必须在服务器准备好处理请求之前完成。

例如，要在 Next.js 中使用 [OpenTelemetry](https://opentelemetry.io/)和 [@vercel/otel](https://vercel.com/docs/tracing/instrumentation)：

**TypeScript**

```ts title="instrumentation.ts" 
import { registerOTel } from '@vercel/otel'

export function register() {
  registerOTel('next-app')
}
```

**JavaScript**

```js title="instrumentation.js" 
import { registerOTel } from '@vercel/otel'

export function register() {
  registerOTel('next-app')
}
```

完整实现参见[配合 OpenTelemetry 使用 Next.js 的示例](https://github.com/vercel/next.js/tree/canary/examples/with-opentelemetry)。

> **Good to know:**
>
> - `instrumentation` 文件应放在项目根目录，而不是 `app` 或 `pages` 目录内。如果你使用 `src` 文件夹，请把该文件放在 `src` 内，与 `pages` 和 `app` 并列。
> - 如果你使用 [`pageExtensions` 配置项](../api-reference/config/next-config-js/pageExtensions.md)添加后缀，还需要同时更新 `instrumentation` 的文件名以匹配。

## 示例

### 导入带有副作用的文件

有时，由于某个文件会产生的副作用，在你的代码中导入它可能很有用。例如，你可能导入一个定义了若干全局变量的文件，但从不在代码中显式使用导入的文件。你仍然可以访问该包声明的全局变量。

我们建议在 `register` 函数内使用 JavaScript 的 `import` 语法导入文件。下面的示例演示了在 `register` 函数中使用 `import` 的基本用法：

**TypeScript**

```ts title="instrumentation.ts" 
export async function register() {
  await import('package-with-side-effect')
}
```

**JavaScript**

```js title="instrumentation.js" 
export async function register() {
  await import('package-with-side-effect')
}
```

> **Good to know:**
>
> 我们建议在 `register` 函数内部导入文件，而不是在文件顶部导入。这样，你可以把所有副作用集中放在代码中的一个位置，并避免在文件顶部全局导入带来的意外后果。

### 导入特定运行时专用代码

Next.js 会在所有环境中调用 `register`，因此请务必条件性地导入任何不支持特定运行时（例如 [Edge 或 Node.js](../api-reference/edge.md)）的代码。你可以使用 `NEXT_RUNTIME` 环境变量获取当前环境：

**TypeScript**

```ts title="instrumentation.ts" 
export async function register() {
  if (process.env.NEXT_RUNTIME === 'nodejs') {
    await import('./instrumentation-node')
  }

  if (process.env.NEXT_RUNTIME === 'edge') {
    await import('./instrumentation-edge')
  }
}
```

**JavaScript**

```js title="instrumentation.js" 
export async function register() {
  if (process.env.NEXT_RUNTIME === 'nodejs') {
    await import('./instrumentation-node')
  }

  if (process.env.NEXT_RUNTIME === 'edge') {
    await import('./instrumentation-edge')
  }
}
```

## 进一步了解 Instrumentation

- [instrumentation.js](../api-reference/file-conventions/instrumentation.md)：instrumentation.js 文件的 API 参考。
