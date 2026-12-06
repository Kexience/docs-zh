---
source_url: https://nextjs.org/docs/app/guides/json-ld
source_hash: sha256:178eac9401bf28131c0497a173dd896e39f9c1435b73376e1a50803473095cf1
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何在 Next.js 应用中实现 JSON-LD

[JSON-LD](https://json-ld.org/) 是一种结构化数据格式，搜索引擎和 AI 可以用它来理解页面在纯内容之外的结构。例如，你可以用它描述一个人、一个事件、一个组织、一部电影、一本书、一份食谱以及许多其他类型的实体。

我们目前对 JSON-LD 的建议是，将结构化数据作为 `<script>` 标签渲染在 `layout.js` 或 `page.js` 组件中。

下面的代码片段使用了 `JSON.stringify`，它不会净化 XSS 注入中使用的恶意字符串。为防止这类漏洞，你可以清除 `JSON-LD` 载荷中的 `HTML` 标签，例如将字符 `<` 替换为其 Unicode 等价形式 `\u003c`。

请查看你所在组织推荐的净化潜在危险字符串的方法，或使用社区维护的 `JSON.stringify` 替代方案，例如 [serialize-javascript](https://www.npmjs.com/package/serialize-javascript)。

**TypeScript**

```tsx title="app/products/[id]/page.tsx" 
export default async function Page({ params }) {
  const { id } = await params
  const product = await getProduct(id)

  const jsonLd = {
    '@context': 'https://schema.org',
    '@type': 'Product',
    name: product.name,
    image: product.image,
    description: product.description,
  }

  return (
    <section>
      {/* Add JSON-LD to your page */}
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{
          __html: JSON.stringify(jsonLd).replace(/</g, '\\u003c'),
        }}
      />
      {/* ... */}
    </section>
  )
}
```

**JavaScript**

```jsx title="app/products/[id]/page.js" 
export default async function Page({ params }) {
  const { id } = await params
  const product = await getProduct(id)

  const jsonLd = {
    '@context': 'https://schema.org',
    '@type': 'Product',
    name: product.name,
    image: product.image,
    description: product.description,
  }

  return (
    <section>
      {/* Add JSON-LD to your page */}
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{
          __html: JSON.stringify(jsonLd).replace(/</g, '\\u003c'),
        }}
      />
      {/* ... */}
    </section>
  )
}
```

你可以使用 Google 的 [富媒体搜索结果测试](https://search.google.com/test/rich-results)或通用的 [Schema Markup Validator](https://validator.schema.org/) 来验证和测试结构化数据。

你可以使用诸如 [`schema-dts`](https://www.npmjs.com/package/schema-dts) 这样的社区包，用 TypeScript 为 JSON-LD 添加类型：

```tsx
import { Product, WithContext } from 'schema-dts'

const jsonLd: WithContext<Product> = {
  '@context': 'https://schema.org',
  '@type': 'Product',
  name: 'Next.js Sticker',
  image: 'https://nextjs.org/imgs/sticker.png',
  description: 'Dynamic at the speed of static.',
}
```

> **Good to know：**
>
> `next/script` 组件针对 JavaScript 的加载和执行做了优化。由于 JSON-LD 是结构化数据而非可执行代码，原生 `<script>` 标签才是这里正确的选择。
