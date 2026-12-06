---
source_url: https://nextjs.org/docs/app/guides/testing/playwright
source_hash: sha256:8257ca26eb7490900238e18237efe8d48f9a002bc14fd92365fb793776297293
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何在 Next.js 中设置 Playwright

Playwright 是一个测试框架，让你可以通过单一 API 自动化 Chromium、Firefox 和 WebKit。你可以用它编写**端到端（E2E）**测试。本指南将展示如何为 Next.js 配置 Playwright，并编写你的第一个测试。

## 快速开始

最快的上手方式是使用 `create-next-app` 配合 [with-playwright 示例](https://github.com/vercel/next.js/tree/canary/examples/with-playwright)。这会创建一个已配置好 Playwright 的 Next.js 项目。

**pnpm**

```bash
pnpm create next-app --example with-playwright with-playwright-app
```

**npm**

```bash
npx create-next-app@latest --example with-playwright with-playwright-app
```

**yarn**

```bash
yarn create next-app --example with-playwright with-playwright-app
```

**bun**

```bash
bun create next-app --example with-playwright with-playwright-app
```

## 手动设置

要安装 Playwright，请运行以下命令：

**pnpm**

```bash
pnpm create playwright
```

**npm**

```bash
npm init playwright
```

**yarn**

```bash
yarn create playwright
```

**bun**

```bash
bun create playwright
```

该命令会引导你完成一系列提示，为你的项目设置并配置 Playwright，其中会添加 `playwright.config.ts` 文件。分步指南请参阅 [Playwright 安装指南](https://playwright.dev/docs/intro#installation)。

## 创建你的第一个 Playwright E2E 测试

创建两个新的 Next.js 页面：

```tsx title="app/page.tsx"
import Link from 'next/link'

export default function Page() {
  return (
    <div>
      <h1>Home</h1>
      <Link href="/about">About</Link>
    </div>
  )
}
```

```tsx title="app/about/page.tsx"
import Link from 'next/link'

export default function Page() {
  return (
    <div>
      <h1>About</h1>
      <Link href="/">Home</Link>
    </div>
  )
}
```

然后，添加一个测试以验证导航是否正常工作：

```ts title="tests/example.spec.ts"
import { test, expect } from '@playwright/test'

test('should navigate to the about page', async ({ page }) => {
  // Start from the index page (the baseURL is set via the webServer in the playwright.config.ts)
  await page.goto('http://localhost:3000/')
  // Find an element with the text 'About' and click on it
  await page.getByRole('link', { name: 'About' }).click()
  // The new URL should be "/about" (baseURL is used there)
  await expect(page).toHaveURL('http://localhost:3000/about')
  // The new page should contain an h1 with "About"
  await expect(page.getByRole('heading', { level: 1 })).toContainText('About')
})
```

> **Good to know:**
>
> 如果你在 `playwright.config.ts` [配置文件](https://playwright.dev/docs/test-configuration)中添加了 [`"baseURL": "http://localhost:3000"`](https://playwright.dev/docs/api/class-testoptions#test-options-base-url)，就可以使用 `page.goto("/")` 而不是 `page.goto("http://localhost:3000/")`。

### 测试由 Cache Components 保留的路由

使用 Cache Components 时，之前的页面在客户端导航后会保持隐藏在 DOM 中。测试定位器可能同时匹配可见路由和隐藏路由中的元素。请使用能感知可见性的定位器。示例和定位器行为请参阅[测试保留的 UI](../preserving-ui-state.md#testing)。

### 运行 Playwright 测试

Playwright 会使用三种浏览器模拟用户浏览你的应用：Chromium、Firefox 和 WebKit，这要求你的 Next.js 服务器正在运行。我们建议针对生产代码运行测试，以更接近应用的真实行为。

先运行 `npm run build` 和 `npm run start`，然后在另一个终端窗口中运行 `npx playwright test` 来执行 Playwright 测试。

> **Good to know:**
>
> 或者，你可以使用 [`webServer`](https://playwright.dev/docs/test-webserver/) 功能，让 Playwright 启动开发服务器并等待其完全可用。

#### 测试独立输出

使用 `output: 'standalone'` 时，先运行 `npm run build`，并[将静态资源复制到 standalone 文件夹](../../api-reference/config/next-config-js/output.md#running-standalone-output)。然后使用以下配置运行 `npx playwright test` 来测试生成的服务器：

```ts title="playwright.config.ts"
import { defineConfig } from '@playwright/test'

const baseURL = 'http://localhost:3000'

export default defineConfig({
  webServer: {
    command: 'node .next/standalone/server.js',
    env: { HOSTNAME: 'localhost', PORT: '3000' },
    url: baseURL,
  },
  use: { baseURL },
})
```

### 在持续集成（CI）上运行 Playwright

Playwright 默认会在[无头模式](https://playwright.dev/docs/ci#running-headed)下运行测试。要安装所有 Playwright 依赖，请运行 `npx playwright install-deps`。

你可以从以下资源中了解更多关于 Playwright 和持续集成的内容：

- [Next.js 配合 Playwright 示例](https://github.com/vercel/next.js/tree/canary/examples/with-playwright)
- [在你所用 CI 提供商上运行 Playwright](https://playwright.dev/docs/ci)
- [Playwright Discord](https://discord.com/invite/playwright-807756831384403968)

## 测试即时导航

如果你正在使用 [Cache Components](../../api-reference/config/next-config-js/cacheComponents.md)，来自 `@next/playwright` 的 `instant()` 辅助函数可以让你断言导航后、动态内容流式传输进来之前立即可见的内容。该辅助函数目前为实验性功能。

> **Good to know:**
>
> 回调测试的 UI 与你在[导航检查器](../instant-navigation.md#visualize-loading-states-with-the-nextjs-devtools)中通过**Pause on navigations**检查的 UI 相同。回调结束时，`instant()` 会解除暂停，效果等同于点击 **Resume**。

### 安装辅助函数

将辅助函数添加到运行 Playwright 检查的包中：

**pnpm**

```bash
pnpm add -D @next/playwright
```

**npm**

```bash
npm install -D @next/playwright
```

**yarn**

```bash
yarn add -D @next/playwright
```

**bun**

```bash
bun add -D @next/playwright
```

启用 Cache Components 后，你可以在 `next dev` 中直接使用该辅助函数，无需额外配置。对于 `next build` 和 `next start`，请按[生产构建](#production-builds)中的说明启用测试 API。

你也可以在独立脚本中将来自 `playwright` 或 `playwright-core` 的 `Page` 传给 `instant()`。`@playwright/test` 运行器是可选的。

### 初始页面加载

在初始页面加载或重新加载时，`instant()` 让你可以在动态服务器内容保持暂停的情况下测试路由的静态外壳：

```ts highlight={5-15} title="e2e/initial-load.test.ts"
import { expect, test } from '@playwright/test'
import { instant } from '@next/playwright'

test('shows the initial shell', async ({ page, baseURL }) => {
  await instant(
    page,
    async () => {
      await page.goto('/dashboard')
      await expect(
        page.getByRole('heading', { name: 'Dashboard' })
      ).toBeVisible()
    },
    { baseURL }
  )
})
```

传入 Playwright 配置的 `baseURL`，以便辅助函数能在 `page.goto()` 之前设置暂停。在回调内部，对静态内容和加载状态进行断言。`instant()` 返回后，动态内容即可流式传入，此时你可以对完成的页面进行断言。

### 客户端导航

在客户端导航时，`instant()` 让你可以测试目标页面的预取 UI。在回调内部点击链接：

```ts highlight={7-11} title="e2e/navigation.test.ts"
import { expect, test } from '@playwright/test'
import { instant } from '@next/playwright'

test('shows the dashboard shell', async ({ page }) => {
  await page.goto('/')

  await instant(page, async () => {
    await page.getByRole('link', { name: 'Dashboard' }).click()
    await page.waitForURL((url) => url.pathname === '/dashboard')
    await expect(page.getByRole('heading', { name: 'Dashboard' })).toBeVisible()
  })
})
```

预取的 UI 可能包含的内容多于初始静态外壳，具体取决于该链接的[预取配置](../optimizing-prefetching.md)。如果页面的全部内容都已缓存或预取，你可以在回调内部对整个页面进行断言。在 `instant()` 返回后再检查剩余的动态内容。

在断言目标 URL 的 UI 之前，请先等待该 URL 出现。否则，共享的选择器可能会在导航完成前匹配到源页面。如果目标页面在动态内容暂停时无法出现，那么等待 URL 会超时，测试随之失败。

Cache Components 可能会保留先前页面并将其隐藏在 DOM 中。请使用默认排除隐藏元素的 `getByRole`，或用 `.filter({ visible: true })` 过滤其他定位器。参见[测试保留的 UI](../preserving-ui-state.md#testing)。

### 生产构建

在启用 Cache Components 的 `next dev` 中，测试 API 自动可用。要测试生产构建，请只为测试服务器启用 [`experimental.exposeTestingApiInProductionBuild`](../../api-reference/config/next-config-js/exposeTestingApiInProductionBuild.md)：

**TypeScript**

```ts highlight={3,8} title="next.config.ts" 
import type { NextConfig } from 'next'

const exposeTestingApi = process.env.EXPOSE_TESTING_API === '1'

const nextConfig: NextConfig = {
  cacheComponents: true,
  experimental: {
    exposeTestingApiInProductionBuild: exposeTestingApi,
  },
}

export default nextConfig
```

**JavaScript**

```js highlight={1,7} title="next.config.js" 
const exposeTestingApi = process.env.EXPOSE_TESTING_API === '1'

/** @type {import('next').NextConfig} */
const nextConfig = {
  cacheComponents: true,
  experimental: {
    exposeTestingApiInProductionBuild: exposeTestingApi,
  },
}

module.exports = nextConfig
```

在构建和启动测试服务器时设置 `EXPOSE_TESTING_API=1`。

```bash title="Terminal"
EXPOSE_TESTING_API=1 pnpm build
EXPOSE_TESTING_API=1 pnpm start
```

在面向用户的生产部署中请保持该选项关闭。

### 参数

```ts
function instant<T>(
  page: Page,
  callback: () => Promise<T>,
  options?: { baseURL?: string }
): Promise<T>
```

| 参数              | 说明                                                                                       |
| ----------------- | ------------------------------------------------------------------------------------------ |
| `page`            | 用于导航和检查的 Playwright 页面。                                                         |
| `callback`        | 包含导航操作和断言的异步函数。动态服务器内容在它完成前保持暂停。                           |
| `options.baseURL` | 应用 URL。在首次页面加载前必填。页面加载后会默认为 `page.url()`。                         |

返回的 Promise 会以回调的结果 resolve，或以回调的错误 reject。回调结束时（包括断言失败时），辅助函数会解除暂停。

### 开发环境中的请求拦截

Playwright 允许你使用 [`page.route()`](https://playwright.dev/docs/api/class-page#page-route) 或 [`browserContext.route()`](https://playwright.dev/docs/api/class-browsercontext#browser-context-route) 拦截网络请求。例如，测试可以延迟响应以检查加载状态，或返回错误以查看页面如何处理失败的请求。

注册任一处处理器都会禁用浏览器的 HTTP 缓存，即使没有任何请求匹配。此时 Chromium 会在请求中发送 `Cache-Control: no-cache`，包括初始页面加载。当 `next dev` 收到该请求头时，它会[绕过服务器缓存](https://nextjs.org/docs/messages/cache-bypass-in-dev)，并对该请求跳过[即时导航校验](https://nextjs.org/docs/messages/instant-navigation-validation)。于是测试可能在未报告导航被阻塞的情况下通过。

- **要在导航期间检查加载状态**，请将页面加载或链接点击包裹在 [`instant()`](#testing-instant-navigations) 中，而不是延迟请求。在回调内部断言加载 UI，然后在回调返回后检查完成的页面。[即时导航指南](../instant-navigation.md#prevent-regressions-with-e2e-tests)展示了这两种导航。
- **要模拟失败的请求**，请保留该路由处理器。要校验跳转到同一页面的导航，请在不带拦截的全新浏览器上下文中打开它。如果该路由被阻塞，浏览器或 `next dev` 终端会显示[是什么阻塞了它](../instant-navigation.md#fixing-a-navigation-that-blocks)。

### 限制

- 如果某个路由没有静态外壳，`instant()` 无法显示它，Next.js 会解除暂停。在 `next dev` 中于 `instant()` 之外打开该路由，即可查看是什么阻塞了它。参见[修复被阻塞的导航](../instant-navigation.md#fixing-a-navigation-that-blocks)。
- 这些测试假定缓存已预热，并检查在动态服务器内容到达之前有哪些 UI 可以渲染。它们不度量冷缓存加载时间或预取延迟。
- 暂停作用于浏览器上下文。在同一上下文中嵌套调用或并发调用 `instant()` 会抛出错误。并发测试请使用独立的上下文。
- 暂停会阻止动态服务器内容，但允许水合继续进行。不需要这些内容的客户端组件在断言执行时可能已经可见。
- 暂停使用按主机名（而非端口）作用域的 cookie。请避免在同一浏览器上下文中对同一主机名下的不同应用混用该机制。

### 搜索参数更新

仅更改搜索参数会更新现有页面。如果该更新因未被预取的数据而挂起，React 可以保持先前内容可见，而不是显示回退内容。

`instant()` 会保留这些数据直到回调结束。因此在回调内等待更新后的 URL 或内容可能会超时，即使普通导航工作正常。如果保留内容正是预期的体验，请在不用暂停的情况下测试[待定反馈](../interactive-apps.md#step-3-filter-with-pending-feedback)和完成后的更新。当所需内容已经可用时，搜索参数更新仍然可以是即时的。

进一步了解如何测试即时导航。

- [即时导航](../instant-navigation.md)：了解如何组织应用以预取和预渲染更多内容，从而提供即时页面加载和客户端导航。
