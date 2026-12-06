---
source_url: https://nextjs.org/docs/app/api-reference/components/font
source_hash: sha256:b585ab3e79e50dd8098758ead23bcf91776ecf340e93ddf7cba6291a07dee822
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Font 模块

[`next/font`](./font.md) 会自动优化你的字体（包括自定义字体），并移除外部网络请求，以提升隐私与性能。

它为任意字体文件提供**内置的自动自托管**。这意味着你可以以最佳方式加载 Web 字体，而不会产生[布局偏移](https://web.dev/articles/cls)。

你也可以方便地使用所有 [Google Fonts](https://fonts.google.com/)。CSS 和字体文件在构建时下载，并与其他静态资源一起自托管。**浏览器不会向 Google 发送任何请求。**

**TypeScript**

```tsx title="app/layout.tsx" 
import { Inter } from 'next/font/google'

// If loading a variable font, you don't need to specify the font weight
const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
})

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" className={inter.className}>
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import { Inter } from 'next/font/google'

// If loading a variable font, you don't need to specify the font weight
const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
})

export default function RootLayout({ children }) {
  return (
    <html lang="en" className={inter.className}>
      <body>{children}</body>
    </html>
  )
}
```

> **🎥 Watch:**
>
> 进一步了解如何使用 `next/font` → [YouTube（6 分钟）](https://www.youtube.com/watch?v=L8_98i_bMMA)。

## 参考

| 键                                         | `font/google` | `font/local` | 类型                       | 是否必需          |
| ------------------------------------------- | ------------- | ------------ | -------------------------- | ----------------- |
| [`src`](#src)                               | ✗             | ✓            | 字符串或对象数组 | 是               |
| [`weight`](#weight)                         | ✓             | ✓            | 字符串或数组            | 必需/可选 |
| [`style`](#style)                           | ✓             | ✓            | 字符串或数组            | -                 |
| [`subsets`](#subsets)                       | ✓             | ✗            | 字符串数组           | -                 |
| [`axes`](#axes)                             | ✓             | ✗            | 字符串数组           | -                 |
| [`display`](#display)                       | ✓             | ✓            | 字符串                     | -                 |
| [`preload`](#preload)                       | ✓             | ✓            | 布尔值                    | -                 |
| [`fallback`](#fallback)                     | ✓             | ✓            | 字符串数组           | -                 |
| [`adjustFontFallback`](#adjustfontfallback) | ✓             | ✓            | 布尔值或字符串          | -                 |
| [`variable`](#variable)                     | ✓             | ✓            | 字符串                     | -                 |
| [`declarations`](#declarations)             | ✗             | ✓            | 对象数组           | -                 |

### `src`

字体文件的路径，可以是字符串，也可以是对象数组（类型为 `Array<{path: string, weight?: string, style?: string}>`），相对于调用字体加载函数的目录。

用于 `next/font/local`

- 必需

示例：

- `src:'./fonts/my-font.woff2'`，其中 `my-font.woff2` 位于 `app` 目录下名为 `fonts` 的目录中
- `src:[{path: './inter/Inter-Thin.ttf', weight: '100',},{path: './inter/Inter-Regular.ttf',weight: '400',},{path: './inter/Inter-Bold-Italic.ttf', weight: '700',style: 'italic',},]`
- 如果在 `app/page.tsx` 中使用 `src:'../styles/fonts/my-font.ttf'` 调用字体加载函数，那么 `my-font.ttf` 位于项目根目录的 `styles/fonts` 中

### `weight`

字体的 [`weight`](https://fonts.google.com/knowledge/glossary/weight)，可取值如下：

- 一个字符串，可取该特定字体支持的各个字重值，如果它是[可变](https://fonts.google.com/variablefonts)字体则也可以是一个范围
- 一个字重值数组，用于非[可变 Google 字体](https://fonts.google.com/variablefonts)的情况。仅适用于 `next/font/google`。

用于 `next/font/google` 和 `next/font/local`

- 如果使用的字体**不是**[可变](https://fonts.google.com/variablefonts)字体，则为必需

示例：

- `weight: '400'`：单个字重值的字符串——对于字体 [`Inter`](https://fonts.google.com/specimen/Inter?query=inter)，可选值为 `'100'`、`'200'`、`'300'`、`'400'`、`'500'`、`'600'`、`'700'`、`'800'`、`'900'` 或 `'variable'`，其中 `'variable'` 是默认值
- `weight: '100 900'`：用于可变字体，表示 `100` 到 `900` 之间的范围字符串
- `weight: ['100','400','900']`：用于非可变字体，包含 3 个可能值的数组

### `style`

字体的 [`style`](https://developer.mozilla.org/docs/Web/CSS/font-style)，可取值如下：

- 一个字符串[值](https://developer.mozilla.org/docs/Web/CSS/font-style#values)，默认值为 `'normal'`
- 一个样式值数组，用于非[可变 Google 字体](https://fonts.google.com/variablefonts)的情况。仅适用于 `next/font/google`。

用于 `next/font/google` 和 `next/font/local`

- 可选

示例：

- `style: 'italic'`：字符串——对 `next/font/google` 可以是 `normal` 或 `italic`
- `style: 'oblique'`：字符串——对 `next/font/local` 可取任意值，但应符合[标准字体样式](https://developer.mozilla.org/docs/Web/CSS/font-style)
- `style: ['italic','normal']`：用于 `next/font/google` 的包含 2 个值的数组——取值来自 `normal` 和 `italic`

### `subsets`

字体的 [`subsets`](https://fonts.google.com/knowledge/glossary/subsetting)，由一组字符串值定义，每个值是你希望[预加载](./font.md#specifying-a-subset)的子集名称。当 [`preload`](#preload) 选项为 true（默认值）时，通过 `subsets` 指定的字体会在 head 中注入一个 link preload 标签。

用于 `next/font/google`

- 可选

示例：

- `subsets: ['latin']`：包含子集 `latin` 的数组

你可以在所用字体对应的 Google Fonts 页面上找到所有子集的列表。

### `axes`

有些可变字体带有额外的 `axes` 可以包含进来。默认只包含字重，以减小文件体积。`axes` 的可取值取决于具体字体。

用于 `next/font/google`

- 可选

示例：

- `axes: ['slnt']`：为 `Inter` 可变字体指定值 `slnt` 的数组，该字体带有 `slnt` 作为额外的 `axes`，如[此处](https://fonts.google.com/variablefonts?vfquery=inter#font-families)所示。你可以在 [Google 可变字体页面](https://fonts.google.com/variablefonts#font-families)上使用筛选器并查看 `wght` 之外的轴，从而找到你的字体支持的 `axes` 值

### `display`

字体的 [`display`](https://developer.mozilla.org/docs/Web/CSS/@font-face/font-display)，可取字符串[值](https://developer.mozilla.org/docs/Web/CSS/@font-face/font-display#values) `'auto'`、`'block'`、`'swap'`、`'fallback'` 或 `'optional'`，默认值为 `'swap'`。

用于 `next/font/google` 和 `next/font/local`

- 可选

示例：

- `display: 'optional'`：赋值为 `optional` 的字符串

### `preload`

一个布尔值，指定是否应[预加载](./font.md#preloading)该字体。默认为 `true`。

一次调用加载的每个字体文件都共享这一设置，因为它们会成为共享同一个 `font-family` 的一组 `@font-face` 规则。

用于 `next/font/google` 和 `next/font/local`

- 可选

示例：

- `preload: false`

### `fallback`

字体无法加载时使用的回退字体。一个由回退字体组成的字符串数组，没有默认值。

- 可选

用于 `next/font/google` 和 `next/font/local`

示例：

- `fallback: ['system-ui', 'arial']`：把回退字体设为 `system-ui` 或 `arial` 的数组

### `adjustFontFallback`

- 对于 `next/font/google`：一个布尔值，设置是否应使用自动回退字体来减少[累积布局偏移](https://web.dev/cls/)。默认为 `true`。
- 对于 `next/font/local`：一个字符串或布尔值 `false`，设置是否应使用自动回退字体来减少[累积布局偏移](https://web.dev/cls/)。可取值为 `'Arial'`、`'Times New Roman'` 或 `false`。默认为 `'Arial'`。

用于 `next/font/google` 和 `next/font/local`

- 可选

示例：

- `adjustFontFallback: false`：用于 `next/font/google`
- `adjustFontFallback: 'Times New Roman'`：用于 `next/font/local`

### `variable`

一个字符串值，用于定义在以 [CSS 变量方式](#css-variables)应用样式时使用的 CSS 变量名。

用于 `next/font/google` 和 `next/font/local`

- 可选

示例：

- `variable: '--my-font'`：声明 CSS 变量 `--my-font`

### `declarations`

一个由字体面[描述符](https://developer.mozilla.org/docs/Web/CSS/@font-face#descriptors)键值对组成的数组，用于进一步定义生成的 `@font-face`。

设置 `font-family` 会替换 Next.js 生成的名字。请让该值与导出的常量保持一致，这样 `className` 和 CSS 变量引用的就是同一个字体族。

```ts title="app/fonts.ts"
import localFont from 'next/font/local'

export const myFont = localFont({
  src: './my-font.woff2',
  declarations: [{ prop: 'font-family', value: 'myFont' }],
})
```

用于 `next/font/local`

- 可选

示例：

- `declarations: [{ prop: 'ascent-override', value: '90%' }]`

## 示例

## Google Fonts

要使用 Google 字体，请从 `next/font/google` 以函数形式导入它。我们建议使用[可变字体](https://fonts.google.com/variablefonts)，以获得最佳性能和灵活性。

**TypeScript**

```tsx title="app/layout.tsx" 
import { Inter } from 'next/font/google'

// If loading a variable font, you don't need to specify the font weight
const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
})

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" className={inter.className}>
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import { Inter } from 'next/font/google'

// If loading a variable font, you don't need to specify the font weight
const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
})

export default function RootLayout({ children }) {
  return (
    <html lang="en" className={inter.className}>
      <body>{children}</body>
    </html>
  )
}
```

如果你无法使用可变字体，就**必须指定字重**：

**TypeScript**

```tsx title="app/layout.tsx" 
import { Roboto } from 'next/font/google'

const roboto = Roboto({
  weight: '400',
  subsets: ['latin'],
  display: 'swap',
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

```jsx title="app/layout.js" 
import { Roboto } from 'next/font/google'

const roboto = Roboto({
  weight: '400',
  subsets: ['latin'],
  display: 'swap',
})

export default function RootLayout({ children }) {
  return (
    <html lang="en" className={roboto.className}>
      <body>{children}</body>
    </html>
  )
}
```

你可以使用数组来指定多个字重和/或样式：

```jsx title="app/layout.js"
const roboto = Roboto({
  weight: ['400', '700'],
  style: ['normal', 'italic'],
  subsets: ['latin'],
  display: 'swap',
})
```

> **Good to know:**
>
> 字体名包含多个单词时使用下划线（\_）。例如 `Roboto Mono` 应导入为 `Roboto_Mono`。

### 指定子集

Google Fonts 会自动进行[子集化](https://fonts.google.com/knowledge/glossary/subsetting)。这会减小字体文件体积并提升性能。你需要定义希望预加载哪些子集。如果在 [`preload`](./font.md#preload) 为 `true` 时未指定任何子集，会产生警告。

可以通过在函数调用中添加子集来完成：

**TypeScript**

```tsx title="app/layout.tsx" 
const inter = Inter({ subsets: ['latin'] })
```

**JavaScript**

```jsx title="app/layout.js" 
const inter = Inter({ subsets: ['latin'] })
```

更多信息请参阅 [Font API 参考](./font.md)。

## 使用多个字体

你可以在应用中导入并使用多个字体。有两种做法。

第一种做法是创建一个导出字体的工具函数，导入它，并在需要的地方应用其 `className`。这样可以确保字体只在被渲染时才预加载：

**TypeScript**

```ts title="app/fonts.ts" 
import { Inter, Roboto_Mono } from 'next/font/google'

export const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
})

export const roboto_mono = Roboto_Mono({
  subsets: ['latin'],
  display: 'swap',
})
```

```tsx title="app/layout.tsx" 
import { inter } from './fonts'

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={inter.className}>
      <body>
        <div>{children}</div>
      </body>
    </html>
  )
}
```

```tsx title="app/page.tsx" 
import { roboto_mono } from './fonts'

export default function Page() {
  return (
    <>
      <h1 className={roboto_mono.className}>My page</h1>
    </>
  )
}
```

**JavaScript**

```js title="app/fonts.js" 
import { Inter, Roboto_Mono } from 'next/font/google'

export const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
})

export const roboto_mono = Roboto_Mono({
  subsets: ['latin'],
  display: 'swap',
})
```

```jsx title="app/layout.js" 
import { inter } from './fonts'

export default function Layout({ children }) {
  return (
    <html lang="en" className={inter.className}>
      <body>
        <div>{children}</div>
      </body>
    </html>
  )
}
```

```jsx title="app/page.js" 
import { roboto_mono } from './fonts'

export default function Page() {
  return (
    <>
      <h1 className={roboto_mono.className}>My page</h1>
    </>
  )
}
```

在上面的示例中，`Inter` 会全局应用，而 `Roboto Mono` 可以按需导入和应用。

另一种做法是创建一个 [CSS 变量](./font.md#variable)，并与你偏好的 CSS 方案配合使用：

**TypeScript**

```tsx title="app/layout.tsx" 
import { Inter, Roboto_Mono } from 'next/font/google'

const inter = Inter({
  subsets: ['latin'],
  variable: '--font-inter',
  display: 'swap',
})

const roboto_mono = Roboto_Mono({
  subsets: ['latin'],
  variable: '--font-roboto-mono',
  display: 'swap',
})

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" className={`${inter.variable} ${roboto_mono.variable}`}>
      <body>
        <h1>My App</h1>
        <div>{children}</div>
      </body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import { Inter, Roboto_Mono } from 'next/font/google'

const inter = Inter({
  subsets: ['latin'],
  variable: '--font-inter',
  display: 'swap',
})

const roboto_mono = Roboto_Mono({
  subsets: ['latin'],
  variable: '--font-roboto-mono',
  display: 'swap',
})

export default function RootLayout({ children }) {
  return (
    <html lang="en" className={`${inter.variable} ${roboto_mono.variable}`}>
      <body>
        <h1>My App</h1>
        <div>{children}</div>
      </body>
    </html>
  )
}
```

```css title="app/global.css"
html {
  font-family: var(--font-inter);
}

h1 {
  font-family: var(--font-roboto-mono);
}
```

在上面的示例中，`Inter` 会全局应用，而所有 `<h1>` 标签都会使用 `Roboto Mono` 样式。

> **Recommendation:**
>
> 请谨慎使用多个字体，因为每个新字体都是客户端需要额外下载的资源。

### 本地字体

导入 `next/font/local` 并指定本地字体文件的 `src`。我们建议使用[可变字体](https://fonts.google.com/variablefonts)，以获得最佳性能和灵活性。

**TypeScript**

```tsx title="app/layout.tsx" 
import localFont from 'next/font/local'

// Font files can be colocated inside of `app`
const myFont = localFont({
  src: './my-font.woff2',
  display: 'swap',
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

// Font files can be colocated inside of `app`
const myFont = localFont({
  src: './my-font.woff2',
  display: 'swap',
})

export default function RootLayout({ children }) {
  return (
    <html lang="en" className={myFont.className}>
      <body>{children}</body>
    </html>
  )
}
```

如果你想为同一个字体族使用多个文件，`src` 可以是数组：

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

更多信息请参阅 [Font API 参考](./font.md)。

### 与 Tailwind CSS 配合使用

`next/font` 通过 [CSS 变量](./font.md#css-variables)与 [Tailwind CSS](https://tailwindcss.com/) 无缝集成。

在下面的示例中，我们使用 `next/font/google` 中的 `Inter` 和 `Roboto_Mono` 字体（你可以使用任意 Google 字体或本地字体）。使用 `variable` 选项为这些字体分别定义 CSS 变量名，例如 `inter` 和 `roboto_mono`。然后应用 `inter.variable` 和 `roboto_mono.variable`，把这些 CSS 变量包含到 HTML 文档中。

> **Good to know:**
>
> 你可以根据偏好、样式需求或项目要求，把这些变量加到 `<html>` 或 `<body>` 标签上。

**TypeScript**

```tsx title="app/layout.tsx" 
import { Inter, Roboto_Mono } from 'next/font/google'

const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
  variable: '--font-inter',
})

const roboto_mono = Roboto_Mono({
  subsets: ['latin'],
  display: 'swap',
  variable: '--font-roboto-mono',
})

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html
      lang="en"
      className={`${inter.variable} ${roboto_mono.variable} antialiased`}
    >
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import { Inter, Roboto_Mono } from 'next/font/google'

const inter = Inter({
  subsets: ['latin'],
  display: 'swap',
  variable: '--font-inter',
})

const roboto_mono = Roboto_Mono({
  subsets: ['latin'],
  display: 'swap',
  variable: '--font-roboto-mono',
})

export default function RootLayout({ children }) {
  return (
    <html
      lang="en"
      className={`${inter.variable} ${roboto_mono.variable} antialiased`}
    >
      <body>{children}</body>
    </html>
  )
}
```

最后，把该 CSS 变量添加到你的 [Tailwind CSS 配置](../../getting-started/css.md#tailwind-css)：

```css title="global.css"
@import 'tailwindcss';

@theme inline {
  --font-sans: var(--font-inter);
  --font-mono: var(--font-roboto-mono);
}
```

### Tailwind CSS v3

```js title="tailwind.config.js"
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './pages/**/*.{js,ts,jsx,tsx}',
    './components/**/*.{js,ts,jsx,tsx}',
    './app/**/*.{js,ts,jsx,tsx}',
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['var(--font-inter)'],
        mono: ['var(--font-roboto-mono)'],
      },
    },
  },
  plugins: [],
}
```

现在你可以使用 `font-sans` 和 `font-mono` 工具类把字体应用到元素上。

```html
<p class="font-sans ...">The quick brown fox ...</p>
<p class="font-mono ...">The quick brown fox ...</p>
```

### 应用样式

你可以通过三种方式应用字体样式：

- [`className`](#classname)
- [`style`](#style-1)
- [CSS 变量](#css-variables)

#### `className`

返回加载字体的只读 CSS `className`，可传给 HTML 元素。

```tsx
<p className={inter.className}>Hello, Next.js!</p>
```

#### `style`

返回加载字体的只读 CSS `style` 对象，可传给 HTML 元素，其中包含 `style.fontFamily`，用于访问字体族名称和回退字体。

```tsx
<p style={inter.style}>Hello World</p>
```

#### CSS 变量

如果你想在外部样式表中设置样式并在那里指定额外的选项，请使用 CSS 变量方式。

除了导入字体，还要导入定义了 CSS 变量的 CSS 文件，并按如下方式设置字体加载对象的 variable 选项：

**TypeScript**

```tsx title="app/page.tsx" 
import { Inter } from 'next/font/google'
import styles from '../styles/component.module.css'

const inter = Inter({
  variable: '--font-inter',
})
```

**JavaScript**

```jsx title="app/page.js" 
import { Inter } from 'next/font/google'
import styles from '../styles/component.module.css'

const inter = Inter({
  variable: '--font-inter',
})
```

要使用该字体，请把要设置样式的文本的父容器 `className` 设为字体加载器的 `variable` 值，并把文本的 `className` 设为外部 CSS 文件中的 `styles` 属性。

**TypeScript**

```tsx title="app/page.tsx" 
<main className={inter.variable}>
  <p className={styles.text}>Hello World</p>
</main>
```

**JavaScript**

```jsx title="app/page.js" 
<main className={inter.variable}>
  <p className={styles.text}>Hello World</p>
</main>
```

在 `component.module.css` CSS 文件中按如下方式定义 `text` 选择器类：

```css title="styles/component.module.css"
.text {
  font-family: var(--font-inter);
  font-weight: 200;
  font-style: italic;
}
```

在上面的示例中，文本 `Hello World` 使用 `Inter` 字体以及生成的字体回退来设置样式，并带有 `font-weight: 200` 和 `font-style: italic`。

### 使用字体定义文件

每次调用 `localFont` 或 Google 字体函数时，该字体都会在应用中以一个实例的形式托管。因此，如果你需要在多个地方使用同一个字体，应该在一处加载它，并在需要的地方导入相关的字体对象。可以通过字体定义文件来实现。

例如，在应用目录根部的 `styles` 文件夹中创建一个 `fonts.ts` 文件。

然后，按如下方式指定字体定义：

**TypeScript**

```ts title="styles/fonts.ts" 
import { Inter, Lora, Source_Sans_3 } from 'next/font/google'
import localFont from 'next/font/local'

// define your variable fonts
const inter = Inter()
const lora = Lora()
// define 2 weights of a non-variable font
const sourceCodePro400 = Source_Sans_3({ weight: '400' })
const sourceCodePro700 = Source_Sans_3({ weight: '700' })
// define a custom local font where GreatVibes-Regular.ttf is stored in the styles folder
const greatVibes = localFont({ src: './GreatVibes-Regular.ttf' })

export { inter, lora, sourceCodePro400, sourceCodePro700, greatVibes }
```

**JavaScript**

```js title="styles/fonts.js" 
import { Inter, Lora, Source_Sans_3 } from 'next/font/google'
import localFont from 'next/font/local'

// define your variable fonts
const inter = Inter()
const lora = Lora()
// define 2 weights of a non-variable font
const sourceCodePro400 = Source_Sans_3({ weight: '400' })
const sourceCodePro700 = Source_Sans_3({ weight: '700' })
// define a custom local font where GreatVibes-Regular.ttf is stored in the styles folder
const greatVibes = localFont({ src: './GreatVibes-Regular.ttf' })

export { inter, lora, sourceCodePro400, sourceCodePro700, greatVibes }
```

现在你可以在代码中这样使用这些定义：

**TypeScript**

```tsx title="app/page.tsx" 
import { inter, lora, sourceCodePro700, greatVibes } from '../styles/fonts'

export default function Page() {
  return (
    <div>
      <p className={inter.className}>Hello world using Inter font</p>
      <p style={lora.style}>Hello world using Lora font</p>
      <p className={sourceCodePro700.className}>
        Hello world using Source_Sans_3 font with weight 700
      </p>
      <p className={greatVibes.className}>My title in Great Vibes font</p>
    </div>
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import { inter, lora, sourceCodePro700, greatVibes } from '../styles/fonts'

export default function Page() {
  return (
    <div>
      <p className={inter.className}>Hello world using Inter font</p>
      <p style={lora.style}>Hello world using Lora font</p>
      <p className={sourceCodePro700.className}>
        Hello world using Source_Sans_3 font with weight 700
      </p>
      <p className={greatVibes.className}>My title in Great Vibes font</p>
    </div>
  )
}
```

为了更便于在代码中访问字体定义，你可以在 `tsconfig.json` 或 `jsconfig.json` 文件中定义路径别名，如下所示：

```json title="tsconfig.json"
{
  "compilerOptions": {
    "paths": {
      "@/fonts": ["./styles/fonts"]
    }
  }
}
```

现在你可以按如下方式导入任意字体定义：

**TypeScript**

```tsx title="app/about/page.tsx" 
import { greatVibes, sourceCodePro400 } from '@/fonts'
```

**JavaScript**

```jsx title="app/about/page.js" 
import { greatVibes, sourceCodePro400 } from '@/fonts'
```

### 预加载

在站点某个页面上调用字体函数时，该字体并不会全局可用，也不会在所有路由上预加载。字体会根据使用它的文件类型，只在相关路由上预加载：

- 如果它是[独立页面](../file-conventions/page.md)，则只在该页面独立的路由上预加载。
- 如果它是[布局](../file-conventions/layout.md)，则在该布局包裹的所有路由上预加载。
- 如果它是[根布局](../file-conventions/layout.md#root-layout)，则会在所有路由上预加载。

## 版本变更

| 版本   | 变更                                                               |
| --------- | --------------------------------------------------------------------- |
| `v13.2.0` | `@next/font` 重命名为 `next/font`。不再需要安装。 |
| `v13.0.0` | 新增 `@next/font`。                                               |
