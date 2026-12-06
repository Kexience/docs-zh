---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/skipTrailingSlashRedirect
source_hash: sha256:d00746f987f68c1e2c8b85b295ef5057f1e1f35844d8cc3ad792e319286e5b3c
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# skipTrailingSlashRedirect

启用 `skipTrailingSlashRedirect` 会关闭自动添加或移除结尾斜杠的重定向。你仍需要的任何重定向都可以在 [Proxy](../../file-conventions/proxy.md) 中自行处理。

**大多数项目不需要这个选项。** 它属于[高级 Proxy 标志](../../file-conventions/proxy.md#advanced-proxy-flags)，用于特定的路由场景和调试。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  skipTrailingSlashRedirect: true,
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  skipTrailingSlashRedirect: true,
}

module.exports = nextConfig
```

## 参考

默认情况下，Next.js 会重定向每个请求，使结尾斜杠与你的 [`trailingSlash`](./trailingSlash.md) 设置一致。

| `trailingSlash` | 请求      | 默认响应                    |
| --------------- | --------- | --------------------------- |
| `false`         | `/about`  | `200`                       |
| `false`         | `/about/` | `308` 重定向到 `/about`     |
| `true`          | `/about`  | `308` 重定向到 `/about/`    |
| `true`          | `/about/` | `200`                       |

启用 `skipTrailingSlashRedirect` 会同时影响服务器响应和客户端导航：

- `/about` 和 `/about/` 都返回 `200`。两者都不会重定向到对方。
- Next.js 不再在客户端导航期间更改结尾斜杠。[`<Link>`](../../components/link.md) 和 router 的 URL 会完全保留所写的路径。

`next.config.js` 中你自己的 `redirects` 和 `rewrites` 仍然会生效。

### 包含点的路径

如果最后一个路径段包含点，Next.js 会把该路径视为文件并移除结尾斜杠，无论 `trailingSlash` 设置如何。靠前路径段中的点没有影响，但 `.well-known/` 下的路径除外——当 `trailingSlash` 为 `true` 时，它不受默认重定向影响。

| 请求                      | `trailingSlash: true`              | `trailingSlash: false`                     | `skipTrailingSlashRedirect: true` |
| ------------------------- | ---------------------------------- | ------------------------------------------ | --------------------------------- |
| `/about`                  | `308` 重定向到 `/about/`           | `200`                                      | `200`                             |
| `/about/`                 | `200`                              | `308` 重定向到 `/about`                    | `200`                             |
| `/gcc.git/`               | `308` 重定向到 `/gcc.git`          | `308` 重定向到 `/gcc.git`                  | `200`                             |
| `/version/1.2.3/`         | `308` 重定向到 `/version/1.2.3`    | `308` 重定向到 `/version/1.2.3`            | `200`                             |
| `/version/1.2.3/my-page/` | `200`                              | `308` 重定向到 `/version/1.2.3/my-page`    | `200`                             |
| `/.well-known/x/`         | `200`                              | `308` 重定向到 `/.well-known/x`            | `200`                             |

启用 `skipTrailingSlashRedirect` 后，这些重定向都不会生成，每个路径都以请求的形式提供服务。

## Good to know

- 仍然像以前一样设置 [`trailingSlash`](./trailingSlash.md)。它仍然控制 Next.js 生成的 URL 以及 [`output: 'export'`](../../../guides/static-exports.md) 的输出文件名。
- 使用 `output: 'export'` 时，这会保留 `href`，而不会把 `/me` 解析为 `/me/`。参见[静态导出](../../../guides/static-exports.md)。
- 同时在 `/about` 和 `/about/` 提供同一页面会让搜索引擎为该页面得到两个 URL。请在元数据中设置[规范 URL](../../functions/generate-metadata.md#alternates)，或在 [Proxy](../../file-conventions/proxy.md) 中重定向。

## 示例

### 在 Proxy 中处理结尾斜杠

启用 `skipTrailingSlashRedirect` 后，Next.js 不再添加结尾斜杠，但 Proxy 仍可以有选择地添加。这个示例会为你自己的路由添加结尾斜杠，同时保持一组旧前缀不变，从而让渐进式迁移更容易。

**TypeScript**

```ts title="proxy.ts" 
import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'

const legacyPrefixes = ['/docs', '/blog']

export default function proxy(request: NextRequest) {
  const { pathname } = request.nextUrl

  if (legacyPrefixes.some((prefix) => pathname.startsWith(prefix))) {
    return NextResponse.next()
  }

  // Apply trailing slash handling, skipping files and `.well-known` paths
  if (
    !pathname.endsWith('/') &&
    !pathname.match(/((?!\.well-known(?:\/.*)?)(?:[^/]+\/)*[^/]+\.\w+)/)
  ) {
    return NextResponse.redirect(new URL(`${pathname}/`, request.nextUrl))
  }
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse } from 'next/server'

const legacyPrefixes = ['/docs', '/blog']

export default function proxy(request) {
  const { pathname } = request.nextUrl

  if (legacyPrefixes.some((prefix) => pathname.startsWith(prefix))) {
    return NextResponse.next()
  }

  // Apply trailing slash handling, skipping files and `.well-known` paths
  if (
    !pathname.endsWith('/') &&
    !pathname.match(/((?!\.well-known(?:\/.*)?)(?:[^/]+\/)*[^/]+\.\w+)/)
  ) {
    return NextResponse.redirect(new URL(`${pathname}/`, request.nextUrl))
  }
}
```

## 版本历史

| 版本      | 变更                               |
| --------- | ---------------------------------- |
| `v13.1.0` | 新增 `skipTrailingSlashRedirect`。 |
