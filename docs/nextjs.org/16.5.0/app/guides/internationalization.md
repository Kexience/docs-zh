---
source_url: https://nextjs.org/docs/app/guides/internationalization
source_hash: sha256:c6209c5829e24e93f4254185b9851cd9b2c43ee736f7573cf4acb79aa48d2f19
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 国际化

Next.js 让你可以配置内容的路由与渲染，以支持多种语言。让站点适应不同区域设置包括翻译内容（本地化）与国际化路由。

## 术语

- **区域设置（Locale）：** 一组语言与格式偏好的标识符。通常包含用户的首选语言，也可能包含其地理区域。
  - `en-US`：美国使用的英语
  - `nl-NL`：荷兰使用的荷兰语
  - `nl`：荷兰语，不指定区域

## 路由概览

建议使用浏览器中用户的语言偏好来选择要使用的区域设置。更改首选语言会修改发送到你应用的 `Accept-Language` 请求头。

例如，使用以下库，你可以传入 `Request`，根据 `Headers`、你计划支持的区域设置以及默认区域设置，确定应选择哪个区域设置。

```js title="proxy.js"
import { match } from '@formatjs/intl-localematcher'
import Negotiator from 'negotiator'

let headers = { 'accept-language': 'en-US,en;q=0.5' }
let languages = new Negotiator({ headers }).languages()
let locales = ['en-US', 'nl-NL', 'nl']
let defaultLocale = 'en-US'

match(languages, locales, defaultLocale) // -> 'en-US'
```

路由可以通过子路径（`/fr/products`）或域名（`my-site.fr/products`）实现国际化。借助这些信息，你现在可以在 [代理](../api-reference/file-conventions/proxy.md)中根据区域设置重定向用户。

```js title="proxy.js"
import { NextResponse } from "next/server";

let locales = ['en-US', 'nl-NL', 'nl']

// Get the preferred locale, similar to the above or using a library
function getLocale(request) { ... }

export function proxy(request) {
  // Check if there is any supported locale in the pathname
  const { pathname } = request.nextUrl
  const pathnameHasLocale = locales.some(
    (locale) => pathname.startsWith(`/${locale}/`) || pathname === `/${locale}`
  )

  if (pathnameHasLocale) return

  // Redirect if there is no locale
  const locale = getLocale(request)
  request.nextUrl.pathname = `/${locale}${pathname}`
  // e.g. incoming request is /products
  // The new URL is now /en-US/products
  return NextResponse.redirect(request.nextUrl)
}

export const config = {
  matcher: [
    // Skip all internal paths (_next)
    '/((?!_next).*)',
    // Optional: only run on root (/) URL
    // '/'
  ],
}
```

最后，确保 `app/` 内的所有特殊文件都嵌套在 `app/[lang]` 下。这样 Next.js 路由就能动态处理路由中的不同区域设置，并把 `lang` 参数传递给每个布局和页面。例如：

**TypeScript**

```tsx title="app/[lang]/page.tsx" 
// You now have access to the current locale
// e.g. /en-US/products -> `lang` is "en-US"
export default async function Page({ params }: PageProps<'/[lang]'>) {
  const { lang } = await params
  return ...
}
```

**JavaScript**

```jsx title="app/[lang]/page.js" 
// You now have access to the current locale
// e.g. /en-US/products -> `lang` is "en-US"
export default async function Page({ params }) {
  const { lang } = await params
  return ...
}
```

> **Good to know：**
>
> `PageProps` 和 `LayoutProps` 是全局可用的 TypeScript 辅助类型，可为路由参数提供强类型。更多细节请参阅 [PageProps](../api-reference/file-conventions/page.md#page-props-helper) 和 [LayoutProps](../api-reference/file-conventions/layout.md#layout-props-helper)。

根布局也可以嵌套在这个新文件夹中（例如 `app/[lang]/layout.js`）。

## 本地化

根据用户的首选区域设置更改显示内容，也就是本地化，并非 Next.js 特有的功能。下文描述的模式在任何 Web 应用中都同样适用。

假设我们要在应用中同时支持英语和荷兰语内容。我们可能会维护两个不同的“字典”，它们是提供从某个键到本地化字符串映射的对象。例如：

```json title="dictionaries/en.json"
{
  "products": {
    "cart": "Add to Cart"
  }
}
```

```json title="dictionaries/nl.json"
{
  "products": {
    "cart": "Toevoegen aan Winkelwagen"
  }
}
```

然后我们可以创建一个 `getDictionary` 函数，用于加载所请求区域设置的翻译：

**TypeScript**

```ts title="app/[lang]/dictionaries.ts" 
import 'server-only'

const dictionaries = {
  en: () => import('./dictionaries/en.json').then((module) => module.default),
  nl: () => import('./dictionaries/nl.json').then((module) => module.default),
}

export type Locale = keyof typeof dictionaries

export const hasLocale = (locale: string): locale is Locale =>
  locale in dictionaries

export const getDictionary = async (locale: Locale) => dictionaries[locale]()
```

**JavaScript**

```js title="app/[lang]/dictionaries.js" 
import 'server-only'

const dictionaries = {
  en: () => import('./dictionaries/en.json').then((module) => module.default),
  nl: () => import('./dictionaries/nl.json').then((module) => module.default),
}

export const hasLocale = (locale) => locale in dictionaries

export const getDictionary = async (locale) => dictionaries[locale]()
```

给定当前选中的语言，我们可以在布局或页面中获取字典。

由于 `lang` 的类型是 `string`，使用 `hasLocale` 可以将其收窄为你支持的区域设置。对不支持的区域设置调用 `notFound()` 会渲染未找到界面。

**TypeScript**

```tsx title="app/[lang]/page.tsx" 
import { notFound } from 'next/navigation'
import { getDictionary, hasLocale } from './dictionaries'

export default async function Page({ params }: PageProps<'/[lang]'>) {
  const { lang } = await params

  if (!hasLocale(lang)) notFound()

  const dict = await getDictionary(lang)
  return <button>{dict.products.cart}</button> // Add to Cart
}
```

**JavaScript**

```jsx title="app/[lang]/page.js" 
import { notFound } from 'next/navigation'
import { getDictionary, hasLocale } from './dictionaries'

export default async function Page({ params }) {
  const { lang } = await params

  if (!hasLocale(lang)) notFound()

  const dict = await getDictionary(lang)
  return <button>{dict.products.cart}</button> // Add to Cart
}
```

因为 `app/` 目录中的所有布局和页面默认都是[服务器组件](../getting-started/server-and-client-components.md)，我们无需担心翻译文件的大小会影响客户端 JavaScript 包体积。这段代码**只在服务器上运行**，只有生成的 HTML 会发送到浏览器。

## 在应用内共享区域设置

区域设置常常在接收它的页面之外也需要使用，例如在共享的数据获取工具或深层嵌套的组件中。与其通过每一层用 prop 逐级传递 `lang`，我们可以直接用 [`next/root-params`](../api-reference/functions/next-root-params.md) 读取它。

`next/root-params` 会为根布局之上的每个动态段导出一个 getter。由于每个路由都嵌套在 `app/[lang]` 下，`lang` 就是一个根参数，任何服务器组件或服务端工具函数都可以调用它的 getter。我们可以把区域设置的查找移入 `getDictionary`，这样调用方就不再需要传入 `lang`：

**TypeScript**

```ts highlight={1,2,15,16,17} title="app/[lang]/dictionaries.ts" 
import { lang } from 'next/root-params'
import { notFound } from 'next/navigation'

const dictionaries = {
  en: () => import('./dictionaries/en.json').then((module) => module.default),
  nl: () => import('./dictionaries/nl.json').then((module) => module.default),
}

export type Locale = keyof typeof dictionaries

export const hasLocale = (locale: string): locale is Locale =>
  locale in dictionaries

export const getDictionary = async () => {
  const locale = await lang()
  if (!hasLocale(locale)) notFound()
  return dictionaries[locale]()
}
```

**JavaScript**

```js highlight={1,2,12,13,14} title="app/[lang]/dictionaries.js" 
import { lang } from 'next/root-params'
import { notFound } from 'next/navigation'

const dictionaries = {
  en: () => import('./dictionaries/en.json').then((module) => module.default),
  nl: () => import('./dictionaries/nl.json').then((module) => module.default),
}

export const hasLocale = (locale) => locale in dictionaries

export const getDictionary = async () => {
  const locale = await lang()
  if (!hasLocale(locale)) notFound()
  return dictionaries[locale]()
}
```

> **Good to know：**
>
> 从 `next/root-params` 导入的文件不需要 `import 'server-only'`。如果在客户端组件中使用，导入本身就会在构建时失败。

随后页面和组件调用 `getDictionary()` 时无需传参，因为区域设置在内部已经解析完成：

**TypeScript**

```tsx highlight={4} title="app/[lang]/page.tsx" 
import { getDictionary } from './dictionaries'

export default async function Page() {
  const dict = await getDictionary()
  return <button>{dict.products.cart}</button> // Add to Cart
}
```

**JavaScript**

```jsx highlight={4} title="app/[lang]/page.js" 
import { getDictionary } from './dictionaries'

export default async function Page() {
  const dict = await getDictionary()
  return <button>{dict.products.cart}</button> // Add to Cart
}
```

> **Good to know：**
>
> 根参数 getter 在服务器组件和服务端工具函数中运行，但不在客户端组件、服务器操作或路由处理器中运行。完整 API 及其缓存行为请参阅 [`next/root-params`](../api-reference/functions/next-root-params.md)。

## 静态渲染

要为给定的一组区域设置生成静态路由，我们可以在任意页面或布局中使用 `generateStaticParams`。它可以是全局的，例如在根布局中：

**TypeScript**

```tsx title="app/[lang]/layout.tsx" 
export async function generateStaticParams() {
  return [{ lang: 'en-US' }, { lang: 'de' }]
}

export default async function RootLayout({
  children,
  params,
}: LayoutProps<'/[lang]'>) {
  return (
    <html lang={(await params).lang}>
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/[lang]/layout.js" 
export async function generateStaticParams() {
  return [{ lang: 'en-US' }, { lang: 'de' }]
}

export default async function RootLayout({ children, params }) {
  return (
    <html lang={(await params).lang}>
      <body>{children}</body>
    </html>
  )
}
```

## 资源

- [最小的 i18n 路由与翻译示例](https://github.com/vercel/next.js/tree/canary/examples/i18n-routing)
- [`next-intl`](https://next-intl.dev)
- [`next-international`](https://github.com/QuiiBz/next-international)
- [`next-i18n-router`](https://github.com/i18nexus/next-i18n-router)
- [`paraglide-next`](https://inlang.com/m/osslbuzt/paraglide-next-i18n)
- [`lingui`](https://lingui.dev)
- [`tolgee`](https://tolgee.io/apps-integrations/next)
- [`next-intlayer`](https://intlayer.org/doc/environment/nextjs)
- [`gt-next`](https://generaltranslation.com/en/docs/next)

相关的 API 参考与约定。

- [root-params](../api-reference/functions/next-root-params.md)：next/root-params 模块的 API 参考，该模块用于访问根级路由参数。
