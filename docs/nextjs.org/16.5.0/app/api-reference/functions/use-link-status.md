---
source_url: https://nextjs.org/docs/app/api-reference/functions/use-link-status
source_hash: sha256:6859df01be7674000e2d123162f5c0b30010f449b55d5314822aaa7c80ea3abc
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# useLinkStatus

`useLinkStatus` 钩子让你跟踪 `<Link>` 的**待定**状态。可用它在导航完成期间提供细微的行内反馈，例如在被点击的链接上显示微光效果。更推荐使用 `loading.js` 提供路由级回退，以及使用预取来实现即时跳转。

`useLinkStatus` 在以下情况很有用：

- [预取](../../getting-started/linking-and-navigating.md#prefetching)被禁用或仍在进行，这意味着导航被阻塞。
- 目标路由是动态的，**并且**不包含可让导航即时完成的 [`loading.js`](../file-conventions/loading.md) 文件。

**TypeScript**

```tsx title="app/hint.tsx" 
'use client'

import Link from 'next/link'
import { useLinkStatus } from 'next/link'

function Hint() {
  const { pending } = useLinkStatus()
  return (
    <span aria-hidden className={`link-hint ${pending ? 'is-pending' : ''}`} />
  )
}

export default function Header() {
  return (
    <header>
      <Link href="/dashboard" prefetch={false}>
        <span className="label">Dashboard</span> <Hint />
      </Link>
    </header>
  )
}
```

**JavaScript**

```jsx title="app/hint.js" 
'use client'

import Link from 'next/link'
import { useLinkStatus } from 'next/link'

function Hint() {
  const { pending } = useLinkStatus()
  return (
    <span aria-hidden className={`link-hint ${pending ? 'is-pending' : ''}`} />
  )
}

export default function Header() {
  return (
    <header>
      <Link href="/dashboard" prefetch={false}>
        <span className="label">Dashboard</span> <Hint />
      </Link>
    </header>
  )
}
```

> **Good to know:**
>
> - `useLinkStatus` 必须在 `Link` 组件的后代组件内使用
> - 当 `Link` 组件上设置了 `prefetch={false}` 时，此钩子最为有用
> - 如果链接的路由已被预取，则会跳过待定状态
> - 快速连续点击多个链接时，只显示最后一个链接的待定状态
> - 此钩子不支持 Pages Router，并且始终返回 `{ pending: false }`
> - 行内指示器很容易造成布局偏移。更推荐使用固定尺寸、始终渲染的提示元素并切换其不透明度，或使用动画。

## 你可能不需要 `useLinkStatus`

在添加行内反馈之前，请考虑：

- 目标路由是静态的且在生产环境中已被预取，因此待定阶段可能被跳过。
- 该路由有 `loading.js` 文件，可通过路由级回退实现即时跳转。

导航通常很快。当你发现某个跳转较慢时，可以把 `useLinkStatus` 当作快速补丁，然后逐步通过预取或 `loading.js` 回退来修复根本原因。

## 参数

```tsx
const { pending } = useLinkStatus()
```

`useLinkStatus` 不接受任何参数。

## 返回值

`useLinkStatus` 返回一个只包含单个属性的对象：

| 属性 | 类型 | 说明 |
| -------- | ------- | -------------------------------------------- |
| pending  | boolean | 在历史记录更新前为 `true`，更新后为 `false` |

## 示例

### 行内链接提示

添加一个细微、不影响布局的固定尺寸提示，在预取尚未完成时确认点击。

**TypeScript**

```tsx title="app/components/loading-indicator.tsx" 
'use client'

import { useLinkStatus } from 'next/link'

export default function LoadingIndicator() {
  const { pending } = useLinkStatus()
  return (
    <span aria-hidden className={`link-hint ${pending ? 'is-pending' : ''}`} />
  )
}
```

```tsx title="app/shop/layout.tsx" 
import Link from 'next/link'
import LoadingIndicator from './components/loading-indicator'

const links = [
  { href: '/shop/electronics', label: 'Electronics' },
  { href: '/shop/clothing', label: 'Clothing' },
  { href: '/shop/books', label: 'Books' },
]

function Menubar() {
  return (
    <div>
      {links.map((link) => (
        <Link key={link.label} href={link.href}>
          <span className="label">{link.label}</span> <LoadingIndicator />
        </Link>
      ))}
    </div>
  )
}

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <div>
      <Menubar />
      {children}
    </div>
  )
}
```

**JavaScript**

```jsx title="app/components/loading-indicator.js" 
'use client'

import { useLinkStatus } from 'next/link'

export default function LoadingIndicator() {
  const { pending } = useLinkStatus()
  return (
    <span aria-hidden className={`link-hint ${pending ? 'is-pending' : ''}`} />
  )
}
```

```jsx title="app/shop/layout.js" 
import Link from 'next/link'
import LoadingIndicator from './components/loading-indicator'

const links = [
  { href: '/shop/electronics', label: 'Electronics' },
  { href: '/shop/clothing', label: 'Clothing' },
  { href: '/shop/books', label: 'Books' },
]

function Menubar() {
  return (
    <div>
      {links.map((link) => (
        <Link key={link.label} href={link.href}>
          <span className="label">{link.label}</span> <LoadingIndicator />
        </Link>
      ))}
    </div>
  )
}

export default function Layout({ children }) {
  return (
    <div>
      <Menubar />
      {children}
    </div>
  )
}
```

## 优雅处理快速导航

如果跳转到新路由很快，用户可能会看到不必要的提示闪烁。要改善用户体验并仅在导航耗时较长时显示提示，一种方法是添加初始动画延迟（例如 100ms），并让动画以不可见状态开始（例如 `opacity: 0`）。

```css title="app/styles/global.css"
.link-hint {
  display: inline-block;
  width: 0.6em;
  height: 0.6em;
  margin-left: 0.25rem;
  border-radius: 9999px;
  background: currentColor;
  opacity: 0;
  visibility: hidden; /* reserve space without showing the hint */
}

.link-hint.is-pending {
  /* Animation 1: fade in after 100ms and keep final opacity */
  /* Animation 2: subtle pulsing while pending */
  visibility: visible;
  animation-name: fadeIn, pulse;
  animation-duration: 200ms, 1s;
  /* Appear only if navigation actually takes time */
  animation-delay: 100ms, 100ms;
  animation-timing-function: ease, ease-in-out;
  animation-iteration-count: 1, infinite;
  animation-fill-mode: forwards, none;
}

@keyframes fadeIn {
  to {
    opacity: 0.35;
  }
}
@keyframes pulse {
  50% {
    opacity: 0.15;
  }
}
```

## 版本历史

| 版本 | 变更 |
| --------- | --------------------------- |
| `v15.3.0` | `useLinkStatus` introduced. |

## 后续步骤

阅读 API 参考，进一步了解本页提到的功能。

- [Link Component](../components/link.md)：使用内置的 `next/link` 组件实现快速的客户端导航。
- [loading.js](../file-conventions/loading.md)：loading.js 文件的 API 参考。
