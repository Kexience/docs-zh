---
source_url: https://nextjs.org/docs/app/guides/scripts
source_hash: sha256:6a74f198faf2a87a213a9fd869e4ae9da1c00f43d3a4b1d7d48f740344b23d4d
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何加载和优化脚本

### 布局脚本

要为多条路由加载第三方脚本，请导入 `next/script` 并把该脚本直接放进布局组件：

**TypeScript**

```tsx title="app/dashboard/layout.tsx" 
import Script from 'next/script'

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <>
      <section>{children}</section>
      <Script src="https://example.com/script.js" />
    </>
  )
}
```

**JavaScript**

```jsx title="app/dashboard/layout.js" 
import Script from 'next/script'

export default function DashboardLayout({ children }) {
  return (
    <>
      <section>{children}</section>
      <Script src="https://example.com/script.js" />
    </>
  )
}
```

当用户访问该文件夹路由（例如 `dashboard/page.js`）或其中任何嵌套路由（例如 `dashboard/settings/page.js`）时，会获取这个第三方脚本。Next.js 会确保该脚本**只加载一次**，即使用户在同一布局的多个路由之间跳转也如此。

### 应用脚本

要为所有路由加载第三方脚本，请导入 `next/script` 并把该脚本直接放进根布局：

**TypeScript**

```tsx title="app/layout.tsx" 
import Script from 'next/script'

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
      <Script src="https://example.com/script.js" />
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import Script from 'next/script'

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
      <Script src="https://example.com/script.js" />
    </html>
  )
}
```

当应用中*任何*路由被访问时，该脚本都会加载并执行。Next.js 会确保该脚本**只加载一次**，即使用户在多个页面之间跳转也如此。

> **建议：**
>
> 我们建议只在特定的页面或布局中包含第三方脚本，以尽量减少对性能的任何不必要影响。

### 策略

虽然 `next/script` 的默认行为允许你在任何页面或布局中加载第三方脚本，但你可以使用 `strategy` 属性微调其加载行为：

- `beforeInteractive`：在任何 Next.js 代码之前、以及页面发生任何水合之前加载脚本。
- `afterInteractive`：（**默认**）尽早加载脚本，但在页面发生部分水合之后。
- `lazyOnload`：在浏览器空闲时稍后加载脚本。
- `worker`：（实验性）在 Web Worker 中加载脚本。

关于每种策略及其使用场景的更多信息，请参阅 [`next/script`](../api-reference/components/script.md#strategy) API 参考文档。

### 将脚本卸载到 Web Worker（实验性）

> **警告：**
>
> `worker` 策略尚不稳定，也尚不支持 App Router。请谨慎使用。

使用 `worker` 策略的脚本会通过 [Partytown](https://partytown.qwik.dev/) 卸载到 Web Worker 中执行。这可以把主线程留给应用的其他代码，从而改善站点性能。

该策略仍处于实验阶段，只有当 `next.config.js` 中启用了 `nextScriptWorkers` 标志时才可使用：

```js title="next.config.js"
module.exports = {
  experimental: {
    nextScriptWorkers: true,
  },
}
```

然后运行开发服务器，Next.js 会引导你安装完成设置所需的包：

**pnpm**

```bash
pnpm dev
```

**npm**

```bash
npm run dev
```

**yarn**

```bash
yarn dev
```

**bun**

```bash
bun dev
```

你会看到类似这样的提示：请运行 `npm install @qwik.dev/partytown` 安装 Partytown

设置完成后，定义 `strategy="worker"` 会自动在你的应用中实例化 Partytown 并把脚本卸载到 Web Worker。

**TypeScript**

```tsx title="pages/home.tsx" 
import Script from 'next/script'

export default function Home() {
  return (
    <>
      <Script src="https://example.com/script.js" strategy="worker" />
    </>
  )
}
```

**JavaScript**

```jsx title="pages/home.js" 
import Script from 'next/script'

export default function Home() {
  return (
    <>
      <Script src="https://example.com/script.js" strategy="worker" />
    </>
  )
}
```

在 Web Worker 中加载第三方脚本需要考虑若干取舍。更多信息请参阅 Partytown 的[取舍](https://partytown.qwik.dev/trade-offs)文档。

### 内联脚本

Script 组件同样支持内联脚本，即不从外部文件加载的脚本。可以把 JavaScript 放在花括号中编写：

```jsx
<Script id="show-banner">
  {`document.getElementById('banner').classList.remove('hidden')`}
</Script>
```

或者使用 `dangerouslySetInnerHTML` 属性：

```jsx
<Script
  id="show-banner"
  dangerouslySetInnerHTML={{
    __html: `document.getElementById('banner').classList.remove('hidden')`,
  }}
/>
```

> **警告：**
>
> 内联脚本必须指定 `id` 属性，Next.js 才能跟踪并优化该脚本。

### 执行附加代码

Script 组件可以配合事件处理器，在特定事件发生后执行附加代码：

- `onLoad`：脚本加载完成后执行代码。
- `onReady`：脚本加载完成后执行代码，并且每次组件挂载时都执行。
- `onError`：脚本加载失败时执行代码。

这些处理器只有在[客户端组件](../getting-started/server-and-client-components.md)内导入并使用 `next/script` 时才有效。要创建客户端入口点，请在文件顶部、任何导入之前添加 `"use client"`：

**TypeScript**

```tsx title="app/page.tsx" 
'use client'

import Script from 'next/script'

export default function Page() {
  return (
    <>
      <Script
        src="https://example.com/script.js"
        onLoad={() => {
          console.log('Script has loaded')
        }}
      />
    </>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
'use client'

import Script from 'next/script'

export default function Page() {
  return (
    <>
      <Script
        src="https://example.com/script.js"
        onLoad={() => {
          console.log('Script has loaded')
        }}
      />
    </>
  )
}
```

关于每个事件处理器的更多信息与示例，请参阅 [`next/script`](../api-reference/components/script.md#onload) API 参考。

### 附加属性

有许多可以赋给 `<script>` 元素的 DOM 属性并不被 Script 组件使用，例如 [`nonce`](https://developer.mozilla.org/docs/Web/HTML/Global_attributes/nonce) 或[自定义数据属性](https://developer.mozilla.org/docs/Web/HTML/Global_attributes/data-*)。包含任何附加属性时，它们都会被自动转发到最终包含在 HTML 中的、经过优化的 `<script>` 元素上。

**TypeScript**

```tsx title="app/page.tsx" 
import Script from 'next/script'

export default function Page() {
  return (
    <>
      <Script
        src="https://example.com/script.js"
        id="example-script"
        nonce="XUENAJFW"
        data-test="script"
      />
    </>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Script from 'next/script'

export default function Page() {
  return (
    <>
      <Script
        src="https://example.com/script.js"
        id="example-script"
        nonce="XUENAJFW"
        data-test="script"
      />
    </>
  )
}
```

## API 参考

进一步了解 next/script API。

- [Script 组件](../api-reference/components/script.md)：使用内置的 `next/script` 组件优化 Next.js 应用中的第三方脚本。
