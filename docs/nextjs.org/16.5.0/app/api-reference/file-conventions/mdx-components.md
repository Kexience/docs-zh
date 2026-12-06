---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/mdx-components
source_hash: sha256:9dc568c3824af0911b8bcd615de13c688d7d892734abe493a3b5723717a9b6ea
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# mdx-components.js

若要在 App Router 中使用 [`@next/mdx`](../../guides/mdx.md)，`mdx-components.js|tsx` 文件是**必需的**，缺少它就无法工作。此外，你还可以用它来[自定义样式](../../guides/mdx.md#using-custom-styles-and-components)。

在项目根目录使用 `mdx-components.tsx`（或 `.js`）文件来定义 MDX 组件。例如，与 `pages` 或 `app` 同级，或者在适用时放在 `src` 内部。

**TypeScript**

```tsx title="mdx-components.tsx" 
import type { MDXComponents } from 'mdx/types'

const components: MDXComponents = {}

export function useMDXComponents(): MDXComponents {
  return components
}
```

**JavaScript**

```js title="mdx-components.js" 
const components = {}

export function useMDXComponents() {
  return components
}
```

## 导出

### `useMDXComponents` 函数

该文件必须导出一个名为 `useMDXComponents` 的函数。此函数不接受任何参数。

**TypeScript**

```tsx title="mdx-components.tsx" 
import type { MDXComponents } from 'mdx/types'

const components: MDXComponents = {}

export function useMDXComponents(): MDXComponents {
  return components
}
```

**JavaScript**

```js title="mdx-components.js" 
const components = {}

export function useMDXComponents() {
  return components
}
```

## 版本历史

| 版本      | 变更               |
| --------- | ------------------ |
| `v13.1.2` | 添加 MDX 组件      |

## 进一步了解 MDX 组件

- [MDX](../../guides/mdx.md)：了解如何配置 MDX 并在 Next.js 应用中使用它。
