---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/metadata/opengraph-image
source_hash: sha256:b58c7bb1c544de2014f2582b5aaadfc4163cadab9e6c83149d69620c8ceee53d
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# opengraph-image 和 twitter-image

`opengraph-image` 和 `twitter-image` 文件约定让你可以为某个路由段设置 Open Graph 和 Twitter 图片。

它们适用于设置当用户分享指向你站点的链接时，在社交网络和消息应用中显示的图片。

设置 Open Graph 和 Twitter 图片有两种方式：

- [使用图片文件（.jpg、.png、.gif）](#image-files-jpg-png-gif)
- [使用代码生成图片（.js、.ts、.tsx）](#generate-images-using-code-js-ts-tsx)

## 与元数据导出的优先级

以下规则同时适用于静态图片文件和生成的图片，遵循[元数据排序](../../functions/generate-metadata.md#ordering)：

- **页面元数据**：页面从其 [`metadata` 对象或 `generateMetadata` 函数](../../functions/generate-metadata.md)中显式设置的 `openGraph.images` 或 `twitter.images` 会覆盖对应的 `opengraph-image` 或 `twitter-image` 文件。这包括同一段中的文件以及从父段继承的图片。
- **布局元数据**：页面同目录的图片文件可以替换同一段或父段中布局配置的图片。这适用于页面省略了对应 `images` 属性的情况。

例如，如果 `app/blog/page.tsx` 把 `openGraph.images` 设置为 `['/custom-og.png']`，那么即使存在 `app/blog/opengraph-image.png`，页面也会使用 `/custom-og.png`。

## 图片文件（.jpg、.png、.gif）

通过在段中放置 `opengraph-image` 或 `twitter-image` 图片文件，使用图片文件设置该路由段的共享图片。

Next.js 会解析该文件，并自动向应用的 `<head>` 元素添加相应的标签。

| 文件约定                                        | 支持的文件类型                  |
| ----------------------------------------------- | ------------------------------- |
| [`opengraph-image`](#opengraph-image)           | `.jpg`, `.jpeg`, `.png`, `.gif` |
| [`twitter-image`](#twitter-image)               | `.jpg`, `.jpeg`, `.png`, `.gif` |
| [`opengraph-image.alt`](#opengraph-imagealttxt) | `.txt`                          |
| [`twitter-image.alt`](#twitter-imagealttxt)     | `.txt`                          |

> **Good to know:**
>
> `twitter-image` 文件大小不得超过 [5MB](https://developer.x.com/en/docs/x-for-websites/cards/overview/summary)，`opengraph-image` 文件大小不得超过 [8MB](https://developers.facebook.com/docs/sharing/webmasters/images)。如果图片文件超过这些限制，构建会失败。

### `opengraph-image`

向任意路由段添加一个 `opengraph-image.(jpg|jpeg|png|gif)` 图片文件。

```html title="<head> output"
<meta property="og:image" content="<generated>" />
<meta property="og:image:type" content="<generated>" />
<meta property="og:image:width" content="<generated>" />
<meta property="og:image:height" content="<generated>" />
```

### `twitter-image`

向任意路由段添加一个 `twitter-image.(jpg|jpeg|png|gif)` 图片文件。

```html title="<head> output"
<meta name="twitter:image" content="<generated>" />
<meta name="twitter:image:type" content="<generated>" />
<meta name="twitter:image:width" content="<generated>" />
<meta name="twitter:image:height" content="<generated>" />
```

### `opengraph-image.alt.txt`

在与 `opengraph-image.(jpg|jpeg|png|gif)` 图片相同的路由段中添加一个配套的 `opengraph-image.alt.txt` 文件作为其替代文本。

```txt title="opengraph-image.alt.txt"
About Acme
```

```html title="<head> output"
<meta property="og:image:alt" content="About Acme" />
```

### `twitter-image.alt.txt`

在与 `twitter-image.(jpg|jpeg|png|gif)` 图片相同的路由段中添加一个配套的 `twitter-image.alt.txt` 文件作为其替代文本。

```txt title="twitter-image.alt.txt"
About Acme
```

```html title="<head> output"
<meta name="twitter:image:alt" content="About Acme" />
```

## 使用代码生成图片（.js、.ts、.tsx）

除了使用[实际的图片文件](#image-files-jpg-png-gif)之外，你还可以通过代码以编程方式**生成**图片。

通过创建一个默认导出函数的 `opengraph-image` 或 `twitter-image` 路由，生成路由段的共享图片。

| 文件约定          | 支持的文件类型       |
| ----------------- | -------------------- |
| `opengraph-image` | `.js`, `.ts`, `.tsx` |
| `twitter-image`   | `.js`, `.ts`, `.tsx` |

> **Good to know:**
>
> - 默认情况下，生成的图片会被[**静态优化**](../../../glossary.md#prerendering)（在构建时生成并缓存），除非它们使用[请求时 API](../../../glossary.md#request-time-apis) 或未缓存的数据。
> - 你可以使用 [`generateImageMetadata`](../../functions/generate-image-metadata.md) 在同一个文件中生成多个图片。
> - `opengraph-image.js` 和 `twitter-image.js` 是特殊路由处理器，默认会被缓存，除非它使用[请求时 API](../../../glossary.md#request-time-apis) 或[动态配置](../../../guides/caching-without-cache-components.md#dynamic)选项。

生成图片最简单的方式是使用 `next/og` 中的 [ImageResponse](../../functions/image-response.md) API。

**TypeScript**

```tsx title="app/about/opengraph-image.tsx" 
import { ImageResponse } from 'next/og'
import { readFile } from 'node:fs/promises'
import { join } from 'node:path'

// Image metadata
export const alt = 'About Acme'
export const size = {
  width: 1200,
  height: 630,
}

export const contentType = 'image/png'

const interSemiBold = await readFile(
  join(process.cwd(), 'assets/Inter-SemiBold.ttf')
)

// Image generation
export default async function Image() {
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
        About Acme
      </div>
    ),
    // ImageResponse options
    {
      // For convenience, we can re-use the exported opengraph-image
      // size config to also set the ImageResponse's width and height.
      ...size,
      fonts: [
        {
          name: 'Inter',
          data: interSemiBold,
          style: 'normal',
          weight: 400,
        },
      ],
    }
  )
}
```

**JavaScript**

```jsx title="app/about/opengraph-image.js" 
import { ImageResponse } from 'next/og'
import { readFile } from 'node:fs/promises'
import { join } from 'node:path'

// Image metadata
export const alt = 'About Acme'
export const size = {
  width: 1200,
  height: 630,
}

export const contentType = 'image/png'

const interSemiBold = await readFile(
  join(process.cwd(), 'assets/Inter-SemiBold.ttf')
)

// Image generation
export default async function Image() {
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
        About Acme
      </div>
    ),
    // ImageResponse options
    {
      // For convenience, we can re-use the exported opengraph-image
      // size config to also set the ImageResponse's width and height.
      ...size,
      fonts: [
        {
          name: 'Inter',
          data: interSemiBold,
          style: 'normal',
          weight: 400,
        },
      ],
    }
  )
}
```

```html title="<head> output"
<meta property="og:image" content="<generated>" />
<meta property="og:image:alt" content="About Acme" />
<meta property="og:image:type" content="image/png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
```

### Props

默认导出函数接收以下 props：

#### `params`（可选）

一个 Promise，解析为一个对象，其中包含从根段一直到 `opengraph-image` 或 `twitter-image` 所在的段的[动态路由参数](../dynamic-routes.md)对象。

> **Good to know:**
>
> 如果你使用 [`generateImageMetadata`](../../functions/generate-image-metadata.md)，该函数还会接收一个 `id` prop，它是一个 Promise，解析为 `generateImageMetadata` 返回的某一项中的 `id` 值。

**TypeScript**

```tsx title="app/shop/[slug]/opengraph-image.tsx" 
export default async function Image({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  // ...
}
```

**JavaScript**

```jsx title="app/shop/[slug]/opengraph-image.js" 
export default async function Image({ params }) {
  const { slug } = await params
  // ...
}
```

| 路由                                       | URL         | `params`                           |
| ------------------------------------------ | ----------- | ---------------------------------- |
| `app/shop/opengraph-image.js`              | `/shop`     | `undefined`                        |
| `app/shop/[slug]/opengraph-image.js`       | `/shop/1`   | `Promise<{ slug: '1' }>`           |
| `app/shop/[tag]/[item]/opengraph-image.js` | `/shop/1/2` | `Promise<{ tag: '1', item: '2' }>` |

### 返回值

默认导出函数应返回一个 `Response`。

> **Good to know:**
>
> `ImageResponse` 符合该返回类型。

### 配置导出

你可以通过在 `opengraph-image` 或 `twitter-image` 路由中导出 `alt`、`size` 和 `contentType` 变量，选择性地配置图片的元数据。

| 选项                          | 类型                                                                                                            |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------- |
| [`alt`](#alt)                 | `string`                                                                                                        |
| [`size`](#size)               | `{ width: number; height: number }`                                                                             |
| [`contentType`](#contenttype) | `string` - [图片 MIME 类型](https://developer.mozilla.org/docs/Web/HTTP/Basics_of_HTTP/MIME_types#image_types)   |

#### `alt`

**TypeScript**

```tsx title="opengraph-image.tsx | twitter-image.tsx" 
export const alt = 'My images alt text'

export default function Image() {}
```

**JavaScript**

```jsx title="opengraph-image.js | twitter-image.js" 
export const alt = 'My images alt text'

export default function Image() {}
```

```html title="<head> output"
<meta property="og:image:alt" content="My images alt text" />
```

#### `size`

**TypeScript**

```tsx title="opengraph-image.tsx | twitter-image.tsx" 
export const size = { width: 1200, height: 630 }

export default function Image() {}
```

**JavaScript**

```jsx title="opengraph-image.js | twitter-image.js" 
export const size = { width: 1200, height: 630 }

export default function Image() {}
```

```html title="<head> output"
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
```

#### `contentType`

**TypeScript**

```tsx title="opengraph-image.tsx | twitter-image.tsx" 
export const contentType = 'image/png'

export default function Image() {}
```

**JavaScript**

```jsx title="opengraph-image.js | twitter-image.js" 
export const contentType = 'image/png'

export default function Image() {}
```

```html title="<head> output"
<meta property="og:image:type" content="image/png" />
```

#### 路由段配置

`opengraph-image` 和 `twitter-image` 是特殊的[路由处理器](../route.md)，可以使用与页面和布局相同的[路由段配置](../route-segment-config.md)选项。

### 示例

#### 使用外部数据

此示例使用 `params` 对象和外部数据来生成图片。

> **Good to know:**
>
> 默认情况下，生成的图片会被静态优化。你可以配置各个 `fetch` 的 [`options`](../../functions/fetch.md) 或路由段[选项](../../../guides/caching-without-cache-components.md#route-segment-config-revalidate)来改变这一行为。

**TypeScript**

```tsx title="app/posts/[slug]/opengraph-image.tsx" 
import { ImageResponse } from 'next/og'

export const alt = 'About Acme'
export const size = {
  width: 1200,
  height: 630,
}
export const contentType = 'image/png'

export default async function Image({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  const post = await fetch(`https://.../posts/${slug}`).then((res) =>
    res.json()
  )

  return new ImageResponse(
    (
      <div
        style={{
          fontSize: 48,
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
    ),
    {
      ...size,
    }
  )
}
```

**JavaScript**

```jsx title="app/posts/[slug]/opengraph-image.js" 
import { ImageResponse } from 'next/og'

export const alt = 'About Acme'
export const size = {
  width: 1200,
  height: 630,
}
export const contentType = 'image/png'

export default async function Image({ params }) {
  const { slug } = await params
  const post = await fetch(`https://.../posts/${slug}`).then((res) =>
    res.json()
  )

  return new ImageResponse(
    (
      <div
        style={{
          fontSize: 48,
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
    ),
    {
      ...size,
    }
  )
}
```

#### 在 Node.js 运行时中使用本地资源

这些示例使用 Node.js 运行时从文件系统读取本地图片，并将其作为 base64 字符串或 `ArrayBuffer` 传给 `<img>` 的 `src` 属性。请把本地资源放在相对于项目根目录的位置，而不是示例源文件所在位置。

该资源不依赖请求数据，因此在模块作用域中只读取一次。参见[可预测的值](../../../getting-started/caching.md#predictable-values)。

**TypeScript**

```tsx title="app/opengraph-image.tsx" 
import { ImageResponse } from 'next/og'
import { join } from 'node:path'
import { readFile } from 'node:fs/promises'

const logoData = await readFile(join(process.cwd(), 'logo.png'), 'base64')
const logoSrc = `data:image/png;base64,${logoData}`

export default async function Image() {
  return new ImageResponse(
    (
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        <img src={logoSrc} height="100" />
      </div>
    )
  )
}
```

**JavaScript**

```jsx title="app/opengraph-image.js" 
import { ImageResponse } from 'next/og'
import { join } from 'node:path'
import { readFile } from 'node:fs/promises'

const logoData = await readFile(join(process.cwd(), 'logo.png'), 'base64')
const logoSrc = `data:image/png;base64,${logoData}`

export default async function Image() {
  return new ImageResponse(
    (
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        <img src={logoSrc} height="100" />
      </div>
    )
  )
}
```

把一个 `ArrayBuffer` 传给 `<img>` 元素的 `src` 属性并不属于 HTML 规范的一部分。`next/og` 使用的渲染引擎支持它，但由于 TypeScript 类型定义遵循规范，你需要使用 `@ts-expect-error` 指令或类似方式来使用这一[特性](https://github.com/vercel/satori/issues/606#issuecomment-2144000453)。

**TypeScript**

```tsx title="app/opengraph-image.tsx" 
import { ImageResponse } from 'next/og'
import { join } from 'node:path'
import { readFile } from 'node:fs/promises'

const logoData = await readFile(join(process.cwd(), 'logo.png'))
const logoSrc = Uint8Array.from(logoData).buffer

export default async function Image() {
  return new ImageResponse(
    (
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        {/* @ts-expect-error Satori accepts ArrayBuffer/typed arrays for <img src> at runtime */}
        <img src={logoSrc} height="100" />
      </div>
    )
  )
}
```

**JavaScript**

```jsx title="app/opengraph-image.js" 
import { ImageResponse } from 'next/og'
import { join } from 'node:path'
import { readFile } from 'node:fs/promises'

const logoData = await readFile(join(process.cwd(), 'logo.png'))
const logoSrc = Uint8Array.from(logoData).buffer

export default async function Image() {
  return new ImageResponse(
    (
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        <img src={logoSrc} height="100" />
      </div>
    )
  )
}
```

## 疑难解答

### 基于文件的图片未被使用

如果页面使用的图片与同目录的 `opengraph-image` 或 `twitter-image` 文件不同：

1. 检查页面渲染出的 `og:image` 或 `twitter:image` meta 标签，找到所选图片的 URL。即使页面的元数据指向别处，基于文件的图片路由仍可提供图片。
2. 检查页面的[元数据导出](#precedence-with-metadata-exports)中是否有 `openGraph.images` 或 `twitter.images`，包括从共享对象复制来的属性。
3. 完全省略对应的 `images` 属性，以使用同目录的文件。

> **Good to know:**
>
> 把 `images` 设置为 `[]`、`null` 或 `undefined` 仍然会覆盖基于文件的图片。对于 Twitter，只有 `[]` 还会同时抑制回退到解析后的 Open Graph 图片。

### 继承的图片消失

当子路由定义了 `openGraph` 或 `twitter` 但没有 `images`，且没有同目录的图片文件时，它可能会丢失继承的图片。关于如何保留继承的字段，请参见[元数据合并](../../functions/generate-metadata.md#merging)。

### 在通配段中使用图片

`opengraph-image` 和 `twitter-image` 文件不能放在[通配段](../dynamic-routes.md#catch-all-segments)（`[...slug]`）或[可选通配段](../dynamic-routes.md#optional-catch-all-segments)（`[[...slug]]`）内。通配段必须是路由的最后一段，因此像 `/blog/[...slug]/opengraph-image` 这样的图片路由永远无法被匹配。Next.js 会针对这些文件报告错误。

请改为从通配段之外的[路由处理器](../route.md)提供该图片，并在 [`generateMetadata`](../../functions/generate-metadata.md) 中引用它：

**TypeScript**

```tsx title="app/og/[...slug]/route.tsx" 
import { ImageResponse } from 'next/og'

export async function GET(
  request: Request,
  { params }: { params: Promise<{ slug: string[] }> }
) {
  const { slug } = await params

  return new ImageResponse(
    <div style={{ fontSize: 64, display: 'flex' }}>{slug.join(' / ')}</div>,
    { width: 1200, height: 630 }
  )
}
```

```tsx title="app/blog/[...slug]/page.tsx" 
import type { Metadata } from 'next'

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string[] }>
}): Promise<Metadata> {
  const { slug } = await params
  const image = `/og/${slug.map(encodeURIComponent).join('/')}`

  return {
    openGraph: { images: [image] },
    twitter: { images: [image] },
  }
}
```

**JavaScript**

```jsx title="app/og/[...slug]/route.js" 
import { ImageResponse } from 'next/og'

export async function GET(request, { params }) {
  const { slug } = await params

  return new ImageResponse(
    <div style={{ fontSize: 64, display: 'flex' }}>{slug.join(' / ')}</div>,
    { width: 1200, height: 630 }
  )
}
```

```jsx title="app/blog/[...slug]/page.js" 
export async function generateMetadata({ params }) {
  const { slug } = await params
  const image = `/og/${slug.map(encodeURIComponent).join('/')}`

  return {
    openGraph: { images: [image] },
    twitter: { images: [image] },
  }
}
```

## 版本历史

| 版本      | 变更                                                  |
| --------- | ----------------------------------------------------- |
| `v16.0.0` | `params` 现在是解析为对象的 Promise                   |
| `v13.3.0` | 引入 `opengraph-image` 和 `twitter-image`。           |
