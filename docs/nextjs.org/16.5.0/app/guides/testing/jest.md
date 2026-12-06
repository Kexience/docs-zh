---
source_url: https://nextjs.org/docs/app/guides/testing/jest
source_hash: sha256:ba9825070bd71148522afbe5c0945fee89f2e03230d14e01f628992a83177633
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何在 Next.js 中设置 Jest

Jest 和 React Testing Library 经常一起用于**单元测试**和**快照测试**。本指南将展示如何为 Next.js 配置 Jest，并编写你的第一个测试。

> **Good to know:**
>
> 由于 `async` 服务器组件对 React 生态来说是新事物，Jest 目前尚不支持它们。你仍然可以为同步的服务器组件和客户端组件运行**单元测试**，但对于 `async` 组件，我们建议使用**端到端测试**。

## 快速开始

你可以使用 `create-next-app` 配合 Next.js 的 [with-jest](https://github.com/vercel/next.js/tree/canary/examples/with-jest) 示例快速开始：

**pnpm**

```bash
pnpm create next-app --example with-jest with-jest-app
```

**npm**

```bash
npx create-next-app@latest --example with-jest with-jest-app
```

**yarn**

```bash
yarn create next-app --example with-jest with-jest-app
```

**bun**

```bash
bun create next-app --example with-jest with-jest-app
```

## 手动设置

自 [Next.js 12](https://nextjs.org/blog/next-12) 发布以来，Next.js 已内置了 Jest 配置。

要设置 Jest，请将 `jest` 及以下包安装为开发依赖：

**pnpm**

```bash
pnpm add -D jest jest-environment-jsdom @testing-library/react @testing-library/dom @testing-library/jest-dom ts-node @types/jest
```

**npm**

```bash
npm install -D jest jest-environment-jsdom @testing-library/react @testing-library/dom @testing-library/jest-dom ts-node @types/jest
```

**yarn**

```bash
yarn add -D jest jest-environment-jsdom @testing-library/react @testing-library/dom @testing-library/jest-dom ts-node @types/jest
```

**bun**

```bash
bun add -D jest jest-environment-jsdom @testing-library/react @testing-library/dom @testing-library/jest-dom ts-node @types/jest
```

运行以下命令生成基础的 Jest 配置文件：

**pnpm**

```bash
pnpm create jest@latest
```

**npm**

```bash
npm init jest@latest
```

**yarn**

```bash
yarn create jest@latest
```

**bun**

```bash
bun create jest@latest
```

该命令会引导你完成一系列提示，为你的项目设置 Jest，其中会自动创建 `jest.config.ts|js` 文件。

更新配置文件以使用 `next/jest`。这个转换器包含让 Jest 与 Next.js 协同工作所需的全部配置项：

**TypeScript**

```ts title="jest.config.ts" 
import type { Config } from 'jest'
import nextJest from 'next/jest.js'

const createJestConfig = nextJest({
  // Provide the path to your Next.js app to load next.config.js and .env files in your test environment
  dir: './',
})

// Add any custom config to be passed to Jest
const config: Config = {
  coverageProvider: 'v8',
  testEnvironment: 'jsdom',
  // Add more setup options before each test is run
  // setupFilesAfterEnv: ['<rootDir>/jest.setup.ts'],
}

// createJestConfig is exported this way to ensure that next/jest can load the Next.js config which is async
export default createJestConfig(config)
```

**JavaScript**

```js title="jest.config.js" 
const nextJest = require('next/jest')

/** @type {import('jest').Config} */
const createJestConfig = nextJest({
  // Provide the path to your Next.js app to load next.config.js and .env files in your test environment
  dir: './',
})

// Add any custom config to be passed to Jest
const config = {
  coverageProvider: 'v8',
  testEnvironment: 'jsdom',
  // Add more setup options before each test is run
  // setupFilesAfterEnv: ['<rootDir>/jest.setup.ts'],
}

// createJestConfig is exported this way to ensure that next/jest can load the Next.js config which is async
module.exports = createJestConfig(config)
```

在底层，`next/jest` 会为你自动配置 Jest，包括：

- 使用 [Next.js 编译器](../../../architecture/nextjs-compiler.md)设置 `transform`。
- 自动模拟样式表（`.css`、`.module.css` 及其 scss 变体）、图片导入和 [`next/font`](../../api-reference/components/font.md)。
- 将 `.env`（及其所有变体）加载到 `process.env`。
- 在测试解析和转换时忽略 `node_modules`。
- 在测试解析时忽略 `.next`。
- 加载 `next.config.js` 以获取启用 SWC 转换的开关。

> **Good to know:**
>
> 若要直接测试环境变量，请在单独的 setup 脚本或 `jest.config.ts` 文件中手动加载它们。更多信息请参阅[测试环境变量](../environment-variables.md#test-environment-variables)。

## 可选：处理绝对导入和模块路径别名

如果你的项目使用了[模块路径别名](../../getting-started/installation.md#set-up-absolute-imports-and-module-path-aliases)，你需要配置 Jest 来解析这些导入，具体做法是将 `jsconfig.json` 文件中的 `paths` 选项与 `jest.config.js` 文件中的 `moduleNameMapper` 选项对应起来。例如：

```json title="tsconfig.json or jsconfig.json"
{
  "compilerOptions": {
    "module": "esnext",
    "moduleResolution": "bundler",
    "baseUrl": "./",
    "paths": {
      "@/components/*": ["components/*"]
    }
  }
}
```

```js title="jest.config.js"
moduleNameMapper: {
  // ...
  '^@/components/(.*)$': '<rootDir>/components/$1',
}
```

## 可选：用自定义匹配器扩展 Jest

`@testing-library/jest-dom` 提供了一组便捷的[自定义匹配器](https://github.com/testing-library/jest-dom#custom-matchers)，例如 `.toBeInTheDocument()`，使编写测试更容易。你可以通过在 Jest 配置文件中添加以下选项，为每个测试导入这些自定义匹配器：

**TypeScript**

```ts title="jest.config.ts" 
setupFilesAfterEnv: ['<rootDir>/jest.setup.ts']
```

**JavaScript**

```js title="jest.config.js" 
setupFilesAfterEnv: ['<rootDir>/jest.setup.js']
```

然后，在 `jest.setup` 中添加以下导入：

**TypeScript**

```ts title="jest.setup.ts" 
import '@testing-library/jest-dom'
```

**JavaScript**

```js title="jest.setup.js" 
import '@testing-library/jest-dom'
```

> **Good to know:**
>
> [`extend-expect` 已在 `v6.0` 中移除](https://github.com/testing-library/jest-dom/releases/tag/v6.0.0)，因此如果你使用的是 6 版本之前的 `@testing-library/jest-dom`，则需要改为导入 `@testing-library/jest-dom/extend-expect`。

如果你需要在每个测试之前添加更多 setup 选项，可以将它们添加到上面的 `jest.setup` 文件中。

## 在 `package.json` 中添加测试脚本

最后，在 `package.json` 文件中添加 Jest 的 `test` 脚本：

```json highlight={6-7} title="package.json"
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "test": "jest",
    "test:watch": "jest --watch"
  }
}
```

`jest --watch` 会在文件发生变化时重新运行测试。更多 Jest CLI 选项请参阅 [Jest 文档](https://jestjs.io/docs/cli#reference)。

### 创建你的第一个测试

你的项目现在已准备好运行测试。在项目根目录下创建一个名为 `__tests__` 的文件夹。

例如，我们可以添加一个测试，检查 `<Page />` 组件是否成功渲染了标题：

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

```jsx title="__tests__/page.test.jsx"
import '@testing-library/jest-dom'
import { render, screen } from '@testing-library/react'
import Page from '../app/page'

describe('Page', () => {
  it('renders a heading', () => {
    render(<Page />)

    const heading = screen.getByRole('heading', { level: 1 })

    expect(heading).toBeInTheDocument()
  })
})
```

你还可以（可选地）添加一个[快照测试](https://jestjs.io/docs/snapshot-testing)，以跟踪组件中任何意外变化：

```jsx title="__tests__/snapshot.js"
import { render } from '@testing-library/react'
import Page from '../app/page'

it('renders homepage unchanged', () => {
  const { container } = render(<Page />)
  expect(container).toMatchSnapshot()
})
```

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

如需进一步阅读，以下资源可能会有所帮助：

- [Next.js 配合 Jest 示例](https://github.com/vercel/next.js/tree/canary/examples/with-jest)
- [Jest 文档](https://jestjs.io/docs/getting-started)
- [React Testing Library 文档](https://testing-library.com/docs/react-testing-library/intro/)
- [Testing Playground](https://testing-playground.com/) - 使用良好的测试实践来匹配元素。
