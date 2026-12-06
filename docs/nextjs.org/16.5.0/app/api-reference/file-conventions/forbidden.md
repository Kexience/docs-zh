---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/forbidden
source_hash: sha256:ef88f1b86cd89f5511f0252224ea8a4fd0aa157f2f8f6131e36eb51d2f9dc0a4
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# forbidden.js

> 该功能目前处于实验阶段，可能会发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享你的反馈。

**forbidden** 文件在调用 [`forbidden`](../functions/forbidden.md) 函数时渲染 UI。

在流式渲染开始之前，Next.js 会返回 `403` 状态码。在流式渲染开始之后，状态码保持为 `200`，并且在响应中渲染 forbidden UI。在两种情况下，Next.js 都会注入 `<meta name="robots" content="noindex" />` 标签。详情参见[状态码](./loading.md#status-codes)。

**TypeScript**

```tsx title="app/forbidden.tsx" 
import Link from 'next/link'

export default function Forbidden() {
  return (
    <div>
      <h2>Forbidden</h2>
      <p>You are not authorized to access this resource.</p>
      <Link href="/">Return Home</Link>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/forbidden.jsx" 
import Link from 'next/link'

export default function Forbidden() {
  return (
    <div>
      <h2>Forbidden</h2>
      <p>You are not authorized to access this resource.</p>
      <Link href="/">Return Home</Link>
    </div>
  )
}
```

## 参考

### Props

`forbidden.js` 组件不接受任何 props。

> **Good to know:**
>
> Next.js 会为其段下的每个路由发送每个 `forbidden.js` 文件，即使 `forbidden()` 从未被调用，并在这些页面上加载它导入的客户端组件。在这些地方，优先使用服务器组件和 [`<Link>`](../components/link.md)，而不是交互式 UI。

## 版本历史

| 版本      | 变更                       |
| --------- | -------------------------- |
| `v15.1.0` | 引入 `forbidden.js`。      |

- [forbidden](../functions/forbidden.md)：forbidden 函数的 API 参考。
