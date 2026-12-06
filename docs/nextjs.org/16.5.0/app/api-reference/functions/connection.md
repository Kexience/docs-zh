---
source_url: https://nextjs.org/docs/app/api-reference/functions/connection
source_hash: sha256:6c12acbd78a0f35d5cce59697e1ca16a75b116409f881c1e4d62839f675d9841
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# connection

`connection()` 函数让你可以声明渲染应等待传入的用户请求后再继续。

当某个组件不使用 `cookies`、`headers` 这类[请求时 API](../../glossary.md#request-time-apis)，但仍需为每个请求产生不同输出（例如 `Math.random()` 或 `new Date()`）时，它很有用。

**TypeScript**

```tsx title="app/page.tsx" 
import { connection } from 'next/server'

export default async function Page() {
  const rand = await getRandomValue()
  return <span>{rand}</span>
}

async function getRandomValue() {
  await connection() // prerendering stops here
  return Math.random()
}
```

**JavaScript**

```jsx title="app/page.js" 
import { connection } from 'next/server'

export default async function Page() {
  const rand = await getRandomValue()
  return <span>{rand}</span>
}

async function getRandomValue() {
  await connection() // prerendering stops here
  return Math.random()
}
```

## 示例

### 同步数据库驱动

来自 `better-sqlite3` 这类同步数据库驱动的查询会在预渲染期间完成。在查询之前调用 `connection()`，可以让它在等待传入请求之后再执行：

**TypeScript**

```ts title="app/lib/data.ts" 
import { connection } from 'next/server'
import Database from 'better-sqlite3'

const db = new Database('app.db')

export async function getVisitorCount() {
  await connection()
  return db.prepare('SELECT value FROM counters WHERE name = ?').get('visitors')
}
```

**JavaScript**

```js title="app/lib/data.js" 
import { connection } from 'next/server'
import Database from 'better-sqlite3'

const db = new Database('app.db')

export async function getVisitorCount() {
  await connection()
  return db.prepare('SELECT value FROM counters WHERE name = ?').get('visitors')
}
```

现在，任何调用 `getVisitorCount()` 的组件都会连同它的其余输出一起被排除在预渲染之外。

## 参考

### 类型

```ts
function connection(): Promise<void>
```

### 参数

- 该函数不接受任何参数。

### 返回值

- 该函数返回一个 `void` Promise。它的值不应被使用。

## Good to know

- `connection` 取代 [`unstable_noStore`](./unstable_noStore.md)，以更好地契合 Next.js 的未来方向。
- 只有在需要动态渲染且未使用常见的请求时 API 时，才需要使用该函数。
- 使用 [Cache Components](../config/next-config-js/cacheComponents.md) 时，把调用 `connection()` 的组件放在 [`<Suspense>`](https://react.dev/reference/react/Suspense) 边界内，可以直接放入，也可以通过 [`loading.js`](../file-conventions/loading.md) 文件等上层组件间接放入。最近的边界的回退内容会被预渲染进[静态外壳](../../glossary.md#static-shell)，而 `connection()` 之后的代码在请求时运行。如果没有边界，导航到该路由时会[被阻塞而无法瞬时完成](https://nextjs.org/docs/messages/blocking-prerender-dynamic)。
- 使用 [Cache Components](../config/next-config-js/cacheComponents.md) 时，如果目的是把内容从静态外壳中排除，优先使用 [`io()`](./io.md)。它的工作方式相同，而且还可以在 [`"use cache"`](../directives/use-cache.md) 作用域内调用，在那里它会立刻解析。只有当渲染确实需要等待真实的用户请求时，才使用 `connection()`。

### 版本历史

| 版本      | 变更                  |
| ------------ | ------------------------ |
| `v15.0.0`    | `connection` 稳定。 |
| `v15.0.0-RC` | 引入 `connection`。 |
