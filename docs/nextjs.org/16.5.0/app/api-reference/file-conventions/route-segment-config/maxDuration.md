---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/route-segment-config/maxDuration
source_hash: sha256:79a26cc044cd579c703048d76660508bde70f6234148a759ccf9b93b1ca7cc4c
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# maxDuration

`maxDuration` 选项允许你设置路由段中服务器端逻辑的最大执行时间（以秒为单位）。部署平台可以使用 Next.js 构建输出中的 `maxDuration` 来添加具体的执行限制。

**TypeScript**

```tsx title="layout.tsx | page.tsx | route.ts" 
export const maxDuration = 5
```

**JavaScript**

```js title="layout.js | page.js | route.js" 
export const maxDuration = 5
```

## 服务器操作

如果使用[服务器操作](../../../getting-started/mutating-data.md)，请在页面层级设置 `maxDuration`，以更改该页面上使用的所有服务器操作的默认超时时间。

## 长时间运行的工作

`maxDuration` 限制的是单个请求。要运行耗时超过平台允许范围的工作，或必须在请求失败时仍然完成的工作，请使用后台任务而不是提高 `maxDuration`。参见[后台任务](../../../guides/background-jobs.md)。

## 版本历史

| 版本       | 变更                       |
| ---------- | -------------------------- |
| `v13.4.10` | 引入 `maxDuration`。       |
