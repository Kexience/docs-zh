---
source_url: https://nextjs.org/docs/app/guides/environment-variables
source_hash: sha256:91213748072f1b2251f4bb0ab33567d3a03a421a3b2716409166b6f582449931
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何在 Next.js 中使用环境变量

Next.js 内置对环境变量的支持，让你可以做到以下几点：

- [使用 `.env` 加载环境变量](#loading-environment-variables)
- [通过 `NEXT_PUBLIC_` 前缀为浏览器打包环境变量](#bundling-environment-variables-for-the-browser)

> **Warning:**
>
> 默认的 `create-next-app` 模板确保所有 `.env` 文件都被加入 `.gitignore`。你几乎永远不该把这些文件提交到仓库。

## 加载环境变量

Next.js 内置支持从 `.env*` 文件加载环境变量到 `process.env`。

```txt title=".env"
DB_HOST=localhost
DB_USER=myuser
DB_PASS=mypassword
```

> **Note:**
>
> Next.js 也支持 `.env*` 文件中的多行变量：
>
> ```bash
> # .env
>
> # you can write with line breaks
> PRIVATE_KEY="-----BEGIN RSA PRIVATE KEY-----
> ...
> Kh9NV...
> ...
> -----END DSA PRIVATE KEY-----"
>
> # or with `\n` inside double quotes
> PRIVATE_KEY="-----BEGIN RSA PRIVATE KEY-----\nKh9NV...\n-----END DSA PRIVATE KEY-----\n"
> ```

> **Note:**
>
> 如果你使用 `/src` 文件夹，请注意 Next.js **只**会从父文件夹加载 .env 文件，**不会**从 `/src` 文件夹加载。
> 这会把 `process.env.DB_HOST`、`process.env.DB_USER` 和 `process.env.DB_PASS` 自动加载到 Node.js 环境中，使你可以在[路由处理器](../api-reference/file-conventions/route.md)中使用它们。

例如：

```js title="app/api/route.js"
export async function GET() {
  const db = await myDB.connect({
    host: process.env.DB_HOST,
    username: process.env.DB_USER,
    password: process.env.DB_PASS,
  })
  // ...
}
```

### 使用 `@next/env` 加载环境变量

如果你需要在 Next.js 运行时之外加载环境变量，例如在 ORM 或测试运行器的根配置文件中，可以使用 `@next/env` 包。

Next.js 内部就是用这个包从 `.env*` 文件加载环境变量的。

要使用它，请安装该包，并使用 `loadEnvConfig` 函数加载环境变量：

**pnpm**

```bash
pnpm add @next/env
```

**npm**

```bash
npm install @next/env
```

**yarn**

```bash
yarn add @next/env
```

**bun**

```bash
bun add @next/env
```

**TypeScript**

```tsx title="envConfig.ts" 
import { loadEnvConfig } from '@next/env'

const projectDir = process.cwd()
loadEnvConfig(projectDir)
```

**JavaScript**

```jsx title="envConfig.js" 
import { loadEnvConfig } from '@next/env'

const projectDir = process.cwd()
loadEnvConfig(projectDir)
```

然后，你可以在需要的地方导入该配置。例如：

**TypeScript**

```tsx title="orm.config.ts" 
import './envConfig.ts'

export default defineConfig({
  dbCredentials: {
    connectionString: process.env.DATABASE_URL!,
  },
})
```

**JavaScript**

```jsx title="orm.config.js" 
import './envConfig.js'

export default defineConfig({
  dbCredentials: {
    connectionString: process.env.DATABASE_URL,
  },
})
```

`@next/env` 以 CommonJS 模块发布。在原生 ES 模块中，例如 `.mjs` 或 `.mts` 文件，或带有 `"type": "module"` 的包中的文件，Node.js 找不到该具名导出，并抛出 `SyntaxError: Named export 'loadEnvConfig' not found`。在这些文件里，请导入默认导出并从它读取 `loadEnvConfig`：

```js title="envConfig.mjs"
import nextEnv from '@next/env'

const { loadEnvConfig } = nextEnv

const projectDir = process.cwd()
loadEnvConfig(projectDir)
```

在你的工具链会编译为 CommonJS 的文件中保留具名导入，因为在那种情况下默认导入可能是 `undefined`。

### 引用其他变量

Next.js 会自动展开使用 `$` 引用其他变量的变量，例如 `.env*` 文件中的 `$VARIABLE`。这让你可以引用其他密钥。例如：

```txt title=".env"
TWITTER_USER=nextjs
TWITTER_URL=https://x.com/$TWITTER_USER
```

在上面的例子中，`process.env.TWITTER_URL` 会被设置为 `https://x.com/nextjs`。

> **Good to know:**
>
> 如果你需要在实际值中使用 `$` 字符，需要对其进行转义，例如 `\$`。

## 为浏览器打包环境变量

非 `NEXT_PUBLIC_` 环境变量只在 Node.js 环境中可用，这意味着浏览器无法访问它们（客户端运行在不同的*环境*中）。

为了让环境变量的值在浏览器中可访问，Next.js 可以在构建时把值“内联”到发送给客户端的 js 打包文件中，把所有对 `process.env.[variable]` 的引用替换为硬编码的值。要让它这样做，你只需给变量加上 `NEXT_PUBLIC_` 前缀。例如：

```txt title=".env"
NEXT_PUBLIC_ANALYTICS_ID=abcdefghijk
```

这会告诉 Next.js 把 Node.js 环境中所有对 `process.env.NEXT_PUBLIC_ANALYTICS_ID` 的引用替换为你运行 `next build` 时环境中的值，使你能在代码的任何地方使用它。它会被内联到发送给浏览器的任何 JavaScript 中。

> **Note:**
>
> 构建之后，你的应用将不再响应这些环境变量的变化。例如，如果你使用 Heroku 流水线把一个环境中构建的 slug 提升到另一个环境，或者构建并部署单个 Docker 镜像到多个环境，所有 `NEXT_PUBLIC_` 变量都会冻结为构建时求值的结果，因此这些值需要在构建项目时正确设置。如果你需要访问运行时的环境变量值，必须自行搭建 API 把它们提供给客户端（按需提供或在初始化时提供）。

```jsx title="pages/index.js"
import setupAnalyticsService from '../lib/my-analytics-service'

// 'NEXT_PUBLIC_ANALYTICS_ID' can be used here as it's prefixed by 'NEXT_PUBLIC_'.
// It will be transformed at build time to `setupAnalyticsService('abcdefghijk')`.
setupAnalyticsService(process.env.NEXT_PUBLIC_ANALYTICS_ID)

function HomePage() {
  return <h1>Hello World</h1>
}

export default HomePage
```

注意，动态查找*不会*被内联，例如：

```js
// This will NOT be inlined, because it uses a variable
const varName = 'NEXT_PUBLIC_ANALYTICS_ID'
setupAnalyticsService(process.env[varName])

// This will NOT be inlined, because it uses a variable
const env = process.env
setupAnalyticsService(env.NEXT_PUBLIC_ANALYTICS_ID)
```

### 运行时环境变量

Next.js 可以同时支持构建时和运行时的环境变量。

**默认情况下，环境变量只在服务器上可用**。要把环境变量暴露给浏览器，它必须以 `NEXT_PUBLIC_` 为前缀。不过，这些公开的环境变量会在 `next build` 期间被内联到 JavaScript 打包文件中。

你可以在动态渲染期间安全地在服务器上读取环境变量：

**TypeScript**

```tsx title="app/page.tsx" 
import { connection } from 'next/server'

export default async function Component() {
  await connection()
  // cookies, headers, and other Request-time APIs
  // will also opt into dynamic rendering, meaning
  // this env variable is evaluated at runtime
  const value = process.env.MY_VALUE
  // ...
}
```

**JavaScript**

```jsx title="app/page.js" 
import { connection } from 'next/server'

export default async function Component() {
  await connection()
  // cookies, headers, and other Request-time APIs
  // will also opt into dynamic rendering, meaning
  // this env variable is evaluated at runtime
  const value = process.env.MY_VALUE
  // ...
}
```

这让你可以使用同一个 Docker 镜像，在不同值的多个环境中逐步提升。

**Good to know:**

- 你可以使用 [`register` 函数](./instrumentation.md)在服务器启动时运行代码。

## 测试环境变量

除了 `development` 和 `production` 环境，还有第三种选项：`test`。就像你可以为开发或生产环境设置默认值一样，你也可以用 `.env.test` 文件为 `testing` 环境做同样的事（尽管它不如前两种常见）。在 `testing` 环境中，Next.js 不会从 `.env.development` 或 `.env.production` 加载环境变量。

当你使用 `jest` 或 `cypress` 之类的工具运行测试，并且需要只为测试目的设置特定环境变量时，这一项很有用。如果 `NODE_ENV` 被设为 `test`，就会加载测试默认值，不过你通常不需要手动这样做，测试工具会为你处理。

你需要记住 `test` 环境与 `development`、`production` 之间有一个小差别：`.env.local` 不会被加载，因为你期望测试对每个人都产生相同的结果。这样每次测试执行都会忽略你的 `.env.local`（它本意是覆盖默认设置），从而在不同执行之间使用相同的环境默认值。

> **Good to know:**
>
> 与默认环境变量类似，`.env.test` 文件应包含在你的仓库中，但 `.env.test.local` 不应包含，因为 `.env*.local` 本意是通过 `.gitignore` 忽略的。

在运行单元测试时，你可以利用 `@next/env` 包中的 `loadEnvConfig` 函数，确保以与 Next.js 相同的方式加载环境变量。

```js
// The below can be used in a Jest global setup file or similar for your testing set-up
import { loadEnvConfig } from '@next/env'

export default async () => {
  const projectDir = process.cwd()
  loadEnvConfig(projectDir)
}
```

如果你的 setup 文件以原生 ES 模块运行，请使用[使用 `@next/env` 加载环境变量](#loading-environment-variables-with-nextenv)中展示的默认导入。

## 环境变量加载顺序

环境变量按以下顺序在这些位置查找，一旦找到该变量就停止。

1. `process.env`
2. `.env.$(NODE_ENV).local`
3. `.env.local`（当 `NODE_ENV` 为 `test` 时不检查。）
4. `.env.$(NODE_ENV)`
5. `.env`

例如，如果 `NODE_ENV` 为 `development`，并且你在 `.env.development.local` 和 `.env` 中都定义了一个变量，则使用 `.env.development.local` 中的值。

> **Good to know:**
>
> `NODE_ENV` 允许的值为 `production`、`development` 和 `test`。

## Good to know

- 如果你使用 [`/src` 目录](../api-reference/file-conventions/src-folder.md)，`.env.*` 文件应保留在项目根目录。
- 如果环境变量 `NODE_ENV` 未赋值，Next.js 在运行 `next dev` 命令时会自动赋值为 `development`，其他所有命令则为 `production`。
- 如果在运行 `next build` 时 `NODE_ENV` 被设为 `development`，构建会失败，除非你选择启用开发构建。参见[非标准 `NODE_ENV`](https://nextjs.org/docs/messages/non-standard-node-env)。

## 版本历史

| 版本     | 变更                                          |
| -------- | --------------------------------------------- |
| `v9.4.0` | 引入对 `.env` 和 `NEXT_PUBLIC_` 的支持。      |
