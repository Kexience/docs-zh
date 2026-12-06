---
source_url: https://nextjs.org/docs/app/api-reference/adapters/routing-with-next-routing
source_hash: sha256:24682b99d6db73297d7596f93eaef49493714adb0fd403726ff62c20adca3f0c
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 使用 @next/routing 进行路由

你可以使用 [`@next/routing`](https://www.npmjs.com/package/@next/routing)，借助 `onBuildComplete` 提供的数据复现 Next.js 的路由匹配行为。

```typescript
import { resolveRoutes } from '@next/routing'

const pathnames = [
  ...outputs.pages,
  ...outputs.pagesApi,
  ...outputs.appPages,
  ...outputs.appRoutes,
  ...outputs.staticFiles,
].map((output) => output.pathname)

const result = await resolveRoutes({
  url: new URL(requestUrl),
  buildId,
  basePath: config.basePath || '',
  i18n: config.i18n,
  headers: new Headers(requestHeaders),
  requestBody, // ReadableStream
  pathnames,
  routes: routing,
  invokeMiddleware: async (ctx) => {
    // platform-specific middleware invocation
    return {}
  },
})

if (result.resolvedPathname) {
  console.log('Resolved pathname:', result.resolvedPathname)
  console.log('Resolved query:', result.resolvedQuery)
  console.log('Invocation target:', result.invocationTarget)
}
```

`resolveRoutes()` 返回：

- `middlewareResponded`：当中间件已经发送响应时为 `true`（适配器不应再调用入口点）。
- `externalRewrite`：当路由解析为外部重写目标时为一个 `URL`。
- `redirect`：当请求应被重定向时为一个包含 `url`（`URL`）和 `status` 的对象。
- `resolvedPathname`：Next.js 路由选中的路由路径名。对于动态路由，这是匹配到的路由模板，例如 `/blog/[slug]`。
- `resolvedQuery`：重写或中间件添加或替换查询参数之后的最终查询。
- `invocationTarget`：针对匹配到的路由要调用的具体路径名和查询。
- `resolvedHeaders`：一个 `Headers` 对象，包含路由过程中添加或修改的任何请求头。
- `status`：路由设置的 HTTP 状态码（例如来自重定向或重写规则）。
- `routeMatches`：从动态路由段中提取的命名匹配记录。

例如，如果 `/blog/post-1?draft=1` 匹配 `/blog/[slug]?slug=post-1`，那么 `resolvedPathname` 为 `/blog/[slug]`，而 `invocationTarget.pathname` 为 `/blog/post-1`。
