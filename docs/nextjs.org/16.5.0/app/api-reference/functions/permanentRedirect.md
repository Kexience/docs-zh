---
source_url: https://nextjs.org/docs/app/api-reference/functions/permanentRedirect
source_hash: sha256:ca3a2e22adf8b6ba2036375166c02b5d89d0a6e0808f0820027c2d3b862d27d1
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# permanentRedirect

`permanentRedirect` 函数让你可以把用户重定向到另一个 URL。`permanentRedirect` 可以在服务器组件、客户端组件、[路由处理器](../file-conventions/route.md)和[服务器函数](../../getting-started/mutating-data.md)中使用。

在流式渲染场景中使用时，它会插入一个 meta 标签，在客户端发起重定向。在服务器操作中，当 JavaScript 可用时 `permanentRedirect` 会执行客户端导航。对于渐进增强的表单提交，它会返回 303 HTTP 重定向响应。其他情况下，它会返回 308（永久）HTTP 重定向响应。

如果资源不存在，你可以改用 [`notFound` 函数](./not-found.md)。

## 参数

`permanentRedirect` 函数接受两个参数：

```js
permanentRedirect(path, type)
```

| 参数      | 类型                                                          | 描述                                             |
| --------- | ------------------------------------------------------------- | ------------------------------------------------ |
| `path`    | `string`                                                      | 要重定向到的 URL。可以是相对路径或绝对路径。     |
| `type`    | `'replace'`（默认）或 `'push'`（服务器操作中的默认值）        | 要执行的重定向类型。                             |

默认情况下，`permanentRedirect` 在[服务器操作](../../getting-started/mutating-data.md)中使用 `push`（在浏览器历史栈中新增一条记录），在其他地方使用 `replace`（替换浏览器历史栈中的当前 URL）。你可以通过指定 `type` 参数来覆盖这一行为。

`RedirectType` 对象包含 `type` 参数可用的选项。

```ts
import { permanentRedirect, RedirectType } from 'next/navigation'

permanentRedirect('/redirect-to', RedirectType.replace)
// or
permanentRedirect('/redirect-to', RedirectType.push)
```

`type` 参数在服务器组件中使用时没有效果。

## 返回值

`permanentRedirect` 不返回任何值。

## 行为

- 在服务器操作和路由处理器中，如果使用 `try/catch` 语句，`permanentRedirect` 应在 `try` 块**之外**调用，因为它会抛出错误。
- 如果你希望返回 307（临时）HTTP 重定向而不是 308（永久），可以改用 [`redirect` 函数](./redirect.md)。

## 示例

调用 `permanentRedirect()` 函数会抛出 `NEXT_REDIRECT` 错误并终止抛出所在路由段的渲染。

```jsx title="app/team/[id]/page.js"
import { permanentRedirect } from 'next/navigation'

async function fetchTeam(id) {
  const res = await fetch('https://...')
  if (!res.ok) return undefined
  return res.json()
}

export default async function Profile({ params }) {
  const { id } = await params
  const team = await fetchTeam(id)
  if (!team) {
    permanentRedirect('/login')
  }

  // ...
}
```

> **Good to know:**
>
> `permanentRedirect` 不要求你写 `return permanentRedirect()`，因为它使用了 TypeScript 的 [`never`](https://www.typescriptlang.org/docs/handbook/2/functions.html#never) 类型。

- [redirect](./redirect.md)：redirect 函数的 API 参考。
