---
source_url: https://nextjs.org/docs/app/api-reference/functions/unstable_rethrow
source_hash: sha256:1bf6c45fa1d88527d349f02c28480de34da72b603f6ecfa5e11c77d3105c688b
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# unstable_rethrow

> 此功能目前尚不稳定，可能会发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享你的反馈。

`unstable_rethrow` 可用于避免捕获 Next.js 在尝试处理你的应用代码中抛出的错误时抛出的内部错误。

例如，调用 `notFound` 函数会抛出 Next.js 内部错误并渲染 [`not-found.js`](../file-conventions/not-found.md) 组件。但是，如果在 `try/catch` 语句的 `try` 块中使用，该错误会被捕获，导致 `not-found.js` 无法渲染：

```tsx title="@/app/ui/component.tsx"
import { notFound } from 'next/navigation'

export default async function Page() {
  try {
    const post = await fetch('https://.../posts/1').then((res) => {
      if (res.status === 404) notFound()
      if (!res.ok) throw new Error(res.statusText)
      return res.json()
    })
  } catch (err) {
    console.error(err)
  }
}
```

你可以使用 `unstable_rethrow` API 重新抛出该内部错误，继续按预期行为执行：

```tsx title="@/app/ui/component.tsx"
import { notFound, unstable_rethrow } from 'next/navigation'

export default async function Page() {
  try {
    const post = await fetch('https://.../posts/1').then((res) => {
      if (res.status === 404) notFound()
      if (!res.ok) throw new Error(res.statusText)
      return res.json()
    })
  } catch (err) {
    unstable_rethrow(err)
    console.error(err)
  }
}
```

以下 Next.js API 依赖于抛出错误，这些错误应被重新抛出并由 Next.js 自身处理：

- [`notFound()`](./not-found.md)
- [`redirect()`](../../guides/redirecting.md#redirect-function)
- [`permanentRedirect()`](../../guides/redirecting.md#permanentredirect-function)

如果某个路由段被标记为必须抛出错误（除非它是静态的），那么请求时 API 调用也会抛出错误，开发者同样不应捕获它。请注意，部分预渲染（PPR）也会影响此行为。这些 API 包括：

- [`cookies`](./cookies.md)
- [`headers`](./headers.md)
- [`searchParams`](../file-conventions/page.md#searchparams-optional)
- `fetch(..., { cache: 'no-store' })`
- `fetch(..., { next: { revalidate: 0 } })`

> **Good to know:**
>
> - 应在 `catch` 块的顶部调用此方法，并把错误对象作为唯一参数传入。它也可以在 Promise 的 `.catch` 处理器中使用。
> - 如果你把会抛出错误的 API 调用封装起来，让**调用方**处理异常，或许就可以避免使用 `unstable_rethrow`。
> - 仅当捕获的异常可能同时包含应用错误和框架控制的异常（如 `redirect()` 或 `notFound()`）时才使用 `unstable_rethrow`。
> - 任何资源清理（如清除 interval、timer 等）都必须在调用 `unstable_rethrow` 之前完成，或者在 `finally` 块中完成。
