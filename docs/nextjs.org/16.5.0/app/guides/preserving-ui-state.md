---
source_url: https://nextjs.org/docs/app/guides/preserving-ui-state
source_hash: sha256:077c6388478aac721783d4e53c806a78bc072a2457c09779b5944a51b74abda4
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Next.js 如何用 Activity 保留 UI 状态

> **Good to know:**
>
> 本指南假定已启用 [Cache Components](../getting-started/caching.md)。在你的 Next 配置文件中设置 [`cacheComponents: true`](../api-reference/config/next-config-js/cacheComponents.md) 即可启用。

在 Cache Components 之前，要在导航之间保留页面级状态，需要使用一些权宜之计，比如把状态提升到[共享布局](../getting-started/layouts-and-pages.md#nesting-layouts)中，或使用外部 store。有了 Cache Components，Next.js 开箱即用地保留状态和 DOM。

导航时 Next.js 不会卸载页面，而是用 React 的 [`<Activity>`](https://react.dev/reference/react/Activity) 组件把它们隐藏起来。Activity 会把 DOM 保留在文档中（用 `display: none` 隐藏），因此 React 状态和 DOM 状态都能保留：表单草稿、滚动位置、展开的 `<details>` 元素、视频播放进度等等。

Next.js 最多保留 3 条路由。超出之后，最旧的路由会被淘汰，并重新从零渲染。

> **Good to know:**
>
> 可以把 [`useRouter().bfcacheId`](../api-reference/functions/use-router.md#bfcacheid) 用作 [React `key`](https://react.dev/learn/preserving-and-resetting-state#option-2-resetting-state-with-a-key)：单个 `<Fragment key={bfcacheId}>` 就能在 push 或 replace 导航时（包括 `<Link>` 点击以及 `router.push` / `router.replace`）重置整个子树，同时在浏览器前进/后退时仍然恢复状态。`bfcacheId` 主要是一个迁移工具。对于新代码，优先使用下面按模式划分的重置方法。

## 选择保留什么

Activity 默认保留所有组件状态和 DOM 状态。某份状态该保留还是重置，取决于用户如何使用这个 UI。下面的示例展示了可以套用到其他具有相同状态或清理需求的组件上的模式。

### 可展开的 UI（下拉菜单、手风琴、面板）

当用户离开后再回来时，Activity 会保留可展开元素的展开/收起状态。

**何时保留：** 带展开分区的侧边栏、FAQ 手风琴或筛选面板。用户是有意设置好视图的，恢复它可以避免重新做一遍。

**何时重置：** 由点击按钮触发的下拉菜单或浮层。这些是临时交互，而不是持久的视图状态。回到页面时下拉菜单已经打开，对用户并不友好。

当 React 状态需要在隐藏时重置，就在 `useLayoutEffect` 清理函数中更新它。例如，下面这个下拉菜单会在 Activity 隐藏组件时关闭：

```tsx highlight={8-10}
'use client'

import { useLayoutEffect, useState } from 'react'

function SettingsDropdown() {
  const [isOpen, setIsOpen] = useState(false)

  useLayoutEffect(() => {
    return () => setIsOpen(false)
  }, [])

  return (
    <div>
      <button onClick={() => setIsOpen((open) => !open)}>Options</button>
      {isOpen && (
        <ul>
          <li>
            <button>Edit Profile</button>
          </li>
          <li>
            <button>Change Password</button>
          </li>
        </ul>
      )}
    </div>
  )
}
```

清理函数在 Activity 隐藏组件之前重置 `isOpen`，因此用户回来时下拉菜单是关闭的。

你也可以用 `Link` 的 [`onNavigate`](../api-reference/components/link.md#onnavigate) 回调，在点击导航链接时立即关闭下拉菜单。

#### 原生 popover

原生 popover 把打开状态保存在 DOM 中。在这个示例中，`useLayoutEffect` 清理函数调用 [`hidePopover()`](https://developer.mozilla.org/docs/Web/API/HTMLElement/hidePopover)，在 Activity 隐藏组件时关闭 popover。

```tsx highlight={9-12}
'use client'

import { useId, useLayoutEffect, useRef } from 'react'

function SettingsPopover() {
  const popoverId = useId()
  const popoverRef = useRef<HTMLDivElement>(null)

  useLayoutEffect(() => {
    const popover = popoverRef.current
    return () => popover?.hidePopover()
  }, [])

  return (
    <>
      <button popoverTarget={popoverId}>Options</button>
      <div id={popoverId} ref={popoverRef} popover="auto">
        <button>Edit Profile</button>
        <button>Change Password</button>
      </div>
    </>
  )
}
```

由于隐藏的页面仍留在 DOM 中，在多个页面间复用硬编码的 ID 可能会把按钮关联到错误的 popover。[`useId`](https://react.dev/reference/react/useId) 为每个组件实例提供唯一的 ID，让按钮始终与自己的 popover 关联。label、`aria-describedby` 和 `form` 属性所用的 ID 也是同理。对于没有独立表单的单选按钮组，请给每个实例各自的组名。

### 对话框与初始化逻辑

Activity 会保留对话框的打开/关闭状态。当 Activity 再次显示组件时，React 会重新运行它的 Effect，包括聚焦输入框之类的初始化逻辑。

**何时保留：** 用户正在操作的多步向导或设置面板。保留步骤和输入状态可以避免丢失进度。

**何时重置：** 用户返回时本应关闭的临时编辑对话框。

要在隐藏时重置打开/关闭状态，请像[下拉菜单示例](#expandable-ui-dropdowns-accordions-panels)那样使用 `useLayoutEffect` 清理函数。

对于通过 portal 渲染的受控对话框，在拥有该状态的组件中重置打开状态，如下拉菜单示例所示。

对于用 `showModal()` 打开的原生对话框，使用指向 `<dialog>` 元素的 ref，并在清理时调用 [`close()`](https://developer.mozilla.org/docs/Web/API/HTMLDialogElement/close)。这样 Activity 隐藏组件时对话框就会关闭。

```tsx highlight={3}
useLayoutEffect(() => {
  const dialog = dialogRef.current
  return () => dialog?.close()
}, [])
```

#### 用 URL 控制对话框

如果对话框应该在访问某个特定 URL 时打开，就从搜索参数推导它的状态。例如，下面这个对话框在 URL 包含 `?edit=true` 时打开：

```tsx highlight={11,20-22,26-29,31,36}
'use client'

import { useSearchParams, useRouter } from 'next/navigation'
import { Suspense, useEffect, useRef } from 'react'

function ProductTab() {
  const router = useRouter()

  return (
    <>
      <button onClick={() => router.push('?edit=true')}>Edit Product</button>
      <Suspense fallback={null}>
        <ProductDialog />
      </Suspense>
    </>
  )
}

function ProductDialog() {
  const searchParams = useSearchParams()
  const router = useRouter()
  const isDialogOpen = searchParams.get('edit') === 'true'
  const inputRef = useRef<HTMLInputElement>(null)

  useEffect(() => {
    if (isDialogOpen) {
      inputRef.current?.focus()
    }
  }, [isDialogOpen])

  if (!isDialogOpen) return null

  return (
    <dialog open>
      <input ref={inputRef} placeholder="Product name" />
      <button onClick={() => router.replace('?', { scroll: false })}>
        Close
      </button>
    </dialog>
  )
}
```

把按钮放在 [`Suspense` 边界](../api-reference/functions/use-search-params.md#prerendering)之外，可以让它在对话框读取搜索参数的同时被预渲染。[空回退](./streaming.md#choosing-a-fallback)可以避免在不打开对话框的 URL 上显示编辑器加载 UI。如果父级已经提供了合适的边界，可以省略本示例中的边界。

通过不带 `?edit=true` 的链接返回会关闭对话框。浏览器的前进/后退导航会恢复该历史记录对应的 URL，因此回到带 `?edit=true` 的 URL 时会再次打开它。

### 表单、输入与状态

Activity 在导航之间保留表单输入值（文本字段、已选选项、复选框状态）、提交结果和状态消息。

**何时保留：** 带筛选的搜索页、用户正在写的草稿，或有未保存更改的设置表单。保留输入状态是最大的 UX 收益之一，因为用户不会丢失已做的工作。

**何时重置：** 每次访问都应从零开始的“新建交易”流程，或者旧的成功/错误消息在新语境下会造成困惑的表单。

#### 提交后重置表单状态

设想一个用户创建新条目的页面。提交后，`router.push` 会导航到新记录。由于 Activity 保留了该页面，返回时表单里仍显示之前的名称。在事件处理器中重置状态，让表单保持干净：

```tsx highlight={13} title="app/new/page.tsx"
'use client'

import { useState } from 'react'
import { useRouter } from 'next/navigation'

export default function NewItemPage() {
  const [name, setName] = useState('')
  const router = useRouter()

  async function handleSubmit(e: React.SubmitEvent<HTMLFormElement>) {
    e.preventDefault()
    const item = await createItem({ name })
    setName('')
    router.push(`/items/${item.id}`)
  }

  return (
    <form onSubmit={handleSubmit}>
      <input value={name} onChange={(e) => setName(e.target.value)} />
      <button type="submit">Create</button>
    </form>
  )
}
```

#### 重置过期的状态消息

如果提交后你把某个状态写入 state 以渲染反馈消息，往往没有一个可靠的用户主动事件来清除它。

用户可能通过你无法控制的 `next/link` 元素导航离开，也可能使用浏览器控件。

返回表单时会显示过期的消息。在这种情况下，可以用 `useLayoutEffect` 清理函数重置表单和状态：

```tsx highlight={17-26}
'use client'

import { useState, useRef, useLayoutEffect } from 'react'

function ContactForm() {
  const [name, setName] = useState('')
  const [status, setStatus] = useState<'idle' | 'success'>('idle')
  const shouldReset = useRef(false)

  async function handleSubmit(e: React.SubmitEvent<HTMLFormElement>) {
    e.preventDefault()
    await sendMessage({ name })
    setStatus('success')
    shouldReset.current = true
  }

  // Reset stale success message when Activity hides this component
  useLayoutEffect(() => {
    return () => {
      if (shouldReset.current) {
        shouldReset.current = false
        setStatus('idle')
        setName('')
      }
    }
  }, [])

  return (
    <form onSubmit={handleSubmit}>
      <input value={name} onChange={(e) => setName(e.target.value)} />
      <button type="submit">Send</button>
      {status === 'success' && <p>Message sent!</p>}
    </form>
  )
}
```

`shouldReset` ref 确保清理只在成功提交后才执行。如果用户在写草稿途中没有提交就离开，他们的输入会被保留。

如果你使用 [`useActionState`](https://react.dev/reference/react/useActionState)，同样适用这种方法。关于如何给 reducer 添加 `RESET` action，请参阅 React 文档中的[重置状态](https://react.dev/reference/react/useActionState#reset-state)。想进一步了解用这些 hook 构建响应式交互，请参阅[构建交互式应用](./interactive-apps.md)指南。

**用回调 ref 重置非受控表单字段**

对于非受控输入，回调 ref 可以在 Activity 隐藏组件时调用 [`form.reset()`](https://developer.mozilla.org/docs/Web/API/HTMLFormElement/reset)。这会把输入恢复为默认值：

```tsx highlight={3-5}
'use client'

function resetOnHide(form: HTMLFormElement | null) {
  return () => form?.reset()
}

function ContactForm() {
  return (
    <form ref={resetOnHide}>
      <input name="email" />
      <input name="message" />
      <button type="submit">Send</button>
    </form>
  )
}
```

当回调变化时，React 会运行上一个 [ref 回调的清理函数](https://react.dev/reference/react-dom/components/common#ref-callback)。把 `resetOnHide` 定义在组件外部可以保持它稳定，这样重新渲染不会意外重置表单。

`form.reset()` 不会重置 React 状态。对于受控输入，请重置传给 `value` 或 `checked` 的状态，如上面的示例所示。

### 隐藏期间被更新的状态

在 Activity 让页面保持隐藏期间，状态可能发生变化。在开发环境中，当隐藏的页面变为可见时，Strict Mode 可能再次运行 Effect 清理函数。清理函数中的无条件重置可能会丢弃隐藏期间收到的更新。关于 Effect 生命周期的更多内容，参见[追踪 Effect 之前是否运行过](#tracking-whether-an-effect-has-run-before)。

例如，一个收件箱用 Effect 清理函数在用户离开时清除它的通知。收件箱隐藏期间来了一条新通知。如果返回时清理函数再次运行，它会在用户看到之前清除这条新通知。

改为在导航处理器中清除之前的通知：

```tsx highlight={11} title="app/inbox/navigation.tsx"
'use client'

import Link from 'next/link'

export function InboxNavigation({
  clearNotification,
}: {
  clearNotification: () => void
}) {
  return (
    <Link href="/settings" onNavigate={clearNotification}>
      Settings
    </Link>
  )
}
```

这样在通过该链接导航时清除通知。要覆盖浏览器控件和其他链接，请[从共享布局观察路由变化](../api-reference/functions/use-pathname.md#do-something-in-response-to-a-route-change)，并为即将离开的页面清除通知。

## 状态与身份验证

Activity 在导航之间保留组件本地状态（`useState`、DOM 输入值），包括身份验证发生变化时。这是 React 的标准行为：props 变化（例如收到新的用户）会触发重新渲染，但不会重置已存在的状态。一个用户写的草稿不应该被另一个用户看到。

对于登出流程，使用 `window.location.href` 而不是 `router.push` 会触发整页刷新，清除所有客户端状态。

要在用户变化时重置表单又不做整页刷新，可以按用户 ID 给它加 key。React 会为每个身份创建新的表单，登录或登出时也是如此。

```tsx
'use client'

import { useState } from 'react'

function UserScopedForm({ userId }: { userId: string | null }) {
  return <DraftForm key={userId} />
}

function DraftForm() {
  const [draft, setDraft] = useState('')

  return <textarea value={draft} onChange={(e) => setDraft(e.target.value)} />
}
```

## 全局样式

当来源组件被 Activity 隐藏时，页面级样式（CSS 变量、z-index、全局类）仍可能影响可见页面。你很可能希望在隐藏时禁用它们：隐藏页面的强调色或 z-index 覆盖不应泄漏到可见页面中。

使用回调 ref 切换样式表的 `media` 属性：

```tsx
<style
  ref={(style) => {
    if (style) style.media = '' // Enable when visible
    return () => {
      if (style) style.media = 'not all' // Disable when hidden
    }
  }}
>
  {`:root { --page-accent: blue; }`}
</style>
```

或者在管理多个 style 元素或更复杂的清理逻辑时使用 `useLayoutEffect`：

```tsx
'use client'

import { useLayoutEffect, useRef } from 'react'

function PageWithStyles() {
  const styleRef = useRef<HTMLStyleElement>(null)

  useLayoutEffect(() => {
    if (styleRef.current) styleRef.current.media = ''
    return () => {
      if (styleRef.current) styleRef.current.media = 'not all'
    }
  }, [])

  return <style ref={styleRef}>{`:root { --page-accent: blue; }`}</style>
}
```

当 Activity 隐藏组件时，清理函数设置 `media="not all"`，从而禁用该样式表。再次可见时，Effect 会重新运行并重置 `media` 以启用它。

### `:has` 选择器

[`:root:has(...)`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:has) 规则会根据其选择器应用样式。被选中的元素和被匹配的元素都不知道这层关系。这是合法的 CSS，但它绕过了 React 的数据流，把不相关的组件耦合在一起。

对于全局状态，优先使用由 React 拥有的 `data-*` 属性：

```tsx
<html data-modal-open={modalOpen ? "true" : undefined}>
```

```css
html[data-modal-open='true'] {
  overflow: hidden;
}
```

把 `:has()` 留给组件内部的局部父子样式：

```css
.card:has(img) {
  padding-top: 0;
}
```

这不只是 React 数据流或 Next.js 的问题。范围过宽的 `:has()` 选择器是真实的性能瓶颈。参见 MDN 上的[性能考量](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:has#performance_considerations)。

> **Good to know:**
>
> 如果隐藏的组件自己定义了全局 `:has` 规则，上一节中的开关会把它连同组件的其他样式一起禁用。

## 测试

被隐藏的 Activity 内容具有 `display: none`，但仍然留在文档中。这既适用于由 Cache Components 保留的路由，也适用于你直接用 `<Activity>` 隐藏的内容。它会影响使用 Playwright、Cypress 或 Puppeteer 等工具的端到端测试：

- **DOM 查询可能找到隐藏元素。** 选择器可能匹配到元素，而不管其是否可见。
- **与隐藏元素交互会失败或超时。** 大多数工具在交互前会等待元素可见，但等待并不能缩小一个同时匹配可见元素和隐藏元素的查询范围。Playwright 会把这种情况报告为 strict mode 违例。
- **断言可能匹配到隐藏内容。** 在断言元素存在时，要明确指定可见性。

### 使用能感知可见性的定位器

优先使用查询可访问性树的定位器，它会排除隐藏元素；或者在操作之前按可见性过滤匹配结果。在 Playwright 中，`getByRole` 查询默认排除隐藏元素：

```ts
// Good - getByRole excludes hidden elements by default
await page.getByRole('button', { name: 'Submit' }).click()
await page.getByRole('textbox', { name: 'Email' }).fill('test@example.com')
```

其他定位器，包括 `getByLabel`、`getByPlaceholder` 和 `.locator()`，可能匹配到隐藏元素。请显式按可见性过滤：

```ts
// Filter by visibility explicitly
await page
  .getByLabel('Email')
  .filter({ visible: true })
  .fill('test@example.com')
await page.getByPlaceholder('Search...').filter({ visible: true }).fill('query')
await page.locator('.product-card').filter({ visible: true }).first().click()
await page
  .locator('[data-testid="timer"]')
  .filter({ visible: true })
  .textContent()

// Avoid - may match hidden elements in Activity boundaries
await page.getByLabel('Email').fill('test@example.com')
await page.locator('.product-card').first().click()
```

`getByRole` 对 Activity、标签页导航、手风琴以及任何把隐藏内容留在 DOM 中的模式都足够健壮。它查询可访问性树，而可访问性树会排除隐藏元素。哪些定位器会匹配隐藏元素，因测试工具及其版本而异，所以请查阅你的工具文档中关于定位器和测试辅助函数的说明来确认。

## 在组件中使用 Activity

Cache Components 在路由层面自动使用 Activity，但你也可以在自己的组件中直接使用 `<Activity>`。这对于标签页、可展开面板，或任何你希望隐藏内容而不卸载它的 UI 都很有用。

### 预渲染隐藏内容

Activity 可以预渲染用户尚未看到的内容。隐藏的边界以较低的优先级渲染。结合 Suspense，这让你可以为用户接下来可能查看的内容预取数据。

服务器组件可以立即开始获取数据，并把 promise 传给客户端组件。客户端组件用 Activity 隐藏内容直到用户请求它，并在渲染时用 `use()` 解析 promise：

```tsx title="app/page.tsx"
import { Suspense } from 'react'
import { ExpandableComments } from './expandable-comments'

async function getCommentsData() {
  return db.comments.findMany()
}

export default function Page() {
  const commentsPromise = getCommentsData()

  return (
    <article>
      <h1>Post Title</h1>
      <p>Main content visible immediately...</p>

      <ExpandableComments commentsPromise={commentsPromise} />
    </article>
  )
}
```

```tsx title="app/expandable-comments.tsx"
'use client'

import { Activity, Suspense, useState, use } from 'react'

type Comment = { id: string; text: string; author: string }

export function ExpandableComments({
  commentsPromise,
}: {
  commentsPromise: Promise<Comment[]>
}) {
  const [expanded, setExpanded] = useState(false)

  return (
    <>
      <button onClick={() => setExpanded((e) => !e)}>
        {expanded ? 'Hide Comments' : 'Show Comments'}
      </button>

      <Activity mode={expanded ? 'visible' : 'hidden'}>
        <Suspense fallback={<CommentsSkeleton />}>
          <Comments commentsPromise={commentsPromise} />
        </Suspense>
      </Activity>
    </>
  )
}

function Comments({
  commentsPromise,
}: {
  commentsPromise: Promise<Comment[]>
}) {
  const comments = use(commentsPromise)
  return (
    <ul>
      {comments.map((c) => (
        <li key={c.id}>{c.text}</li>
      ))}
    </ul>
  )
}

function CommentsSkeleton() {
  return <div>Loading comments...</div>
}
```

服务器组件立即开始获取评论，并把 promise 传给 `ExpandableComments`。Activity 以较低优先级渲染隐藏内容。当用户点击 “Show Comments” 时，如果数据已就绪，评论会立即出现。否则 Suspense 会显示 `CommentsSkeleton`，直到请求完成。

### Effect 与媒体清理

当 Activity 隐藏内容时，React 会像卸载时那样运行 Effect 清理函数。这意味着只要你写了正确的清理逻辑，定时器、订阅和媒体播放都会自动暂停：

```tsx
'use client'

import { useEffect, useState } from 'react'

function LiveTimer() {
  const [count, setCount] = useState(0)

  useEffect(() => {
    const id = setInterval(() => setCount((c) => c + 1), 1000)
    return () => clearInterval(id) // Pauses when hidden
  }, [])

  return <p>Count: {count}</p>
}
```

对于 `<video>` 和 `<audio>` 这类媒体元素，`display: none` 不会停止播放。用 `useLayoutEffect` 添加显式清理：

```tsx
'use client'

import { useLayoutEffect, useRef } from 'react'

function VideoPlayer({ src }: { src: string }) {
  const videoRef = useRef<HTMLVideoElement>(null)

  useLayoutEffect(() => {
    const video = videoRef.current
    return () => {
      video?.pause() // Pauses when hidden, preserves playback position
    }
  }, [])

  return <video ref={videoRef} src={src} controls />
}
```

当组件再次可见时，Effect 会重新运行，而播放位置会保留，因为 DOM 节点从未被移除。

如果清理函数移除或更改了某个 DOM 属性，请在 Effect 的 setup 中恢复它。例如，下面的 Effect 在隐藏时释放视频的媒体资源，并在显示时恢复它的 source。它替换了上面 `VideoPlayer` 中的 Effect。

```tsx highlight={4,7-8}
useLayoutEffect(() => {
  const video = videoRef.current
  if (!video) return
  video.src = src
  return () => {
    video.pause()
    video.removeAttribute('src')
    video.load()
  }
}, [src])
```

释放 source 也会重置播放位置。如果你只需要停止播放，请使用前面的 `pause()` 示例来保留播放位置。

### 追踪 Effect 之前是否运行过

Effect 在每次从隐藏变为可见时都会运行，而不只是在初始挂载时。可以用一个 ref 记录 Effect 之前是否运行过：

```tsx
'use client'

import { useEffect, useRef } from 'react'

function TrackedComponent() {
  const hasRunRef = useRef(false)

  useEffect(() => {
    if (!hasRunRef.current) {
      hasRunRef.current = true
      console.log('Effect ran for the first time')
    } else {
      console.log('Effect ran again')
    }
  }, [])

  return <div>...</div>
}
```

这个 ref 在隐藏/显示循环之间持续存在。在开发环境中，[Strict Mode 会额外运行一次 setup 和 cleanup 循环](https://react.dev/reference/react/StrictMode#fixing-bugs-found-by-re-running-effects-in-development)，因此 `else` 分支也可能在初始挂载时执行。它记录的是 Effect 之前是否运行过，而不是是否发生过导航。请确保 setup 和 cleanup 可以安全地重复执行。

## 示例

[Activity Patterns Demo](https://react-activity-patterns.labs.vercel.dev)（[源码](https://github.com/nextjs/react-activity-patterns)）是一个启用了 Cache Components、包含三条路由的 Next.js 应用。在它们之间导航即可看到状态保留的实际效果：

- **Data** —— 在导航之间保持状态的可排序表格和可选中列表，以及一个在后台预渲染的评价区块
- **Forms** —— 具有可持久化 DOM 状态（`<details>`、复选框、文本输入）的筛选面板，以及一个提交后使用 `useLayoutEffect` 清理函数重置的订阅表单
- **Side Effects** —— 一个离开时暂停、返回时继续的实时定时器，以及一个会自动暂停并保留播放位置的视频播放器

## 相关

进一步了解 Cache Components 和保留 UI 状态。

- [缓存](../getting-started/caching.md)：了解如何在 Next.js 中缓存数据和 UI
- [迁移到 Cache Components](./migrating-to-cache-components.md)：了解如何在 Next.js 中从路由段配置迁移到 Cache Components。
