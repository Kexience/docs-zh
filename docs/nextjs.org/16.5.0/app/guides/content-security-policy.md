---
source_url: https://nextjs.org/docs/app/guides/content-security-policy
source_hash: sha256:c4a004a4e1ba36824db792d714ecaf9bb31ff42c79719c4794b04314f49320b4
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何为你的 Next.js 应用设置内容安全策略（CSP）

[内容安全策略（CSP）](https://developer.mozilla.org/docs/Web/HTTP/CSP)对于保护你的 Next.js 应用免受跨站脚本（XSS）、点击劫持以及其他代码注入攻击等各种安全威胁非常重要。

借助 CSP，开发者可以指定哪些源被允许作为内容源，用于脚本、样式表、图片、字体、对象、媒体（音频、视频）、iframe 等。

**示例**

- [严格 CSP](https://github.com/vercel/next.js/tree/canary/examples/with-strict-csp)

## Nonce

[nonce](https://developer.mozilla.org/docs/Web/HTML/Global_attributes/nonce) 是为一次性使用而创建的唯一的随机字符串。它与 CSP 配合使用，可以有选择地允许某些内联脚本或样式执行，从而绕过严格的 CSP 指令。

### 为什么使用 nonce？

CSP 可以同时阻止内联脚本和外部脚本，以防止攻击。nonce 让你能够安全地允许特定脚本运行——前提是它们包含匹配的 nonce 值。

如果攻击者想把脚本加载到你的页面中，他们需要猜出 nonce 值。这就是 nonce 必须不可预测、且每个请求都唯一的原因。

### 用代理添加 nonce

[代理](../api-reference/file-conventions/proxy.md)让你可以在页面渲染之前添加响应头并生成 nonce。

每次查看页面时，都应生成新的 nonce。这意味着你**必须使用[动态渲染](../glossary.md#dynamic-rendering)来添加 nonce**。

例如：

> **Good to know:**
>
> 开发环境中需要 `'unsafe-eval'`，因为 React 使用 `eval` 提供增强的调试信息，例如在浏览器中重建服务端错误堆栈。生产环境不需要 `unsafe-eval`。默认情况下，React 和 Next.js 在生产环境中都不使用 `eval`。

**TypeScript**

```ts title="proxy.ts" 
import { NextRequest, NextResponse } from 'next/server'

export function proxy(request: NextRequest) {
  const nonce = Buffer.from(crypto.randomUUID()).toString('base64')
  const isDev = process.env.NODE_ENV === 'development'
  const cspHeader = `
    default-src 'self';
    script-src 'self' 'nonce-${nonce}' 'strict-dynamic'${isDev ? " 'unsafe-eval'" : ''};
    style-src 'self' 'nonce-${nonce}';
    img-src 'self' blob: data:;
    font-src 'self';
    object-src 'none';
    base-uri 'self';
    form-action 'self';
    frame-ancestors 'none';
    upgrade-insecure-requests;
`
  // Replace newline characters and spaces
  const contentSecurityPolicyHeaderValue = cspHeader
    .replace(/\s{2,}/g, ' ')
    .trim()

  const requestHeaders = new Headers(request.headers)
  requestHeaders.set('x-nonce', nonce)

  requestHeaders.set(
    'Content-Security-Policy',
    contentSecurityPolicyHeaderValue
  )

  const response = NextResponse.next({
    request: {
      headers: requestHeaders,
    },
  })
  response.headers.set(
    'Content-Security-Policy',
    contentSecurityPolicyHeaderValue
  )

  return response
}
```

**JavaScript**

```js title="proxy.js" 
import { NextResponse } from 'next/server'

export function proxy(request) {
  const nonce = Buffer.from(crypto.randomUUID()).toString('base64')
  const isDev = process.env.NODE_ENV === 'development'
  const cspHeader = `
    default-src 'self';
    script-src 'self' 'nonce-${nonce}' 'strict-dynamic'${isDev ? " 'unsafe-eval'" : ''};
    style-src 'self' 'nonce-${nonce}';
    img-src 'self' blob: data:;
    font-src 'self';
    object-src 'none';
    base-uri 'self';
    form-action 'self';
    frame-ancestors 'none';
    upgrade-insecure-requests;
`
  // Replace newline characters and spaces
  const contentSecurityPolicyHeaderValue = cspHeader
    .replace(/\s{2,}/g, ' ')
    .trim()

  const requestHeaders = new Headers(request.headers)
  requestHeaders.set('x-nonce', nonce)
  requestHeaders.set(
    'Content-Security-Policy',
    contentSecurityPolicyHeaderValue
  )

  const response = NextResponse.next({
    request: {
      headers: requestHeaders,
    },
  })
  response.headers.set(
    'Content-Security-Policy',
    contentSecurityPolicyHeaderValue
  )

  return response
}
```

默认情况下，代理会在所有请求上运行。你可以使用 [`matcher`](../api-reference/file-conventions/proxy.md#matcher) 把代理过滤为只在特定路径上运行。

我们建议忽略匹配的预取请求（来自 `next/link`）以及不需要 CSP 响应头的静态资源。

**TypeScript**

```ts title="proxy.ts" 
export const config = {
  matcher: [
    /*
     * Match all request paths except for the ones starting with:
     * - api (API routes)
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico (favicon file)
     */
    {
      source: '/((?!api|_next/static|_next/image|favicon.ico).*)',
      missing: [
        { type: 'header', key: 'next-router-prefetch' },
        { type: 'header', key: 'purpose', value: 'prefetch' },
      ],
    },
  ],
}
```

**JavaScript**

```js title="proxy.js" 
export const config = {
  matcher: [
    /*
     * Match all request paths except for the ones starting with:
     * - api (API routes)
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico (favicon file)
     */
    {
      source: '/((?!api|_next/static|_next/image|favicon.ico).*)',
      missing: [
        { type: 'header', key: 'next-router-prefetch' },
        { type: 'header', key: 'purpose', value: 'prefetch' },
      ],
    },
  ],
}
```

### nonce 在 Next.js 中的工作方式

要使用 nonce，你的页面必须**动态渲染**。这是因为 Next.js 会在**服务端渲染**期间根据请求中存在的 CSP 响应头来应用 nonce。静态页面在构建时生成，此时不存在任何请求或响应头——因此无法注入 nonce。

以下是动态渲染页面中 nonce 支持的工作方式：

1. **代理生成 nonce**：你的代理为请求创建一个唯一的 nonce，把它加入 `Content-Security-Policy` 响应头，同时也设置到自定义的 `x-nonce` 响应头中。
2. **Next.js 提取 nonce**：渲染期间，Next.js 解析 `Content-Security-Policy` 响应头，并使用 `'nonce-{value}'` 模式提取 nonce。
3. **nonce 被自动应用**：Next.js 会把 nonce 附加到：
   - 框架脚本（React、Next.js 运行时）
   - 页面专属的 JavaScript 包
   - Next.js 生成的内联样式和脚本
   - 任何使用 `nonce` prop 的 `<Script>` 组件

由于这种自动行为，你无需为每个标签手动添加 nonce。

### 强制动态渲染

如果你使用 nonce，可能需要让页面显式选择加入动态渲染：

**TypeScript**

```tsx title="app/page.tsx" 
import { connection } from 'next/server'

export default async function Page() {
  // wait for an incoming request to render this page
  await connection()
  // Your page content
}
```

**JavaScript**

```jsx title="app/page.jsx" 
import { connection } from 'next/server'

export default async function Page() {
  // wait for an incoming request to render this page
  await connection()
  // Your page content
}
```

### 读取 nonce

你可以在[服务器组件](../getting-started/server-and-client-components.md)中使用 [`headers`](../api-reference/functions/headers.md) 读取 nonce：

**TypeScript**

```tsx title="app/page.tsx" 
import { headers } from 'next/headers'
import Script from 'next/script'

export default async function Page() {
  const nonce = (await headers()).get('x-nonce')

  return (
    <Script
      src="https://www.googletagmanager.com/gtag/js"
      strategy="afterInteractive"
      nonce={nonce}
    />
  )
}
```

**JavaScript**

```jsx title="app/page.jsx" 
import { headers } from 'next/headers'
import Script from 'next/script'

export default async function Page() {
  const nonce = (await headers()).get('x-nonce')

  return (
    <Script
      src="https://www.googletagmanager.com/gtag/js"
      strategy="afterInteractive"
      nonce={nonce}
    />
  )
}
```

## 使用 CSP 时的静态渲染与动态渲染

使用 nonce 会对你 Next.js 应用的渲染方式产生重要影响：

### 动态渲染要求

当你在 CSP 中使用 nonce 时，**所有页面都必须动态渲染**。这意味着：

- 页面会构建成功，但如果未正确配置为动态渲染，可能会遇到运行时错误
- 每次请求都会生成带新 nonce 的新页面
- 静态优化和增量静态再生成（ISR）会被禁用
- 未经额外配置，页面无法被 CDN 缓存
- **部分预渲染（PPR）与基于 nonce 的 CSP 不兼容**，因为静态外壳脚本无法访问 nonce

### 性能影响

从静态渲染转向动态渲染会影响性能：

- **首次页面加载更慢**：页面必须在每次请求时生成
- **服务器负载增加**：每个请求都需要服务端渲染
- **无法 CDN 缓存**：动态页面默认无法在边缘缓存
- **托管成本更高**：动态渲染需要更多服务器资源

### 何时使用 nonce

在以下情况下考虑使用 nonce：

- 你有严格的安全要求，禁止使用 `'unsafe-inline'`
- 你的应用处理敏感数据
- 你需要允许特定内联脚本同时阻止其他脚本
- 合规要求强制实施严格 CSP

## 不使用 Nonce

对于不需要 nonce 的应用，你可以直接在 [`next.config.js`](../api-reference/config/next-config-js.md) 文件中设置 CSP 响应头：

```js title="next.config.js"
const isDev = process.env.NODE_ENV === 'development'

const cspHeader = `
    default-src 'self';
    script-src 'self' 'unsafe-inline'${isDev ? " 'unsafe-eval'" : ''};
    style-src 'self' 'unsafe-inline';
    img-src 'self' blob: data:;
    font-src 'self';
    object-src 'none';
    base-uri 'self';
    form-action 'self';
    frame-ancestors 'none';
    upgrade-insecure-requests;
`

module.exports = {
  async headers() {
    return [
      {
        source: '/(.*)',
        headers: [
          {
            key: 'Content-Security-Policy',
            value: cspHeader.replace(/\n/g, ''),
          },
        ],
      },
    ]
  },
}
```

## 子资源完整性（实验性）

作为 nonce 的替代方案，Next.js 提供基于哈希的 CSP 的实验性支持，使用子资源完整性（SRI）。这种做法让你在保持静态生成的同时仍能实施严格的 CSP。

> **Good to know:**
>
> 该特性为实验性，仅在 App Router 应用中可用。

### SRI 的工作方式

SRI 不使用 nonce，而是在构建时为你的 JavaScript 文件生成加密哈希。这些哈希会作为 `integrity` 属性添加到 script 标签上，让浏览器能够验证文件在传输过程中未被修改。

### 启用 SRI

在你的 `next.config.js` 中添加实验性的 SRI 配置：

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    sri: {
      algorithm: 'sha256', // or 'sha384' or 'sha512'
    },
  },
}

module.exports = nextConfig
```

### 配合 SRI 的 CSP 配置

启用 SRI 后，你可以继续使用现有的 CSP 策略。SRI 独立工作，方式是给资源添加 `integrity` 属性：

> **Good to know:**
>
> 对于动态渲染场景，如有需要，你仍可用代理生成 nonce，从而把 SRI 完整性属性和基于 nonce 的 CSP 两种方式结合起来。

```js title="next.config.js"
const isDev = process.env.NODE_ENV === 'development'

const cspHeader = `
    default-src 'self';
    script-src 'self'${isDev ? " 'unsafe-eval'" : ''};
    style-src 'self';
    img-src 'self' blob: data:;
    font-src 'self';
    object-src 'none';
    base-uri 'self';
    form-action 'self';
    frame-ancestors 'none';
    upgrade-insecure-requests;
`

module.exports = {
  experimental: {
    sri: {
      algorithm: 'sha256',
    },
  },
  async headers() {
    return [
      {
        source: '/(.*)',
        headers: [
          {
            key: 'Content-Security-Policy',
            value: cspHeader.replace(/\n/g, ''),
          },
        ],
      },
    ]
  },
}
```

### SRI 相对 nonce 的优势

- **静态生成**：页面可以被静态生成并缓存
- **CDN 兼容**：静态页面可与 CDN 缓存配合使用
- **性能更好**：无需为每个请求执行服务端渲染
- **构建时安全**：哈希在构建时生成，确保完整性

### SRI 的限制

- **实验性**：特性可能变更或被移除
- **仅限 App Router**：Pages Router 不支持
- **仅构建时**：无法处理动态生成的脚本

## 开发环境与生产环境的考量

CSP 的实现方式在开发环境和生产环境之间有所不同：

### 开发环境

开发环境中需要启用 `'unsafe-eval'`，因为 React 使用 `eval` 提供增强的调试信息，例如在浏览器中重建服务端错误堆栈，向你显示错误在服务端的来源位置：

**TypeScript**

```ts title="proxy.ts" 
export function proxy(request: NextRequest) {
  const nonce = Buffer.from(crypto.randomUUID()).toString('base64')
  const isDev = process.env.NODE_ENV === 'development'

  const cspHeader = `
    default-src 'self';
    script-src 'self' 'nonce-${nonce}' 'strict-dynamic' ${isDev ? "'unsafe-eval'" : ''};
    style-src 'self' ${isDev ? "'unsafe-inline'" : `'nonce-${nonce}'`};
    img-src 'self' blob: data:;
    font-src 'self';
    object-src 'none';
    base-uri 'self';
    form-action 'self';
    frame-ancestors 'none';
    upgrade-insecure-requests;
`

  // Rest of proxy implementation
}
```

**JavaScript**

```js title="proxy.js" 
export function proxy(request) {
  const nonce = Buffer.from(crypto.randomUUID()).toString('base64')
  const isDev = process.env.NODE_ENV === 'development'

  const cspHeader = `
    default-src 'self';
    script-src 'self' 'nonce-${nonce}' 'strict-dynamic' ${isDev ? "'unsafe-eval'" : ''};
    style-src 'self' ${isDev ? "'unsafe-inline'" : `'nonce-${nonce}'`};
    img-src 'self' blob: data:;
    font-src 'self';
    object-src 'none';
    base-uri 'self';
    form-action 'self';
    frame-ancestors 'none';
    upgrade-insecure-requests;
`

  // Rest of proxy implementation
}
```

### 生产部署

生产环境中的常见问题：

- **nonce 未应用**：确保你的代理在所有必要的路由上运行
- **静态资源被阻止**：确认你的 CSP 允许 Next.js 静态资源
- **第三方脚本**：把必要的域名添加到你的 CSP 策略中

## 疑难解答

### 第三方脚本

在 CSP 下使用第三方脚本时：

**TypeScript**

```tsx title="app/layout.tsx" 
import { GoogleTagManager } from '@next/third-parties/google'
import { headers } from 'next/headers'

export default async function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  const nonce = (await headers()).get('x-nonce')

  return (
    <html lang="en">
      <body>
        {children}
        <GoogleTagManager gtmId="GTM-XYZ" nonce={nonce} />
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.jsx" 
import { GoogleTagManager } from '@next/third-parties/google'
import { headers } from 'next/headers'

export default async function RootLayout({ children }) {
  const nonce = (await headers()).get('x-nonce')

  return (
    <html lang="en">
      <body>
        {children}
        <GoogleTagManager gtmId="GTM-XYZ" nonce={nonce} />
      </body>
    </html>
  )
}
```

更新你的 CSP 以允许第三方域名：

**TypeScript**

```ts title="proxy.ts" 
const cspHeader = `
  default-src 'self';
  script-src 'self' 'nonce-${nonce}' 'strict-dynamic' https://www.googletagmanager.com;
  connect-src 'self' https://www.google-analytics.com;
  img-src 'self' data: https://www.google-analytics.com;
`
```

**JavaScript**

```js title="proxy.js" 
const cspHeader = `
  default-src 'self';
  script-src 'self' 'nonce-${nonce}' 'strict-dynamic' https://www.googletagmanager.com;
  connect-src 'self' https://www.google-analytics.com;
  img-src 'self' data: https://www.google-analytics.com;
`
```

### 常见的 CSP 违规

1. **内联样式**：使用支持 nonce 的 CSS-in-JS 库，或把样式移到外部文件
2. **动态导入**：确保你的 script-src 策略允许动态导入
3. **WebAssembly**：使用 WebAssembly 时添加 `'wasm-unsafe-eval'`
4. **Service Worker**：为 service worker 脚本添加合适的策略

## 版本历史

| 版本       | 变更                                                          |
| ---------- | ------------------------------------------------------------- |
| `v16.2.0`  | 为 Turbopack 添加实验性 SRI 支持                               |
| `v14.0.0`  | 为基于哈希的 CSP 添加实验性 SRI 支持                           |
| `v13.4.20` | 推荐用于正确处理 nonce 和解析 CSP 响应头。                     |

- [proxy.js](../api-reference/file-conventions/proxy.md)：proxy.js 文件的 API 参考。
- [headers](../api-reference/functions/headers.md)：headers 函数的 API 参考。
