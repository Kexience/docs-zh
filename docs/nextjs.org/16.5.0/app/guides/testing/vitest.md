---
source_url: https://nextjs.org/docs/app/guides/testing/vitest
source_hash: sha256:50fea68c02cabc6a9582703f7ded6a3ab8966e79e031b58b81578d8b8785de70
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何在 Next.js 中设置 Vitest

Vitest 和 React Testing Library 经常一起用于**单元测试**。本指南将展示如何为 Next.js 配置 Vitest，并编写你的第一个测试。

> **Good to know:**
>
> 由于 `async` 服务器组件对 React 生态来说是新事物，Vitest 目前尚不支持它们。你仍然可以为同步的服务器组件和客户端组件运行**单元测试**，但对于 `async` 组件，我们建议使用**端到端测试**。

## 快速开始

你可以使用 `create-next-app` 配合 Next.js 的 [with-vitest](https://github.com/vercel/next.js/tree/canary/examples/with-vitest) 示例快速开始：

**pnpm**

```bash
pnpm create next-app --example with-vitest with-vitest-app
```

**npm**

```bash
npx create-next-app@latest --example with-vitest with-vitest-app
```

**yarn**

```bash
yarn create next-app --example with-vitest with-vitest-app
```

**bun**

```bash
bun create next-app --example with-vitest with-vitest-app
```

## 手动设置

Vitest 5 和 jsdom 31 要求的 Node.js 版本高于 [Next.js 的最低要求](../../getting-started/installation.md#system-requirements)。请使用 Node.js 24 发行线中 24.15 或更高版本进行下面的设置。如果你使用其他 Node.js 版本，请根据 [Vitest 安装要求](https://vitest.dev/guide/)和 [jsdom 要求](https://github.com/jsdom/jsdom#basic-usage)选择兼容的依赖版本。

对于 TypeScript 项目，下面的命令还会安装 `@types/node@24` 以匹配该运行时并满足 Vitest 5 的对等依赖。这会替换由 `create-next-app` 生成的项目中的 `@types/node@20` 依赖。仅升级 Node.js 不会更新这些类型定义。

要手动设置 Vitest，请将 `vitest` 及以下包安装为开发依赖：

**pnpm**

```bash
# Using TypeScript
pnpm add -D vitest @vitejs/plugin-react jsdom @testing-library/react @testing-library/dom vite-tsconfig-paths @types/node@24
# Using JavaScript
pnpm add -D vitest @vitejs/plugin-react jsdom @testing-library/react @testing-library/dom
```

**npm**

```bash
# Using TypeScript
npm install -D vitest @vitejs/plugin-react jsdom @testing-library/react @testing-library/dom vite-tsconfig-paths @types/node@24
# Using JavaScript
npm install -D vitest @vitejs/plugin-react jsdom @testing-library/react @testing-library/dom
```

**yarn**

```bash
# Using TypeScript
yarn add -D vitest @vitejs/plugin-react jsdom @testing-library/react @testing-library/dom vite-tsconfig-paths @types/node@24
# Using JavaScript
yarn add -D vitest @vitejs/plugin-react jsdom @testing-library/react @testing-library/dom
```

**bun**

```bash
# Using TypeScript
bun add -D vitest @vitejs/plugin-react jsdom @testing-library/react @testing-library/dom vite-tsconfig-paths @types/node@24
# Using JavaScript
bun add -D vitest @vitejs/plugin-react jsdom @testing-library/react @testing-library/dom
```

在项目根目录创建 `vitest.config.mts|js` 文件，并添加以下选项：

**TypeScript**

```ts title="vitest.config.mts" 
import { defineConfig } from 'vitest/config'
import react from '@vitejs/plugin-react'
import tsconfigPaths from 'vite-tsconfig-paths'

export default defineConfig({
  plugins: [tsconfigPaths(), react()],
  test: {
    environment: 'jsdom',
  },
})
```

**JavaScript**

```js title="vitest.config.js" 
import { defineConfig } from 'vitest/config'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  test: {
    environment: 'jsdom',
  },
})
```

有关配置 Vitest 的更多信息，请参阅 [Vitest 配置](https://vitest.dev/config/#configuration)文档。

然后，在 `package.json` 中添加 `test` 脚本：

```json title="package.json"
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "test": "vitest"
  }
}
```

当你运行 `npm run test` 时，Vitest 默认会**监听**项目中的变化。

## 创建你的第一个 Vitest 单元测试

通过创建一个测试来检查 `<Page />` 组件是否成功渲染标题，以确认一切正常工作：

**TypeScript**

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

```tsx title="__tests__/page.test.tsx" 
import { expect, test } from 'vitest'
import { render, screen } from '@testing-library/react'
import Page from '../app/page'

test('Page', () => {
  render(<Page />)
  expect(screen.getByRole('heading', { level: 1, name: 'Home' })).toBeDefined()
})
```

**JavaScript**

```jsx title="app/page.jsx" 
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

```jsx title="__tests__/page.test.jsx" 
import { expect, test } from 'vitest'
import { render, screen } from '@testing-library/react'
import Page from '../app/page'

test('Page', () => {
  render(<Page />)
  expect(screen.getByRole('heading', { level: 1, name: 'Home' })).toBeDefined()
})
```

> **Good to know:**
>
> 上面的示例使用了常见的 `__tests__` 约定，但测试文件也可以与 `app` 路由放在同一目录下。

Vitest 的 jsdom 环境不会运行 App Router 的导航运行时。请使用显式 mock 来测试你自己的 `onNavigate` 逻辑或使用 `useLinkStatus` 的 UI。要验证导航和待定状态，请针对正在运行的 Next.js 应用使用 [Playwright E2E 测试](./playwright.md#creating-your-first-playwright-e2e-test)。

## 运行测试

然后，运行以下命令来执行你的测试：

**pnpm**

```bash
pnpm test
```

**npm**

```bash
npm run test
```

**yarn**

```bash
yarn test
```

**bun**

```bash
bun run test
```

## 其他资源

以下资源可能会有所帮助：

- [Next.js 配合 Vitest 示例](https://github.com/vercel/next.js/tree/canary/examples/with-vitest)
- [Vitest 文档](https://vitest.dev/guide/)
- [React Testing Library 文档](https://testing-library.com/docs/react-testing-library/intro/)
