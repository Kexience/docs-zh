---
source_url: https://nextjs.org/docs/app/api-reference/functions/generate-sitemaps
source_hash: sha256:f006952ea65464fd61acf645c28956cceb9c4363184e87f14c63414c876e644f
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# generateSitemaps

你可以用 `generateSitemaps` 函数为应用生成多个 sitemap。

## 返回值

`generateSitemaps` 返回一个对象数组，每个对象带有 `id` 属性。

## URL

生成的 sitemap 会提供在 `/.../sitemap/[id].xml`。例如 `/product/sitemap/1.xml`。

## 示例

例如，要用 `generateSitemaps` 拆分 sitemap，请返回一个包含 sitemap `id` 的对象数组。然后使用 `id` 生成各自独立的 sitemap。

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

## 版本历史

| 版本   | 变更                                                                                                                                              |
| --------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `v16.0.0` | `generateSitemaps` 返回的 `id` 值现在以解析为 `string` 的 promise 形式传给 sitemap 函数。                    |
| `v15.0.0` | `generateSitemaps` 现在在开发环境和生产环境之间生成一致的 URL                                                                  |
| `v13.3.2` | 引入 `generateSitemaps`。在开发环境中，你可以在 `/.../sitemap.xml/[id]` 查看生成的 sitemap。例如 `/product/sitemap.xml/1`。 |

## 下一步

了解如何为 Next.js 应用创建 sitemap。

- [sitemap.xml](../file-conventions/metadata/sitemap.md)：sitemap.xml 文件的 API 参考。
