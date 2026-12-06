---
source_url: https://nextjs.org/docs/app/getting-started/fonts
source_hash: sha256:c5644ca7de974a192028084f89f6c566f6c524171066cdc43c9e3b836bccf649
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 字体优化

[`next/font`](../api-reference/components/font.md) 模块会自动优化你的字体并移除外部网络请求，从而提升隐私性和性能。

它包含对任意字体文件的**内置自托管**能力。这意味着你可以以最佳方式加载 Web 字体，且不会产生布局偏移。

要开始使用 `next/font`，请从 [`next/font/local`](#local-fonts) 或 [`next/font/google`](#google-fonts) 导入它，以合适的选项把它作为函数调用，并设置要应用该字体的元素的 `className`。例如：

**TypeScript**

```tsx highlight={1,3-5,9} title="app/layout.tsx" 
import { Geist } from 'next/font/google'

const geist = Geist({
  subsets: ['latin'],
})

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={geist.className}>
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx highlight={1,3-5,9} title="app/layout.js" 
import { Geist } from 'next/font/google'

const geist = Geist({
  subsets: ['latin'],
})

export default function Layout({ children }) {
  return (
    <html lang="en" className={geist.className}>
      <body>{children}</body>
    </html>
  )
}
```

字体的作用域限于使用它的组件。要把字体应用到整个应用，请把它添加到[根布局](../api-reference/file-conventions/layout.md#root-layout)。

## Google 字体

你可以自动自托管任意 Google Font。字体会作为静态资源包含在内，并从与你部署相同的域名提供，这意味着当用户访问你的站点时，浏览器不会向 Google 发送任何请求。

要开始使用 Google Font，请从 `next/font/google` 导入你选定的字体：

**TypeScript**

```tsx title="app/layout.tsx" 
import { Geist } from 'next/font/google'

const geist = Geist({
  subsets: ['latin'],
})

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" className={geist.className}>
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import { Geist } from 'next/font/google'

const geist = Geist({
  subsets: ['latin'],
})

export default function RootLayout({ children }) {
  return (
    <html lang="en" className={geist.className}>
      <body>{children}</body>
    </html>
  )
}
```

我们建议使用[可变字体](https://fonts.google.com/variablefonts)以获得最佳性能和灵活性。但如果无法使用可变字体，你需要指定字重：

**TypeScript**

```tsx highlight={4} title="app/layout.tsx" 
import { Roboto } from 'next/font/google'

const roboto = Roboto({
  weight: '400',
  subsets: ['latin'],
})

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" className={roboto.className}>
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx highlight={4} title="app/layout.js" 
import { Roboto } from 'next/font/google'

const roboto = Roboto({
  weight: '400',
  subsets: ['latin'],
})

export default function RootLayout({ children }) {
  return (
    <html lang="en" className={roboto.className}>
      <body>{children}</body>
    </html>
  )
}
```

## 本地字体

要使用本地字体，请从 `next/font/local` 导入 `localFont` 函数并指定本地字体文件的 [`src`](../api-reference/components/font.md#src)。路径相对于调用 `localFont` 的文件解析。字体可以存放在项目中的任何位置，包括 [`public`](../api-reference/file-conventions/public-folder.md) 文件夹，或与 `app` 文件夹放在同一目录。例如，要使用存放在 `app/fonts/` 中的字体：

**TypeScript**

```tsx title="app/layout.tsx" 
import localFont from 'next/font/local'

const myFont = localFont({
  src: './my-font.woff2',
})

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" className={myFont.className}>
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import localFont from 'next/font/local'

const myFont = localFont({
  src: './my-font.woff2',
})

export default function RootLayout({ children }) {
  return (
    <html lang="en" className={myFont.className}>
      <body>{children}</body>
    </html>
  )
}
```

如果你想为一个字体家族使用多个文件，`src` 可以是数组：

```js
const roboto = localFont({
  src: [
    {
      path: './Roboto-Regular.woff2',
      weight: '400',
      style: 'normal',
    },
    {
      path: './Roboto-Italic.woff2',
      weight: '400',
      style: 'italic',
    },
    {
      path: './Roboto-Bold.woff2',
      weight: '700',
      style: 'normal',
    },
    {
      path: './Roboto-BoldItalic.woff2',
      weight: '700',
      style: 'italic',
    },
  ],
})
```

## API 参考

阅读 API 参考以了解 Next.js Font 的完整特性

- [Font](../api-reference/components/font.md)：使用内置的 `next/font` loader 优化 Web 字体加载。
