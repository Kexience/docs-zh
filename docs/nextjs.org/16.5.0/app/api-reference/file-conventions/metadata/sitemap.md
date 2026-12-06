---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/metadata/sitemap
source_hash: sha256:053fd55226d70ca9f5ea5a2e5479ef0cea5e48d21c270b1969d620c570531606
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# sitemap.xml

`sitemap.(xml|js|ts)` 是一个特殊文件，符合 [Sitemaps XML 格式](https://www.sitemaps.org/protocol.html)，可帮助搜索引擎爬虫更高效地索引你的站点。

### Sitemap 文件（.xml）

对于较小的应用，你可以创建 `sitemap.xml` 文件并将其放在 `app` 目录的根目录。

```xml title="app/sitemap.xml"
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://acme.com</loc>
    <lastmod>2023-04-06T15:02:24.021Z</lastmod>
    <changefreq>yearly</changefreq>
    <priority>1</priority>
  </url>
  <url>
    <loc>https://acme.com/about</loc>
    <lastmod>2023-04-06T15:02:24.021Z</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://acme.com/blog</loc>
    <lastmod>2023-04-06T15:02:24.021Z</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.5</priority>
  </url>
</urlset>
```

### 使用代码生成 sitemap（.js、.ts）

你可以使用 `sitemap.(js|ts)` 文件约定，通过导出一个返回 URL 数组的默认函数，以编程方式**生成** sitemap。如果使用 TypeScript，可以使用 [`Sitemap`](#returns) 类型。

> **Good to know:**
>
> `sitemap.js` 是一种特殊路由处理器，默认会被缓存，除非它使用了[请求时 API](../../../glossary.md#request-time-apis) 或[动态配置](../../../guides/caching-without-cache-components.md#dynamic)选项。

**TypeScript**

```ts title="app/sitemap.ts" 
import type { MetadataRoute } from 'next'

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    {
      url: 'https://acme.com',
      lastModified: new Date(),
      changeFrequency: 'yearly',
      priority: 1,
    },
    {
      url: 'https://acme.com/about',
      lastModified: new Date(),
      changeFrequency: 'monthly',
      priority: 0.8,
    },
    {
      url: 'https://acme.com/blog',
      lastModified: new Date(),
      changeFrequency: 'weekly',
      priority: 0.5,
    },
  ]
}
```

**JavaScript**

```js title="app/sitemap.js" 
export default function sitemap() {
  return [
    {
      url: 'https://acme.com',
      lastModified: new Date(),
      changeFrequency: 'yearly',
      priority: 1,
    },
    {
      url: 'https://acme.com/about',
      lastModified: new Date(),
      changeFrequency: 'monthly',
      priority: 0.8,
    },
    {
      url: 'https://acme.com/blog',
      lastModified: new Date(),
      changeFrequency: 'weekly',
      priority: 0.5,
    },
  ]
}
```

输出：

```xml title="acme.com/sitemap.xml"
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://acme.com</loc>
    <lastmod>2023-04-06T15:02:24.021Z</lastmod>
    <changefreq>yearly</changefreq>
    <priority>1</priority>
  </url>
  <url>
    <loc>https://acme.com/about</loc>
    <lastmod>2023-04-06T15:02:24.021Z</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://acme.com/blog</loc>
    <lastmod>2023-04-06T15:02:24.021Z</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.5</priority>
  </url>
</urlset>
```

### 使用 Cache Components 进行预渲染

启用 [Cache Components](../../config/next-config-js/cacheComponents.md) 后，用 `new Date()` 设置 `lastModified` 的 sitemap 会在每次请求时生成，而不是在构建时预渲染。要预渲染 sitemap，请把函数改为 `async`，添加 [`use cache`](../../directives/use-cache.md) 指令，并用 [`cacheLife`](../../functions/cacheLife.md) 设置 sitemap 的重新生成频率：

**TypeScript**

```ts highlight={2,4-6} title="app/sitemap.ts" 
import type { MetadataRoute } from 'next'
import { cacheLife } from 'next/cache'

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  'use cache'
  cacheLife('max')

  return [
    {
      url: 'https://acme.com',
      lastModified: new Date(),
      changeFrequency: 'yearly',
      priority: 1,
    },
  ]
}
```

**JavaScript**

```js highlight={1,3-5} title="app/sitemap.js" 
import { cacheLife } from 'next/cache'

export default async function sitemap() {
  'use cache'
  cacheLife('max')

  return [
    {
      url: 'https://acme.com',
      lastModified: new Date(),
      changeFrequency: 'yearly',
      priority: 1,
    },
  ]
}
```

使用 `max` 配置文件时，Next.js 会复用该日期 30 天，然后在下次请求时于后台重新生成 sitemap。如果你的 URL 变化更频繁，请选择更短的[预设配置文件](../../functions/cacheLife.md#preset-cache-profiles)。

当前日期属于[随机值和时戳](../../../getting-started/caching.md#random-values-and-timestamps)之一，它们不会被预渲染，`Date.now()`、`Math.random()` 和 `crypto.randomUUID()` 也是如此。当 sitemap 获取数据但不缓存时（例如从 CMS 获取文章列表），它也会在每次请求时生成。`use cache` 指令可以覆盖所有这些情况。

每种情况下构建都会在没有警告的情况下成功，因此请检查 `next build` 打印的路由表。预渲染的 sitemap 标记为 `○`（Static），每次请求生成的 sitemap 标记为 `ƒ`（Dynamic）：

```bash title="Terminal"
Route (app)       Revalidate  Expire
┌ ○ /
├ ○ /_not-found
└ ○ /sitemap.xml         30d      1y


○  (Static)  prerendered as static content
```

### 图片 Sitemap

你可以使用 `images` 属性创建图片 sitemap。更多细节请参阅 [Google 开发者文档](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps)。

```ts title="app/sitemap.ts" 
import type { MetadataRoute } from 'next'

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    {
      url: 'https://example.com',
      lastModified: '2021-01-01',
      changeFrequency: 'weekly',
      priority: 0.5,
      images: ['https://example.com/image.jpg'],
    },
  ]
}
```

输出：

```xml title="acme.com/sitemap.xml"
<?xml version="1.0" encoding="UTF-8"?>
<urlset
  xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
  xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"
>
  <url>
    <loc>https://example.com</loc>
    <image:image>
      <image:loc>https://example.com/image.jpg</image:loc>
    </image:image>
    <lastmod>2021-01-01</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.5</priority>
  </url>
</urlset>
```

### 视频 Sitemap

你可以使用 `videos` 属性创建视频 sitemap。更多细节请参阅 [Google 开发者文档](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps)。

```ts title="app/sitemap.ts" 
import type { MetadataRoute } from 'next'

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    {
      url: 'https://example.com',
      lastModified: '2021-01-01',
      changeFrequency: 'weekly',
      priority: 0.5,
      videos: [
        {
          title: 'example',
          thumbnail_loc: 'https://example.com/image.jpg',
          description: 'this is the description',
        },
      ],
    },
  ]
}
```

输出：

```xml title="acme.com/sitemap.xml"
<?xml version="1.0" encoding="UTF-8"?>
<urlset
  xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
  xmlns:video="http://www.google.com/schemas/sitemap-video/1.1"
>
  <url>
    <loc>https://example.com</loc>
    <video:video>
      <video:title>example</video:title>
      <video:thumbnail_loc>https://example.com/image.jpg</video:thumbnail_loc>
      <video:description>this is the description</video:description>
    </video:video>
    <lastmod>2021-01-01</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.5</priority>
  </url>
</urlset>
```

### 生成本地化 Sitemap

**TypeScript**

```ts title="app/sitemap.ts" 
import type { MetadataRoute } from 'next'

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    {
      url: 'https://acme.com',
      lastModified: new Date(),
      alternates: {
        languages: {
          es: 'https://acme.com/es',
          de: 'https://acme.com/de',
        },
      },
    },
    {
      url: 'https://acme.com/about',
      lastModified: new Date(),
      alternates: {
        languages: {
          es: 'https://acme.com/es/about',
          de: 'https://acme.com/de/about',
        },
      },
    },
    {
      url: 'https://acme.com/blog',
      lastModified: new Date(),
      alternates: {
        languages: {
          es: 'https://acme.com/es/blog',
          de: 'https://acme.com/de/blog',
        },
      },
    },
  ]
}
```

**JavaScript**

```js title="app/sitemap.js" 
export default function sitemap() {
  return [
    {
      url: 'https://acme.com',
      lastModified: new Date(),
      alternates: {
        languages: {
          es: 'https://acme.com/es',
          de: 'https://acme.com/de',
        },
      },
    },
    {
      url: 'https://acme.com/about',
      lastModified: new Date(),
      alternates: {
        languages: {
          es: 'https://acme.com/es/about',
          de: 'https://acme.com/de/about',
        },
      },
    },
    {
      url: 'https://acme.com/blog',
      lastModified: new Date(),
      alternates: {
        languages: {
          es: 'https://acme.com/es/blog',
          de: 'https://acme.com/de/blog',
        },
      },
    },
  ]
}
```

输出：

```xml title="acme.com/sitemap.xml"
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>https://acme.com</loc>
    <xhtml:link
      rel="alternate"
      hreflang="es"
      href="https://acme.com/es"/>
    <xhtml:link
      rel="alternate"
      hreflang="de"
      href="https://acme.com/de"/>
    <lastmod>2023-04-06T15:02:24.021Z</lastmod>
  </url>
  <url>
    <loc>https://acme.com/about</loc>
    <xhtml:link
      rel="alternate"
      hreflang="es"
      href="https://acme.com/es/about"/>
    <xhtml:link
      rel="alternate"
      hreflang="de"
      href="https://acme.com/de/about"/>
    <lastmod>2023-04-06T15:02:24.021Z</lastmod>
  </url>
  <url>
    <loc>https://acme.com/blog</loc>
    <xhtml:link
      rel="alternate"
      hreflang="es"
      href="https://acme.com/es/blog"/>
    <xhtml:link
      rel="alternate"
      hreflang="de"
      href="https://acme.com/de/blog"/>
    <lastmod>2023-04-06T15:02:24.021Z</lastmod>
  </url>
</urlset>
```

### 生成多个 sitemap

对大多数应用来说，单个 sitemap 就足够了。但对于大型 Web 应用，你可能需要把 sitemap 拆分成多个文件。

创建多个 sitemap 有两种方式：

- 在多个路由段中嵌套 `sitemap.(xml|js|ts)`，例如 `app/sitemap.xml` 和 `app/products/sitemap.xml`。
- 使用 [`generateSitemaps`](../../functions/generate-sitemaps.md) 函数。

例如，要用 `generateSitemaps` 拆分 sitemap，请返回一个包含 sitemap `id` 的对象数组。然后使用 `id` 生成各个唯一的 sitemap。

**TypeScript**

```ts title="app/product/sitemap.ts" 
import type { MetadataRoute } from 'next'
import { BASE_URL } from '@/app/lib/constants'

export async function generateSitemaps() {
  // Fetch the total number of products and calculate the number of sitemaps needed
  return [{ id: 0 }, { id: 1 }, { id: 2 }, { id: 3 }]
}

export default async function sitemap(props: {
  id: Promise<string>
}): Promise<MetadataRoute.Sitemap> {
  const id = await props.id
  // Google's limit is 50,000 URLs per sitemap
  const start = id * 50000
  const end = start + 50000
  const products = await getProducts(
    `SELECT id, date FROM products WHERE id BETWEEN ${start} AND ${end}`
  )
  return products.map((product) => ({
    url: `${BASE_URL}/product/${product.id}`,
    lastModified: product.date,
  }))
}
```

**JavaScript**

```js title="app/product/sitemap.js" 
import { BASE_URL } from '@/app/lib/constants'

export async function generateSitemaps() {
  // Fetch the total number of products and calculate the number of sitemaps needed
  return [{ id: 0 }, { id: 1 }, { id: 2 }, { id: 3 }]
}

export default async function sitemap(props) {
  const id = await props.id
  // Google's limit is 50,000 URLs per sitemap
  const start = id * 50000
  const end = start + 50000
  const products = await getProducts(
    `SELECT id, date FROM products WHERE id BETWEEN ${start} AND ${end}`
  )
  return products.map((product) => ({
    url: `${BASE_URL}/product/${product.id}`,
    lastModified: product.date,
  }))
}
```

生成的 sitemap 会位于 `/.../sitemap/[id].xml`。例如 `/product/sitemap/1.xml`。

更多信息请参见 [`generateSitemaps` API 参考](../../functions/generate-sitemaps.md)。

## 返回值

从 `sitemap.(xml|ts|js)` 导出的默认函数应返回一个对象数组，其中每个对象包含以下属性：

```tsx
type Sitemap = Array<{
  url: string
  lastModified?: string | Date
  changeFrequency?:
    | 'always'
    | 'hourly'
    | 'daily'
    | 'weekly'
    | 'monthly'
    | 'yearly'
    | 'never'
  priority?: number
  alternates?: {
    languages?: Languages<string>
  }
  images?: string[]
  videos?: Videos[]
}>
```

## 版本历史

| 版本       | 变更                                                         |
| ---------- | ------------------------------------------------------------ |
| `v16.0.0`  | `id` 现在是解析为 `string` 的 Promise。                      |
| `v14.2.0`  | 新增本地化支持。                                             |
| `v13.4.14` | 为 sitemap 新增 `changeFrequency` 和 `priority` 属性。       |
| `v13.3.0`  | 引入 `sitemap`。                                             |

## 后续步骤

了解如何使用 generateSitemaps 函数。

- [generateSitemaps](../../functions/generate-sitemaps.md)：了解如何使用 generateSitemaps 函数为你的应用创建多个 sitemap。
