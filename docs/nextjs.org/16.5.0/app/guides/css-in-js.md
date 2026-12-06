---
source_url: https://nextjs.org/docs/app/guides/css-in-js
source_hash: sha256:5606cdde023c60e7cafdda2423c8a36aeb1445b19bbd02b7d3c5335c917d8693
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何使用 CSS-in-JS 库

> **警告：**
>
> 将 CSS-in-JS 与服务器组件、流式渲染等较新的 React 特性配合使用时，需要库作者支持最新版本的 React，包括[并发渲染](https://react.dev/blog/2022/03/29/react-v18#what-is-concurrent-react)。

`app` 目录中的客户端组件支持以下库（按字母顺序）：

- [`ant-design`](https://ant.design/docs/react/use-with-next#using-app-router)
- [`chakra-ui`](https://chakra-ui.com/getting-started/nextjs-app-guide)
- [`@fluentui/react-components`](https://react.fluentui.dev/?path=/docs/concepts-developer-server-side-rendering-next-js-appdir-setup--page)
- [`kuma-ui`](https://kuma-ui.com)
- [`@mui/material`](https://mui.com/material-ui/guides/next-js-app-router/)
- [`@mui/joy`](https://mui.com/joy-ui/integrations/next-js-app-router/)
- [`pandacss`](https://panda-css.com)
- [`styled-jsx`](#styled-jsx)
- [`styled-components`](#styled-components)
- [`stylex`](https://stylexjs.com)
- [`tamagui`](https://tamagui.dev/docs/guides/next-js#server-components)
- [`tss-react`](https://tss-react.dev/)
- [`vanilla-extract`](https://vanilla-extract.style)

以下库正在开发对上述特性的支持：

- [`emotion`](https://github.com/emotion-js/emotion/issues/2928)

> **Good to know:**
>
> 我们正在测试不同的 CSS-in-JS 库，后续会为支持 React 18 特性和/或 `app` 目录的库补充更多示例。

## 在 `app` 中配置 CSS-in-JS

配置 CSS-in-JS 需要三步选择加入：

1. 一个**样式注册表**，用于收集一次渲染中的所有 CSS 规则。
2. [`useServerInsertedHTML`](../api-reference/functions/use-server-inserted-html.md) Hook，用于在任何可能用到这些规则的内容之前注入它们。
3. 一个客户端组件，在初次服务端渲染时用样式注册表包裹你的应用。

### `styled-jsx`

在客户端组件中使用 `styled-jsx` 需要 `v5.1.0`。首先，创建一个新的注册表：

**TypeScript**

```tsx title="app/registry.tsx" 
'use client'

import React, { useState } from 'react'
import { useServerInsertedHTML } from 'next/navigation'
import { StyleRegistry, createStyleRegistry } from 'styled-jsx'

export default function StyledJsxRegistry({
  children,
}: {
  children: React.ReactNode
}) {
  // Only create stylesheet once with lazy initial state
  // x-ref: https://reactjs.org/docs/hooks-reference.html#lazy-initial-state
  const [jsxStyleRegistry] = useState(() => createStyleRegistry())

  useServerInsertedHTML(() => {
    const styles = jsxStyleRegistry.styles()
    jsxStyleRegistry.flush()
    return <>{styles}</>
  })

  return <StyleRegistry registry={jsxStyleRegistry}>{children}</StyleRegistry>
}
```

**JavaScript**

```jsx title="app/registry.js" 
'use client'

import React, { useState } from 'react'
import { useServerInsertedHTML } from 'next/navigation'
import { StyleRegistry, createStyleRegistry } from 'styled-jsx'

export default function StyledJsxRegistry({ children }) {
  // Only create stylesheet once with lazy initial state
  // x-ref: https://reactjs.org/docs/hooks-reference.html#lazy-initial-state
  const [jsxStyleRegistry] = useState(() => createStyleRegistry())

  useServerInsertedHTML(() => {
    const styles = jsxStyleRegistry.styles()
    jsxStyleRegistry.flush()
    return <>{styles}</>
  })

  return <StyleRegistry registry={jsxStyleRegistry}>{children}</StyleRegistry>
}
```

然后，用该注册表包裹你的[根布局](../api-reference/file-conventions/layout.md#root-layout)：

**TypeScript**

```tsx title="app/layout.tsx" 
import StyledJsxRegistry from './registry'

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html>
      <body>
        <StyledJsxRegistry>{children}</StyledJsxRegistry>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import StyledJsxRegistry from './registry'

export default function RootLayout({ children }) {
  return (
    <html>
      <body>
        <StyledJsxRegistry>{children}</StyledJsxRegistry>
      </body>
    </html>
  )
}
```

[在此查看示例](https://github.com/vercel/next.js/tree/canary/examples/with-styled-jsx)。

### Styled Components

下面是一个配置 `styled-components@6` 或更新版本的示例：

首先，在 `next.config.js` 中启用 styled-components。

```js title="next.config.js"
module.exports = {
  compiler: {
    styledComponents: true,
  },
}
```

然后，使用 `styled-components` API 创建一个全局注册表组件，用于收集渲染过程中生成的所有 CSS 样式规则，并创建一个函数来返回这些规则。接着使用 `useServerInsertedHTML` Hook，把注册表中收集到的样式注入根布局的 `<head>` HTML 标签中。

**TypeScript**

```tsx title="lib/registry.tsx" 
'use client'

import React, { useState } from 'react'
import { useServerInsertedHTML } from 'next/navigation'
import { ServerStyleSheet, StyleSheetManager } from 'styled-components'

export default function StyledComponentsRegistry({
  children,
}: {
  children: React.ReactNode
}) {
  // Only create stylesheet once with lazy initial state
  // x-ref: https://reactjs.org/docs/hooks-reference.html#lazy-initial-state
  const [styledComponentsStyleSheet] = useState(() => new ServerStyleSheet())

  useServerInsertedHTML(() => {
    const styles = styledComponentsStyleSheet.getStyleElement()
    styledComponentsStyleSheet.instance.clearTag()
    return <>{styles}</>
  })

  if (typeof window !== 'undefined') return <>{children}</>

  return (
    <StyleSheetManager sheet={styledComponentsStyleSheet.instance}>
      {children}
    </StyleSheetManager>
  )
}
```

**JavaScript**

```jsx title="lib/registry.js" 
'use client'

import React, { useState } from 'react'
import { useServerInsertedHTML } from 'next/navigation'
import { ServerStyleSheet, StyleSheetManager } from 'styled-components'

export default function StyledComponentsRegistry({ children }) {
  // Only create stylesheet once with lazy initial state
  // x-ref: https://reactjs.org/docs/hooks-reference.html#lazy-initial-state
  const [styledComponentsStyleSheet] = useState(() => new ServerStyleSheet())

  useServerInsertedHTML(() => {
    const styles = styledComponentsStyleSheet.getStyleElement()
    styledComponentsStyleSheet.instance.clearTag()
    return <>{styles}</>
  })

  if (typeof window !== 'undefined') return <>{children}</>

  return (
    <StyleSheetManager sheet={styledComponentsStyleSheet.instance}>
      {children}
    </StyleSheetManager>
  )
}
```

用样式注册表组件包裹根布局的 `children`：

**TypeScript**

```tsx title="app/layout.tsx" 
import StyledComponentsRegistry from './lib/registry'

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html>
      <body>
        <StyledComponentsRegistry>{children}</StyledComponentsRegistry>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import StyledComponentsRegistry from './lib/registry'

export default function RootLayout({ children }) {
  return (
    <html>
      <body>
        <StyledComponentsRegistry>{children}</StyledComponentsRegistry>
      </body>
    </html>
  )
}
```

[在此查看示例](https://github.com/vercel/next.js/tree/canary/examples/with-styled-components)。

> **Good to know:**
>
> - 服务端渲染期间，样式会被提取到全局注册表，并写入 HTML 的 `<head>` 中。这能确保样式规则位于任何可能用到它们的内容之前。未来我们可能会借助 React 即将推出的特性来决定样式的注入位置。
> - 流式渲染期间，每个分块中的样式都会被收集并追加到已有样式中。客户端水合完成后，`styled-components` 会像往常一样接管，并注入后续的动态样式。
> - 我们特意在组件树的顶层使用客户端组件作为样式注册表，因为这样提取 CSS 规则更高效。它避免了在后续的服务端渲染中重新生成样式，也避免这些样式被包含在服务器组件负载中发送。
> - 对于需要配置 styled-components 编译的各个属性的高级用例，可以阅读我们的 [Next.js styled-components API 参考](../../architecture/nextjs-compiler.md#styled-components)了解更多。
