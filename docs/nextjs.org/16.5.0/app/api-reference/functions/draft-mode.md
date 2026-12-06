---
source_url: https://nextjs.org/docs/app/api-reference/functions/draft-mode
source_hash: sha256:b2cb4a2c1bc5d1886e65f4b763d392845b3f008ffe622e7bfb69aa510492486c
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# draftMode

`draftMode` 是一个**异步**函数，允许你启用和禁用[草稿模式](../../guides/draft-mode.md)，并可在[服务器组件](../../getting-started/server-and-client-components.md)中检查草稿模式是否已启用。

**TypeScript**

```tsx title="app/page.tsx" 
import { draftMode } from 'next/headers'

export default async function Page() {
  const { isEnabled } = await draftMode()
}
```

**JavaScript**

```jsx title="app/page.js" 
import { draftMode } from 'next/headers'

export default async function Page() {
  const { isEnabled } = await draftMode()
}
```

## 参考

以下方法和属性可用：

| 方法      | 说明                                                                       |
| ----------- | --------------------------------------------------------------------------------- |
| `isEnabled` | 布尔值，表示草稿模式是否已启用。                          |
| `enable()`  | 通过在路由处理器中设置 cookie（`__prerender_bypass`）来启用草稿模式。 |
| `disable()` | 通过在路由处理器中删除 cookie 来禁用草稿模式。                      |

## Good to know

- `draftMode` 是一个**异步**函数，返回 promise。你必须使用 `async/await` 或 React 的 [`use`](https://react.dev/reference/react/use) 函数。
  - 在 14 及更早版本中，`draftMode` 是同步函数。为帮助保持向后兼容，在 Next.js 15 中你仍然可以同步访问它，但这一行为将来会被废弃。
- 每次运行 `next build` 都会生成一个新的绕过 cookie 值。这确保绕过 cookie 无法被猜出。
- 要在本地通过 HTTP 测试草稿模式，你的浏览器需要允许第三方 cookie 和本地存储访问。
- [`isEnabled`](#checking-if-draft-mode-is-enabled) 可以在[缓存指令](../directives/use-cache.md)作用域内读取。而 `cookies()`、`headers()` 等其他运行时 API 即使在草稿模式激活时也不允许在缓存指令作用域内使用。
- 在缓存指令作用域内调用 `enable()` 或 `disable()` 会抛出错误。
- 草稿模式启用时，缓存指令作用域下的所有函数和组件都会在每个请求中重新执行，结果不会保存到缓存。这确保草稿内容始终是最新的。

## 示例

### 启用草稿模式

要启用草稿模式，新建一个[路由处理器](../file-conventions/route.md)并调用 `enable()` 方法：

**TypeScript**

```tsx title="app/draft/route.ts" 
import { draftMode } from 'next/headers'

export async function GET(request: Request) {
  const draft = await draftMode()
  draft.enable()
  return new Response('Draft mode is enabled')
}
```

**JavaScript**

```js title="app/draft/route.js" 
import { draftMode } from 'next/headers'

export async function GET(request) {
  const draft = await draftMode()
  draft.enable()
  return new Response('Draft mode is enabled')
}
```

### 禁用草稿模式

默认情况下，关闭浏览器时草稿模式会话就会结束。

要手动禁用草稿模式，在[路由处理器](../file-conventions/route.md)中调用 `disable()` 方法：

**TypeScript**

```tsx title="app/draft/route.ts" 
import { draftMode } from 'next/headers'

export async function GET(request: Request) {
  const draft = await draftMode()
  draft.disable()
  return new Response('Draft mode is disabled')
}
```

**JavaScript**

```js title="app/draft/route.js" 
import { draftMode } from 'next/headers'

export async function GET(request) {
  const draft = await draftMode()
  draft.disable()
  return new Response('Draft mode is disabled')
}
```

然后发送一个请求来调用该路由处理器。如果通过 [`<Link>` 组件](../components/link.md)调用该路由，你必须传入 `prefetch={false}`，以免在预取时意外删除 cookie。

### 检查草稿模式是否已启用

你可以用 `isEnabled` 属性检查服务器组件中草稿模式是否已启用：

**TypeScript**

```tsx title="app/page.tsx" 
import { draftMode } from 'next/headers'

export default async function Page() {
  const { isEnabled } = await draftMode()
  return (
    <main>
      <h1>My Blog Post</h1>
      <p>Draft Mode is currently {isEnabled ? 'Enabled' : 'Disabled'}</p>
    </main>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import { draftMode } from 'next/headers'

export default async function Page() {
  const { isEnabled } = await draftMode()
  return (
    <main>
      <h1>My Blog Post</h1>
      <p>Draft Mode is currently {isEnabled ? 'Enabled' : 'Disabled'}</p>
    </main>
  )
}
```

## 版本历史

| 版本      | 变更                                                                                                  |
| ------------ | -------------------------------------------------------------------------------------------------------- |
| `v15.0.0-RC` | `draftMode` 现在是异步函数。提供了[自动化迁移脚本（codemod）](../../guides/upgrading/codemods.md#150)。 |
| `v13.4.0`    | 引入 `draftMode`。                                                                                  |

## 下一步

通过这份分步指南了解如何使用草稿模式。

- [草稿模式](../../guides/draft-mode.md)：为某个请求绕过 Next.js 缓存，让编辑者可以预览无头 CMS 中尚未发布的内容。
