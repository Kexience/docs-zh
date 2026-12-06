---
source_url: https://nextjs.org/docs/app/guides/mdx
source_hash: sha256:1b55e0ec219daf791ffbe1261929572a826789ea6ad959efbcdc5522ae1b83ed
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何在 Next.js 中使用 markdown 和 MDX

[Markdown](https://daringfireball.net/projects/markdown/syntax) 是一种用于格式化文本的轻量标记语言。它允许你用纯文本语法编写，并将其转换为结构合法的 HTML。它常用于在网站和博客上撰写内容。

你这样写……

```md
I **love** using [Next.js](https://nextjs.org/)
```

输出：

```html
<p>I <strong>love</strong> using <a href="https://nextjs.org/">Next.js</a></p>
```

[MDX](https://mdxjs.com/) 是 markdown 的超集，让你可以直接在 markdown 文件中编写 [JSX](https://react.dev/learn/writing-markup-with-jsx)。它是一种在内容中添加动态交互性并嵌入 React 组件的强大方式。

Next.js 既支持应用内的本地 MDX 内容，也支持在服务器上动态获取的远程 MDX 文件。Next.js 插件负责把 markdown 和 React 组件转换为 HTML，包括支持在服务器组件中使用（App Router 中的默认方式）。

> **Good to know：**
>
> 查看 [Portfolio Starter Kit](https://vercel.com/templates/next.js/portfolio-starter-kit) 模板以获取完整可运行的示例。

## 安装依赖

`@next/mdx` 包及相关包用于配置 Next.js，使其能够处理 markdown 和 MDX。**它从本地文件获取数据**，让你可以直接在 `/pages` 或 `/app` 目录中创建扩展名为 `.md` 或 `.mdx` 的页面。

安装这些包以便用 Next.js 渲染 MDX：

**pnpm**

```bash
pnpm add @next/mdx @mdx-js/loader @mdx-js/react @types/mdx
```

**npm**

```bash
npm install @next/mdx @mdx-js/loader @mdx-js/react @types/mdx
```

**yarn**

```bash
yarn add @next/mdx @mdx-js/loader @mdx-js/react @types/mdx
```

**bun**

```bash
bun add @next/mdx @mdx-js/loader @mdx-js/react @types/mdx
```

## 配置 `next.config.mjs`

更新项目根目录下的 `next.config.mjs` 文件，将其配置为使用 MDX：

```js title="next.config.mjs"
import createMDX from '@next/mdx'

/** @type {import('next').NextConfig} */
const nextConfig = {
  // Configure `pageExtensions` to include markdown and MDX files
  pageExtensions: ['js', 'jsx', 'md', 'mdx', 'ts', 'tsx'],
  // Optionally, add any other Next.js config below
}

const withMDX = createMDX({
  // Add markdown plugins here, as desired
})

// Merge MDX config with Next.js config
export default withMDX(nextConfig)
```

这样 `.mdx` 文件就可以在应用中充当页面、路由或导入模块。

### 处理 `.md` 文件

默认情况下，`@next/mdx` 只编译扩展名为 `.mdx` 的文件。要用 webpack 处理 `.md` 文件，请更新 `extension` 选项：

```js title="next.config.mjs"
const withMDX = createMDX({
  extension: /\.(md|mdx)$/,
})
```

## 添加 `mdx-components.tsx` 文件

在项目根目录创建一个 `mdx-components.tsx`（或 `.js`）文件来定义全局 MDX 组件。例如，与 `pages` 或 `app` 同级，或者在适用的情况下放在 `src` 内。

**TypeScript**

```tsx title="mdx-components.tsx" 
import type { MDXComponents } from 'mdx/types'

const components: MDXComponents = {}

export function useMDXComponents(): MDXComponents {
  return components
}
```

**JavaScript**

```js title="mdx-components.js" 
const components = {}

export function useMDXComponents() {
  return components
}
```

> **Good to know：**
>
> - 在 App Router 中使用 `@next/mdx` 时，`mdx-components.tsx` 是**必需的**，缺少它就无法工作。
> - 进一步了解 [`mdx-components.tsx` 文件约定](../api-reference/file-conventions/mdx-components.md)。
> - 了解如何[使用自定义样式和组件](#using-custom-styles-and-components)。

## 渲染 MDX

你可以使用 Next.js 基于文件的路由渲染 MDX，也可以把 MDX 文件导入到其他页面中。

### 使用基于文件的路由

使用基于文件的路由时，你可以像使用其他页面一样使用 MDX 页面。

在 App Router 应用中，这包括能够使用[元数据](../getting-started/metadata-and-og-images.md)。

在 `/app` 目录中创建一个新的 MDX 页面：

```txt
  my-project
  ├── app
  │   └── mdx-page
  │       └── page.(mdx/md)
  |── mdx-components.(tsx/js)
  └── package.json
```

你可以在这些文件中使用 MDX，甚至可以直接在 MDX 页面中导入 React 组件：

```mdx
import { MyComponent } from 'my-component'

# Welcome to my MDX page!

This is some **bold** and _italics_ text.

This is a list in markdown:

- One
- Two
- Three

Checkout my React component:

<MyComponent />
```

导航到 `/mdx-page` 路由应该会显示你渲染出的 MDX 页面。

### 使用导入

在 `/app` 目录中创建一个新页面，并在任意位置创建一个 MDX 文件：

```txt
  .
  ├── app/
  │   └── mdx-page/
  │       └── page.(tsx/js)
  ├── markdown/
  │   └── welcome.(mdx/md)
  ├── mdx-components.(tsx/js)
  └── package.json
```

你可以在这些文件中使用 MDX，甚至可以直接在 MDX 页面中导入 React 组件：

```mdx title="markdown/welcome.mdx"
import { MyComponent } from 'my-component'

# Welcome to my MDX page!

This is some **bold** and _italics_ text.

This is a list in markdown:

- One
- Two
- Three

Checkout my React component:

<MyComponent />
```

在页面中导入该 MDX 文件以显示内容：

**TypeScript**

```tsx title="app/mdx-page/page.tsx" 
import Welcome from '@/markdown/welcome.mdx'

export default function Page() {
  return <Welcome />
}
```

**JavaScript**

```jsx title="app/mdx-page/page.js" 
import Welcome from '@/markdown/welcome.mdx'

export default function Page() {
  return <Welcome />
}
```

导航到 `/mdx-page` 路由应该会显示你渲染出的 MDX 页面。

### 使用动态导入

你可以导入动态 MDX 组件，而不必为 MDX 文件使用文件系统路由。

例如，你可以有一个动态路由段，从单独的目录加载 MDX 组件：

![动态 MDX 组件的路由段](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/mdx-files.png)

[`generateStaticParams`](../api-reference/functions/generate-static-params.md) 可用于预渲染提供的路由。在导入之前请确认请求的 slug 映射到真实文件，如果文件不存在则调用 [`notFound()`](../api-reference/functions/not-found.md)：

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
import { notFound } from 'next/navigation'

const contentSlugs = ['welcome', 'about']

export default async function Page({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params

  if (!contentSlugs.includes(slug)) {
    notFound()
  }

  const { default: Post } = await import(`@/content/${slug}.mdx`)

  return <Post />
}

export function generateStaticParams() {
  return contentSlugs.map((slug) => ({ slug }))
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
import { notFound } from 'next/navigation'

const contentSlugs = ['welcome', 'about']

export default async function Page({ params }) {
  const { slug } = await params

  if (!contentSlugs.includes(slug)) {
    notFound()
  }

  const { default: Post } = await import(`@/content/${slug}.mdx`)

  return <Post />
}

export function generateStaticParams() {
  return contentSlugs.map((slug) => ({ slug }))
}
```

> **Good to know：**
>
> 确保在导入时指定 `.mdx` 文件扩展名。虽然使用[模块路径别名](../getting-started/installation.md#set-up-absolute-imports-and-module-path-aliases)（例如 `@/content`）并非必需，但它确实能简化你的导入路径。

## 使用自定义样式和组件

markdown 渲染后会映射到原生 HTML 元素。例如，编写以下 markdown：

```md
## This is a heading

This is a list in markdown:

- One
- Two
- Three
```

会生成以下 HTML：

```html
<h2>This is a heading</h2>

<p>This is a list in markdown:</p>

<ul>
  <li>One</li>
  <li>Two</li>
  <li>Three</li>
</ul>
```

要为 markdown 添加样式，你可以提供映射到所生成 HTML 元素的自定义组件。样式和组件可以全局实现、局部实现，也可以借助共享布局实现。

### 全局样式和组件

在 `mdx-components.tsx` 中添加样式和组件会影响应用中的*所有* MDX 文件。

**TypeScript**

```tsx title="mdx-components.tsx" 
import type { MDXComponents } from 'mdx/types'
import Image, { ImageProps } from 'next/image'

// This file allows you to provide custom React components
// to be used in MDX files. You can import and use any
// React component you want, including inline styles,
// components from other libraries, and more.

const components = {
  // Allows customizing built-in components, e.g. to add styling.
  h1: ({ children }) => (
    <h1 style={{ color: 'red', fontSize: '48px' }}>{children}</h1>
  ),
  img: (props) => (
    <Image
      sizes="100vw"
      style={{ width: '100%', height: 'auto' }}
      {...(props as ImageProps)}
    />
  ),
} satisfies MDXComponents

export function useMDXComponents(): MDXComponents {
  return components
}
```

**JavaScript**

```jsx title="mdx-components.js" 
import Image from 'next/image'

// This file allows you to provide custom React components
// to be used in MDX files. You can import and use any
// React component you want, including inline styles,
// components from other libraries, and more.

const components = {
  // Allows customizing built-in components, e.g. to add styling.
  h1: ({ children }) => (
    <h1 style={{ color: 'red', fontSize: '48px' }}>{children}</h1>
  ),
  img: (props) => (
    <Image sizes="100vw" style={{ width: '100%', height: 'auto' }} {...props} />
  ),
}

export function useMDXComponents() {
  return components
}
```

### 局部样式和组件

你可以通过把局部样式和组件传给导入的 MDX 组件，将它们应用到特定页面。它们会与[全局样式和组件](#global-styles-and-components)合并并覆盖后者。

**TypeScript**

```tsx title="app/mdx-page/page.tsx" 
import Welcome from '@/markdown/welcome.mdx'

function CustomH1({ children }) {
  return <h1 style={{ color: 'blue', fontSize: '100px' }}>{children}</h1>
}

const overrideComponents = {
  h1: CustomH1,
}

export default function Page() {
  return <Welcome components={overrideComponents} />
}
```

**JavaScript**

```jsx title="app/mdx-page/page.js" 
import Welcome from '@/markdown/welcome.mdx'

function CustomH1({ children }) {
  return <h1 style={{ color: 'blue', fontSize: '100px' }}>{children}</h1>
}

const overrideComponents = {
  h1: CustomH1,
}

export default function Page() {
  return <Welcome components={overrideComponents} />
}
```

### 共享布局

要在多个 MDX 页面之间共享布局，你可以在 App Router 中使用[内置的布局支持](../api-reference/file-conventions/layout.md)。

**TypeScript**

```tsx title="app/mdx-page/layout.tsx" 
export default function MdxLayout({ children }: { children: React.ReactNode }) {
  // Create any shared layout or styles here
  return <div style={{ color: 'blue' }}>{children}</div>
}
```

**JavaScript**

```jsx title="app/mdx-page/layout.js" 
export default function MdxLayout({ children }) {
  // Create any shared layout or styles here
  return <div style={{ color: 'blue' }}>{children}</div>
}
```

### 使用 Tailwind 排版插件

如果你使用 [Tailwind](https://tailwindcss.com) 为应用添加样式，使用 [`@tailwindcss/typography` 插件](https://tailwindcss.com/docs/plugins#typography)可以让你在 markdown 文件中复用 Tailwind 配置和样式。

该插件会添加一组 `prose` 类，可用于为来自 markdown 等来源的内容块添加排版样式。

[安装 Tailwind 排版插件](https://github.com/tailwindlabs/tailwindcss-typography?tab=readme-ov-file#installation)并与[共享布局](#shared-layouts)配合使用，添加你想要的 `prose`。

**TypeScript**

```tsx title="app/mdx-page/layout.tsx" 
export default function MdxLayout({ children }: { children: React.ReactNode }) {
  // Create any shared layout or styles here
  return (
    <div className="prose prose-headings:mt-8 prose-headings:font-semibold prose-headings:text-black prose-h1:text-5xl prose-h2:text-4xl prose-h3:text-3xl prose-h4:text-2xl prose-h5:text-xl prose-h6:text-lg dark:prose-headings:text-white">
      {children}
    </div>
  )
}
```

**JavaScript**

```jsx title="app/mdx-page/layout.js" 
export default function MdxLayout({ children }) {
  // Create any shared layout or styles here
  return (
    <div className="prose prose-headings:mt-8 prose-headings:font-semibold prose-headings:text-black prose-h1:text-5xl prose-h2:text-4xl prose-h3:text-3xl prose-h4:text-2xl prose-h5:text-xl prose-h6:text-lg dark:prose-headings:text-white">
      {children}
    </div>
  )
}
```

## Frontmatter

Frontmatter 是一种类似 YAML 的键值对，可用于存储页面相关的数据。`@next/mdx` 默认**不**支持 frontmatter，不过有许多为 MDX 内容添加 frontmatter 的方案，例如：

- [remark-frontmatter](https://github.com/remarkjs/remark-frontmatter)
- [remark-mdx-frontmatter](https://github.com/remcohaszing/remark-mdx-frontmatter)
- [gray-matter](https://github.com/jonschlinkert/gray-matter)

`@next/mdx` **确实**允许你像使用其他 JavaScript 组件一样使用导出：

```mdx title="content/blog-post.mdx"
export const metadata = {
  author: 'John Doe',
}

# Blog post
```

现在可以在 MDX 文件之外引用这些元数据：

**TypeScript**

```tsx title="app/blog/page.tsx" 
import BlogPost, { metadata } from '@/content/blog-post.mdx'

export default function Page() {
  console.log('metadata: ', metadata)
  //=> { author: 'John Doe' }
  return <BlogPost />
}
```

**JavaScript**

```jsx title="app/blog/page.js" 
import BlogPost, { metadata } from '@/content/blog-post.mdx'

export default function Page() {
  console.log('metadata: ', metadata)
  //=> { author: 'John Doe' }
  return <BlogPost />
}
```

一个常见用例是遍历一组 MDX 并提取数据，例如根据所有博客文章创建一个博客索引页面。你可以使用 [Node 的 `fs` 模块](https://nodejs.org/api/fs.html)或 [globby](https://www.npmjs.com/package/globby) 等包读取文章目录并提取元数据。

> **Good to know：**
>
> - 使用 `fs`、`globby` 等只能在服务器端进行。
> - 查看 [Portfolio Starter Kit](https://vercel.com/templates/next.js/portfolio-starter-kit) 模板以获取完整可运行的示例。

## remark 和 rehype 插件

你可以选择性地提供 remark 和 rehype 插件来转换 MDX 内容。

例如，你可以使用 [`remark-gfm`](https://github.com/remarkjs/remark-gfm) 来支持 GitHub Flavored Markdown。

由于 remark 和 rehype 生态仅支持 ESM，你需要使用 `next.config.mjs` 或 `next.config.ts` 作为配置文件。

```js title="next.config.mjs"
import remarkGfm from 'remark-gfm'
import createMDX from '@next/mdx'

/** @type {import('next').NextConfig} */
const nextConfig = {
  // Allow .mdx extensions for files
  pageExtensions: ['js', 'jsx', 'md', 'mdx', 'ts', 'tsx'],
  // Optionally, add any other Next.js config below
}

const withMDX = createMDX({
  // Add markdown plugins here, as desired
  options: {
    remarkPlugins: [remarkGfm],
    rehypePlugins: [],
  },
})

// Combine MDX and Next.js config
export default withMDX(nextConfig)
```

### 在 Turbopack 中使用插件

要在 [Turbopack](../api-reference/turbopack.md) 中使用插件，请升级到最新的 `@next/mdx`，并用字符串指定插件名：

```js title="next.config.mjs"
import createMDX from '@next/mdx'

/** @type {import('next').NextConfig} */
const nextConfig = {
  pageExtensions: ['js', 'jsx', 'md', 'mdx', 'ts', 'tsx'],
}

const withMDX = createMDX({
  options: {
    remarkPlugins: [
      // Without options
      'remark-gfm',
      // With options
      ['remark-toc', { heading: 'The Table' }],
    ],
    rehypePlugins: [
      // Without options
      'rehype-slug',
      // With options
      ['rehype-katex', { strict: true, throwOnError: true }],
    ],
  },
})

export default withMDX(nextConfig)
```

> **Good to know：**
>
> 带不可序列化选项的 remark 和 rehype 插件目前还无法在 [Turbopack](../api-reference/turbopack.md) 中使用，因为 JavaScript 函数无法传递给 Rust。

## 深入探讨：markdown 是如何转换为 HTML 的？

React 原生并不理解 markdown。markdown 纯文本需要先转换为 HTML。这可以通过 `remark` 和 `rehype` 完成。

`remark` 是围绕 markdown 的工具生态。`rehype` 则是围绕 HTML 的对应生态。例如，下面的代码片段把 markdown 转换为 HTML：

```js
import { unified } from 'unified'
import remarkParse from 'remark-parse'
import remarkRehype from 'remark-rehype'
import rehypeSanitize from 'rehype-sanitize'
import rehypeStringify from 'rehype-stringify'

main()

async function main() {
  const file = await unified()
    .use(remarkParse) // Convert into markdown AST
    .use(remarkRehype) // Transform to HTML AST
    .use(rehypeSanitize) // Sanitize HTML input
    .use(rehypeStringify) // Convert AST into serialized HTML
    .process('Hello, Next.js!')

  console.log(String(file)) // <p>Hello, Next.js!</p>
}
```

`remark` 和 `rehype` 生态中包含用于[语法高亮](https://github.com/atomiks/rehype-pretty-code)、[为标题添加链接](https://github.com/rehypejs/rehype-autolink-headings)、[生成目录](https://github.com/remarkjs/remark-toc)等目的的插件。

如上所示使用 `@next/mdx` 时，你**不需要**直接使用 `remark` 或 `rehype`，因为它已为你处理好了。我们在这里描述它，是为了让你更深入地理解 `@next/mdx` 包底层做了什么。

## 使用基于 Rust 的 MDX 编译器（实验性）

Next.js 支持一个用 Rust 编写的新 MDX 编译器。该编译器仍处于实验阶段，不建议用于生产环境。要使用新编译器，你需要在把 `next.config.js` 传给 `withMDX` 时对它进行配置：

```js title="next.config.js"
module.exports = withMDX({
  experimental: {
    mdxRs: true,
  },
})
```

`mdxRs` 也接受一个对象，用于配置如何转换 mdx 文件。

```js title="next.config.js"
module.exports = withMDX({
  experimental: {
    mdxRs: {
      jsxRuntime?: string            // Custom jsx runtime
      jsxImportSource?: string       // Custom jsx import source,
      providerImportSource?: string  // Module providing a `useMDXComponents` context
      mdxType?: 'gfm' | 'commonmark' // Configure what kind of mdx syntax will be used to parse & transform
    },
  },
})
```

## 有用的链接

- [MDX](https://mdxjs.com)
- [`@next/mdx`](https://www.npmjs.com/package/@next/mdx)
- [remark](https://github.com/remarkjs/remark)
- [rehype](https://github.com/rehypejs/rehype)
- [Markdoc](https://markdoc.dev/docs/nextjs)
