---
source_url: https://nextjs.org/docs/app/api-reference/functions/use-server-inserted-html
source_hash: sha256:432f8f7a8bfdea99a65e0a05d968d37571b563ed4ad6608a04f163bcee992c31
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# useServerInsertedHTML

`useServerInsertedHTML` 钩子让**客户端组件**可以从组件树的任意位置向 Next.js 生成的 HTML 文档注入标记。它仅在 App Router 中有效，在 Pages Router 中调用不会有任何作用。

你返回的节点会与页面分开渲染，并在 Next.js 生成 HTML 时插入其中。此钩子的存在是为 CSS-in-JS 样式注册表服务的：这类注册表收集渲染过程中产生的规则，并把这些规则冲刷到文档中，置于使用它们的标记之前。

**TypeScript**

```tsx title="app/registry.tsx" 
'use client'

import { useState } from 'react'
import { useServerInsertedHTML } from 'next/navigation'
import { StyleRegistry, createStyleRegistry } from 'styled-jsx'

export default function StyledJsxRegistry({
  children,
}: {
  children: React.ReactNode
}) {
  const [registry] = useState(() => createStyleRegistry())

  useServerInsertedHTML(() => {
    const styles = registry.styles()
    registry.flush()
    return <>{styles}</>
  })

  return <StyleRegistry registry={registry}>{children}</StyleRegistry>
}
```

**JavaScript**

```jsx title="app/registry.js" 
'use client'

import { useState } from 'react'
import { useServerInsertedHTML } from 'next/navigation'
import { StyleRegistry, createStyleRegistry } from 'styled-jsx'

export default function StyledJsxRegistry({ children }) {
  const [registry] = useState(() => createStyleRegistry())

  useServerInsertedHTML(() => {
    const styles = registry.styles()
    registry.flush()
    return <>{styles}</>
  })

  return <StyleRegistry registry={registry}>{children}</StyleRegistry>
}
```

完整的配置方式（包括 `styled-components`）参见[如何使用 CSS-in-JS 库](../../guides/css-in-js.md)。

## 参数

```tsx
useServerInsertedHTML(callback: () => React.ReactNode)
```

| 参数 | 类型 | 说明 |
| ---------- | ----------------------- | ------------------------------------------------------------- |
| `callback` | `() => React.ReactNode` | 返回要插入到所生成 HTML 文档中的节点。 |

## 返回值

该钩子不返回值。

## 行为

### 回调在每次冲刷时运行一次

随着你的组件树挂起和解析，Next.js 会分块冲刷文档，而每个已注册的回调在每次冲刷时都会运行，而不是每次渲染只运行一次。因此单个组件的回调可能被调用多次，请让它不产生副作用。

只要 Next.js 生成 HTML 文档，回调就会运行，无论是在直接导航时还是在任何预渲染期间。

在 `<head>` 发送之前插入的内容会进入 `<head>`。之后插入的任何内容会进入 `<body>`。在这个示例中，`Header` 和 `Feed` 使用 CSS-in-JS 库设置样式，因此注册表会在它们渲染时收集其 CSS 规则。

```tsx title="app/page.tsx"
import { Suspense } from 'react'
import { Header } from './header'
import { Feed } from './feed'

export default function Page() {
  return (
    <>
      {/* Renders before the head closes, so its CSS rules go into <head>. */}
      <Header />
      <Suspense fallback={<p>Loading feed</p>}>
        {/* Resolves after the head is closed, so its CSS rules go into <body>. */}
        <Feed />
      </Suspense>
    </>
  )
}
```

这假设 `Header` 上方没有任何内容挂起。如果有内容挂起，`Header` 会在 head 关闭之后渲染，其 CSS 规则也会进入 `<body>`。

在上面的样式注册表模式中，`styled-jsx` 会在你的组件树渲染时收集它找到的 CSS 规则。每次冲刷时，回调返回到目前为止收集到的规则并清空注册表，因此下一次只携带自上次以来新发现的规则。如果每次都返回相同的节点，文档最终会在每次冲刷后多出一份副本。

样式注册表之所以有效，是因为 `<style>` 标签无论最终落在哪里都会作用于整个文档。

在客户端导航时此钩子不起作用。你的 CSS-in-JS 库会在浏览器中自行注入规则，因此样式仍然会作用于过渡之后渲染的组件。

### 内联脚本优先考虑其他选项

更推荐在 React 服务器组件中声明内联脚本，如[防止水合前的闪烁](../../guides/preventing-flash-before-hydration.md)所示。此钩子适用于支撑正在渲染的组件树的节点，例如 CSS-in-JS 注册表在渲染时收集的 `<style>` 标签。

只有当脚本上方的所有内容都未挂起时，脚本才会被包含在 `<head>` 中，因此组件树的变动可能把它移到 `<body>` 中，而且不会报错。

如果你使用此钩子，请用 `useRef` 标志保护回调，使脚本只插入一次，而不是在每次冲刷时插入。无论从钩子返回的脚本，还是在 JSX 中写的内联脚本，都不会在客户端导航时运行，因此两者都只适合防止无样式内容闪烁或其他一次性的副作用。对于在 JSX 中写的脚本，React 会在开发环境中记录一条警告，而此钩子会静默跳过。

Next.js 不会为你返回的脚本添加 [nonce](../../guides/content-security-policy.md)。在要求 nonce 的 `script-src` 策略下，浏览器会阻止该脚本。

## 后续步骤

阅读 API 参考，进一步了解本页提到的功能。

- [CSS-in-JS](../../guides/css-in-js.md)：在 Next.js 中使用 CSS-in-JS 库
- [服务器组件与客户端组件](../../getting-started/server-and-client-components.md)：了解如何使用 React 服务器组件和客户端组件在服务端或客户端渲染应用的一部分。
- [服务器与客户端边界](../../guides/server-and-client-boundary.md)：了解服务器组件和客户端组件在 App Router 中运行的位置，以及它们之间的边界如何工作。
