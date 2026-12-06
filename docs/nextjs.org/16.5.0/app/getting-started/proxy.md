---
source_url: https://nextjs.org/docs/app/getting-started/proxy
source_hash: sha256:1dce9207ac06c6f2a51eaf07d12859b88346a90bc3fa70c5714429e91dca3c6c
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 代理

## 代理

> **Good to know:**
>
> 从 Next.js 16 开始，Middleware 现在称为 Proxy（代理），以更好地体现其用途。功能保持不变。

代理让你可以在请求完成之前运行代码。然后，根据传入的请求，你可以通过重写、重定向、修改请求或响应头，或直接返回响应来修改响应。

### 使用场景

代理能发挥作用的常见场景包括：

- 为所有页面或部分页面修改请求头
- 基于 A/B 测试或实验重写到不同页面
- 基于传入请求属性进行编程式重定向

对于简单的重定向，请先考虑使用 `next.config.ts` 中的 [`redirects`](../api-reference/config/next-config-js/redirects.md) 配置。当你需要访问请求数据或更复杂的逻辑时，才应使用代理。

### 限制

代理*不*适用于缓慢的数据获取。虽然代理对[乐观检查](../guides/authentication.md#optimistic-checks-with-proxy-optional)（例如基于权限的重定向）有帮助，但它不应被用作完整的会话管理或授权方案。

[`use cache`](../api-reference/directives/use-cache.md) 和 [`use server`](../api-reference/directives/use-server.md) 等指令在代理中没有效果，因为代理不会应用[指令转换](../api-reference/directives.md)。

`cache`、`next.revalidate` 和 `next.tags` 等 `fetch` 选项也不会缓存响应。要在代理中复用缓存数据，请使用[外部缓存或数据存储](../guides/redirecting.md#managing-redirects-at-scale-advanced)。或者，把这项工作移到受支持的上下文中，例如服务器组件或路由处理器。

### 约定

在项目根目录（如果适用则在 `src` 内）创建一个 `proxy.ts`（或 `.js`）文件，使其与 `pages` 或 `app` 处于同一层级。

> **Note:**
>
> 虽然每个项目只支持一个 `proxy.ts` 文件，但你仍然可以把代理逻辑组织成模块。把代理功能拆分到单独的 `.ts` 或 `.js` 文件中，再导入你的主 `proxy.ts` 文件。这样可以更清晰地管理路由专属的代理逻辑，并在 `proxy.ts` 中聚合以实现集中控制。强制使用单个代理文件简化了配置、避免了潜在冲突，并通过避免多层代理来优化性能。

### 示例

你可以把代理函数作为默认导出，或命名为 `proxy` 的具名导出：

**TypeScript**

```ts title="proxy.ts" 
import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

// This function can be marked `async` if using `await` inside
export function proxy(request: NextRequest) {
  return NextResponse.redirect(new URL('/home', request.url))
}

// Alternatively, you can use a default export:
// export default function proxy(request: NextRequest) { ... }

export const config = {
  matcher: '/about/:path*',
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse } from 'next/server'

// This function can be marked `async` if using `await` inside
export function proxy(request) {
  return NextResponse.redirect(new URL('/home', request.url))
}

// Alternatively, you can use a default export:
// export default function proxy(request) { ... }

export const config = {
  matcher: '/about/:path*',
}
```

`matcher` 配置让你可以筛选代理在哪些特定路径上运行。关于路径匹配的更多细节，请参阅 [Matcher](../api-reference/file-conventions/proxy.md#matcher) 文档。

进一步了解[使用 `proxy`](../guides/backend-for-frontend.md#proxy)，或参阅 `proxy` 的 [API 参考](../api-reference/file-conventions/proxy.md)。

## API 参考

进一步了解代理

- [proxy.js](../api-reference/file-conventions/proxy.md)：proxy.js 文件的 API 参考。
- [Backend for Frontend](../guides/backend-for-frontend.md)：了解如何把 Next.js 用作后端框架
