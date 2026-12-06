---
source_url: https://nextjs.org/docs/app/api-reference/functions/unstable_noStore
source_hash: sha256:f6ce3df4d95e7c60d03f9f7f3d9deb7e7c0d31d3c49e45b508e4f85cc252730d
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# unstable_noStore

> 这是一个旧版 API，已不再推荐。为向后兼容仍然支持。

**在版本 15 中，我们建议使用 [`connection`](./connection.md) 而不是 `unstable_noStore`。**

`unstable_noStore` 可用于以声明方式退出预渲染，并指出某个组件不应被缓存。

```jsx
import { unstable_noStore as noStore } from 'next/cache';

export default async function ServerComponent() {
  noStore();
  const result = await db.query(...);
  ...
}
```

> **Good to know:**
>
> - `unstable_noStore` 等价于 `fetch` 上的 `cache: 'no-store'`
> - 相比 `export const dynamic = 'force-dynamic'`，更推荐 `unstable_noStore`，因为它粒度更细，可以按组件使用

- 在 [`unstable_cache`](./unstable_cache.md) 内部使用 `unstable_noStore` 不会退出静态生成。它会改为遵循缓存配置来决定是否缓存结果。

## 用法

如果你不想给 `fetch` 传额外选项，例如 `cache: 'no-store'`、`next: { revalidate: 0 }`，或者在 `fetch` 不可用的情况下，你可以用 `noStore()` 替代以上所有用例。

```jsx
import { unstable_noStore as noStore } from 'next/cache';

export default async function ServerComponent() {
  noStore();
  const result = await db.query(...);
  ...
}
```

## 版本历史

| 版本 | 变更 |
| --------- | ----------------------------------------------- |
| `v15.0.0` | `unstable_noStore` 已废弃，改用 `connection`。 |
| `v14.0.0` | `unstable_noStore` introduced.                  |
