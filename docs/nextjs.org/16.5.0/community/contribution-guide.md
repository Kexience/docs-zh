---
source_url: https://nextjs.org/docs/community/contribution-guide
source_hash: sha256:bfb484917460c10e76734da8d2daa5a59ce68d1617570d92b0cf86ca7d04f0e8
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 文档贡献指南

欢迎来到 Next.js 文档贡献指南！很高兴你能来到这里。

本页介绍如何编辑 Next.js 文档。我们的目标是让社区中的每个人都能自信地为文档做出贡献并改进文档。

## 为什么要贡献？

开源工作永远做不完，文档也是如此。贡献文档是初学者参与开源的好方式，也是经验丰富的开发者梳理更复杂主题、同时与社区分享知识的好方式。

通过为 Next.js 文档做贡献，你正在帮助我们为所有开发者打造更完善的学习资源。无论你是发现了拼写错误、难以理解的章节，还是意识到某个主题缺失，你的贡献都受到欢迎和感谢。

## 如何贡献

文档内容位于 [Next.js 仓库](https://github.com/vercel/next.js/tree/canary/docs)。要做出贡献，你可以直接在 GitHub 上编辑文件，也可以克隆仓库在本地编辑。

### GitHub 工作流

如果你刚接触 GitHub，我们建议阅读 [GitHub 开源指南](https://opensource.guide/how-to-contribute/#opening-a-pull-request)，了解如何复刻（fork）仓库、创建分支并提交拉取请求。

> **Good to know:**
>
> 文档底层的代码位于一个私有代码库中，该代码库会同步到 Next.js 公开仓库。这意味着你无法在本地预览文档。不过，合并拉取请求后，你可以在 [nextjs.org](https://nextjs.org/docs/docs) 上看到你的改动。

### 编写 MDX

文档使用 [MDX](https://mdxjs.com/) 编写，这是一种支持 JSX 语法的 Markdown 格式，让我们可以在文档中嵌入 React 组件。Markdown 语法的快速概览见 [GitHub Markdown 指南](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)。

### VSCode

#### 本地预览改动

VSCode 内置 Markdown 预览器，可用来在本地查看你的编辑。要为 MDX 文件启用预览器，你需要在用户设置中添加一个配置项。

打开命令面板（Mac 上为 `⌘ + ⇧ + P`，Windows 上为 `Ctrl + Shift + P`），搜索 `Preferences: Open User Settings (JSON)`。

然后，在 `settings.json` 文件中添加下面这行：

```json title="settings.json"
{
  "files.associations": {
    "*.mdx": "markdown"
  }
}
```

接着再次打开命令面板，搜索 `Markdown: Preview File` 或 `Markdown: Open Preview to the Side`。这会打开一个预览窗口，你可以在其中看到格式化后的改动。

#### 扩展

我们也为 VSCode 用户推荐以下扩展：

- [MDX](https://marketplace.visualstudio.com/items?itemName=unifiedjs.vscode-mdx)：为 MDX 提供智能提示和语法高亮。
- [Prettier](https://marketplace.visualstudio.com/items?itemName=esbenp.prettier-vscode)：保存时格式化 MDX 文件。

### 审查流程

提交贡献后，Next.js 团队或开发者体验（DX）团队会审查你的改动、提供反馈，并在准备就绪时合并拉取请求。

如有任何疑问或需要进一步帮助，请在 PR 的评论中告诉我们。感谢你为 Next.js 文档做出贡献，成为我们社区的一员！

> **Tip:**
>
> 提交 PR 之前先运行 `pnpm prettier-fix` 以执行 Prettier。

## 文件结构

文档使用**文件系统路由**。每个文件夹以及 [`/docs`](https://github.com/vercel/next.js/tree/canary/docs) 内的文件都代表一个路由段。这些段用于生成 URL 路径、导航和面包屑。

文件结构反映了你在网站上看到的导航，默认情况下导航项按字母顺序排序。不过，我们可以在文件夹或文件名前加上两位数字（`00-`）来改变项目的顺序。

例如，在[函数 API 参考](../app/api-reference/functions.md)中，页面按字母顺序排序，因为这样开发者更容易找到某个特定函数：

```txt
04-functions
├── after.mdx
├── cacheLife.mdx
├── cacheTag.mdx
└── ...
```

但在 [App Router 部分](https://nextjs.org/docs/app)中，文件前缀是两位数字，按开发者学习这些概念的顺序排序：

```txt
01-getting-started
├── 01-installation.mdx
├── 02-project-structure.mdx
├── 03-layouts-and-pages.mdx
└── ...
```

要快速找到某个页面，你可以使用 `⌘ + P`（Mac）或 `Ctrl + P`（Windows）在 VSCode 中打开搜索栏，然后输入你想找的页面的 slug，例如 `installation`。

> **为什么不使用清单文件？**
>
> 我们曾考虑使用清单文件（另一种常见的生成文档导航的方式），但发现清单很快就会与文件不同步。文件系统路由促使我们思考文档的结构，也更符合 Next.js 的原生方式。

## 元数据

每个页面在文件顶部都有一个用三条短横线分隔的元数据块。

### 必填字段

以下字段是**必填**的：

| 字段          | 描述                                                                        |
| ------------- | --------------------------------------------------------------------------- |
| `title`       | 页面的 `<h1>` 标题，用于 SEO 和 OG 图片。                                    |
| `description` | 页面的描述，用于 SEO 的 `<meta name="description">` 标签。                   |

```yaml title="required-fields.mdx"
---
title: Page Title
description: Page Description
---
```

良好的做法是把页面标题限制在 2-3 个词（例如 Optimizing Images），把描述限制在 1-2 句话（例如 Learn how to optimize images in Next.js）。

### 可选字段

以下字段是**可选**的：

| 字段        | 描述                                                                                                                                             |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `nav_title` | 覆盖导航中显示的页面标题。当页面标题过长无法容纳时很有用。未提供时使用 `title` 字段。                                                          |
| `source`    | 将内容拉取到共享页面中。参见[共享页面](#shared-pages)。                                                                                         |
| `related`   | 文档底部的相关页面列表。它们会自动转换为卡片。参见[相关链接](#related-links)。                                                                  |
| `version`   | 开发阶段。例如 `experimental`、`legacy`、`unstable`、`RC`                                                                                       |

```yaml title="optional-fields.mdx"
---
nav_title: Nav Item Title
source: app/building-your-application/optimizing/images
related:
  description: See the image component API reference.
  links:
    - app/api-reference/components/image
version: experimental
---
```

## `App` 与 `Pages` 文档

由于 **App Router** 和 **Pages Router** 中的大多数功能完全不同，它们的文档分别保存在不同的部分（`02-app` 和 `03-pages`）。不过，也有一些功能是两者共用的。

### 共享页面

为避免内容重复并防止内容不同步，我们使用 `source` 字段把某个页面的内容拉取到另一个页面中。例如，`<Link>` 组件在 **App** 和 **Pages** 中的行为*大体*相同。我们可以不复制内容，而是把 `app/.../link.mdx` 的内容拉取到 `pages/.../link.mdx`：

```mdx title="app/.../link.mdx"
---
title: <Link>
description: API reference for the <Link> component.
---

This API reference will help you understand how to use the props
and configuration options available for the Link Component.
```

```mdx title="pages/.../link.mdx"
---
title: <Link>
description: API reference for the <Link> component.
source: app/api-reference/components/link
---

{/* DO NOT EDIT THIS PAGE. */}
{/* The content of this page is pulled from the source above. */}
```

这样我们只需在一处编辑内容，两个部分就会同时体现。

### 共享内容

在共享页面中，有时会有 **App Router** 或 **Pages Router** 专属的内容。例如，`<Link>` 组件有一个 `shallow` 属性，只在 **Pages** 中可用，**App** 中不可用。

为确保内容只在正确的路由中显示，我们可以用 `<AppOnly>` 或 `<PagesOnly>` 组件包裹内容块：

```mdx title="app/.../link.mdx"
This content is shared between App and Pages.

<PagesOnly>

This content will only be shown on the Pages docs.

</PagesOnly>

This content is shared between App and Pages.
```

你很可能在示例和代码块中使用这些组件。

## 代码块

代码块应包含一个可复制粘贴的最小可运行示例。这意味着代码应能在无需额外配置的情况下运行。

例如，如果你在展示如何使用 `<Link>` 组件，就应包含 `import` 语句和 `<Link>` 组件本身。

```tsx title="app/page.tsx"
import Link from 'next/link'

export default function Page() {
  return <Link href="/about">About</Link>
}
```

提交之前务必在本地运行示例，以确保代码是最新的且可以正常工作。

### 语言与文件名

代码块应有一个包含语言和 `filename` 的头部。例如：

````mdx title="code-example.mdx"
```tsx filename="app/page.tsx"
export default function Page() {
  return <h1>Hello, Next.js!</h1>
}
```
````

对于 CLI 命令，使用 `package` 属性来展示各个包管理器的命令：

````mdx title="code-example.mdx"
```bash package="pnpm"
pnpm create next-app
```

```bash package="npm"
npx create-next-app@latest
```

```bash package="yarn"
yarn create next-app
```

```bash package="bun"
bun create next-app
```
````

文档中的大多数示例用 `tsx` 和 `jsx` 编写，少数用 `bash`。不过你可以使用任何受支持的语言，这里是[完整列表](https://github.com/shikijs/shiki/blob/main/docs/languages.md#all-languages)。

编写 JavaScript 代码块时，我们使用以下语言与扩展名组合。

|                                | 语言       | 扩展名    |
| ------------------------------ | ---------- | --------- |
| 包含 JSX 代码的 JavaScript 文件 | ` ```jsx ` | .js       |
| 不含 JSX 的 JavaScript 文件     | ` ```js `  | .js       |
| 包含 JSX 的 TypeScript 文件     | ` ```tsx ` | .tsx      |
| 不含 JSX 的 TypeScript 文件     | ` ```ts `  | .ts       |

> **Good to know:**
>
> - 包含 **JSX** 代码的 JavaScript 文件务必使用 **`.js`** 扩展名。
> - 例如 ` ```jsx filename="app/layout.js" `

### TS 与 JS 切换器

添加语言切换器，让用户可以在 TypeScript 和 JavaScript 之间切换。代码块应优先提供 TypeScript 版本，并附上 JavaScript 版本以方便用户。

目前，我们依次编写 TS 和 JS 示例，并用 `switcher` 属性把它们关联起来：

````mdx title="code-example.mdx"
```tsx filename="app/page.tsx" switcher

```

```jsx filename="app/page.js" switcher

```
````

> **Good to know:**
>
> 我们计划将来自动把 TypeScript 片段编译为 JavaScript。在此之前，你可以使用 [transform.tools](https://transform.tools/typescript-to-javascript)。

### 行高亮

代码行可以高亮，这在你想把注意力引向代码的某个特定部分时很有用。通过给 `highlight` 属性传入数字即可高亮行。

**单行：** `highlight={1}`

```tsx {1} title="app/page.tsx"
import Link from 'next/link'

export default function Page() {
  return <Link href="/about">About</Link>
}
```

**多行：** `highlight={1,3}`

```tsx highlight={1,3} title="app/page.tsx"
import Link from 'next/link'

export default function Page() {
  return <Link href="/about">About</Link>
}
```

**行范围：** `highlight={1-5}`

```tsx highlight={1-5} title="app/page.tsx"
import Link from 'next/link'

export default function Page() {
  return <Link href="/about">About</Link>
}
```

## 图标

文档中可以使用以下图标：

```mdx title="mdx-icon.mdx"
<Check size={18} />
<Cross size={18} />
```

**输出：**

✓

✗

文档中不使用 emoji。

## 提示块

对于重要但不关键的信息，使用提示块。提示块是补充信息又不分散用户对主要内容注意力的好方法。

```mdx title="notes.mdx"
> **Good to know**: This is a single line note.

> **Good to know**:
>
> - We also use this format for multi-line notes.
> - There are sometimes multiple items worth knowing or keeping in mind.
```

**输出：**

> **Good to know:**
>
> 这是一条单行提示。

> **Good to know:**
>
> - 多行提示也使用这种格式。
> - 有时会有多个值得了解或留意的条目。

## 相关链接

相关链接通过添加指向合理的下一步的链接，引导用户的学习路径。

- 链接会以卡片形式显示在页面主要内容下方。
- 对于有子页面的页面，链接会自动生成。

使用页面元数据中的 `related` 字段创建相关链接。

```yaml title="example.mdx"
---
related:
  description: Learn how to quickly get started with your first application.
  links:
    - app/building-your-application/routing/defining-routes
    - app/building-your-application/data-fetching
    - app/api-reference/file-conventions/page
---
```

### 嵌套字段

| 字段          | 是否必填 | 描述                                                                                                                                                         |
| ------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `title`       | 可选     | 卡片列表的标题。默认为 **Next Steps**。                                                                                                                     |
| `description` | 可选     | 卡片列表的描述。                                                                                                                                            |
| `links`       | 必填     | 指向其他文档页面的链接列表。每个列表项应为相对 URL 路径（不带前导斜杠），例如 `app/api-reference/file-conventions/page`                                       |

## 图表

图表是解释复杂概念的好方法。我们使用 [Figma](https://www.figma.com/) 创建图表，遵循 Vercel 的设计指南。

图表目前存放在我们私有 Next.js 站点的 `/public` 文件夹中。如果你想更新或添加图表，请带着你的想法提交 [GitHub issue](https://github.com/vercel/next.js/issues/new?assignees=\&labels=template%3A+documentation\&projects=\&template=4.docs_request.yml\&title=Docs%3A+)。

## 自定义组件与 HTML

文档可用的 React 组件有：`<Image />`（next/image）、`<PagesOnly />`、`<AppOnly />`、`<Cross />` 和 `<Check />`。除 `<details>` 标签外，文档中不允许使用原始 HTML。

如果你对新组件有想法，请提交 [GitHub issue](https://github.com/vercel/next.js/issues/new/choose)。

## 风格指南

本节为刚接触技术写作的人提供文档编写准则。

### 页面模板

虽然没有严格的页面模板，但文档中会反复出现以下页面章节：

- **概述：** 页面第一段应告诉用户这个功能是什么、用于什么场景，随后是一个最小可运行示例或其 API 参考。
- **约定：** 如果功能有约定，应在此处说明。
- **示例**：展示该功能在不同使用场景下的用法。
- **API 表格**：API 页面应在页面顶部提供一个概览表，包含跳转到对应章节的链接（在可能的情况下）。
- **下一步（相关链接）**：添加指向相关页面的链接，引导用户的学习路径。

你可以按需添加这些章节。

### 页面类型

文档页面还分为两类：概念型和参考型。

- **概念型**页面用于解释某个概念或功能。它们通常比参考页面更长，包含更多信息。在 Next.js 文档中，概念型页面位于 **Building Your Application** 部分。
- **参考型**页面用于解释具体的 API。它们通常更短、更聚焦。在 Next.js 文档中，参考型页面位于 **API Reference** 部分。

> **Good to know:**
>
> 根据你所贡献的页面，你可能需要遵循不同的语气和风格。例如，概念型页面更具指导性，使用*你*来称呼用户。参考型页面更偏技术，使用更多祈使性词语，如"create、update、accept"，并且倾向于省略*你*。

### 语气

以下是保持文档风格和语气一致的一些准则：

- 写清晰简洁的句子，避免跑题。
  - 如果你发现自己用了很多逗号，可以考虑把句子拆成多句，或改用列表。
  - 把复杂的词换成更简单的词。例如用*use*而不是*utilize*。
- 谨慎使用*this*一词。它可能含糊不清、令人困惑，如果不明确，不要害怕重复句子的主语。
  - 例如用*Next.js uses React*而不是*Next.js uses this*。
- 使用主动语态而不是被动语态。主动句更易读。
  - 例如用*Next.js uses React*而不是*React is used by Next.js*。如果你发现自己用了*was*和*by*这类词，可能就是在使用被动语态。
- 避免使用*easy*、*quick*、*simple*、*just*等词语。这类说法是主观的，可能会让用户感到挫败。
- 避免使用*don't*、*can't*、*won't*等否定词。这可能会让读者感到挫败。
  - 例如用*"You can use the `Link` component to create links between pages"*而不是*"Don't use the `<a>` tag to create links between pages"*。
- 使用第二人称（you/your）。这样更亲切、更有参与感。
- 使用性别中立的语言。指代受众时使用*developers*、*users*或*readers*。
- 如果添加代码示例，确保它们格式规范且可以正常工作。

这些准则并不全面，但应该能帮你入门。如果你想进一步深入学习技术写作，可以看看 [Google Technical Writing Course](https://developers.google.com/tech-writing/overview)。

***

感谢你为文档做出贡献，成为 Next.js 社区的一员！
