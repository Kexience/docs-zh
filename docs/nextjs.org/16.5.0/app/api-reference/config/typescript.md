---
source_url: https://nextjs.org/docs/app/api-reference/config/typescript
source_hash: sha256:c1c34c1842a7cd2c77934b9a73870fa7989f27f9910db4521f34e9dc59d7f388
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# TypeScript

Next.js 内置了 TypeScript 支持：当你使用 `create-next-app` 创建新项目时，它会自动安装必要的包并配置好相应的设置。

要在现有项目中添加 TypeScript，请将文件重命名为 `.ts` / `.tsx`。运行 `next dev` 和 `next build`，它会自动安装必要的依赖，并添加一个包含推荐配置选项的 `tsconfig.json` 文件。

> **Good to know:**
>
> 如果你已经有 `jsconfig.json` 文件，请将旧 `jsconfig.json` 中的 `paths` 编译器选项复制到新的 `tsconfig.json` 文件中，然后删除旧的 `jsconfig.json` 文件。

## 使用 TypeScript 7

[TypeScript 7](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) 目前不提供 JavaScript 编译器 API。要在 `next build` 期间使用 TypeScript 7，请在你的项目中安装它：

**pnpm**

```bash
pnpm add -D typescript@^7
```

**npm**

```bash
npm install -D typescript@^7
```

**yarn**

```bash
yarn add -D typescript@^7
```

**bun**

```bash
bun add -D typescript@^7
```

Next.js 默认使用项目本地的 `tsc` CLI，因此无需额外配置。要改用 JavaScript 编译器 API，请将 [`experimental.useTypeScriptCli`](next-config-js/useTypeScriptCli.md) 设为 `false`。

> **Good to know:**
>
> - CLI 类型检查会输出 `tsc` 原生的诊断信息。它不会为路由、页面、布局或路由处理器应用 Next.js 特有的代码帧或重写错误。
> - CLI 会检查由你的 `tsconfig` 文件选中的整个项目。当该配置包含测试文件和 `.next/dev/types` 时，它们也会被检查。[`next build --debug-build-paths`](../cli/next.md#next-build-options) 不会缩小参与类型检查的文件范围，与此选项一起使用时会发出警告。
> - [`typescript.tsconfigPath`](#custom-tsconfig-path) 仍然用于选择传递给 `tsc` 的配置。[`typescript.ignoreBuildErrors`](#disabling-typescript-errors-in-production) 会跳过类型检查步骤，包括 CLI 检查器。
> - `experimental.useTypeScriptCli` 是实验性的，其行为可能会变化。

## IDE 插件

Next.js 包含一个自定义的 TypeScript 插件和类型检查器，VSCode 和其他代码编辑器可以利用它进行高级类型检查和自动补全。

你可以通过以下方式在 VS Code 中启用该插件：

1. 打开命令面板（`Ctrl/⌘` + `Shift` + `P`）
2. 搜索 "TypeScript: Select TypeScript Version"
3. 选择 "Use Workspace Version"

![TypeScript 命令面板](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/typescript-command-palette.png)

现在，在编辑文件时就会启用该自定义插件。默认情况下，运行 `next build` 时会使用项目本地的 `tsc` CLI。将 [`experimental.useTypeScriptCli`](#using-typescript-7) 设为 `false` 即可改用自定义类型检查器。

TypeScript 插件可以帮助：

- 在传入无效的[段配置选项](../file-conventions/route-segment-config.md)值时发出警告。
- 显示可用选项和上下文相关文档。
- 确保正确使用 `'use client'` 指令。
- 确保客户端 hook（如 `useState`）只在客户端组件中使用。

> **🎥 Watch:**
>
> 了解内置的 TypeScript 插件 → [YouTube（3 分钟）](https://www.youtube.com/watch?v=pqMqn9fKEf8)

## 端到端类型安全

Next.js App Router 具有**增强的类型安全**。这包括：

1. **获取函数与页面之间没有数据序列化**：你可以直接在服务器上的组件、布局和页面中 `fetch`。这些数据*不需要*被序列化（转换为字符串）后再传给客户端供 React 使用。相反，由于 `app` 默认使用服务器组件，我们可以直接使用 `Date`、`Map`、`Set` 等值，无需任何额外步骤。以前，你需要用 Next.js 特有的类型手动标注服务器与客户端之间的边界。
2. **组件之间的数据流更加顺畅**：随着 `_app` 被移除并由根布局取代，现在更容易可视化组件与页面之间的数据流。以前，在各个 `pages` 和 `_app` 之间流动的数据很难标注类型，还可能引入令人困惑的 bug。在 App Router 中采用[就近数据获取](../../getting-started/fetching-data.md)后，这不再是问题。

[Next.js 中的数据获取](../../getting-started/fetching-data.md)现在提供了尽可能接近端到端的类型安全，同时不会对你的数据库或内容提供商的选择做出强制规定。

我们可以像使用普通 TypeScript 那样为响应数据标注类型。例如：

```tsx title="app/page.tsx" 
async function getData() {
  const res = await fetch('https://api.example.com/...')
  // The return value is *not* serialized
  // You can return Date, Map, Set, etc.
  return res.json()
}

export default async function Page() {
  const name = await getData()

  return '...'
}
```

要实现*完整的*端到端类型安全，还需要你的数据库或内容提供商支持 TypeScript。这可以通过使用 [ORM](https://en.wikipedia.org/wiki/Object%E2%80%93relational_mapping) 或类型安全的查询构建器来实现。

## 路由感知的类型辅助工具

Next.js 会为 App Router 的路由类型生成全局辅助工具。它们无需导入即可使用，并在 `next dev`、`next build` 期间或通过 [`next typegen`](../cli/next.md#next-typegen-options) 生成：

- [`PageProps`](../file-conventions/page.md#page-props-helper)
- [`LayoutProps`](../file-conventions/layout.md#layout-props-helper)
- [`RouteContext`](../file-conventions/route.md#route-context-helper)

路由字面量会排除[路由组](../file-conventions/route-groups.md)文件夹，并保留动态段：

| 文件                                   | 类型辅助工具                  |
| -------------------------------------- | ----------------------------- |
| `app/(marketing)/blog/[slug]/page.tsx` | `PageProps<'/blog/[slug]'>`   |
| `app/(marketing)/layout.tsx`           | `LayoutProps<'/'>`            |
| `app/(api)/users/[id]/route.ts`        | `RouteContext<'/users/[id]'>` |

## `next-env.d.ts`

Next.js 会在你的项目根目录生成一个 `next-env.d.ts` 文件。该文件引用了 Next.js 的类型定义，使 TypeScript 能够识别非代码导入（图片、样式表等）和 Next.js 特有的类型。

运行 `next dev`、`next build` 或 [`next typegen`](../cli/next.md#next-typegen-options) 会重新生成该文件。

> **Good to know:**
>
> - `next-env.d.ts` 由 Next.js 管理。其内容属于实现细节，可能随时间变化。请将它添加到 `.gitignore`。如果你的项目已经跟踪了该文件，请将其从 Git 中移除。不要手动编辑此文件。
> - 该文件必须位于你 `tsconfig.json` 的 `include` 数组中（`create-next-app` 会自动完成这一点）。

## 示例

### 对 Next.js 配置文件进行类型检查

你可以通过使用 `next.config.ts`，在 Next.js 配置中使用 TypeScript 并导入类型。

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  /* config options here */
}

export default nextConfig
```

`next.config.ts` 中的模块解析目前仅限于 CommonJS。不过，在 Node.js v22.10.0 及更高版本中，[使用 Node.js 原生 TypeScript 解析器](#using-nodejs-native-typescript-resolver-for-nextconfigts)时可以使用 ECMAScript Modules（ESM）语法。

使用 `next.config.js` 文件时，你可以像下面这样通过 JSDoc 在 IDE 中添加一些类型检查：

```js title="next.config.js"
// @ts-check

/** @type {import('next').NextConfig} */
const nextConfig = {
  /* config options here */
}

module.exports = nextConfig
```

### 为 `next.config.ts` 使用 Node.js 原生 TypeScript 解析器

> **Note:**
>
> 在 Node.js v22.10.0+ 上可用，且仅在启用该特性时可用。Next.js 不会主动启用它。

Next.js 会检测 [Node.js 原生 TypeScript 解析器](https://nodejs.org/api/typescript.html)，检测依据是 **v22.10.0** 中新增的 [`process.features.typescript`](https://nodejs.org/api/process.html#processfeaturestypescript)。当它存在时，`next.config.ts` 可以使用原生 ESM，包括顶层 `await` 和动态 `import()`。此机制继承了 Node 解析器的能力和限制。

在 **v22.18.0+** 的 Node.js 版本中，`process.features.typescript` 默认启用。对于 **v22.10.0** 到 **22.17.x** 之间的版本，请使用 `NODE_OPTIONS=--experimental-transform-types` 启用：

```bash title="Terminal"
NODE_OPTIONS=--experimental-transform-types next <command>
```

#### 对于 CommonJS 项目（默认）

尽管 `next.config.ts` 在 CommonJS 项目中支持原生 ESM 语法，但 Node.js 默认仍会将 `next.config.ts` 视为 CommonJS 文件，当检测到模块语法时，Node.js 会将该文件重新解析为 ESM。因此，对于 CommonJS 项目，我们建议使用 `next.config.mts` 文件来明确表示它是 ESM 模块：

```ts title="next.config.mts"
import type { NextConfig } from 'next'

// Top-level await and dynamic import are supported
const flags = await import('./flags.js').then((m) => m.default ?? m)

const nextConfig: NextConfig = {
  /* config options here */
  typedRoutes: Boolean(flags?.typedRoutes),
}

export default nextConfig
```

#### 对于 ESM 项目

当 `package.json` 中的 `"type"` 设置为 `"module"` 时，你的项目使用 ESM。关于此设置的更多信息，参见 [Node.js 文档](https://nodejs.org/api/packages.html#type)。在这种情况下，你可以直接用 ESM 语法编写 `next.config.ts`。

> **Good to know:**
>
> 当在 `package.json` 中使用 `"type": "module"` 时，项目中的所有 `.js` 和 `.ts` 文件默认都会被当作 ESM 模块处理。如有需要，你可能要把使用 CommonJS 语法的文件重命名为 `.cjs` 或 `.cts` 扩展名。

### 静态类型链接

Next.js 可以对链接进行静态类型标注，从而在使用 `next/link` 时防止拼写错误和其他错误，提升页面之间导航时的类型安全。

在 Pages Router 和 App Router 中，这都适用于 `next/link` 的 `href` 属性。在 App Router 中，它还会为 `next/navigation` 的 `push`、`replace` 和 `prefetch` 等方法标注类型。它不会为 Pages Router 中的 `next/router` 方法标注类型。

字面量 `href` 字符串会被验证，而非字面量 `href` 可能需要用 `as Route` 进行类型断言。

要启用此特性，需要开启 `typedRoutes`，并且项目需要使用 TypeScript。

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  typedRoutes: true,
}

export default nextConfig
```

Next.js 会在 `.next/types` 中生成链接定义，其中包含应用中所有现有路由的信息，TypeScript 随后可以利用这些信息在你的编辑器中就无效链接给出反馈。

> **Good to know:**
>
> 如果你的项目不是用 `create-next-app` 创建的，请确保将 `.next/types/**/*.ts` 添加到 `tsconfig.json` 的 `include` 数组中，以包含生成的 Next.js 类型：

```json highlight={4} title="tsconfig.json"
{
  "include": [
    "next-env.d.ts",
    ".next/types/**/*.ts",
    "**/*.ts",
    "**/*.tsx"
  ],
  "exclude": ["node_modules"]
}
```

目前支持包括动态段在内的任何字符串字面量。对于非字面量字符串，你需要手动使用 `as Route` 进行断言。下面的示例展示了 `next/link` 和 `next/navigation` 的用法：

```tsx title="app/example-client.tsx"
'use client'

import type { Route } from 'next'
import Link from 'next/link'
import { useRouter } from 'next/navigation'

export default function Example() {
  const router = useRouter()
  const slug = 'nextjs'

  return (
    <>
      {/* Link: literal and dynamic */}
      <Link href="/about" />
      <Link href={`/blog/${slug}`} />
      <Link href={('/blog/' + slug) as Route} />
      {/* TypeScript error if href is not a valid route */}
      <Link href="/aboot" />

      {/* Router: literal and dynamic strings are validated */}
      <button onClick={() => router.push('/about')}>Push About</button>
      <button onClick={() => router.replace(`/blog/${slug}`)}>
        Replace Blog
      </button>
      <button onClick={() => router.prefetch('/contact')}>
        Prefetch Contact
      </button>

      {/* For non-literal strings, cast to Route */}
      <button onClick={() => router.push(('/blog/' + slug) as Route)}>
        Push Non-literal Blog
      </button>
    </>
  )
}
```

这同样适用于由代理定义的重定向路由：

```ts title="proxy.ts"
import { NextRequest, NextResponse } from 'next/server'

export function proxy(request: NextRequest) {
  if (request.nextUrl.pathname === '/proxy-redirect') {
    return NextResponse.redirect(new URL('/', request.url))
  }

  return NextResponse.next()
}
```

```tsx title="app/some/page.tsx"
import type { Route } from 'next'
import Link from 'next/link'

export default function Page() {
  return <Link href={'/proxy-redirect' as Route}>Link Text</Link>
}
```

要在包装 `next/link` 的自定义组件中接受 `href`，请使用泛型：

```tsx
import type { Route } from 'next'
import Link from 'next/link'

function Card<T extends string>({ href }: { href: Route<T> | URL }) {
  return (
    <Link href={href}>
      <div>My Card</div>
    </Link>
  )
}
```

你也可以为简单的数据结构标注类型，并通过迭代来渲染链接：

```ts title="components/nav-items.ts"
import type { Route } from 'next'

type NavItem<T extends string = string> = {
  href: T
  label: string
}

export const navItems: NavItem<Route>[] = [
  { href: '/', label: 'Home' },
  { href: '/about', label: 'About' },
  { href: '/blog', label: 'Blog' },
]
```

然后遍历这些项来渲染 `Link`：

```tsx title="components/nav.tsx"
import Link from 'next/link'
import { navItems } from './nav-items'

export function Nav() {
  return (
    <nav>
      {navItems.map((item) => (
        <Link key={item.href} href={item.href}>
          {item.label}
        </Link>
      ))}
    </nav>
  )
}
```

> **它是如何工作的？**
>
> 在运行 `next typegen`、`next dev` 或 `next build` 时，Next.js 会在 `.next` 中生成一个隐藏的 `.d.ts` 文件，其中包含应用中所有现有路由的信息（所有有效路由作为 `Link` 的 `href` 类型）。该 `.d.ts` 文件会被纳入 `tsconfig.json`，TypeScript 编译器会检查该 `.d.ts` 并在你的编辑器中就无效链接给出反馈。

### 环境变量的类型 IntelliSense

在开发期间，Next.js 会在 `.next/types` 中生成一个 `.d.ts` 文件，其中包含已加载环境变量的信息，供编辑器的 IntelliSense 使用。如果同一个环境变量键在多个文件中定义，会根据[环境变量加载顺序](../../guides/environment-variables.md#environment-variable-load-order)进行去重。

要启用此特性，需要开启 `experimental.typedEnv`，并且项目需要使用 TypeScript。

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    typedEnv: true,
  },
}

export default nextConfig
```

> **Good to know:**
>
> 类型是根据开发运行时加载的环境变量生成的，默认不包含 `.env.production*` 文件中的变量。要包含生产特定的变量，请以 `NODE_ENV=production` 运行 `next dev`。

### 配合异步服务器组件

要在 TypeScript 中使用 `async` 服务器组件，请确保使用 TypeScript `5.1.3` 或更高版本，以及 `@types/react` `18.2.8` 或更高版本。

如果你使用的是较旧版本的 TypeScript，可能会看到 `'Promise<Element>' is not a valid JSX element` 类型错误。升级到最新版本的 TypeScript 和 `@types/react` 应能解决此问题。

### 增量类型检查

自 `v10.2.1` 起，Next.js 在你的 `tsconfig.json` 中启用[增量类型检查](https://www.typescriptlang.org/tsconfig#incremental)后便支持该功能，这有助于加快大型应用中的类型检查速度。

### 自定义 `tsconfig` 路径

在某些情况下，你可能希望为构建或工具链使用不同的 TypeScript 配置。为此，请在 `next.config.ts` 中设置 `typescript.tsconfigPath`，让 Next.js 指向另一个 `tsconfig` 文件。

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  typescript: {
    tsconfigPath: 'tsconfig.build.json',
  },
}

export default nextConfig
```

例如，为生产构建切换到不同的配置：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const isProd = process.env.NODE_ENV === 'production'

const nextConfig: NextConfig = {
  typescript: {
    tsconfigPath: isProd ? 'tsconfig.build.json' : 'tsconfig.json',
  },
}

export default nextConfig
```

**为什么你可能想为构建使用单独的 `tsconfig`**

在 monorepo 等场景中，你可能需要放宽检查，因为构建还会验证不符合你项目标准的共享依赖；或者在 CI 中放宽检查，以便在本地迁移到更严格的 TypeScript 设置期间继续交付（同时仍希望 IDE 能突出显示误用）。

例如，如果你的项目使用 `useUnknownInCatchVariables`，但一些 monorepo 依赖仍假定为 `any`：

```json title="tsconfig.build.json"
{
  "extends": "./tsconfig.json",
  "compilerOptions": {
    "useUnknownInCatchVariables": false
  }
}
```

这样你的编辑器会通过 `tsconfig.json` 保持严格，同时允许生产构建使用放宽的设置。

> **Good to know:**
>
> - IDE 通常会读取 `tsconfig.json` 来提供诊断和 IntelliSense，因此即使生产构建使用替代配置，你仍会看到 IDE 警告。如果你希望编辑器行为一致，请同步关键选项。
> - 在开发环境中，只有 `tsconfig.json` 会被监视变化。如果你通过 `typescript.tsconfigPath` 编辑其他文件名，请重启开发服务器以应用更改。
> - 所配置的文件会用于 `next dev`、`next build` 和 `next typegen`。

### 自定义 `distDir`

Next.js 会更新你的 `tsconfig.json`，以将生成的类型纳入 [`distDir`](next-config-js/distDir.md)。如果你更改了 `distDir`，可能需要手动从 `include` 中移除旧路径。

### 在生产环境中禁用 TypeScript 错误

当项目中存在 TypeScript 错误时，Next.js 会让你的**生产构建**（`next build`）失败。

如果你希望 Next.js 在应用存在错误时仍危险地生成生产代码，可以禁用内置的类型检查步骤。

如果禁用，请务必在构建或部署流程中运行类型检查，否则可能非常危险。

打开 `next.config.ts`，并在 [`typescript`](next-config-js/typescript.md) 配置中启用 `ignoreBuildErrors` 选项：

```ts title="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  typescript: {
    // !! WARN !!
    // Dangerously allow production builds to successfully complete even if
    // your project has type errors.
    // !! WARN !!
    ignoreBuildErrors: true,
  },
}

export default nextConfig
```

> **Good to know:**
>
> 你可以在构建前自己运行 `tsc --noEmit` 来检查 TypeScript 错误。这对于希望在部署前检查 TypeScript 错误的 CI/CD 流水线很有用。

### 自定义类型声明

当你需要声明自定义类型时，可能会想修改 `next-env.d.ts`。然而，该文件是自动生成的，你所做的任何更改都会被覆盖。相反，你应该创建一个新文件（我们称之为 `new-types.d.ts`），并在 `tsconfig.json` 中引用它：

```json title="tsconfig.json"
{
  "compilerOptions": {
    "skipLibCheck": true
    //...truncated...
  },
  "include": [
    "new-types.d.ts",
    "next-env.d.ts",
    ".next/types/**/*.ts",
    "**/*.ts",
    "**/*.tsx"
  ],
  "exclude": ["node_modules"]
}
```

## 版本变更

| 版本      | 变更                                                                                                                                    |
| --------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `v15.0.0` | 为 TypeScript 项目新增了 [`next.config.ts`](#type-checking-nextjs-configuration-files) 支持。                                            |
| `v13.2.0` | 静态类型链接以 beta 形式提供。                                                                                                          |
| `v12.0.0` | 现在默认使用 [SWC](../../../architecture/nextjs-compiler.md) 编译 TypeScript 和 TSX，以获得更快的构建速度。                                   |
| `v10.2.1` | 在 `tsconfig.json` 中启用后，支持[增量类型检查](https://www.typescriptlang.org/tsconfig#incremental)。                                  |
