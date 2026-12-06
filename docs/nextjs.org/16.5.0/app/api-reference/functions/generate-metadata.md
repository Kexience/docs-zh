---
source_url: https://nextjs.org/docs/app/api-reference/functions/generate-metadata
source_hash: sha256:54050e07726b66493fde456071ae99f4ab06fc625980b86f76f5a5c59e9fd3eb
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# generateMetadata

你可以使用 `metadata` 对象或 `generateMetadata` 函数来定义 metadata。

## `metadata` 对象

要定义静态 metadata，从 `layout.js` 或 `page.js` 文件中导出一个 [`Metadata` 对象](#metadata-fields)。

**TypeScript**

```tsx title="layout.tsx | page.tsx" 
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: '...',
  description: '...',
}

export default function Page() {}
```

**JavaScript**

```jsx title="layout.js | page.js" 
export const metadata = {
  title: '...',
  description: '...',
}

export default function Page() {}
```

> 支持选项的完整列表参见 [Metadata 字段](#metadata-fields)。

## `generateMetadata` 函数

动态 metadata 依赖**动态信息**，例如当前路由参数、外部数据或父段中的 `metadata`，可以通过导出一个返回 [`Metadata` 对象](#metadata-fields)的 `generateMetadata` 函数来设置。

解析 `generateMetadata` 是渲染页面的一部分。如果页面可以预渲染且 `generateMetadata` 未引入动态行为，生成的 metadata 会包含在页面的初始 HTML 中。

否则，由 `generateMetadata` 解析出的 metadata [可以在发送初始 UI 之后流式发送](./generate-metadata.md#streaming-metadata)。

**TypeScript**

```tsx title="app/products/[id]/page.tsx" 
import type { Metadata, ResolvingMetadata } from 'next'

type Props = {
  params: Promise<{ id: string }>
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>
}

export async function generateMetadata(
  { params, searchParams }: Props,
  parent: ResolvingMetadata
): Promise<Metadata> {
  // read route params
  const { id } = await params

  // fetch data
  const product = await fetch(`https://.../${id}`).then((res) => res.json())

  // optionally access and extend (rather than replace) parent metadata
  const previousImages = (await parent).openGraph?.images || []

  return {
    title: product.title,
    openGraph: {
      images: ['/some-specific-page-image.jpg', ...previousImages],
    },
  }
}

export default function Page({ params, searchParams }: Props) {}
```

**JavaScript**

```jsx title="app/products/[id]/page.js" 
export async function generateMetadata({ params, searchParams }, parent) {
  // read route params
  const { id } = await params

  // fetch data
  const product = await fetch(`https://.../${id}`).then((res) => res.json())

  // optionally access and extend (rather than replace) parent metadata
  const previousImages = (await parent).openGraph?.images || []

  return {
    title: product.title,
    openGraph: {
      images: ['/some-specific-page-image.jpg', ...previousImages],
    },
  }
}

export default function Page({ params, searchParams }) {}
```

为了让 `params` 和 `searchParams` 获得类型补全，你可以在页面中用 [`PageProps<'/route'>`](../file-conventions/page.md#page-props-helper)、在布局中用 [`LayoutProps<'/route'>`](../file-conventions/layout.md#layout-props-helper) 标注第一个参数的类型。

> **Good to know:**
>
> - metadata 可以添加到 `layout.js` 和 `page.js` 文件中。
> - Next.js 会自动解析 metadata，并为页面创建相关的 `<head>` 标签。
> - `metadata` 对象和 `generateMetadata` 函数导出**仅在服务器组件中受支持**。
> - 不能从同一个路由段同时导出 `metadata` 对象和 `generateMetadata` 函数。
> - `generateMetadata` 内部的 `fetch` 请求在 `generateMetadata`、`generateStaticParams`、布局、页面和服务器组件之间对相同数据会自动[记忆化](../../glossary.md#memoization)。
> - 如果 `fetch` 不可用，可以使用 React 的 [`cache`](https://react.dev/reference/react/cache)。
> - 页面在 `metadata` 或 `generateMetadata` 中显式设置的 `openGraph.images` 或 `twitter.images` 属性会覆盖同一段中或从父段继承的对应[基于文件的图片](../file-conventions/metadata/opengraph-image.md#precedence-with-metadata-exports)。

## 为什么 `generateMetadata` 仅支持服务器组件

`generateMetadata` 和 `metadata` 导出仅支持服务器组件，因为 metadata 必须在页面组件渲染之前在服务器上解析完成。这样 Next.js 才能把 metadata 包含在初始 HTML 响应中。

如果你需要使用客户端组件特性，请让 `page.tsx` 保持为服务器组件，并把客户端组件逻辑移到单独的文件中：

**TypeScript**

```tsx title="app/page.tsx" 
import type { Metadata } from 'next'
import { InteractiveComponent } from './interactive-component'

export const metadata: Metadata = {
  title: 'My Page',
}

export default function Page() {
  return <InteractiveComponent />
}
```

```tsx title="app/interactive-component.tsx" 
'use client'

export function InteractiveComponent() {
  // Client-side interactivity (hooks, event handlers, etc.)
}
```

**JavaScript**

```jsx title="app/page.js" 
import { InteractiveComponent } from './interactive-component'

export const metadata = {
  title: 'My Page',
}

export default function Page() {
  return <InteractiveComponent />
}
```

```jsx title="app/interactive-component.js" 
'use client'

export function InteractiveComponent() {
  // Client-side interactivity (hooks, event handlers, etc.)
}
```

## 参考

### 参数

`generateMetadata` 函数接受以下参数：

- `props` - 包含当前路由参数的对象：
  - `params` - 一个对象，包含从根段到调用 `generateMetadata` 所在段的[动态路由参数](../file-conventions/dynamic-routes.md)对象。示例：

    | 路由                           | URL         | `params`                  |
    | ------------------------------- | ----------- | ------------------------- |
    | `app/shop/[slug]/page.js`       | `/shop/1`   | `{ slug: '1' }`           |
    | `app/shop/[tag]/[item]/page.js` | `/shop/1/2` | `{ tag: '1', item: '2' }` |
    | `app/shop/[...slug]/page.js`    | `/shop/1/2` | `{ slug: ['1', '2'] }`    |

  - `searchParams` - 包含当前 URL 的[查询参数](https://developer.mozilla.org/docs/Learn/Common_questions/What_is_a_URL#parameters)的对象。示例：

    | URL             | `searchParams`       |
    | --------------- | -------------------- |
    | `/shop?a=1`     | `{ a: '1' }`         |
    | `/shop?a=1&b=2` | `{ a: '1', b: '2' }` |
    | `/shop?a=1&a=2` | `{ a: ['1', '2'] }`  |

- `parent` - 一个 promise，解析为从父路由段合并得到的 metadata。

### 返回值

`generateMetadata` 应返回一个包含一个或多个 metadata 字段的 [`Metadata` 对象](#metadata-fields)。

> **Good to know:**
>
> - 如果 metadata 不依赖请求信息，应使用静态的 [`metadata` 对象](#the-metadata-object)来定义，而不是 `generateMetadata`。
> - `fetch` 请求在 `generateMetadata`、`generateStaticParams`、布局、页面和服务器组件之间对相同数据会自动记忆化。如果 `fetch` 不可用，可以使用 React 的 [`cache`](https://react.dev/reference/react/cache)。
> - `searchParams` 仅在 `page.js` 段中可用。
> - Next.js 的 [`redirect()`](./redirect.md) 和 [`notFound()`](./not-found.md) 方法也可以在 `generateMetadata` 内部使用。

## Metadata 字段

静态 `metadata` 对象和 `generateMetadata` 返回的对象都支持相同的字段。所有字段都是可选的，可以按需组合使用。

通过 `viewport` 或 `generateViewport` 配置 [`themeColor`、`colorScheme` 以及视口设置](./generate-viewport.md)。对应的 `metadata` 字段已废弃。

### `title`

`title` 属性用于设置文档的标题。可以定义为简单的[字符串](#string)，也可以是可选的[模板对象](#template)。

#### 字符串

```jsx title="layout.js | page.js"
export const metadata = {
  title: 'Next.js',
}
```

```html title="<head> output"
<title>Next.js</title>
```

#### `default`

`title.default` 可以为未定义 `title` 的子路由段提供**回退标题**。

```tsx title="app/layout.tsx"
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: {
    default: 'Acme',
  },
}
```

```tsx title="app/about/page.tsx"
import type { Metadata } from 'next'

export const metadata: Metadata = {}

// Output: <title>Acme</title>
```

#### `template`

`title.template` 可以为**子**路由段中定义的 `title` 添加前缀或后缀。

**TypeScript**

```tsx title="app/layout.tsx" 
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: {
    template: '%s | Acme',
    default: 'Acme', // a default is required when creating a template
  },
}
```

```tsx title="app/about/page.tsx" 
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'About',
}

// Output: <title>About | Acme</title>
```

**JavaScript**

```jsx title="app/layout.js" 
export const metadata = {
  title: {
    template: '%s | Acme',
    default: 'Acme', // a default is required when creating a template
  },
}
```

```jsx title="app/about/page.js" 
export const metadata = {
  title: 'About',
}

// Output: <title>About | Acme</title>
```

> **Good to know:**
>
> - `title.template` 作用于**子**路由段，而**不**作用于定义它的段。这意味着：
>   - 添加 `title.template` 时，`title.default` 是**必需的**。
>   - 在 `layout.js` 中定义的 `title.template` 不会应用于同一路由段中 `page.js` 里定义的 `title`。
>   - 在 `page.js` 中定义的 `title.template` 没有效果，因为页面始终是终止段（它没有子路由段）。
> - 如果路由未定义 `title` 或 `title.default`，`title.template` **不会生效**。

#### `absolute`

`title.absolute` 可以提供**忽略**父段中设置的 `title.template` 的标题。

**TypeScript**

```tsx title="app/layout.tsx" 
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: {
    template: '%s | Acme',
  },
}
```

```tsx title="app/about/page.tsx" 
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: {
    absolute: 'About',
  },
}

// Output: <title>About</title>
```

**JavaScript**

```jsx title="app/layout.js" 
export const metadata = {
  title: {
    template: '%s | Acme',
  },
}
```

```jsx title="app/about/page.js" 
export const metadata = {
  title: {
    absolute: 'About',
  },
}

// Output: <title>About</title>
```

> **Good to know:**
>
> - `layout.js`
>   - `title`（字符串）和 `title.default` 定义子段的默认标题（针对未定义自己 `title` 的子段）。如果最近的父段存在 `title.template`，它会在此基础上应用。
>   - `title.absolute` 定义子段的默认标题。它会忽略父段的 `title.template`。
>   - `title.template` 为子段定义新的标题模板。
> - `page.js`
>   - 如果页面未定义自己的标题，将使用最近的父级解析出的标题。
>   - `title`（字符串）定义路由标题。如果最近的父段存在 `title.template`，它会在此基础上应用。
>   - `title.absolute` 定义路由标题。它会忽略父段的 `title.template`。
>   - `title.template` 在 `page.js` 中没有效果，因为页面始终是路由的终止段。

### `description`

```jsx title="layout.js | page.js"
export const metadata = {
  description: 'The React Framework for the Web',
}
```

```html title="<head> output"
<meta name="description" content="The React Framework for the Web" />
```

### 其他字段

你还可以使用[文档 metadata](https://html.spec.whatwg.org/multipage/semantics.html#standard-metadata-names)为页面标识应用名称、作者和关键词：

```jsx title="layout.js | page.js"
export const metadata = {
  generator: 'Next.js',
  applicationName: 'Next.js',
  referrer: 'origin-when-cross-origin',
  keywords: ['Next.js', 'React', 'JavaScript'],
  authors: [{ name: 'Seb' }, { name: 'Josh', url: 'https://nextjs.org' }],
  creator: 'Jiachi Liu',
  publisher: 'Sebastian Markbåge',
}
```

```html title="<head> output"
<meta name="application-name" content="Next.js" />
<meta name="author" content="Seb" />
<link rel="author" href="https://nextjs.org" />
<meta name="author" content="Josh" />
<meta name="generator" content="Next.js" />
<meta name="keywords" content="Next.js,React,JavaScript" />
<meta name="referrer" content="origin-when-cross-origin" />
<meta name="creator" content="Jiachi Liu" />
<meta name="publisher" content="Sebastian Markbåge" />
```

| 字段                                                  | 接受的输入                                                                                                   |
| ------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------- |
| `applicationName`、`generator`、`creator`、`publisher` | `string`                                                                                                         |
| `authors`                                              | `{ name?: string, url?: string \| URL }` 或这类对象的数组                                            |
| `keywords`                                             | `string` 或 `string[]`；数组会用逗号连接                                                            |
| `referrer`                                             | 受支持的 [referrer 策略](https://developer.mozilla.org/docs/Web/HTML/Reference/Elements/meta/name/referrer) |

`referrer` 接受 `'no-referrer'`、`'origin'`、`'no-referrer-when-downgrade'`、`'origin-when-cross-origin'`、`'same-origin'`、`'strict-origin'` 或 `'strict-origin-when-cross-origin'`。

### `metadataBase`

`metadataBase` 接受绝对 URL 字符串或 `URL` 实例。它为需要完整限定 URL 的 `metadata` 字段设置基础 URL 前缀。

- `metadataBase` 允许**当前路由段及以下**定义的基于 URL 的 `metadata` 字段使用**相对路径**，而不必使用原本必需的绝对 URL。
- 字段的相对路径会与 `metadataBase` 组合，形成完整限定的 URL。

```jsx title="layout.js | page.js"
export const metadata = {
  metadataBase: new URL('https://acme.com'),
  alternates: {
    canonical: '/',
    languages: {
      'en-US': '/en-US',
      'de-DE': '/de-DE',
    },
  },
  openGraph: {
    images: '/og-image.png',
  },
}
```

```html title="<head> output"
<link rel="canonical" href="https://acme.com" />
<link rel="alternate" hreflang="en-US" href="https://acme.com/en-US" />
<link rel="alternate" hreflang="de-DE" href="https://acme.com/de-DE" />
<meta property="og:image" content="https://acme.com/og-image.png" />
```

> **Good to know:**
>
> - `metadataBase` 通常在根 `app/layout.js` 中设置，以应用于所有路由中基于 URL 的 `metadata` 字段。
> - 当 `generateMetadata` 使用 `'use cache'` 时，其返回值必须可序列化。缓存函数不支持 `URL` 实例，因此 `metadataBase` 这类值应以字符串返回（例如 `url.toString()`）。参见 [`use cache` 的序列化要求](../directives/use-cache.md#serialization)。
> - `metadataBase` 可以包含子域名，例如 `https://app.acme.com`，也可以包含基础路径，例如 `https://acme.com/start/from/here`
> - 如果某个 `metadata` 字段提供了绝对 URL，`metadataBase` 会被忽略。
> - 使用相对 URL 时请显式设置 `metadataBase`。否则社交图片会使用回退的源并可能产生警告；其他 URL 字段可以保持相对。
> - Next.js 会把 `metadataBase`（例如 `https://acme.com/`）与相对字段（例如 `/path`）之间的重复斜杠规范化为单个斜杠（例如 `https://acme.com/path`）

#### URL 组合

URL 组合偏向开发者意图，而不是默认的目录遍历语义。

- `metadataBase` 与 `metadata` 字段之间的末尾斜杠会被规范化。
- `metadata` 字段中的“绝对”路径（通常本应替换整个 URL 路径）会被当作“相对”路径处理（从 `metadataBase` 的末尾开始）。

例如，给定以下 `metadataBase`：

**TypeScript**

```tsx title="app/layout.tsx" 
import type { Metadata } from 'next'

export const metadata: Metadata = {
  metadataBase: new URL('https://acme.com'),
}
```

**JavaScript**

```jsx title="app/layout.js" 
export const metadata = {
  metadataBase: new URL('https://acme.com'),
}
```

任何继承上述 `metadataBase` 并设置自己值的 `metadata` 字段都会按如下方式解析：

| `metadata` 字段                 | 解析后的 URL                     |
| -------------------------------- | -------------------------------- |
| `/`                              | `https://acme.com`               |
| `./`                             | `https://acme.com`               |
| `payments`                       | `https://acme.com/payments`      |
| `/payments`                      | `https://acme.com/payments`      |
| `./payments`                     | `https://acme.com/payments`      |
| `../payments`                    | `https://acme.com/payments`      |
| `https://beta.acme.com/payments` | `https://beta.acme.com/payments` |

### `formatDetection`

`formatDetection` 接受布尔类型的 `telephone`、`date`、`address`、`email` 和 `url` 字段。把字段设为 `false` 会添加对应的 `key=no` 指令；`true` 和省略的字段不添加任何指令。电话检测行为参见 Apple 的[格式检测参考](https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariHTMLRef/Articles/MetaTags.html)。

```jsx title="layout.js | page.js"
export const metadata = {
  formatDetection: {
    email: false,
    address: false,
    telephone: false,
  },
}
```

```html title="<head> output"
<meta name="format-detection" content="telephone=no, address=no, email=no" />
```

### `openGraph`

`openGraph` 为页面配置 [Open Graph metadata](https://ogp.me/)。图片 URL 可以是绝对的，也可以在设置了 [`metadataBase`](#metadatabase) 时使用相对路径。音频和视频请使用绝对 URL。

```jsx title="layout.js | page.js"
export const metadata = {
  openGraph: {
    title: 'Next.js',
    description: 'The React Framework for the Web',
    url: 'https://nextjs.org',
    type: 'website',
    images: [{ url: 'https://nextjs.org/og.png', width: 800, height: 600 }],
  },
}
```

```html title="<head> output"
<meta property="og:title" content="Next.js" />
<meta property="og:description" content="The React Framework for the Web" />
<meta property="og:url" content="https://nextjs.org" />
<meta property="og:type" content="website" />
<meta property="og:image" content="https://nextjs.org/og.png" />
<meta property="og:image:width" content="800" />
<meta property="og:image:height" content="600" />
```

#### Open Graph 字段

所有 Open Graph 类型都接受以下字段。各属性的含义与要求参见 [Open Graph 协议](https://ogp.me/#metadata)。

| 字段                                                     | 接受的输入                                                   |
| --------------------------------------------------------- | ---------------------------------------------------------------- |
| `title`                                                   | `string` 或[标题对象](#title)                             |
| `description`、`siteName`、`locale`、`countryName`        | `string`                                                         |
| `url`                                                     | `string` 或 `URL`                                                |
| `alternateLocale`、`emails`、`phoneNumbers`、`faxNumbers` | `string` 或 `string[]`                                           |
| `determiner`                                              | `'a'`、`'an'`、`'the'`、`'auto'` 或 `''`（省略该标签）        |
| `ttl`                                                     | `number`                                                         |
| `images`、`audio`、`videos`                               | URL 字符串、`URL`、媒体描述符，或这些值的数组 |

#### Open Graph 媒体描述符

媒体描述符接受必需的 `url` 以及可选的[结构化属性](https://ogp.me/#structured)：

| 字段              | 类型                 | 适用范围           |
| ------------------ | -------------------- | -------------------- |
| `url`、`secureUrl` | `string` 或 `URL`    | 图片、音频、视频 |
| `type`             | `string`             | 图片、音频、视频 |
| `width`、`height`  | `string` 或 `number` | 图片、视频        |
| `alt`              | `string`             | 图片               |

相对图片 URL 会通过 [`metadataBase`](#metadatabase) 解析。音频和视频请使用绝对 URL。

#### Open Graph 类型

设置 `type` 可以为某个 [Open Graph 对象类型](https://ogp.me/#types)添加字段。例如：

```jsx title="layout.js | page.js"
export const metadata = {
  openGraph: {
    type: 'article',
    publishedTime: '2026-01-01T00:00:00.000Z',
    authors: ['https://example.com/authors/ada'],
  },
}
```

```html title="<head> output"
<meta property="og:type" content="article" />
<meta property="article:published_time" content="2026-01-01T00:00:00.000Z" />
<meta property="article:author" content="https://example.com/authors/ada" />
```

> **Good to know:**
>
> 使用[基于文件的 Metadata API](../file-conventions/metadata/opengraph-image.md#image-files-jpg-png-gif)从图片文件生成 Open Graph 图片 metadata。

下表列出 Next.js 为每种 `type` 支持的字段。所有类型也都接受[通用 Open Graph 字段](#open-graph-fields)。

| `type`                  | 额外字段                                                               |
| ----------------------- | ------------------------------------------------------------------------------- |
| `'website'`             | 无                                                                            |
| `'article'`             | `publishedTime`、`modifiedTime`、`expirationTime`、`authors`、`section`、`tags` |
| `'book'`                | `isbn`、`releaseDate`、`authors`、`tags`                                        |
| `'profile'`             | `firstName`、`lastName`、`username`、`gender`                                   |
| `'music.song'`          | `duration`、`albums`、`musicians`                                               |
| `'music.album'`         | `songs`、`musicians`、`releaseDate`                                             |
| `'music.playlist'`      | `songs`、`creators`                                                             |
| `'music.radio_station'` | `creators`                                                                      |
| `'video.movie'`         | `actors`、`directors`、`writers`、`duration`、`releaseDate`、`tags`             |
| `'video.episode'`       | `actors`、`directors`、`writers`、`duration`、`releaseDate`、`tags`、`series`   |
| `'video.tv_show'`       | 无                                                                            |
| `'video.other'`         | 无                                                                            |

| 类型专属字段                                              | 接受的输入                                                                                        |
| ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| `publishedTime`、`modifiedTime`、`expirationTime`、`releaseDate` | 日期/时间字符串                                                                                      |
| `isbn`、`section`、`firstName`、`lastName`、`username`、`gender` | `string`                                                                                              |
| `duration`                                                       | `number`                                                                                              |
| `tags`                                                           | `string` 或 `string[]`                                                                                |
| `authors`、`musicians`、`creators`、`directors`、`writers`       | `string`、`URL`，或其中之一的数组                                                                |
| `series`                                                         | `string` 或 `URL`                                                                                     |
| `albums`、`songs`                                                | `string`、`URL`、`{ url: string \| URL, disc?: number, track?: number }`，或这些值的数组 |
| `actors`                                                         | `string`、`URL`、`{ url: string \| URL, role?: string }`，或这些值的数组                 |

Next.js 会把驼峰命名的字段名映射为协议属性，例如 `modifiedTime` 映射为 `article:modified_time`。

### `robots`

`robots` 为页面设置爬虫指令。使用 `googleBot` 可以为 Googlebot 提供单独的指令：

```tsx title="layout.tsx | page.tsx"
import type { Metadata } from 'next'

export const metadata: Metadata = {
  robots: {
    index: true,
    follow: true,
    nocache: false,
    googleBot: {
      index: true,
      follow: true,
      noimageindex: false,
      'max-video-preview': -1,
      'max-image-preview': 'large',
      'max-snippet': -1,
    },
  },
}
```

```html title="<head> output"
<meta name="robots" content="index, follow" />
<meta
  name="googlebot"
  content="index, follow, max-video-preview:-1, max-image-preview:large, max-snippet:-1"
/>
```

#### Robots 字段

`robots` 和 `googleBot` 都接受指令字符串或对象。其对象字段如下。只有 `robots` 对象接受 `googleBot` 字段。

| 字段                                                                                                         | 接受的输入                         |
| ------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| `index`、`follow`                                                                                             | `boolean`                              |
| `noarchive`、`nosnippet`、`noimageindex`、`nocache`、`notranslate`、`indexifembedded`、`nositelinkssearchbox` | `boolean`                              |
| `unavailable_after`                                                                                           | `string`                               |
| `'max-video-preview'`                                                                                         | `number` 或 `string`                   |
| `'max-image-preview'`                                                                                         | `'none'`、`'standard'` 或 `'large'`   |
| `'max-snippet'`                                                                                               | `number`                               |
| `googleBot`                                                                                                   | `string` 或爬虫指令对象 |

对于 `index` 和 `follow`，`false` 会输出 `noindex` 和 `nofollow`。其他布尔字段只在为 `true` 时才输出对应指令。已废弃的对象键 `noindex` 和 `nofollow` 不作为可接受的布尔选项。

各指令的含义及 Googlebot 的支持情况参见 Google 的 [robots meta 标签参考](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)。Next.js 只负责输出所配置的标签；具体遵守哪些指令由各爬虫决定。

### `icons`

`icons` 添加图标链接，按类别分组：

```jsx title="layout.js | page.js"
export const metadata = {
  icons: {
    icon: [
      { url: '/icon.png' },
      { url: '/icon-dark.png', media: '(prefers-color-scheme: dark)' },
    ],
    shortcut: '/shortcut-icon.png',
    apple: '/apple-icon.png',
    other: { rel: 'mask-icon', url: '/mask-icon.svg', color: '#000000' },
  },
}
```

```html title="<head> output"
<link rel="shortcut icon" href="/shortcut-icon.png" />
<link rel="icon" href="/icon.png" />
<link rel="icon" href="/icon-dark.png" media="(prefers-color-scheme: dark)" />
<link rel="apple-touch-icon" href="/apple-icon.png" />
<link rel="mask-icon" href="/mask-icon.svg" color="#000000" />
```

> **Good to know:**
>
> 使用[基于文件的 Metadata API](../file-conventions/metadata/app-icons.md#image-files-ico-jpg-png)从图片文件生成图标 metadata。

#### 图标类别与描述符

`icons` 接受 URL 字符串、`URL` 实例、URL/描述符数组，或类别对象。每个类别接受单个条目或数组；`other` 只接受描述符。

| 类别   | 默认 `rel`      |
| ---------- | ------------------ |
| `icon`     | `icon`             |
| `shortcut` | `shortcut icon`    |
| `apple`    | `apple-touch-icon` |
| `other`    | `icon`             |

描述符中只有 `url` 是必需的。显式设置的 `rel` 会覆盖类别默认值。各属性的含义参见 [`<link>` 参考](https://developer.mozilla.org/docs/Web/HTML/Reference/Elements/link#attributes)。

| 描述符字段                         | 类型                           |
| ---------------------------------------- | ------------------------------ |
| `url`                                    | `string` 或 `URL`              |
| `type`、`sizes`、`color`、`rel`、`media` | `string`                       |
| `fetchPriority`                          | `'high'`、`'low'` 或 `'auto'` |

### `themeColor`

> **已废弃：**
>
> `metadata` 中的 `themeColor` 选项自 Next.js 14 起已废弃。请改用 [`viewport` 配置](./generate-viewport.md)。

### `colorScheme`

> **已废弃：**
>
> `metadata` 中的 `colorScheme` 选项自 Next.js 14 起已废弃。请改用 [`viewport` 配置](./generate-viewport.md)。

### `manifest`

`manifest` 链接到 [Web 应用清单](https://developer.mozilla.org/docs/Web/Manifest)。它接受 URL 字符串或 `URL` 实例。

```jsx title="layout.js | page.js"
export const metadata = {
  manifest: 'https://nextjs.org/manifest.json',
}
```

```html title="<head> output"
<link rel="manifest" href="https://nextjs.org/manifest.json" />
```

### `twitter`

`twitter` 配置 Twitter Card metadata。图片 URL 可以是绝对的，也可以在设置了 [`metadataBase`](#metadatabase) 时使用相对路径。

设置 `card` 以选择卡片类型。例如，使用 `'summary_large_image'` 来显示带大图的卡片：

```jsx title="layout.js | page.js"
export const metadata = {
  twitter: {
    card: 'summary_large_image',
    title: 'Next.js',
    description: 'The React Framework for the Web',
    siteId: '1467726470533754880',
    creator: '@nextjs',
    creatorId: '1467726470533754880',
    images: ['https://nextjs.org/og.png'],
  },
}
```

```html title="<head> output"
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:site:id" content="1467726470533754880" />
<meta name="twitter:creator" content="@nextjs" />
<meta name="twitter:creator:id" content="1467726470533754880" />
<meta name="twitter:title" content="Next.js" />
<meta name="twitter:description" content="The React Framework for the Web" />
<meta name="twitter:image" content="https://nextjs.org/og.png" />
```


#### Twitter 字段

所有卡片类型都接受以下字段：

| 字段                                                   | 接受的输入                                                                                 |
| ------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| `card`                                                  | `'summary'`、`'summary_large_image'`、`'player'` 或 `'app'`                                   |
| `site`、`siteId`、`creator`、`creatorId`、`description` | `string`                                                                                       |
| `title`                                                 | `string` 或[标题对象](#title)                                                           |
| `images`                                                | URL 字符串、`URL`、[图片描述符](#twitter-image-descriptors)，或这些值的数组 |

如果省略 `card`，当所提供的 `images` 解析为非空列表时解析器使用 `'summary_large_image'`，否则使用 `'summary'`。需要特定卡片类型时请显式设置 `card`。

配置了 `openGraph` 时，其中的标题、描述和图片可以填补缺失的 Twitter 字段。配置了 `openGraph` 或 `twitter` 对象时，缺失的社交标题和描述也可以继承文档的 `title` 和 `description`。

#### 播放器卡片

对于 `card: 'player'`，请在 `players` 中提供媒体播放器 URL、流 URL 和尺寸。多个播放器请使用这类对象的数组：

**TypeScript**

```tsx title="app/layout.tsx | app/page.tsx" 
import type { Metadata } from 'next'

export const metadata: Metadata = {
  twitter: {
    card: 'player',
    players: {
      playerUrl: 'https://example.com/player',
      streamUrl: 'https://example.com/video.mp4',
      width: 1280,
      height: 720,
    },
  },
}
```

**JavaScript**

```jsx title="app/layout.jsx | app/page.jsx" 
export const metadata = {
  twitter: {
    card: 'player',
    players: {
      playerUrl: 'https://example.com/player',
      streamUrl: 'https://example.com/video.mp4',
      width: 1280,
      height: 720,
    },
  },
}
```

四个播放器字段都是必需的。`playerUrl` 和 `streamUrl` 接受绝对 URL 字符串或 `URL` 实例；`width` 和 `height` 是数字。

#### 应用卡片

对于 `card: 'app'`，请提供 `app` 对象。`id` 和 `url` 映射接受可选的 `iphone`、`ipad` 和 `googleplay` 键：

```jsx title="layout.js | page.js"
export const metadata = {
  twitter: {
    card: 'app',
    app: {
      name: 'Example App',
      id: {
        iphone: '123456789',
        ipad: '123456789',
        googleplay: 'com.example.app',
      },
      url: { iphone: 'https://example.com/app' },
    },
  },
}
```

| 字段  | 接受的输入                                                                           |
| ------ | ---------------------------------------------------------------------------------------- |
| `id`   | 必需的映射。iPhone/iPad ID 接受字符串或数字；Google Play ID 只接受字符串。 |
| `url`  | 可选的映射，值为绝对 URL 字符串或 `URL` 实例                                  |
| `name` | 可选的 `string`，所有平台共用                                               |

#### Twitter 图片描述符

Twitter 图片描述符使用与 [Open Graph 图片描述符](#open-graph-media-descriptors)相同的字段：必需的 `url`，以及可选的 `alt`、`secureUrl`、`type`、`width` 和 `height`。

### `viewport`

> **已废弃：**
>
> `metadata` 中的 `viewport` 选项自 Next.js 14 起已废弃。请改用 [`viewport` 配置](./generate-viewport.md)。

### `verification`

`verification` 支持 `google`、`yahoo`、`yandex` 和 `me`。每一项接受字符串、数字，或字符串/数字数组。使用 `other` 可以把额外的 meta 名称映射到相同形式的值。

```jsx title="layout.js | page.js"
export const metadata = {
  verification: {
    google: 'google',
    yandex: 'yandex',
    yahoo: 'yahoo',
    me: ['my-email', 'my-link'],
    other: {
      'custom-verification': 'custom-token',
    },
  },
}
```

```html title="<head> output"
<meta name="google-site-verification" content="google" />
<meta name="y_key" content="yahoo" />
<meta name="yandex-verification" content="yandex" />
<meta name="me" content="my-email" />
<meta name="me" content="my-link" />
<meta name="custom-verification" content="custom-token" />
```

### `appleWebApp`

`appleWebApp` 配置 Web 应用 metadata，例如标题、启动图和状态栏样式。各平台的具体行为参见 Apple 的 [Safari metadata 参考](https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariHTMLRef/Articles/MetaTags.html)：

```jsx title="layout.js | page.js"
export const metadata = {
  appleWebApp: {
    title: 'Apple Web App',
    statusBarStyle: 'black-translucent',
    startupImage: [
      '/assets/startup/apple-touch-startup-image-768x1004.png',
      {
        url: '/assets/startup/apple-touch-startup-image-1536x2008.png',
        media: '(device-width: 768px) and (device-height: 1024px)',
      },
    ],
  },
}
```

`appleWebApp` 接受 `true`、`false` 或对象。`true` 启用 Web 应用能力；`false` 会省略 Apple Web 应用 metadata。对象字段如下：

| 字段            | 类型                                                                 | 默认值                           |
| ---------------- | -------------------------------------------------------------------- | --------------------------------- |
| `capable`        | `boolean`                                                            | 提供对象时为 `true` |
| `title`          | `string`                                                             | 无                              |
| `startupImage`   | URL 字符串、`{ url: string, media?: string }`，或其中之一的数组 | 无                              |
| `statusBarStyle` | `'default'`、`'black'` 或 `'black-translucent'`                     | `'default'`                       |

### `itunes`

使用 `itunes` 配置 `apple-itunes-app` [智能应用横幅](https://developer.apple.com/documentation/webkit/promoting-apps-with-smart-app-banners)：

```jsx title="layout.js | page.js"
export const metadata = {
  itunes: {
    appId: 'myAppStoreID',
    appArgument: 'myAppArgument',
  },
}
```

```html title="<head> output"
<meta
  name="apple-itunes-app"
  content="app-id=myAppStoreID, app-argument=myAppArgument"
/>
```

`appId` 是必需的字符串。可选的 `appArgument` 字符串会使用 [`metadataBase`](#metadatabase) 和当前路由解析。

### `alternates`

`alternates` 添加指向页面规范 URL 及其他版本的链接，例如翻译版本和 RSS 订阅：

```jsx title="layout.js | page.js"
export const metadata = {
  alternates: {
    canonical: { url: 'https://nextjs.org', title: 'Next.js' },
    languages: {
      'en-US': 'https://nextjs.org/en-US',
      'de-DE': 'https://nextjs.org/de-DE',
      'x-default': 'https://nextjs.org',
    },
    media: {
      'only screen and (max-width: 600px)': 'https://nextjs.org/mobile',
    },
    types: {
      'application/rss+xml': [
        { url: 'https://nextjs.org/rss', title: 'RSS feed' },
      ],
    },
  },
}
```

```html title="<head> output"
<link rel="canonical" href="https://nextjs.org" title="Next.js" />
<link rel="alternate" hreflang="en-US" href="https://nextjs.org/en-US" />
<link rel="alternate" hreflang="de-DE" href="https://nextjs.org/de-DE" />
<link rel="alternate" hreflang="x-default" href="https://nextjs.org" />
<link
  rel="alternate"
  media="only screen and (max-width: 600px)"
  href="https://nextjs.org/mobile"
/>
<link
  rel="alternate"
  type="application/rss+xml"
  href="https://nextjs.org/rss"
  title="RSS feed"
/>
```

| 字段       | 接受的输入                                                                              |
| ----------- | ------------------------------------------------------------------------------------------- |
| `canonical` | URL 字符串、`URL`，或 `{ url: string \| URL, title?: string }`                              |
| `languages` | 语言代码（包括 `'x-default'`）到 URL 字符串、`URL` 或描述符数组的映射 |
| `media`     | 媒体查询到 URL 字符串、`URL` 或描述符数组的映射                            |
| `types`     | 内容类型到 URL 字符串、`URL` 或描述符数组的映射                            |

映射中的描述符使用 `{ url: string | URL, title?: string }`。可选的描述符 `title` 会为链接添加 `title` 属性。为同一个映射键提供多个链接时请使用数组。

### `appLinks`

`appLinks` 描述页面对应的原生应用目标。配置应用支持的平台：

```jsx title="layout.js | page.js"
export const metadata = {
  appLinks: {
    ios: {
      url: 'https://nextjs.org/ios',
      app_store_id: 'app_store_id',
    },
    android: {
      package: 'com.example.android/package',
      app_name: 'app_name_android',
    },
    web: {
      url: 'https://nextjs.org/web',
      should_fallback: true,
    },
  },
}
```

```html title="<head> output"
<meta property="al:ios:url" content="https://nextjs.org/ios" />
<meta property="al:ios:app_store_id" content="app_store_id" />
<meta property="al:android:package" content="com.example.android/package" />
<meta property="al:android:app_name" content="app_name_android" />
<meta property="al:web:url" content="https://nextjs.org/web" />
<meta property="al:web:should_fallback" content="true" />
```

每个平台接受一个描述符或描述符数组。描述符字段如下：

| 平台                                        | 必需字段           | 可选字段                                                      |
| ----------------------------------------------- | ------------------------- | -------------------------------------------------------------------- |
| `ios`、`iphone`、`ipad`                         | `url`（`string` 或 `URL`） | `app_store_id`（`string` 或 `number`）、`app_name`（`string`）         |
| `android`                                       | `package`（`string`）      | `url`（`string` 或 `URL`）、`class`（`string`）、`app_name`（`string`） |
| `windows_phone`、`windows`、`windows_universal` | `url`（`string` 或 `URL`） | `app_id`（`string`）、`app_name`（`string`）                           |
| `web`                                           | `url`（`string` 或 `URL`） | `should_fallback`（`boolean`）                                        |

每个字段会输出 `al:<platform>:<field>`，例如 `al:iphone:app_name` 或 `al:windows:app_id`。

### `archives`

`archives` 链接到具有历史价值的记录、文档或其他资料的集合（[来源](https://www.w3.org/TR/2011/WD-html5-20110113/links.html#rel-archives)）。它接受字符串或字符串数组。

```jsx title="layout.js | page.js"
export const metadata = {
  archives: ['https://nextjs.org/13'],
}
```

```html title="<head> output"
<link rel="archives" href="https://nextjs.org/13" />
```

### `assets`

`assets` 接受字符串或字符串数组。

```jsx title="layout.js | page.js"
export const metadata = {
  assets: ['https://nextjs.org/assets'],
}
```

```html title="<head> output"
<link rel="assets" href="https://nextjs.org/assets" />
```

### `bookmarks`

`bookmarks` 接受字符串或字符串数组。

```jsx title="layout.js | page.js"
export const metadata = {
  bookmarks: ['https://nextjs.org/13'],
}
```

```html title="<head> output"
<link rel="bookmarks" href="https://nextjs.org/13" />
```

### `pagination`

`pagination` 链接到序列中的上一页和下一页。它的 `previous` 和 `next` 字段各接受字符串或 `URL`，并输出 `rel="prev"` 和 `rel="next"` 链接。

```jsx title="layout.js | page.js"
export const metadata = {
  pagination: {
    previous: 'https://nextjs.org/blog?page=1',
    next: 'https://nextjs.org/blog?page=3',
  },
}
```

```html title="<head> output"
<link rel="prev" href="https://nextjs.org/blog?page=1" />
<link rel="next" href="https://nextjs.org/blog?page=3" />
```

### `abstract`

`abstract` 接受字符串并输出 `<meta name="abstract" content="..." />`。建议优先使用 [`description`](#description)，它会取代该字段。

### `classification`

`classification` 接受字符串并输出 `<meta name="classification" content="..." />`。

### `category`

`category` 接受字符串并输出 `category` meta 标签。

```jsx title="layout.js | page.js"
export const metadata = {
  category: 'technology',
}
```

```html title="<head> output"
<meta name="category" content="technology" />
```

### `facebook`

`facebook.appId` 接受字符串；`facebook.admins` 接受字符串或字符串数组。同时提供 `appId` 和 `admins` 数组会输出两组标签。平台要求参见 [Facebook 参考](https://developers.facebook.com/docs/plugins/comments/#moderation-setup-instructions)。

```jsx title="layout.js | page.js"
export const metadata = {
  facebook: {
    appId: '12345678',
    admins: ['12345678', '87654321'],
  },
}
```

```html title="<head> output"
<meta property="fb:app_id" content="12345678" />
<meta property="fb:admins" content="12345678" />
<meta property="fb:admins" content="87654321" />
```

### `pinterest`

使用 `pinterest.richPin` 启用或禁用 [Pinterest Rich Pins](https://developers.pinterest.com/docs/web-features/rich-pins-overview/)。它接受布尔值或字符串，并输出 `pinterest-rich-pin` meta 标签。

```jsx title="layout.js | page.js"
export const metadata = {
  pinterest: {
    richPin: true,
  },
}
```

```html title="<head> output"
<meta property="pinterest-rich-pin" content="true" />
```

### `other`

使用 `other` 添加自定义命名的 meta 标签。值可以是字符串、数字，或其中之一的数组。数组会输出多个同名标签：

```jsx title="layout.js | page.js"
export const metadata = {
  other: {
    custom: ['meta1', 'meta2'],
  },
}
```

```html title="<head> output"
<meta name="custom" content="meta1" /> <meta name="custom" content="meta2" />
```

## 类型

你可以使用 `Metadata` 类型为 metadata 添加类型安全。如果你在 IDE 中使用了[内置 TypeScript 插件](../config/typescript.md)，就不需要手动添加类型，但如果需要，你仍然可以显式添加。

### `metadata` 对象

```tsx title="layout.tsx | page.tsx"
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'Next.js',
}
```

### `generateMetadata` 函数

#### 普通函数

```tsx title="layout.tsx | page.tsx"
import type { Metadata } from 'next'

export function generateMetadata(): Metadata {
  return {
    title: 'Next.js',
  }
}
```

#### 异步函数

```tsx title="layout.tsx | page.tsx"
import type { Metadata } from 'next'

export async function generateMetadata(): Promise<Metadata> {
  return {
    title: 'Next.js',
  }
}
```

#### 使用段 props

```tsx title="layout.tsx | page.tsx"
import type { Metadata } from 'next'

type Props = {
  params: Promise<{ id: string }>
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>
}

export function generateMetadata({ params, searchParams }: Props): Metadata {
  return {
    title: 'Next.js',
  }
}

export default function Page({ params, searchParams }: Props) {}
```

#### 使用父级 metadata

```tsx title="layout.tsx | page.tsx"
import type { Metadata, ResolvingMetadata } from 'next'

export async function generateMetadata(
  { params, searchParams }: Props,
  parent: ResolvingMetadata
): Promise<Metadata> {
  return {
    title: 'Next.js',
  }
}
```

#### JavaScript 项目

对于 JavaScript 项目，你可以使用 JSDoc 添加类型安全。

```js title="layout.js | page.js"
/** @type {import("next").Metadata} */
export const metadata = {
  title: 'Next.js',
}
```

## 不支持的 Metadata

旧式的顶层键 `apple-touch-fullscreen` 和 `apple-touch-icon-precomposed` 已废弃，不接受值。请分别使用 `appleWebApp` 和 `icons.apple`。图标描述符的 `rel` 是一个独立的链接属性。

以下 metadata 类型目前没有内置支持。不过，它们仍然可以在布局或页面本身中渲染。

| Metadata                      | 建议                                                                                                                                                                                                                               |
| ----------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `<meta http-equiv="...">`     | 通过 [`redirect()`](./redirect.md)、[代理](../file-conventions/proxy.md#nextresponse)、[安全响应头](../config/next-config-js/headers.md)使用合适的 HTTP 响应头 |
| `<base>`                      | 在布局或页面本身中渲染该标签。                                                                                                                                                                                                 |
| `<noscript>`                  | 在布局或页面本身中渲染该标签。                                                                                                                                                                                                 |
| `<style>`                     | 进一步了解 [Next.js 中的样式](../../getting-started/css.md)。                                                                                                                                                                        |
| `<script>`                    | 进一步了解[使用脚本](../../guides/scripts.md)。                                                                                                                                                                                  |
| `<link rel="stylesheet" />`   | 在布局或页面本身中直接 `import` 样式表。                                                                                                                                                                                  |
| `<link rel="preload" />`      | 使用 [ReactDOM preload 方法](#link-relpreload)                                                                                                                                                                                              |
| `<link rel="preconnect" />`   | 使用 [ReactDOM preconnect 方法](#link-relpreconnect)                                                                                                                                                                                        |
| `<link rel="dns-prefetch" />` | 使用 [ReactDOM prefetchDNS 方法](#link-reldns-prefetch)                                                                                                                                                                                     |

## 资源提示

`<link>` 元素有多个 `rel` 关键字，可以用来提示浏览器某个外部资源可能很快会被需要。浏览器会根据关键字利用这些信息应用预加载优化。

虽然 Metadata API 不直接支持这些提示，但你可以使用新的 [`ReactDOM` 方法](https://github.com/facebook/react/pull/26237)把它们安全地插入文档的 `<head>` 中。

**TypeScript**

```tsx title="app/preload-resources.tsx" 
'use client'

import ReactDOM from 'react-dom'

export function PreloadResources() {
  ReactDOM.preload('...', { as: '...' })
  ReactDOM.preconnect('...', { crossOrigin: '...' })
  ReactDOM.prefetchDNS('...')

  return '...'
}
```

**JavaScript**

```jsx title="app/preload-resources.js" 
'use client'

import ReactDOM from 'react-dom'

export function PreloadResources() {
  ReactDOM.preload('...', { as: '...' })
  ReactDOM.preconnect('...', { crossOrigin: '...' })
  ReactDOM.prefetchDNS('...')

  return '...'
}
```

### `<link rel="preload">`

在页面渲染（浏览器）生命周期的早期开始加载资源。[MDN 文档](https://developer.mozilla.org/docs/Web/HTML/Attributes/rel/preload)。

```tsx
ReactDOM.preload(href: string, options: { as: string })
```

```html title="<head> output"
<link rel="preload" href="..." as="..." />
```

### `<link rel="preconnect">`

提前与某个源建立连接。[MDN 文档](https://developer.mozilla.org/docs/Web/HTML/Attributes/rel/preconnect)。

```tsx
ReactDOM.preconnect(href: string, options?: { crossOrigin?: string })
```

```html title="<head> output"
<link rel="preconnect" href="..." crossorigin />
```

### `<link rel="dns-prefetch">`

在请求资源之前尝试解析域名。[MDN 文档](https://developer.mozilla.org/docs/Web/HTML/Attributes/rel/dns-prefetch)。

```tsx
ReactDOM.prefetchDNS(href: string)
```

```html title="<head> output"
<link rel="dns-prefetch" href="..." />
```

> **Good to know:**
>
> - 这些方法目前仅支持在客户端组件中使用，而客户端组件在初始页面加载时仍会在服务端渲染。
> - `next/font`、`next/image` 和 `next/script` 等 Next.js 内置功能会自动处理相关的资源提示。

## 行为

### 默认字段

即使路由未定义 metadata，也会始终添加两个默认 `meta` 标签：

- [meta charset 标签](https://developer.mozilla.org/docs/Web/HTML/Element/meta#attr-charset)设置网站字符编码。
- [meta viewport 标签](https://developer.mozilla.org/docs/Web/HTML/Viewport_meta_tag)设置网站视口宽度与缩放，以适应不同设备。

```html
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
```

> **Good to know:**
>
> 你可以使用 [`viewport` 对象或 `generateViewport` 函数](./generate-viewport.md)自定义默认的 viewport meta 标签。

### 流式 metadata

流式 metadata 让 Next.js 无需等待 `generateMetadata` 完成就能渲染并把初始 UI 发送给浏览器。

当 `generateMetadata` 解析完成时，生成的 metadata 标签会被追加到 `<body>` 标签中。我们已经验证，会执行 JavaScript 并检查完整 DOM 的爬虫（例如 `Googlebot`）能够正确解析 metadata。

对于无法执行 JavaScript 的 **HTML 受限爬虫**（例如 `facebookexternalhit`），Next.js 会在开始响应之前等待 `generateMetadata`。生成的 metadata 会出现在 `<head>` 标签中。`generateMetadata` 解析完成后，Next.js 就可以开始响应并流式发送页面其余内容。

Next.js 会通过查看 User Agent 请求头自动识别 **HTML 受限爬虫**。你可以在 Next.js 配置文件中使用 [`htmlLimitedBots`](../config/next-config-js/htmlLimitedBots.md) 选项覆盖默认的 [User Agent 列表](https://github.com/vercel/next.js/blob/canary/packages/next/src/shared/lib/router/utils/html-bots.ts)。

要完全禁用流式 metadata：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const config: NextConfig = {
  htmlLimitedBots: /.*/,
}

export default config
```

**JavaScript**

```js title="next.config.js" 
module.exports = {
  htmlLimitedBots: /.*/,
}
```

流式 metadata 通过缩短 [TTFB](https://developer.mozilla.org/docs/Glossary/Time_to_first_byte) 提升感知性能，并有助于降低 [LCP](https://developer.mozilla.org/docs/Glossary/Largest_contentful_paint) 时间。

覆盖 `htmlLimitedBots` 可能导致响应时间变长。流式 metadata 是高级特性，大多数情况下默认值已经足够。

### 使用 Cache Components 时

启用 [Cache Components](../../getting-started/caching.md) 后，`generateMetadata` 遵循与其他组件相同的规则。如果 metadata 访问运行时数据（`cookies()`、`headers()`、`params`、`searchParams`）或执行未缓存的数据获取，它就会被推迟到请求时。

Next.js 如何处理这一点取决于页面的其余部分：

- **如果其他部分也被推迟到请求时**：预渲染会生成静态外壳，metadata 与其他被推迟的内容一起流式发送。
- **如果页面或布局本身可以完全预渲染**：Next.js 要求做出明确选择：尽量缓存数据，或表明这种延迟渲染是有意为之。

页面其余部分完全可预渲染却在运行时流式发送 metadata 并不常见。为了确保这一行为是有意为之，Next.js 会抛出错误，指出需要处理的是哪个页面或布局。

要解决这个问题，你有两个选项。如果 metadata 依赖外部数据而不依赖运行时数据，请使用 `use cache`：

```tsx highlight={2} title="app/page.tsx"
export async function generateMetadata() {
  'use cache'
  const { title, description } = await db.query('site-metadata')
  return { title, description }
}
```

如果 metadata 确实需要运行时数据，请在页面中添加一个动态标记组件：

```tsx highlight={11-14,19,31} title="app/page.tsx"
import { Suspense } from 'react'
import { cookies } from 'next/headers'
import { connection } from 'next/server'

export async function generateMetadata() {
  const token = (await cookies()).get('token')?.value
  // ... use token to fetch personalized metadata
  return { title: 'Personalized Title' }
}

const Connection = async () => {
  await connection()
  return null
}

async function DynamicMarker() {
  return (
    <Suspense fallback={null}>
      <Connection />
    </Suspense>
  )
}

export default function Page() {
  // DO NOT place await connection() here
  // doing so prevents the article tag content from
  // being included in the static shell
  return (
    <>
      <article>Static content</article>
      <DynamicMarker />
    </>
  )
}
```

`DynamicMarker` 组件不渲染任何内容，只是告诉 Next.js 该页面包含有意为之的动态内容。它的[空回退](../../guides/streaming.md#choosing-a-fallback)让静态内容可以正常预渲染，而不为这个标记添加加载 UI。

完整的修复选项与权衡参见 [Next.js 在 `generateMetadata()` 中遇到运行时数据](https://nextjs.org/docs/messages/blocking-prerender-metadata-runtime)和 [Next.js 在 `generateMetadata()` 中遇到未缓存数据](https://nextjs.org/docs/messages/blocking-prerender-metadata-dynamic)。

### 顺序

metadata 按顺序求值，从根段开始，一直到最接近最终 `page.js` 段的那个段。例如：

1. `app/layout.tsx`（根布局）
2. `app/blog/layout.tsx`（嵌套博客布局）
3. `app/blog/[slug]/page.tsx`（博客页面）

### 合并

按照[求值顺序](#ordering)，同一路由中多个段导出的 Metadata 对象会**浅层**合并，形成该路由的最终 metadata 输出。重复的键会根据顺序被**替换**。

这意味着在较早的段中定义的、带有嵌套字段的 metadata（例如 [`openGraph`](./generate-metadata.md#opengraph) 和 [`robots`](./generate-metadata.md#robots)）会被最后一个定义它们的段**覆盖**。

`other` 字段是例外：它的自定义标签名会跨段合并。当两个段提供相同的自定义标签名时，后一个段的值会替换前一个段中该名称的值。

#### 覆盖字段

```jsx title="app/layout.js"
export const metadata = {
  title: 'Acme',
  openGraph: {
    title: 'Acme',
    description: 'Acme is a...',
  },
}
```

```jsx title="app/blog/page.js"
export const metadata = {
  title: 'Blog',
  openGraph: {
    title: 'Blog',
  },
}

// Output:
// <title>Blog</title>
// <meta property="og:title" content="Blog" />
```

在上面的示例中：

- `app/layout.js` 中的 `title` 被 `app/blog/page.js` 中的 `title` **替换**。
- `app/layout.js` 中的所有 `openGraph` 字段在 `app/blog/page.js` 中都被**替换**，因为 `app/blog/page.js` 设置了 `openGraph` metadata。注意 `openGraph.description` 已不存在。

如果你想在段之间共享部分嵌套字段，同时覆盖其他字段，可以把它们提取到单独的变量中：

```jsx title="app/shared-metadata.js"
export const openGraphImage = { images: ['http://...'] }
```

```jsx title="app/page.js"
import { openGraphImage } from './shared-metadata'

export const metadata = {
  openGraph: {
    ...openGraphImage,
    title: 'Home',
  },
}
```

```jsx title="app/about/page.js"
import { openGraphImage } from '../shared-metadata'

export const metadata = {
  openGraph: {
    ...openGraphImage,
    title: 'About',
  },
}
```

在上面的示例中，OG 图片在 `app/layout.js` 和 `app/about/page.js` 之间共享，而标题各不相同。

#### 继承字段

```jsx title="app/layout.js"
export const metadata = {
  title: 'Acme',
  openGraph: {
    title: 'Acme',
    description: 'Acme is a...',
  },
}
```

```jsx title="app/about/page.js"
export const metadata = {
  title: 'About',
}

// Output:
// <title>About</title>
// <meta property="og:title" content="Acme" />
// <meta property="og:description" content="Acme is a..." />
```

**说明**

- `app/layout.js` 中的 `title` 被 `app/about/page.js` 中的 `title` **替换**。
- `app/layout.js` 中的所有 `openGraph` 字段在 `app/about/page.js` 中被**继承**，因为 `app/about/page.js` 没有设置 `openGraph` metadata。

## 版本历史

| 版本   | 变更                                                                                                                                                 |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `v15.2.0` | 为 `generateMetadata` 引入流式支持。                                                                                                     |
| `v14.0.0` | `viewport`、`themeColor` 和 `colorScheme` 已废弃，改用 [`viewport` 配置](./generate-viewport.md)。 |
| `v13.2.0` | 引入 `metadata` 和 `generateMetadata`。                                                                                                           |

## 下一步

查看所有 Metadata API 选项。

- [Metadata 文件](../file-conventions/metadata.md)：metadata 文件约定的 API 文档。
- [generateViewport](./generate-viewport.md)：generateViewport 函数的 API 参考。
- [缓存](../../getting-started/caching.md)：了解如何在 Next.js 中缓存数据和 UI
- [cacheComponents](../config/next-config-js/cacheComponents.md)：了解如何在 Next.js 中启用 cacheComponents 标志。
