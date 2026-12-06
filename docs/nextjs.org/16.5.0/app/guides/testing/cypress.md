---
source_url: https://nextjs.org/docs/app/guides/testing/cypress
source_hash: sha256:e3bc56f3ed165651cd40af3c44745d1173cfbf6bd1e7bfe7026c1ad6a173680f
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何在 Next.js 中配置 Cypress

[Cypress](https://www.cypress.io/) 是一个用于**端到端（E2E）测试**和**组件测试**的测试运行器。本页将展示如何在 Next.js 中配置 Cypress 并编写你的第一批测试。

> **Warning:**
>
> - 13.6.3 以下的 Cypress 版本在使用 `moduleResolution:"bundler"` 时不支持 [TypeScript 5](https://github.com/cypress-io/cypress/issues/27731)。不过该问题已在 Cypress 13.6.3 及更高版本中解决。[cypress v13.6.3](https://docs.cypress.io/guides/references/changelog#13-6-3)

## 快速开始

你可以使用 `create-next-app` 搭配 [with-cypress 示例](https://github.com/vercel/next.js/tree/canary/examples/with-cypress)快速上手。

**pnpm**

```bash
pnpm create next-app --example with-cypress with-cypress-app
```

**npm**

```bash
npx create-next-app@latest --example with-cypress with-cypress-app
```

**yarn**

```bash
yarn create next-app --example with-cypress with-cypress-app
```

**bun**

```bash
bun create next-app --example with-cypress with-cypress-app
```

## 手动配置

要手动配置 Cypress，请将 `cypress` 安装为开发依赖：

**pnpm**

```bash
pnpm add -D cypress
```

**npm**

```bash
npm install -D cypress
```

**yarn**

```bash
yarn add -D cypress
```

**bun**

```bash
bun add -D cypress
```

把 Cypress 的 `open` 命令添加到 `package.json` 的 scripts 字段中：

```json title="package.json"
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "eslint",
    "cypress:open": "cypress open"
  }
}
```

首次运行 Cypress，以打开 Cypress 测试套件：

**pnpm**

```bash
pnpm cypress:open
```

**npm**

```bash
npm run cypress:open
```

**yarn**

```bash
yarn cypress:open
```

**bun**

```bash
bun run cypress:open
```

你可以选择配置 **E2E 测试**和/或**组件测试**。选择其中任一选项都会自动在你的项目中创建 `cypress.config.js` 文件和 `cypress` 文件夹。

## 编写你的第一个 Cypress E2E 测试

确保你的 `cypress.config` 文件包含以下配置：

**TypeScript**

```ts title="cypress.config.ts" 
import { defineConfig } from 'cypress'

export default defineConfig({
  e2e: {
    setupNodeEvents(on, config) {},
  },
})
```

**JavaScript**

```js title="cypress.config.js" 
const { defineConfig } = require('cypress')

module.exports = defineConfig({
  e2e: {
    setupNodeEvents(on, config) {},
  },
})
```

然后，创建两个新的 Next.js 文件：

```jsx title="app/page.js"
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

```jsx title="app/about/page.js"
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

添加一个测试，检查导航是否正常工作：

```js title="cypress/e2e/app.cy.js"
describe('Navigation', () => {
  it('should navigate to the about page', () => {
    // Start from the index page
    cy.visit('http://localhost:3000/')

    // Find a link with an href attribute containing "about" and click it
    cy.get('a[href*="about"]').click()

    // The new url should include "/about"
    cy.url().should('include', '/about')

    // The new page should contain an h1 with "About"
    cy.get('h1').filter(':visible').contains('About')
  })
})
```

### 测试由 Cache Components 保留的路由

在 Cache Components 下，客户端导航之后先前的页面仍会保留在 DOM 中（只是隐藏）。`cy.get()` 之类的查询仍然可以匹配到这些元素。在交互之前或断言数量之前，使用 [`.filter(':visible')`](https://docs.cypress.io/api/commands/filter#Filter-to-visible-elements-with-the-visible-selector) 缩小匹配范围。更多细节参见[测试被保留的 UI](../preserving-ui-state.md#testing)。

### 运行 E2E 测试

Cypress 会模拟用户浏览你的应用，这要求你的 Next.js 服务器正在运行。我们建议针对生产代码运行测试，这样更接近应用的真实行为。

运行 `npm run build && npm run start` 构建你的 Next.js 应用，然后在另一个终端窗口中运行 `npm run cypress:open` 启动 Cypress 并运行你的 E2E 测试套件。

> **Good to know:**
>
> - 在 `cypress.config.js` 配置文件中添加 `baseUrl: 'http://localhost:3000'`，就可以用 `cy.visit("/")` 代替 `cy.visit("http://localhost:3000/")`。
> - 另一种做法是安装 [`start-server-and-test`](https://www.npmjs.com/package/start-server-and-test) 包，让 Next.js 生产服务器与 Cypress 一起运行。安装后，把 `"test": "start-server-and-test start http://localhost:3000 cypress"` 添加到 `package.json` 的 scripts 字段中。记得在有新改动后重新构建应用。

## 编写你的第一个 Cypress 组件测试

组件测试会构建并挂载特定组件，无需打包整个应用或启动服务器。

在 Cypress 应用中选择 **Component Testing**，然后选择 **Next.js** 作为前端框架。项目中将创建 `cypress/component` 文件夹，并更新 `cypress.config.js` 文件以启用组件测试。

确保你的 `cypress.config` 文件包含以下配置：

**TypeScript**

```ts title="cypress.config.ts" 
import { defineConfig } from 'cypress'

export default defineConfig({
  component: {
    devServer: {
      framework: 'next',
      bundler: 'webpack',
    },
  },
})
```

**JavaScript**

```js title="cypress.config.js" 
const { defineConfig } = require('cypress')

module.exports = defineConfig({
  component: {
    devServer: {
      framework: 'next',
      bundler: 'webpack',
    },
  },
})
```

沿用上一节中的相同组件，添加一个测试来验证组件渲染出预期的输出：

```tsx title="cypress/component/about.cy.tsx"
import Page from '../../app/page'

describe('<Page />', () => {
  it('should render and display expected content', () => {
    // Mount the React component for the Home page
    cy.mount(<Page />)

    // The new page should contain an h1 with "Home"
    cy.get('h1').contains('Home')

    // Validate that a link with the expected URL is present
    // Following the link is better suited to an E2E test
    cy.get('a[href="/about"]').should('be.visible')
  })
})
```

> **Good to know:**
>
> - Cypress 目前不支持对 `async` 服务器组件进行组件测试。我们建议使用 E2E 测试。
> - 由于组件测试不需要 Next.js 服务器，`<Image />` 这类依赖服务器可用的功能可能无法开箱即用。

### 运行组件测试

在终端中运行 `npm run cypress:open` 启动 Cypress 并运行你的组件测试套件。

## 持续集成（CI）

除了交互式测试，你还可以使用 `cypress run` 命令以无头方式运行 Cypress，这更适合 CI 环境：

```json title="package.json"
{
  "scripts": {
    //...
    "e2e": "start-server-and-test dev http://localhost:3000 \"cypress open --e2e\"",
    "e2e:headless": "start-server-and-test dev http://localhost:3000 \"cypress run --e2e\"",
    "component": "cypress open --component",
    "component:headless": "cypress run --component"
  }
}
```

你可以从以下资源中进一步了解 Cypress 与持续集成：

- [Next.js 与 Cypress 示例](https://github.com/vercel/next.js/tree/canary/examples/with-cypress)
- [Cypress 持续集成文档](https://docs.cypress.io/guides/continuous-integration/introduction)
- [Cypress GitHub Actions 指南](https://on.cypress.io/github-actions)
- [官方 Cypress GitHub Action](https://github.com/cypress-io/github-action)
- [Cypress Discord](https://discord.com/invite/cypress)
