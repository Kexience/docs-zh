---
source_url: https://nextjs.org/docs/app/api-reference/directives/use-client
source_hash: sha256:3963c60a1468b4d313dba3f481c772b4da80ae6b67a0d0c55c325df27a7d2595
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# use client

`'use client'` 指令声明了组件在**客户端**渲染的入口点，在创建需要客户端 JavaScript 能力的交互式用户界面（UI）时使用，例如状态管理、事件处理和访问浏览器 API。这是 React 的一项特性。

> **Good to know:**
>
> 你不需要为每个包含客户端组件的文件都添加 `'use client'` 指令，只需添加到那些你希望其组件在服务器组件中直接渲染的文件。`'use client'` 指令定义了[服务端与客户端边界](../../guides/server-and-client-boundary.md)，从这类文件导出的组件就充当客户端的入口点。

## 用法

要声明客户端组件的入口点，请在**文件顶部**、任何 import 之前添加 `'use client'` 指令。该指令作用于整个模块，不能放在组件或函数内部：

**TypeScript**

```tsx highlight={1} title="app/components/counter.tsx" 
'use client'

import { useState } from 'react'

export default function Counter() {
  const [count, setCount] = useState(0)

  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={() => setCount(count + 1)}>Increment</button>
    </div>
  )
}
```

**JavaScript**

```jsx highlight={1} title="app/components/counter.js" 
'use client'

import { useState } from 'react'

export default function Counter() {
  const [count, setCount] = useState(0)

  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={() => setCount(count + 1)}>Increment</button>
    </div>
  )
}
```

使用 `'use client'` 指令时，客户端组件的 props 必须是[可序列化的](https://react.dev/reference/rsc/use-client#serializable-types)。这意味着 props 需要采用 React 在从服务器向客户端发送数据时能够序列化的格式。

**TypeScript**

```tsx highlight={4} title="app/components/counter.tsx" 
'use client'

export default function Counter({
  onClick /* ❌ Function is not serializable */,
}) {
  return (
    <div>
      <button onClick={onClick}>Increment</button>
    </div>
  )
}
```

**JavaScript**

```jsx highlight={4} title="app/components/counter.js" 
'use client'

export default function Counter({
  onClick /* ❌ Function is not serializable */,
}) {
  return (
    <div>
      <button onClick={onClick}>Increment</button>
    </div>
  )
}
```

## 在服务器组件中嵌套客户端组件

组合服务器组件和客户端组件，可以构建出既高性能又具交互性的应用：

1. **服务器组件**：用于静态内容、数据获取和对 SEO 友好的元素。
2. **客户端组件**：用于需要状态、副作用或浏览器 API 的交互式元素。
3. **组件组合**：按需在服务器组件中嵌套客户端组件，以清晰分离服务端与客户端逻辑。

在下面的示例中：

- `Header` 是一个处理静态内容的服务器组件。
- `Counter` 是一个实现页面内交互的客户端组件。

**TypeScript**

```tsx highlight={2,8} title="app/page.tsx" 
import Header from './header'
import Counter from './counter' // This is a Client Component

export default function Page() {
  return (
    <div>
      <Header />
      <Counter />
    </div>
  )
}
```

**JavaScript**

```jsx highlight={2,8} title="app/page.js" 
import Header from './header'
import Counter from './counter' // This is a Client Component

export default function Page() {
  return (
    <div>
      <Header />
      <Counter />
    </div>
  )
}
```

## 参考

有关 `'use client'` 的更多信息，请参阅 [React 文档](https://react.dev/reference/rsc/use-client)。
