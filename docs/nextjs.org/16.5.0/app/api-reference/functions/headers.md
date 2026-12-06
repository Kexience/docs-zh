---
source_url: https://nextjs.org/docs/app/api-reference/functions/headers
source_hash: sha256:8f8955bb38d915eca436aad2b271cd03b8bdd0d725700f07bae5a82d959595c1
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# headers

`headers` 是一个**异步**函数，让你可以从[服务器组件](../../getting-started/server-and-client-components.md)中**读取**传入的 HTTP 请求头。

**TypeScript**

```tsx title="app/page.tsx" 
import { headers } from 'next/headers'

export default async function Page() {
  const headersList = await headers()
  const userAgent = headersList.get('user-agent')
}
```

**JavaScript**

```jsx title="app/page.js" 
import { headers } from 'next/headers'

export default async function Page() {
  const headersList = await headers()
  const userAgent = headersList.get('user-agent')
}
```

## 参考

### 参数

`headers` 不接受任何参数。

### 返回值

`headers` 返回一个**只读**的 [Web Headers](https://developer.mozilla.org/docs/Web/API/Headers) 对象。

- [`Headers.entries()`](https://developer.mozilla.org/docs/Web/API/Headers/entries)：返回一个 [`iterator`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Iteration_protocols)（迭代器），用于遍历该对象中包含的所有键值对。
- [`Headers.forEach()`](https://developer.mozilla.org/docs/Web/API/Headers/forEach)：针对该 `Headers` 对象中的每个键值对执行一次提供的函数。
- [`Headers.get()`](https://developer.mozilla.org/docs/Web/API/Headers/get)：按给定名称返回 `Headers` 对象中某个请求头的所有值组成的 [`String`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Global_Objects/String) 序列。
- [`Headers.has()`](https://developer.mozilla.org/docs/Web/API/Headers/has)：返回一个布尔值，表示 `Headers` 对象是否包含某个请求头。
- [`Headers.keys()`](https://developer.mozilla.org/docs/Web/API/Headers/keys)：返回一个 [`iterator`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Iteration_protocols)（迭代器），用于遍历该对象中包含的所有键值对的键。
- [`Headers.values()`](https://developer.mozilla.org/docs/Web/API/Headers/values)：返回一个 [`iterator`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Iteration_protocols)（迭代器），用于遍历该对象中包含的所有键值对的值。

## Good to know

- `headers` 是一个**异步**函数，返回一个 promise。你必须使用 `async/await` 或 React 的 [`use`](https://react.dev/reference/react/use) 函数。
  - 在 14 及更早版本中，`headers` 是同步函数。为了兼顾向后兼容性，在 Next.js 15 中你仍然可以同步访问它，但这种行为在将来会被弃用。
- 由于 `headers` 是只读的，你无法 `set` 或 `delete` 传出的请求头。
- `headers` 是一个[请求时 API](../../glossary.md#request-time-apis)，其返回值无法事先得知。使用它会让路由进入**[动态渲染](../../glossary.md#dynamic-rendering)**。
- 在 [Cache Components](../../getting-started/caching.md) 下，在 [`<Suspense>`](https://react.dev/reference/react/Suspense) 边界之外调用 `headers()` 会阻止路由被预渲染。修复选项参见 [Next.js 在预渲染期间遇到运行时数据](https://nextjs.org/docs/messages/blocking-prerender-runtime)。

## 示例

### 使用 Authorization 请求头

```jsx title="app/page.js"
import { headers } from 'next/headers'

export default async function Page() {
  const authorization = (await headers()).get('authorization')
  const res = await fetch('...', {
    headers: { authorization }, // Forward the authorization header
  })
  const user = await res.json()

  return <h1>{user.name}</h1>
}
```

## 版本历史

| 版本         | 变更                                                                                                   |
| ------------ | ------------------------------------------------------------------------------------------------------ |
| `v15.0.0-RC` | `headers` 现在是异步函数。提供了 [codemod](../../guides/upgrading/codemods.md#150)。                  |
| `v13.0.0`    | 引入 `headers`。                                                                                       |
