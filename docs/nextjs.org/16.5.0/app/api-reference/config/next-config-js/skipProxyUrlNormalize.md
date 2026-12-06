---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/skipProxyUrlNormalize
source_hash: sha256:9188a2fe822abe335bc41df5a02770e6ce8e7cec7a5d58f401d4e682ef5cc858
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# skipProxyUrlNormalize

启用 `skipProxyUrlNormalize` 后，[Proxy](../../file-conventions/proxy.md) 看到的是原始请求，而不是 Next.js 规范化后的版本。这包括客户端导航期间使用的内部 URL、查询参数和请求头。

**大多数项目不需要这个选项。** 它属于[高级 Proxy 标志](../../file-conventions/proxy.md#advanced-proxy-flags)，用于特定的路由场景和调试。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  skipProxyUrlNormalize: true,
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  skipProxyUrlNormalize: true,
}

module.exports = nextConfig
```

## 参考

在客户端导航期间，Next.js 使用内部请求，而不是把目标 URL 作为完整文档加载来请求。默认情况下，Next.js 会在请求到达 Proxy 之前对其进行规范化，因此 Proxy 在客户端导航和整页加载时看到的目标 URL 相同。

Next.js 还会对 Proxy 返回的内容进行规范化，因此你重写或重定向到的任何 URL 都会被改写以保持一致。

设置 `skipProxyUrlNormalize: true` 后，这两种规范化都不会执行。Proxy 收到的是按原样发送的请求，它重写或重定向到的目标也按原样发送：

| 默认行为                                                                                                                                                                             | 使用 `skipProxyUrlNormalize: true` 时 |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------- |
| `request.nextUrl` 会将内部数据 URL 解析回路由路径并提取区域设置                                                                                                                      | 保存按原样请求的 pathname             |
| `request.url` 是规范化后的 URL                                                                                                                                                       | 是原始请求 URL                        |
| 内部 `_rsc` 查询参数会被剥离                                                                                                                                                         | 保留                                  |
| Next.js 内部导航头（`rsc`、`next-router-state-tree`、`next-router-prefetch`、`next-router-segment-prefetch`、`next-hmr-refresh`）会从 `request.headers` 中移除                              | 保留                                  |
| `NextResponse.rewrite()` 的目标会被重新序列化并带上构建 ID                                                                                                                           | 按原样发送                            |
| `NextResponse.redirect()` 的 `Location` 会被改写为相对 URL                                                                                                                           | 按原样发送，保留结尾斜杠              |
| 使用 [`trailingSlash: true`](./trailingSlash.md) 时，会在 Proxy 运行前追加结尾斜杠                                                          | pathname 原样传递                     |

### 已弃用的别名

该选项的旧名是 `skipMiddlewareUrlNormalize`，来自 Proxy 还被称为 Middleware 的时期。它仍然可用，并会记录一条弃用警告。同时设置两者会抛出错误：

```bash title="Terminal"
Config options `skipProxyUrlNormalize` and `skipMiddlewareUrlNormalize` cannot be set at the same time. Please use `skipProxyUrlNormalize` instead.
```

[版本 16 的 codemod](../../../guides/upgrading/codemods.md#160) 会替你完成重命名。

## Good to know

- 避免使用内部导航头来为客户端导航和整页加载返回不同内容。
- 你不需要这个选项来限制 Proxy 在哪些路由上运行。[`matcher`](../../file-conventions/proxy.md#matcher) 配置在两种情况下仍然匹配目标 URL。
- 只有 Proxy 看到的请求和响应会变化。文件系统路由、`next.config.js` 中的 `redirects` 和 `rewrites` 行为不变。

## 示例

### 按客户端发送的原样读取 URL

在客户端导航期间，Next.js 会向请求添加 `_rsc` 查询参数及其内部导航头。启用该选项后，Proxy 可以读取这两者。

**TypeScript**

```ts title="proxy.ts" 
import type { NextRequest } from 'next/server'

export default function proxy(request: NextRequest) {
  console.log(request.nextUrl.searchParams.get('_rsc'))
  // Enabled: the value Next.js added to the request
  // Disabled: null

  console.log(request.headers.get('rsc'))
  // Enabled: '1' during client-side navigation
  // Disabled: null
}
```

**JavaScript**

```js title="proxy.js" 
export default function proxy(request) {
  console.log(request.nextUrl.searchParams.get('_rsc'))
  // Enabled: the value Next.js added to the request
  // Disabled: null

  console.log(request.headers.get('rsc'))
  // Enabled: '1' during client-side navigation
  // Disabled: null
}
```

## 版本历史

| 版本      | 变更                                                                  |
| --------- | --------------------------------------------------------------------- |
| `v16.0.0` | 由 `skipMiddlewareUrlNormalize` 重命名为 `skipProxyUrlNormalize`。    |
| `v13.1.0` | 新增 `skipMiddlewareUrlNormalize`。                                   |
