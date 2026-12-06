---
source_url: https://nextjs.org/docs/app/guides/preventing-flash-before-hydration
source_hash: sha256:ca9c3734b94b5d1ee04cf512c04db4a541c1842d885a1a8a561870ffddd73ee0
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何防止水合前的内容闪烁

在服务端渲染期间，用户的偏好、浏览器设置和客户端存储都不可用。服务器会输出一个合理的默认值，但依赖仅客户端状态（语言环境、时区、主题、持久化的交互）的 UI 可能需要在浏览器中更新。如果在浏览器完成绘制之后再修正，就会产生无样式内容闪烁（FOUC）。

针对这个问题，有几种常见做法：

- 客户端组件最初在服务端和客户端渲染出不同的值，会导致水合错误。
- 在水合之后于 `useEffect` 中更新状态可以避免该错误，但可能引入可见的闪烁，并多出一次渲染。
- 只在服务端渲染意味着完全放弃针对客户端的格式化。

使用在浏览器解析 HTML 时同步执行的**内联脚本**，你可以在**首次绘制之前**更新 DOM。本指南涵盖日期、主题和持久化的 UI 状态。

## 示例

配套的[演示](https://preventing-flash-before-hydration.labs.vercel.dev/)（[源码](https://github.com/nextjs/preventing-flash-before-hydration)）使用 `LANG=ja_JP.UTF-8` 构建，以模拟服务端与客户端的语言环境不一致。你可以对比：

- 内联脚本格式化日期，无闪烁、无水合错误
- 直接调用 `toLocaleDateString()` 的客户端组件，会显示水合错误
- 使用惰性 `useState` 初始化函数把展开的分区持久化到 `localStorage` 的手风琴

使用 Chrome DevTools 的 [Sensors](https://developer.chrome.com/docs/devtools/sensors) 覆盖你的语言环境（例如 `ru-RU`），看看每种做法表现如何。

## 日期与格式化

像 `2026-06-15T18:00:00Z` 这样的 UTC 时间戳代表一个固定的时间点，但它在展示时如何格式化取决于用户的语言环境和时区。服务端的 `toLocaleDateString()` 和 `Intl.DateTimeFormat` 使用服务器的设置，可能与用户的不一致。

### 问题所在

一个自然的做法是用客户端组件来格式化日期：

**TypeScript**

```tsx title="app/components/event-date.tsx" 
'use client'

export function EventDate({ date }: { date: string }) {
  return <p>{new Date(date).toLocaleDateString()}</p>
}
```

**JavaScript**

```jsx title="app/components/event-date.js" 
'use client'

export function EventDate({ date }) {
  return <p>{new Date(date).toLocaleDateString()}</p>
}
```

在 SSR 期间，`toLocaleDateString()` 在 Node.js 中运行，并使用服务器的语言环境格式化（例如 `6/15/2026`）。水合时，React 会在浏览器中重新执行组件，产出用户语言环境的格式（例如 `2026/6/15`）。React 检测到不一致，抛出水合错误，用户就会看到闪烁。

你可以用 `useEffect` 在水合后更新日期来绕开这个问题，但用户仍然会先看到服务端格式化的日期。服务器组件可以完全避开这个错误，但日期会永久固定为服务器的语言环境。

> **Good to know:**
>
> 如果你的机器语言环境与浏览器一致，这个问题在本地开发时很容易被忽略。请让开发服务器的 `TZ` 和 `LANG` 与浏览器不同，以便尽早发现不一致（例如 `TZ=UTC LANG=ja_JP.UTF-8 next dev`）。`TZ=UTC` 是个不错的默认值，因为大多数服务器都运行在 UTC 下。

### 用内联脚本修复

当浏览器格式化的日期必须在 React 加载之前就可见时，使用这种做法。如果服务端格式化的值或占位内容可以接受，参见[渲染客户端专属内容](#rendering-client-specific-content)。

1. 服务端用它自己的语言环境把日期渲染进一个 `<p>`。
2. 在该元素之后放置一个 `<script>`（通过 [`dangerouslySetInnerHTML`](https://react.dev/reference/react-dom/components/common#dangerously-setting-the-inner-html)）。浏览器会在解析 HTML 期间、首次绘制之前**同步**执行它。
3. 给该元素加上 [`suppressHydrationWarning`](https://react.dev/reference/react-dom/client/hydrateRoot#suppressing-unavoidable-hydration-mismatch-errors)，因为内联脚本在 React 水合之前就改变了文本。参见下文的[理解 `suppressHydrationWarning`](#understanding-suppresshydrationwarning)。

**TypeScript**

```tsx title="app/events/page.tsx" 
import { getEvent } from '@/app/lib/events'

export default async function Page() {
  const event = await getEvent('nextjs-conf')

  return (
    <section>
      <h1>{event.name}</h1>
      <p id="event-date" suppressHydrationWarning>
        {new Date(event.date).toLocaleDateString()}
      </p>
      <script
        dangerouslySetInnerHTML={{
          __html: `document.getElementById("event-date").textContent=new Date("${event.date}").toLocaleDateString()`,
        }}
      />
    </section>
  )
}
```

**JavaScript**

```jsx title="app/events/page.js" 
import { getEvent } from '@/app/lib/events'

export default async function Page() {
  const event = await getEvent('nextjs-conf')

  return (
    <section>
      <h1>{event.name}</h1>
      <p id="event-date" suppressHydrationWarning>
        {new Date(event.date).toLocaleDateString()}
      </p>
      <script
        dangerouslySetInnerHTML={{
          __html: `document.getElementById("event-date").textContent=new Date("${event.date}").toLocaleDateString()`,
        }}
      />
    </section>
  )
}
```

这对整页加载（直接访问、刷新）有效。对于通过 `<Link>` 的客户端导航，参见[提取可复用组件](#extracting-a-reusable-component)。

### 理解 `suppressHydrationWarning`

当 React 水合并发现文本不一致时：

- **没有 `suppressHydrationWarning`**：React 会把它当作水合错误，并从最近的错误或 Suspense 边界开始进行客户端渲染来恢复。这会导致闪烁，而且**该边界内其他组件上的内联脚本修正会丢失**，因为 React 重建 DOM 时脚本不会重新执行。
- **有 `suppressHydrationWarning`**：React 保留 DOM 中现有的内容，丢弃客户端为该元素输出的结果。DOM 说了算。

内联脚本在 React 水合之前就把正确的值放进了 DOM。即使对服务器组件，React 在水合时也会把 DOM 与 RSC payload 对比，而内联脚本已经改变了文本。`suppressHydrationWarning` 告诉 React 接受 DOM，而不是 payload。

### 提取可复用组件

通过 DOM 更新插入的脚本不会在浏览器中执行。在客户端导航时，React 会根据 RSC payload 渲染组件，脚本不会运行。把这个组件做成客户端组件即可解决：`toLocaleDateString()` 在软导航时直接在浏览器中运行，而内联脚本负责硬导航。[`useId`](https://react.dev/reference/react/useId) 会为每个实例生成稳定且唯一的 ID。

在开发环境中，渲染出 `<script>` 标签时 React 还会给出警告。要避免这一点，可以把脚本包在一个辅助组件里：在服务端设置 `type="text/javascript"`，在客户端设置 `type="text/plain"`。给这个辅助组件标记 `'use client'`，这样当它被服务器组件直接导入时也能正常工作。类型不一致由 `suppressHydrationWarning` 处理。

**TypeScript**

```tsx title="app/components/inline-script.tsx" 
'use client'

export function InlineScript({ html }: { html: string }) {
  return (
    <script
      type={typeof window === 'undefined' ? 'text/javascript' : 'text/plain'}
      suppressHydrationWarning
      dangerouslySetInnerHTML={{ __html: html }}
    />
  )
}
```

**JavaScript**

```jsx title="app/components/inline-script.js" 
'use client'

export function InlineScript({ html }) {
  return (
    <script
      type={typeof window === 'undefined' ? 'text/javascript' : 'text/plain'}
      suppressHydrationWarning
      dangerouslySetInnerHTML={{ __html: html }}
    />
  )
}
```

> **Good to know:**
>
> [`useServerInsertedHTML`](../api-reference/functions/use-server-inserted-html.md) 也能避免该警告，但它在这里无法替代 `InlineScript`。它会把脚本插入到组件标记之前，因此脚本会在 `<time>` 元素出现之前运行。它更适合作用于整个文档的脚本，例如[主题](#themes)中的主题脚本。

**TypeScript**

```tsx title="app/components/local-date.tsx" 
'use client'

import { useId } from 'react'
import { InlineScript } from './inline-script'

export function LocalDate({
  date,
  options,
}: {
  date: string
  options?: Intl.DateTimeFormatOptions
}) {
  const id = useId()

  return (
    <>
      <time id={id} dateTime={date} suppressHydrationWarning>
        {new Date(date).toLocaleDateString(undefined, options)}
      </time>
      <InlineScript
        html={`{var n=document.getElementById("${id}");if(n)n.textContent=new Date("${date}").toLocaleDateString(undefined,${JSON.stringify(options)})}`}
      />
    </>
  )
}
```

**JavaScript**

```jsx title="app/components/local-date.js" 
'use client'

import { useId } from 'react'
import { InlineScript } from './inline-script'

export function LocalDate({ date, options }) {
  const id = useId()

  return (
    <>
      <time id={id} dateTime={date} suppressHydrationWarning>
        {new Date(date).toLocaleDateString(undefined, options)}
      </time>
      <InlineScript
        html={`{var n=document.getElementById("${id}");if(n)n.textContent=new Date("${date}").toLocaleDateString(undefined,${JSON.stringify(options)})}`}
      />
    </>
  )
}
```

- **硬导航**（初始加载、刷新）：脚本在解析 HTML 期间执行并修正日期。`suppressHydrationWarning` 让 React 接受 DOM。
- **客户端导航**（通过 `<Link>`）：`toLocaleDateString()` 作为客户端组件渲染的一部分在浏览器中运行。脚本是 `text/plain`，会被忽略。

**TypeScript**

```tsx title="app/events/page.tsx" 
import { LocalDate } from '@/app/components/local-date'
import { getEvent } from '@/app/lib/events'

export default async function Page() {
  const event = await getEvent('nextjs-conf')

  return (
    <section>
      <h1>{event.name}</h1>
      <LocalDate
        date={event.date}
        options={{ year: 'numeric', month: 'long', day: 'numeric' }}
      />
    </section>
  )
}
```

**JavaScript**

```jsx title="app/events/page.js" 
import { LocalDate } from '@/app/components/local-date'
import { getEvent } from '@/app/lib/events'

export default async function Page() {
  const event = await getEvent('nextjs-conf')

  return (
    <section>
      <h1>{event.name}</h1>
      <LocalDate
        date={event.date}
        options={{ year: 'numeric', month: 'long', day: 'numeric' }}
      />
    </section>
  )
}
```

> **Good to know:**
>
> - 使用带 `dateTime` 属性的 [`<time>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/time) 元素，这样搜索引擎和屏幕阅读器不管显示文本是什么都能解析 ISO 字符串。
> - 使用 `dangerouslySetInnerHTML` 的内联脚本会被不允许 `'unsafe-inline'` 的严格[内容安全策略](https://developer.mozilla.org/en-US/docs/Web/HTTP/CSP)阻止。如果你的应用使用了 CSP，需要添加 [nonce](./content-security-policy.md)。

## 主题

你的页面可能是用默认主题（例如浅色）服务端渲染的，但用户已经在 `localStorage` 中保存了深色模式偏好。同样的内联脚本技巧仍然适用：读取该值，并在浏览器绘制之前设置 `<html>` 上的 `data-theme` 属性。

**TypeScript**

```tsx title="app/layout.tsx" 
export default function RootLayout({ children }: LayoutProps<'/'>) {
  return (
    <html lang="en" data-theme="light" suppressHydrationWarning>
      <head>
        <script
          dangerouslySetInnerHTML={{
            __html: `(function(){try{var t=localStorage.getItem("theme");if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}})()`,
          }}
        />
      </head>
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
export default function RootLayout({ children }) {
  return (
    <html lang="en" data-theme="light" suppressHydrationWarning>
      <head>
        <script
          dangerouslySetInnerHTML={{
            __html: `(function(){try{var t=localStorage.getItem("theme");if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}})()`,
          }}
        />
      </head>
      <body>{children}</body>
    </html>
  )
}
```

```css title="app/globals.css"
[data-theme='light'] {
  --background: #ffffff;
  --foreground: #000000;
}

[data-theme='dark'] {
  --background: #0a0a0a;
  --foreground: #ededed;
}
```

脚本在 `<head>` 中运行，因此在任何内容绘制之前就应用了正确的主题。`try/catch` 处理 `localStorage` 不可用的情况。

> **Good to know:**
>
> 你也可以在客户端组件中从 [`useServerInsertedHTML`](../api-reference/functions/use-server-inserted-html.md) 返回主题脚本，并借助一个 `useRef` 标志让它只插入一次。这样可以避免脚本警告，但脚本只在初始文档上运行。对主题来说这没问题，因为它在 `<html>` 上设置的属性会在导航之间持续存在。

### 把主题存到 cookie 中

与 `localStorage` 不同，cookie 会随每个请求发送，所以服务端*可以*用 [`cookies()`](../api-reference/functions/cookies.md) 读取它。但在根布局中读取它会让整个应用退出静态预渲染（在 [Cache Components](../api-reference/config/next-config-js/cacheComponents.md) 下，还会强制该布局下每个段都阻塞）。为了让页面以通用默认值保持静态预渲染又能避免闪烁，改为在内联脚本中读取 cookie：

**TypeScript**

```tsx title="app/layout.tsx" 
export default function RootLayout({ children }: LayoutProps<'/'>) {
  return (
    <html lang="en" data-theme="light" suppressHydrationWarning>
      <head>
        <script
          dangerouslySetInnerHTML={{
            __html: `(function(){try{var m=document.cookie.match(/(?:^|; )theme=([^;]*)/);if(m)document.documentElement.setAttribute("data-theme",decodeURIComponent(m[1]))}catch(e){}})()`,
          }}
        />
      </head>
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
export default function RootLayout({ children }) {
  return (
    <html lang="en" data-theme="light" suppressHydrationWarning>
      <head>
        <script
          dangerouslySetInnerHTML={{
            __html: `(function(){try{var m=document.cookie.match(/(?:^|; )theme=([^;]*)/);if(m)document.documentElement.setAttribute("data-theme",decodeURIComponent(m[1]))}catch(e){}})()`,
          }}
        />
      </head>
      <body>{children}</body>
    </html>
  )
}
```

要切换主题，请在 `<html>` 上设置该属性，并把选择持久化到 cookie：

```js
const theme = 'dark'
document.documentElement.setAttribute('data-theme', theme)
document.cookie = `theme=${encodeURIComponent(theme)}; path=/; max-age=31536000; SameSite=Lax`
```

## 与 React 状态同步

当客户端组件管理交互状态时（例如哪个手风琴分区是展开的），React 的初始状态必须与内联脚本设置的 DOM 一致。请使用**惰性状态初始化函数**，让它从与脚本相同的来源读取。

**TypeScript**

```tsx title="app/components/accordion.tsx" 
'use client'

import { useState, useCallback } from 'react'
import { InlineScript } from './inline-script'

const STORAGE_KEY = 'open-section'

const sections = [
  {
    id: 'setup',
    title: 'Setup',
    content: 'Install dependencies and create your project.',
  },
  {
    id: 'usage',
    title: 'Usage',
    content: 'Import the component and pass your data.',
  },
  {
    id: 'deploy',
    title: 'Deploy',
    content: 'Push to your Git provider and deploy.',
  },
]

const DEFAULT_ID = sections[0].id
const SECTION_IDS = sections.map((s) => s.id)

export function Accordion() {
  const [openId, setOpenId] = useState(() => {
    if (typeof window === 'undefined') return DEFAULT_ID
    return localStorage.getItem(STORAGE_KEY) ?? DEFAULT_ID
  })

  const handleToggle = useCallback(
    (id: string) => (e: React.ToggleEvent<HTMLDetailsElement>) => {
      if (e.newState === 'open') {
        setOpenId(id)
        localStorage.setItem(STORAGE_KEY, id)
      }
    },
    []
  )

  return (
    <div>
      {sections.map((section) => (
        <details
          key={section.id}
          name="accordion"
          id={`section-${section.id}`}
          open={openId === section.id}
          onToggle={handleToggle(section.id)}
        >
          <summary>{section.title}</summary>
          <p>{section.content}</p>
        </details>
      ))}
      <InlineScript
        html={`{var id=localStorage.getItem("${STORAGE_KEY}")??"${DEFAULT_ID}";${JSON.stringify(SECTION_IDS)}.forEach(function(s){var el=document.getElementById("section-"+s);if(el){if(s===id)el.setAttribute("open","");else el.removeAttribute("open")}})}`}
      />
    </div>
  )
}
```

**JavaScript**

```jsx title="app/components/accordion.js" 
'use client'

import { useState, useCallback } from 'react'
import { InlineScript } from './inline-script'

const STORAGE_KEY = 'open-section'

const sections = [
  {
    id: 'setup',
    title: 'Setup',
    content: 'Install dependencies and create your project.',
  },
  {
    id: 'usage',
    title: 'Usage',
    content: 'Import the component and pass your data.',
  },
  {
    id: 'deploy',
    title: 'Deploy',
    content: 'Push to your Git provider and deploy.',
  },
]

const DEFAULT_ID = sections[0].id
const SECTION_IDS = sections.map((s) => s.id)

export function Accordion() {
  const [openId, setOpenId] = useState(() => {
    if (typeof window === 'undefined') return DEFAULT_ID
    return localStorage.getItem(STORAGE_KEY) ?? DEFAULT_ID
  })

  const handleToggle = useCallback(
    (id) => (e) => {
      if (e.newState === 'open') {
        setOpenId(id)
        localStorage.setItem(STORAGE_KEY, id)
      }
    },
    []
  )

  return (
    <div>
      {sections.map((section) => (
        <details
          key={section.id}
          name="accordion"
          id={`section-${section.id}`}
          open={openId === section.id}
          onToggle={handleToggle(section.id)}
        >
          <summary>{section.title}</summary>
          <p>{section.content}</p>
        </details>
      ))}
      <InlineScript
        html={`{var id=localStorage.getItem("${STORAGE_KEY}")??"${DEFAULT_ID}";${JSON.stringify(SECTION_IDS)}.forEach(function(s){var el=document.getElementById("section-"+s);if(el){if(s===id)el.setAttribute("open","");else el.removeAttribute("open")}})}`}
      />
    </div>
  )
}
```

内联脚本和惰性 `useState` 初始化函数都从 `localStorage` 读取。两者始终一致，因此 React 的初始状态与 DOM 匹配。

## 在开发环境中重新应用属性

内联脚本在解析期间设置属性，这对生产构建来说已经足够。但在开发环境中，[React 的 Strict Mode](https://react.dev/reference/react/StrictMode) 会重新挂载组件一次以暴露 bug，而在那次重新挂载时，它会把 `<html>`、`<head>` 和 `<body>` 重置为只保留它从 JSX 管理的属性，从而清除脚本设置的那个属性。页面随后就会在没有该属性的情况下渲染，忽略了这个值的真实来源。

一种修复方式是：完全不用内联脚本，按没有它时的做法来处理。在客户端读取已存储的值，并在拥有主题的组件中，于[绘制之前](#why-not-useeffect)运行的 [`useLayoutEffect`](https://react.dev/reference/react/useLayoutEffect) 里应用它：

```tsx title="app/components/theme-toggle.tsx"
'use client'

import { useLayoutEffect } from 'react'

export function ThemeToggle() {
  // Re-apply after React clears it on the dev remount. This is a no-op in production.
  useLayoutEffect(() => {
    const theme = localStorage.getItem('theme')
    if (theme) document.documentElement.setAttribute('data-theme', theme)
  }, [])

  function toggle() {
    const next =
      (localStorage.getItem('theme') ?? 'light') === 'dark' ? 'light' : 'dark'
    localStorage.setItem('theme', next)
    document.documentElement.setAttribute('data-theme', next)
  }

  return <button onClick={toggle}>Toggle theme</button>
}
```

## 何时使用其他方式

如果浏览器可以复用服务端生成的值，就[把它作为 prop 传入](../getting-started/server-and-client-components.md#passing-data-from-server-to-client-components)。只有当浏览器专属的值需要在首次绘制之前可见时，才使用内联脚本。

| 场景                                                              | 做法                                                                                                                                                                                                   |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 日期依赖请求数据（cookies、headers）                              | 使用 [`headers()`](../api-reference/functions/headers.md) 或 [`cookies()`](../api-reference/functions/cookies.md) 读取请求数据并在服务端格式化                                                   |
| 日期实时更新（倒计时器、时钟）                                    | 在服务端和客户端使用相同的初始值，然后[在 effect 中更新它](https://nextjs.org/docs/messages/blocking-prerender-current-time-client#move-into-effect-or-event-handler)                                                    |
| 页面已经是完全动态的                                              | 在服务端使用 `Accept-Language` 请求头格式化日期                                                                                                                                                       |
| 在语言之间翻译内容                                                | 使用[国际化](./internationalization.md)，配合按语言环境的静态构建或动态渲染                                                                                                               |
| 浏览器专属内容可以等到水合                                        | 显示[服务端渲染的回退](#rendering-client-specific-content)                                                                                                                                            |
| UI 订阅了会变化的浏览器值，例如网络状态                           | 使用[带服务端快照的 `useSyncExternalStore`](https://react.dev/reference/react/useSyncExternalStore#adding-support-for-server-rendering)，让水合从服务端渲染的值开始 |

### 渲染客户端专属内容

如果服务端格式化的日期在首次绘制时有用，可以把它作为[仅浏览器组件](./single-page-applications.md#rendering-components-only-in-the-browser)的回退显示出来。在服务端计算一次这个标签：

```jsx title="app/page.js"
import { LocalDateWithFallback } from '@/app/components/browser-date'

export default function Page() {
  const date = '2026-06-15T18:00:00Z'
  const serverLabel = new Date(date).toLocaleDateString()

  return <LocalDateWithFallback date={date} serverLabel={serverLabel} />
}
```

在回退中不加修改地使用这个标签。`use(browser())` 解析完成后，浏览器会格式化自己的版本：

```jsx title="app/components/browser-date.js"
'use client'

import { Suspense, use } from 'react'
import { browser } from 'react-dom'

function BrowserDate({ date }) {
  use(browser())

  return <time dateTime={date}>{new Date(date).toLocaleDateString()}</time>
}

export function LocalDateWithFallback({ date, serverLabel }) {
  return (
    <Suspense fallback={<time dateTime={date}>{serverLabel}</time>}>
      <BrowserDate date={date} />
    </Suspense>
  )
}
```

当 React 替换回退时，日期可能发生变化。如果浏览器格式化的日期必须在首次绘制时可见，请使用[内联脚本](#fixing-it-with-an-inline-script)。对于[在点击之后才加载并首次渲染](./lazy-loading.md#loading-on-interaction)的组件，没有可供该组件水合的服务端渲染内容。

### 为什么不用 `useEffect`？

React 的[两趟渲染示例](https://react.dev/reference/react/useEffect#displaying-different-content-on-the-server-and-the-client)在服务端和水合期间使用同一个占位内容，然后在 effect 中更新它。用户会在 effect 运行之前看到占位内容。在 effect 中同步设置状态还会增加一次渲染，并触发 [`react-hooks/set-state-in-effect`](https://react.dev/reference/eslint-plugin-react-hooks/lints/set-state-in-effect)。

`useLayoutEffect` 在绘制之前、但在水合之后运行。它能防止水合与绘制之间的闪烁，但不能防止 HTML 到达与 React 水合之间的闪烁。在慢速连接下，浏览器会在 React 加载完成之前就绘制服务端 HTML。而内联脚本在 HTML **解析**期间运行，那时 React 还没参与进来。

### 为什么不在请求时从 headers 或 cookies 读取？

用 `await headers()` 读取 `Accept-Language` 可以让服务端按请求格式化。在 Cache Components 下，你可以只把日期包进 Suspense 回退，让页面其余部分保持静态。但你得显示回退而不是立即显示内容，而且 `Accept-Language` 不包含时区信息。

## 下一步

- 当你需要基于请求数据格式化时，[读取 cookies](../api-reference/functions/cookies.md)或 [headers](../api-reference/functions/headers.md)。
- 为多语言支持[配置国际化](./internationalization.md)。
- 其他常见的造成水合不一致的原因及其解决方案，参见 [React 水合错误](https://nextjs.org/docs/messages/react-hydration-error)。
