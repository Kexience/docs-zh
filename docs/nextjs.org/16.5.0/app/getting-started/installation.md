---
source_url: https://nextjs.org/docs/app/getting-started/installation
source_hash: sha256:e28038eff488c73821d5ed18e7da6e1d45b0d1ba49c6d55628a8000e25a4f09b
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 安装

创建一个新的 Next.js 应用并在本地运行它。

## 快速开始

1. 创建一个名为 `my-app` 的新 Next.js 应用
2. `cd my-app` 并启动开发服务器。
3. 访问 `http://localhost:3000`。

**pnpm**

```bash
pnpm create next-app@latest my-app --yes
cd my-app
pnpm dev
```

**npm**

```bash
npx create-next-app@latest my-app --yes
cd my-app
npm run dev
```

**yarn**

```bash
yarn create next-app@latest my-app --yes
cd my-app
yarn dev
```

**bun**

```bash
bun create next-app@latest my-app --yes
cd my-app
bun dev
```

- `--yes` 会使用已保存的偏好或默认值跳过提示。默认设置会启用 TypeScript、Tailwind CSS、ESLint、App Router 和 Turbopack，导入别名为 `@/*`，并包含 `AGENTS.md` 以引导编码代理编写最新的 Next.js 代码。

## 系统要求

开始之前，请确保你的开发环境满足以下要求：

- 最低 Node.js 版本：[20.9](https://nodejs.org/)
- 操作系统：macOS、Windows（含 WSL）和 Linux。

## 支持的浏览器

Next.js 无需任何配置即可支持现代浏览器。

- Chrome 111+
- Edge 111+
- Firefox 111+
- Safari 16.4+

进一步了解[浏览器支持](../../architecture/supported-browsers.md)，包括如何配置 polyfill 以及针对特定浏览器。

## 使用 CLI 创建

创建新的 Next.js 应用最快的方式是使用 [`create-next-app`](../api-reference/cli/create-next-app.md)，它会为你自动完成所有设置。要创建项目，请运行：

**pnpm**

```bash
pnpm create next-app
```

**npm**

```bash
npx create-next-app@latest
```

**yarn**

```bash
yarn create next-app
```

**bun**

```bash
bun create next-app
```

安装过程中，你会看到以下提示：

```txt title="Terminal"
What is your project named? my-app
Would you like to use the recommended Next.js defaults?
    Yes, use recommended defaults - TypeScript, ESLint, No React Compiler, Tailwind CSS, No src/ directory, Cache Components, AGENTS.md, Agent feedback
    No, reuse previous settings
    No, customize settings - Choose your own preferences
```

如果你选择 `customize settings`，会看到以下提示：

```txt title="Terminal"
Would you like to use TypeScript? No / Yes
Which linter would you like to use? ESLint / Biome / None
Would you like to use React Compiler? No / Yes
Would you like to use Tailwind CSS? No / Yes
Would you like your code inside a `src/` directory? No / Yes
Would you like to use Cache Components? No / Yes
Would you like to customize the import alias (`@/*` by default)? No / Yes
What import alias would you like configured? @/*
Would you like to include AGENTS.md to guide coding agents to write up-to-date Next.js code? No / Yes
Would you like to help improve Next.js by letting agents prepare anonymized feedback for your review as you code? (Disable anytime with `experimental.agentFeedback: false`.) No / Yes
```

在这些提示之后，[`create-next-app`](../api-reference/cli/create-next-app.md) 会创建一个以你的项目名命名的文件夹，并安装所需的依赖。

## 手动安装

要手动创建新的 Next.js 应用，请安装所需的包：

**pnpm**

```bash
pnpm i next@latest react@latest react-dom@latest
```

**npm**

```bash
npm i next@latest react@latest react-dom@latest
```

**yarn**

```bash
yarn add next@latest react@latest react-dom@latest
```

**bun**

```bash
bun add next@latest react@latest react-dom@latest
```

> **Good to know:**
>
> - `App Router` 内置使用 [React canary 版本](https://react.dev/blog/2023/05/03/react-canaries)，其中包含 React 19 的所有稳定变更，以及在框架中验证的较新功能，但你仍应在 package.json 中声明 react 和 react-dom，以兼容工具和生态。
> - `Pages Router` 使用你 `package.json` 中的 React 版本。

然后，在 `package.json` 文件中添加以下脚本：

```json title="package.json"
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "eslint",
    "lint:fix": "eslint --fix"
  }
}
```

这些脚本对应应用开发的不同阶段：

- `next dev`：使用 Turbopack（默认打包器）启动开发服务器。
- `next build`：为生产环境构建应用。
- `next start`：启动生产服务器。
- `eslint`：运行 ESLint。

Turbopack 现在是默认打包器。要使用 Webpack，请运行 `next dev --webpack` 或 `next build --webpack`。配置详情参见 [Turbopack 文档](../api-reference/turbopack.md)。

### 创建 `app` 目录

Next.js 使用文件系统路由，这意味着应用中的路由由你的文件结构决定。

创建一个 `app` 文件夹。然后，在 `app` 内创建一个 `layout.tsx` 文件。该文件是[根布局](../api-reference/file-conventions/layout.md#root-layout)。它是必需的，并且必须包含 `<html>` 和 `<body>` 标签。

**TypeScript**

```tsx title="app/layout.tsx" 
export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
```

创建一个包含一些初始内容的首页 `app/page.tsx`：

**TypeScript**

```tsx title="app/page.tsx" 
export default function Page() {
  return <h1>Hello, Next.js!</h1>
}
```

**JavaScript**

```jsx title="app/page.js" 
export default function Page() {
  return <h1>Hello, Next.js!</h1>
}
```

当用户访问应用的根路径（`/`）时，`layout.tsx` 和 `page.tsx` 都会被渲染。

![App 文件夹结构](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/app-getting-started.png)

> **Good to know:**
>
> - 如果你忘记创建根布局，Next.js 会在使用 `next dev` 运行开发服务器时自动创建该文件。
> - 你可以选择在项目根目录使用 [`src` 文件夹](../api-reference/file-conventions/src-folder.md)，将应用代码与配置文件分开。

### 创建 `public` 文件夹（可选）

在项目根目录创建一个 [`public` 文件夹](../api-reference/file-conventions/public-folder.md)，用于存放图片、字体等静态资源。之后你的代码可以从基础 URL（`/`）开始引用 `public` 内的文件。

然后你就可以使用根路径（`/`）引用这些资源。例如，`public/profile.png` 可以通过 `/profile.png` 引用：

**TypeScript**

```tsx highlight={4} title="app/page.tsx" 
import Image from 'next/image'

export default function Page() {
  return <Image src="/profile.png" alt="Profile" width={100} height={100} />
}
```

**JavaScript**

```jsx highlight={4} title="app/page.js" 
import Image from 'next/image'

export default function Page() {
  return <Image src="/profile.png" alt="Profile" width={100} height={100} />
}
```

## 运行开发服务器

1. 运行 `npm run dev` 启动开发服务器。
2. 访问 `http://localhost:3000` 查看你的应用。
3. 编辑 `app/page.tsx` 文件并保存，即可在浏览器中看到更新后的结果。

## 设置 TypeScript

> 最低 TypeScript 版本：`v5.1.0`

Next.js 内置 TypeScript 支持。要往项目中添加 TypeScript，请将文件重命名为 `.ts` / `.tsx` 并运行 `next dev`。Next.js 会自动安装必要的依赖，并添加一个包含推荐配置选项的 `tsconfig.json` 文件。

### IDE 插件

Next.js 包含一个自定义的 TypeScript 插件和类型检查器，VSCode 和其他代码编辑器可以用它进行高级类型检查和自动补全。

你可以在 VS Code 中这样启用该插件：

1. 打开命令面板（`Ctrl/⌘` + `Shift` + `P`）
2. 搜索 "TypeScript: Select TypeScript Version"
3. 选择 "Use Workspace Version"

![TypeScript 命令面板](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/typescript-command-palette.png)

更多信息参见 [TypeScript 参考](../api-reference/config/typescript.md)页面。

## 设置编辑器

App Router 按约定命名文件，例如 `page.tsx`、`layout.tsx` 和 `route.ts`，因此你的编辑器很快就会被同名标签页填满。为每个标签页标注其所在文件夹，例如 `blog/[id]`，这样就能区分它们。

在 VS Code 1.88+ 或 Cursor 中，向 `.vscode/settings.json` 添加[自定义编辑器标签](https://code.visualstudio.com/updates/v1_88#_customize-editor-labels)。标注到两层文件夹可以避免像 `blog/[id]/page.tsx` 这样的动态路由全都折叠成相同的 `[id]` 标签：

```json title=".vscode/settings.json"
{
  "workbench.editor.customLabels.patterns": {
    "**/app/**/page.tsx": "${dirname(1)}/${dirname} - page.tsx",
    "**/app/**/layout.tsx": "${dirname(1)}/${dirname} - layout.tsx",
    "**/app/**/loading.tsx": "${dirname(1)}/${dirname} - loading.tsx",
    "**/app/**/error.tsx": "${dirname(1)}/${dirname} - error.tsx",
    "**/app/**/not-found.tsx": "${dirname(1)}/${dirname} - not-found.tsx",
    "**/app/**/template.tsx": "${dirname(1)}/${dirname} - template.tsx",
    "**/app/**/default.tsx": "${dirname(1)}/${dirname} - default.tsx",
    "**/app/**/route.ts": "${dirname(1)}/${dirname} - route.ts"
  }
}
```

或者复制下面这段提示，让你的编码代理来完成设置：

设置自定义编辑器标签，让我的 Next.js App Router 文件易于区分。阅读 https\://nextjs.org/docs/app/getting-started/installation#set-up-your-editor，并把其中展示的 workbench.editor.customLabels.patterns 配置添加到我的 .vscode/settings.json，如果文件不存在就创建它。标签内容可自行调整。如果我使用其他编辑器，就应用等效设置，或者告诉我它已自动生效，并保持我的其他设置不变。

> **Good to know:**
>
> JetBrains IDE（WebStorm、IntelliJ）会自动为同名文件显示文件夹，因此无需设置。

## 设置代码检查

Next.js 支持使用 ESLint 或 Biome 进行代码检查。选择一种检查器，并通过 `package.json` 脚本直接运行它。

- 使用 **ESLint**（规则全面）：

```json title="package.json"
{
  "scripts": {
    "lint": "eslint",
    "lint:fix": "eslint --fix"
  }
}
```

- 或使用 **Biome**（快速的检查器 + 格式化工具）：

```json title="package.json"
{
  "scripts": {
    "lint": "biome check",
    "format": "biome format --write"
  }
}
```

如果你的项目之前使用 `next lint`，请用 codemod 将脚本迁移到 ESLint CLI：

```bash title="Terminal"
npx @next/codemod@canary next-lint-to-eslint-cli .
```

如果你使用 ESLint，请创建显式配置（推荐 `eslint.config.mjs`）。ESLint 同时支持[传统的 `.eslintrc.*` 和较新的 `eslint.config.mjs` 格式](https://eslint.org/docs/latest/use/configure/configuration-files#configuring-eslint)。推荐配置参见 [ESLint API 参考](../api-reference/config/eslint.md#with-core-web-vitals)。

> **Good to know:**
>
> 从 Next.js 16 开始，`next build` 不再自动运行代码检查。你可以改为通过 NPM 脚本运行检查器。

更多信息参见 [ESLint 插件](../api-reference/config/eslint.md)页面。

## 设置绝对导入和模块路径别名

Next.js 内置支持 `tsconfig.json` 和 `jsconfig.json` 文件的 `"paths"` 和 `"baseUrl"` 选项。

这些选项允许你将项目目录映射为绝对路径，从而更简单、更整洁地导入模块。例如：

```jsx
// Before
import { Button } from '../../../components/button'

// After
import { Button } from '@/components/button'
```

要配置绝对导入，请在 `tsconfig.json` 或 `jsconfig.json` 文件中添加 `baseUrl` 配置选项。例如：

```json title="tsconfig.json or jsconfig.json"
{
  "compilerOptions": {
    "baseUrl": "src/"
  }
}
```

除了配置 `baseUrl` 路径，你还可以使用 `"paths"` 选项为模块路径设置"别名"。

例如，以下配置将 `@/components/*` 映射到 `components/*`：

```json title="tsconfig.json or jsconfig.json"
{
  "compilerOptions": {
    "baseUrl": "src/",
    "paths": {
      "@/styles/*": ["styles/*"],
      "@/components/*": ["components/*"]
    }
  }
}
```

每个 `"paths"` 都相对于 `baseUrl` 的位置。

## 升级你的 Next.js 应用

保持你的 Next.js 版本最新。每次发布都会带来安全补丁、缺陷修复、性能优化以及新功能，保持更新能让每一次升级都足够小。运行 `upgrade` 命令：

**pnpm**

```bash
pnpm next upgrade
```

**npm**

```bash
npx next upgrade
```

**yarn**

```bash
yarn next upgrade
```

**bun**

```bash
bunx next upgrade
```

升级还会更新 `next` 包内置于 `node_modules/next/dist/docs/` 的文档。新功能随其文档一起到来，现有页面也会获得新发现的指导建议和注意事项。项目中的 [AI 编码代理](../guides/ai-agents.md) 将基于你安装的版本工作，而不是依赖它们的训练数据。

要让编码代理执行并验证升级，请运行 `npx next@canary upgrade --agent=latest`。其他策略参见[使用编码代理升级](../guides/upgrading/agent-upgrade.md)。

版本指南和手动升级步骤参见[升级](./upgrading.md)，或查看[预览文档](https://preview.nextjs.org)以在功能进入稳定版之前探索它们。
