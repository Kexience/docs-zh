---
source_url: https://nextjs.org/docs/app/guides/tailwind-v3-css
source_hash: sha256:8d8eef904bbe6b10b6c3981589a16cd7e70df4bf10bb9e9d9130e5ac452656bc
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何在 Next.js 应用中安装 Tailwind CSS v3

本指南将带你了解如何在 Next.js 应用中安装 [Tailwind CSS v3](https://v3.tailwindcss.com/)。

> **Good to know:**
>
> 最新的 Tailwind 4 配置方式，请参阅 [Tailwind CSS 配置说明](../getting-started/css.md#tailwind-css)。

## 安装 Tailwind v3

安装 Tailwind CSS 及其对等依赖，然后运行 `init` 命令生成 `tailwind.config.js` 和 `postcss.config.js` 文件：

**pnpm**

```bash
pnpm add -D tailwindcss@^3 postcss autoprefixer
npx tailwindcss init -p
```

**npm**

```bash
npm install -D tailwindcss@^3 postcss autoprefixer
npx tailwindcss init -p
```

**yarn**

```bash
yarn add -D tailwindcss@^3 postcss autoprefixer
npx tailwindcss init -p
```

**bun**

```bash
bun add -D tailwindcss@^3 postcss autoprefixer
bunx tailwindcss init -p
```

## 配置 Tailwind v3

在 `tailwind.config.js` 文件中配置模板路径：

```js title="tailwind.config.js"
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './app/**/*.{js,ts,jsx,tsx,mdx}',
    './pages/**/*.{js,ts,jsx,tsx,mdx}',
    './components/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

在全局 CSS 文件中添加 Tailwind 指令：

```css title="app/globals.css"
@tailwind base;
@tailwind components;
@tailwind utilities;
```

在根布局中导入该 CSS 文件：

**TypeScript**

```tsx title="app/layout.tsx" 
import './globals.css'

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import './globals.css'

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
```

## 使用类名

安装 Tailwind CSS 并添加全局样式后，你就可以在应用中使用 Tailwind 的工具类。

**TypeScript**

```tsx title="app/page.tsx" 
export default function Page() {
  return <h1 className="text-3xl font-bold underline">Hello, Next.js!</h1>
}
```

**JavaScript**

```jsx title="app/page.js" 
export default function Page() {
  return <h1 className="text-3xl font-bold underline">Hello, Next.js!</h1>
}
```

## 与 Turbopack 一起使用

从 Next.js 13.1 开始，[Turbopack](https://turbo.build/pack/docs/features/css#tailwind-css) 已支持 Tailwind CSS 和 PostCSS。
