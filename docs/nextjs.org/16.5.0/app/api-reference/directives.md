---
source_url: https://nextjs.org/docs/app/api-reference/directives
source_hash: sha256:b8561e81df87bdc65dd5f7798cafb187e353232bfff8c4b65fee22e827975baa
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 指令

指令是字符串字面量，用于告诉编译器和打包器该如何处理它周围的代码。单独看，指令就像普通字符串，但 Next.js 和 React 会把它们当作指令来读取，用其转换所覆盖的代码。一条指令可以创建客户端入口点或服务器函数，也可以缓存函数或组件的输出。

| 指令                                                            | 定义方  | 作用                            |
| --------------------------------------------------------------- | ------- | ------------------------------- |
| [`'use client'`](directives/use-client.md) | React   | 从服务器组件创建客户端入口点     |
| [`'use server'`](directives/use-server.md) | React   | 将服务器端函数暴露为服务器函数   |
| [`'use cache'`](directives/use-cache.md)   | Next.js | 根据代码的输入缓存并复用输出     |

`'use cache'` 指令还有 [`'use cache: remote'`](directives/use-cache-remote.md) 和 [`'use cache: private'`](directives/use-cache-private.md) 两个变体。可以配置自定义的[缓存处理器](config/next-config-js/cacheHandlers.md)来控制缓存条目的存储位置。

> **Good to know:**
>
> Next.js 在开发和构建两种环境下都会在编译期间应用指令。
>
> 错误浮层、指示器和堆栈追踪会指向源文件及其行号，而不是生成的输出。

## 指令应该放在哪里

`'use client'` 指令必须出现在文件顶部、位于所有 import 之前。它作用于整个模块，并定义了一个文件级的边界，因为该模块会被打包并发送到浏览器。你无法内联使用 `'use client'`。

把 `'use server'` 或 `'use cache'` 放在文件顶部，可让指令作用于每个导出。把其中任一指令放在函数顶部，则只作用于该函数。

**TypeScript**

```ts title="app/data.ts" 
// File-level: applies to every export
'use cache'

export async function getUser(id: string) {
  return { id }
}
```

```tsx title="app/user.tsx" 
// Function-level: applies to this function only
export async function User() {
  'use cache'
  return <p>User</p>
}
```

**JavaScript**

```js title="app/data.js" 
// File-level: applies to every export
'use cache'

export async function getUser(id) {
  return { id }
}
```

```jsx title="app/user.js" 
// Function-level: applies to this function only
export async function User() {
  'use cache'
  return <p>User</p>
}
```

`'use server'` 和 `'use cache'` 应在服务器模块中声明，而不是在 `'use client'` 模块中。

要把 `'use server'` 或 `'use cache'` 函数导入客户端组件，请把指令放在服务器模块顶部。客户端组件拿到的只是一个引用，调用它会在服务器上执行该函数。

当指令只应作用于某个函数或组件时，把它放在函数内部。当它应作用于多个导出函数时，把它放在文件顶部，而不是重复声明。

被文件级 `'use server'` 或 `'use cache'` 指令覆盖的每个导出函数都必须是 `async` 的。

## 每条指令的要求

指令会对其覆盖的代码施加规则：

- **`'use client'`** 把其导出标记为服务器与客户端之间的边界。跨越该边界的客户端组件 props 必须是[可序列化](https://react.dev/reference/rsc/use-client#serializable-types)的。事件处理器这类普通函数无法跨越边界，但服务器函数可以以引用的形式跨越。
- **`'use server'`** 把其覆盖的函数标记为[服务器函数](../glossary.md#server-function)。服务器函数必须是 `async` 的。当从客户端组件调用时，其参数和返回值会通过网络序列化。客户端组件拿到的是在服务器上调用该函数的引用，而不是函数本身的代码。
- **`'use cache'`** 根据输入缓存其覆盖的函数或组件的输出。被缓存的函数和组件必须是 `async` 的。它们的参数和返回值必须可序列化，但被缓存代码原样透传、不做检查的不可序列化值除外。被缓存的代码不能直接读取 `cookies()`、`headers()` 或 `searchParams` 这类请求时 API。

在页面或布局文件的顶部使用 `'use cache'` 时，`generateMetadata` 和 `generateStaticParams` 这类导出函数必须是 `async` 的。

## 放置位置决定了缓存的内容

使用 `'use cache'` 时，放置位置决定了缓存条目的作用范围。把指令放在页面顶部会缓存页面的输出以及它导入的组件。把同一条指令放在某个数据函数内部，则只缓存该函数的结果。当一次数据请求承担了昂贵的计算时，应缓存该函数而不是整个页面。

使用 [`'use cache: remote'`](directives/use-cache-remote.md) 时，缓存条目由远程缓存处理器存储。条目越大，存储和网络成本可能越高。

- [use cache: private](directives/use-cache-private.md)：了解如何使用 "use cache: private" 指令缓存会访问运行时请求 API 的函数。
- [use cache: remote](directives/use-cache-remote.md)：了解如何使用 "use cache: remote" 指令，通过远程缓存处理器实现持久化的共享缓存。
- [use cache](directives/use-cache.md)：了解如何使用 "use cache" 指令在 Next.js 应用中缓存数据。
- [use client](directives/use-client.md)：了解如何使用 use client 指令在客户端渲染组件。
- [use server](directives/use-server.md)：了解如何使用 use server 指令在服务器上执行代码。
