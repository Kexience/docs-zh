---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/metadata/robots
source_hash: sha256:79dc7aff3ab55e99e4c38ab8b560b931be555a89cf41382d1075efe6a4079481
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# robots.txt

在 `app` 目录的**根目录**添加或生成一个符合 [Robots 排除标准](https://en.wikipedia.org/wiki/Robots.txt#Standard)的 `robots.txt` 文件，以告知搜索引擎爬虫它们可以在你的站点上访问哪些 URL。

## 静态 `robots.txt`

```txt title="app/robots.txt"
User-Agent: *
Allow: /
Disallow: /private/

Sitemap: https://acme.com/sitemap.xml
```

## 生成 Robots 文件

添加一个 `robots.js` 或 `robots.ts` 文件，返回一个 [`Robots` 对象](#robots-object)。

> **Good to know:**
>
> `robots.js` 是一种特殊路由处理器，默认会被缓存，除非它使用了[请求时 API](../../../glossary.md#request-time-apis) 或[动态配置](../../../guides/caching-without-cache-components.md#dynamic)选项。

**TypeScript**

```ts title="app/robots.ts" 
import type { MetadataRoute } from 'next'

export default function robots(): MetadataRoute.Robots {
  return {
    rules: {
      userAgent: '*',
      allow: '/',
      disallow: '/private/',
    },
    sitemap: 'https://acme.com/sitemap.xml',
  }
}
```

**JavaScript**

```js title="app/robots.js" 
export default function robots() {
  return {
    rules: {
      userAgent: '*',
      allow: '/',
      disallow: '/private/',
    },
    sitemap: 'https://acme.com/sitemap.xml',
  }
}
```

输出：

```txt
User-Agent: *
Allow: /
Disallow: /private/

Sitemap: https://acme.com/sitemap.xml
```

### 自定义特定用户代理

你可以通过向 `rules` 属性传入用户代理数组，来自定义各个搜索引擎爬虫抓取你站点的方式。例如：

**TypeScript**

```ts title="app/robots.ts" 
import type { MetadataRoute } from 'next'

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      {
        userAgent: 'Googlebot',
        allow: ['/'],
        disallow: '/private/',
      },
      {
        userAgent: ['Applebot', 'Bingbot'],
        disallow: ['/'],
      },
    ],
    sitemap: 'https://acme.com/sitemap.xml',
  }
}
```

**JavaScript**

```js title="app/robots.js" 
export default function robots() {
  return {
    rules: [
      {
        userAgent: 'Googlebot',
        allow: ['/'],
        disallow: ['/private/'],
      },
      {
        userAgent: ['Applebot', 'Bingbot'],
        disallow: ['/'],
      },
    ],
    sitemap: 'https://acme.com/sitemap.xml',
  }
}
```

输出：

```txt
User-Agent: Googlebot
Allow: /
Disallow: /private/

User-Agent: Applebot
Disallow: /

User-Agent: Bingbot
Disallow: /

Sitemap: https://acme.com/sitemap.xml
```

### 非标准指令

一些搜索引擎支持不属于 [Robots 排除标准](https://en.wikipedia.org/wiki/Robots.txt#Standard)的指令，例如 `Request-Rate`（Seznam）或 `Clean-param`（Yandex）。可以通过规则上的 `other` 字段传入这些指令。键会保留其大小写，数组值会为每个条目输出一行，并限定在该规则的 `User-Agent` 块内。

**TypeScript**

```ts title="app/robots.ts" 
import type { MetadataRoute } from 'next'

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      { userAgent: '*', allow: '/' },
      {
        userAgent: 'SeznamBot',
        allow: '/',
        other: {
          'Request-Rate': '10/1m',
        },
      },
    ],
  }
}
```

**JavaScript**

```js title="app/robots.js" 
export default function robots() {
  return {
    rules: [
      { userAgent: '*', allow: '/' },
      {
        userAgent: 'SeznamBot',
        allow: '/',
        other: {
          'Request-Rate': '10/1m',
        },
      },
    ],
  }
}
```

输出：

```txt
User-Agent: *
Allow: /

User-Agent: SeznamBot
Allow: /
Request-Rate: 10/1m
```

> **Good to know:**
>
> `other` 中的值会原样传递。Next.js 不会校验指令名或指令值，因此请参阅目标搜索引擎的文档以获取准确的语法。

### Robots 对象

```tsx
type Robots = {
  rules:
    | {
        userAgent?: string | string[]
        allow?: string | string[]
        disallow?: string | string[]
        crawlDelay?: number
        other?: Record<string, string | number | Array<string | number>>
      }
    | Array<{
        userAgent: string | string[]
        allow?: string | string[]
        disallow?: string | string[]
        crawlDelay?: number
        other?: Record<string, string | number | Array<string | number>>
      }>
  sitemap?: string | string[]
  host?: string
}
```

## 版本历史

| 版本      | 变更                                                        |
| --------- | ----------------------------------------------------------- |
| `v16.3.0` | 新增 `other` 字段，用于非标准的按代理指令。                 |
| `v13.3.0` | 引入 `robots`。                                             |
