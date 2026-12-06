---
source_url: https://nextjs.org/docs/app/getting-started/metadata-and-og-images
source_hash: sha256:474aff474d6ee3018d1cd822ea8f05b7fe5f2fedf1338cac7a28235796db0c77
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 元数据与 OG 图片

元数据 API 可用于定义应用元数据，以提升 SEO 和 Web 分享效果，包括：

1. [静态 `metadata` 对象](#static-metadata)
2. [动态 `generateMetadata` 函数](#generated-metadata)
3. 特殊的[文件约定](../api-reference/file-conventions/metadata.md)，可用于添加静态或动态生成的 [favicon](#favicons) 和 [OG 图片](#static-open-graph-images)。

有了上述所有选项，Next.js 会自动为你的页面生成相关的 `<head>` 标签，你可以在浏览器开发者工具中查看。

`metadata` 对象和 `generateMetadata` 函数的导出仅在服务器组件中受支持。

## 默认字段

有两个默认 `meta` 标签始终会被添加，即使路由没有定义元数据：

- [meta charset 标签](https://developer.mozilla.org/docs/Web/HTML/Element/meta#attr-charset)设置网站字符编码。
- [meta viewport 标签](https://developer.mozilla.org/docs/Web/HTML/Viewport_meta_tag)设置网站视口宽度和缩放，以适配不同设备。

```html
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
```

其他元数据字段可以通过 `Metadata` 对象（用于[静态元数据](#static-metadata)）或 `generateMetadata` 函数（用于[生成的元数据](#generated-metadata)）来定义。

## 静态元数据

要定义静态元数据，请从静态的 [`layout.js`](../api-reference/file-conventions/layout.md) 或 [`page.js`](../api-reference/file-conventions/page.md) 文件中导出 [`Metadata` 对象](../api-reference/functions/generate-metadata.md#metadata-object)。例如，为博客路由添加标题和描述：

**TypeScript**

```tsx title="app/blog/layout.tsx" 
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'My Blog',
  description: '...',
}

export default function Layout() {}
```

**JavaScript**

```jsx title="app/blog/layout.js" 
export const metadata = {
  title: 'My Blog',
  description: '...',
}

export default function Layout() {}
```

你可以在 [`generateMetadata` 文档](../api-reference/functions/generate-metadata.md#metadata-fields)中查看可用选项的完整列表。

## 生成的元数据

你可以使用 [`generateMetadata`](../api-reference/functions/generate-metadata.md) 函数来 `fetch` 依赖数据的元数据。例如，获取某篇博客文章的标题和描述：

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
import type { Metadata, ResolvingMetadata } from 'next'

type Props = {
  params: Promise<{ slug: string }>
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>
}

export async function generateMetadata(
  { params, searchParams }: Props,
  parent: ResolvingMetadata
): Promise<Metadata> {
  const slug = (await params).slug

  // fetch post information
  const post = await fetch(`https://api.vercel.app/blog/${slug}`).then((res) =>
    res.json()
  )

  return {
    title: post.title,
    description: post.description,
  }
}

export default function Page({ params, searchParams }: Props) {}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
export async function generateMetadata({ params, searchParams }, parent) {
  const slug = (await params).slug

  // fetch post information
  const post = await fetch(`https://api.vercel.app/blog/${slug}`).then((res) =>
    res.json()
  )

  return {
    title: post.title,
    description: post.description,
  }
}

export default function Page({ params, searchParams }) {}
```

### 流式元数据

对于动态渲染的页面，Next.js 会单独流式传输元数据，在 `generateMetadata` 解析完成后将其注入 HTML，而不会阻塞 UI 渲染。

流式元数据通过让可视内容先流式传输来提升感知性能。

对于期望元数据出现在 `<head>` 标签中的**机器人和爬虫**（例如 `Twitterbot`、`Slackbot`、`Bingbot`），流式元数据会被**禁用**。它们通过传入请求的 User Agent 头来识别。

你可以使用 Next.js 配置文件中的 [`htmlLimitedBots`](../api-reference/config/next-config-js/htmlLimitedBots.md#disabling) 选项来自定义或完全**禁用**流式元数据。

预渲染的页面不使用流式传输，因为元数据在构建时就已经解析。

进一步了解[流式元数据](../api-reference/functions/generate-metadata.md#streaming-metadata)。

### 缓存数据请求

有些情况下，你需要为元数据和页面本身获取**相同**的数据。为避免重复请求，你可以使用 React 的 [`cache` 函数](https://react.dev/reference/react/cache) 缓存返回值，只获取一次数据。例如，为元数据和页面同时获取博客文章信息：

**TypeScript**

```ts highlight={5} title="app/lib/data.ts" 
import { cache } from 'react'
import { db } from '@/app/lib/db'

// getPost will be used twice, but execute only once
export const getPost = cache(async (slug: string) => {
  const res = await db.query.posts.findFirst({ where: eq(posts.slug, slug) })
  return res
})
```

```tsx title="app/blog/[slug]/page.tsx" 
import { getPost } from '@/app/lib/data'

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  const post = await getPost(slug)
  return {
    title: post.title,
    description: post.description,
  }
}

export default async function Page({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  const post = await getPost(slug)
  return <div>{post.title}</div>
}
```

**JavaScript**

```js highlight={5} title="app/lib/data.js" 
import { cache } from 'react'
import { db } from '@/app/lib/db'

// getPost will be used twice, but execute only once
export const getPost = cache(async (slug) => {
  const res = await db.query.posts.findFirst({ where: eq(posts.slug, slug) })
  return res
})
```

```jsx title="app/blog/[slug]/page.js" 
import { getPost } from '@/app/lib/data'

export async function generateMetadata({ params }) {
  const { slug } = await params
  const post = await getPost(slug)
  return {
    title: post.title,
    description: post.description,
  }
}

export default async function Page({ params }) {
  const { slug } = await params
  const post = await getPost(slug)
  return <div>{post.title}</div>
}
```

## 基于文件的元数据

以下特殊文件可用于元数据：

- [favicon.ico、apple-icon.jpg 和 icon.jpg](../api-reference/file-conventions/metadata/app-icons.md)
- [opengraph-image.jpg 和 twitter-image.jpg](../api-reference/file-conventions/metadata/opengraph-image.md)
- [robots.txt](../api-reference/file-conventions/metadata/robots.md)
- [sitemap.xml](../api-reference/file-conventions/metadata/sitemap.md)

你可以用它们提供静态元数据，也可以用代码以编程方式生成这些文件。

## Favicon

Favicon 是代表你站点的小图标，会出现在书签和搜索结果中。要为应用添加 favicon，请创建一个 `favicon.ico` 并放到 app 文件夹的根目录。

![App 文件夹内的 Favicon 特殊文件，与 layout 和 page 文件同级](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/favicon-ico.png)

> 你也可以用代码以编程方式生成 favicon。更多信息请参阅 [favicon 文档](../api-reference/file-conventions/metadata/app-icons.md)。

## 静态 Open Graph 图片

Open Graph（OG）图片是代表你站点在社交媒体上展示的图片。要为应用添加静态 OG 图片，请在 app 文件夹的根目录创建一个 `opengraph-image.jpg` 文件。

![App 文件夹内的 OG 图片特殊文件，与 layout 和 page 文件同级](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/opengraph-image.png)

你也可以在更深的文件夹结构中创建 `opengraph-image.jpg`，为特定路由添加 OG 图片。例如，要为 `/blog` 路由创建专属 OG 图片，请在 `blog` 文件夹内添加 `opengraph-image.jpg` 文件。

![blog 文件夹内的 OG 图片特殊文件](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/opengraph-image-blog.png)

越具体的图片优先级越高，会覆盖文件夹结构中位于其上层位置的任何 OG 图片。

> 也支持 `jpeg`、`png` 和 `gif` 等其他图片格式。更多信息请参阅 [Open Graph 图片文档](../api-reference/file-conventions/metadata/opengraph-image.md)。

## 生成的 Open Graph 图片

[`ImageResponse` 构造函数](../api-reference/functions/image-response.md)让你可以使用 JSX 和 CSS 生成动态图片。这对于依赖数据的 OG 图片非常有用。

例如，要为每篇博客文章生成唯一的 OG 图片，请在 `blog/[slug]` 文件夹内添加 `opengraph-image.tsx` 文件，并从 `next/og` 导入 `ImageResponse` 构造函数：

**TypeScript**

```tsx title="app/blog/[slug]/opengraph-image.tsx" 
import { ImageResponse } from 'next/og'
import { getPost } from '@/app/lib/data'

// Image metadata
export const size = {
  width: 1200,
  height: 630,
}

export const contentType = 'image/png'

// Image generation
export default async function Image({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  const post = await getPost(slug)

  return new ImageResponse(
    (
      // ImageResponse JSX element
      <div
        style={{
          fontSize: 128,
          background: 'white',
          width: '100%',
          height: '100%',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        {post.title}
      </div>
    )
  )
}
```

**JavaScript**

```jsx title="app/blog/[slug]/opengraph-image.js" 
import { ImageResponse } from 'next/og'
import { getPost } from '@/app/lib/data'

// Image metadata
export const size = {
  width: 1200,
  height: 630,
}

export const contentType = 'image/png'

// Image generation
export default async function Image({ params }) {
  const { slug } = await params
  const post = await getPost(slug)

  return new ImageResponse(
    (
      // ImageResponse JSX element
      <div
        style={{
          fontSize: 128,
          background: 'white',
          width: '100%',
          height: '100%',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        {post.title}
      </div>
    )
  )
}
```

`ImageResponse` 支持常见 CSS 属性，包括 flexbox 和绝对定位、自定义字体、文本换行、居中以及嵌套图片。[查看受支持 CSS 属性的完整列表](../api-reference/functions/image-response.md)。

> **Good to know:**
>
> - 示例可在 [Vercel OG Playground](https://og-playground.vercel.app/) 中找到。
> - `ImageResponse` 使用 [`@vercel/og`](https://vercel.com/docs/og-image-generation)、[`satori`](https://github.com/vercel/satori) 和 `resvg` 把 HTML 和 CSS 转换为 PNG。
> - 仅支持 flexbox 和部分 CSS 属性。高级布局（例如 `display: grid`）无法使用。

## API 参考

进一步了解本页提到的元数据 API。

- [generateMetadata](../api-reference/functions/generate-metadata.md)：了解如何为 Next.js 应用添加元数据以提升搜索引擎优化（SEO）和 Web 分享效果。
- [generateViewport](../api-reference/functions/generate-viewport.md)：generateViewport 函数的 API 参考。
- [ImageResponse](../api-reference/functions/image-response.md)：ImageResponse 构造函数的 API 参考。
- [元数据文件](../api-reference/file-conventions/metadata.md)：元数据文件约定的 API 文档。
- [favicon、icon 和 apple-icon](../api-reference/file-conventions/metadata/app-icons.md)：Favicon、Icon 和 Apple Icon 文件约定的 API 参考。
- [opengraph-image 和 twitter-image](../api-reference/file-conventions/metadata/opengraph-image.md)：Open Graph Image 和 Twitter Image 文件约定的 API 参考。
- [robots.txt](../api-reference/file-conventions/metadata/robots.md)：robots.txt 文件的 API 参考。
- [sitemap.xml](../api-reference/file-conventions/metadata/sitemap.md)：sitemap.xml 文件的 API 参考。
- [htmlLimitedBots](../api-reference/config/next-config-js/htmlLimitedBots.md)：指定应收到阻塞式元数据的 user agent 列表。
