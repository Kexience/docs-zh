---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/metadata/app-icons
source_hash: sha256:d37d3241227351a70bbd0f8cbf1366b09f56bda8f64cc5affadbb334cb1d30e6
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# favicon、icon 和 apple-icon

`favicon`、`icon` 或 `apple-icon` 文件约定让你可以为应用设置图标。

它们适用于添加应用图标，这些图标会出现在浏览器标签页、手机主屏幕和搜索结果等位置。

设置应用图标有两种方式：

- [使用图片文件（.ico、.jpg、.png）](#image-files-ico-jpg-png)
- [使用代码生成图标（.js、.ts、.tsx）](#generate-icons-using-code-js-ts-tsx)

## 图片文件（.ico、.jpg、.png）

通过在 `/app` 目录中放置 `favicon`、`icon` 或 `apple-icon` 图片文件，使用图片文件设置应用图标。
`favicon` 图片只能位于 `app/` 的顶层。

Next.js 会解析该文件，并自动向应用的 `<head>` 元素添加相应的标签。

| 文件约定                    | 支持的文件类型                          | 有效位置        |
| --------------------------- | --------------------------------------- | --------------- |
| [`favicon`](#favicon)       | `.ico`                                  | `app/`          |
| [`icon`](#icon)             | `.ico`, `.jpg`, `.jpeg`, `.png`, `.svg` | `app/**/*`      |
| [`apple-icon`](#apple-icon) | `.jpg`, `.jpeg`, `.png`                 | `app/**/*`      |

### `favicon`

在根 `/app` 路由段添加一个 `favicon.ico` 图片文件。

```html title="<head> output"
<link rel="icon" href="/favicon.ico" sizes="any" />
```

### `icon`

添加一个 `icon.(ico|jpg|jpeg|png|svg)` 图片文件。

```html title="<head> output"
<link
  rel="icon"
  href="/icon?<generated>"
  type="image/<generated>"
  sizes="<generated>"
/>
```

### `apple-icon`

添加一个 `apple-icon.(jpg|jpeg|png)` 图片文件。

```html title="<head> output"
<link
  rel="apple-touch-icon"
  href="/apple-icon?<generated>"
  type="image/<generated>"
  sizes="<generated>"
/>
```

> **Good to know:**
>
> - 你可以通过在文件名后添加数字后缀来设置多个图标。例如 `icon1.png`、`icon2.png` 等。带编号的文件会按字典序排序。
> - Favicon 只能设置在根 `/app` 段中。如果你需要更细的粒度，可以使用 [`icon`](#icon)。
> - 相应的 `<link>` 标签及其属性（如 `rel`、`href`、`type` 和 `sizes`）由图标类型和所解析文件的元数据决定。
> - 例如，一个 32 × 32px 的 `.png` 文件会带有 `type="image/png"` 和 `sizes="32x32"` 属性。
> - 当扩展名为 `.svg` 或文件尺寸无法确定时，图标会添加 `sizes="any"`。更多细节见这份 [favicon 手册](https://evilmartians.com/chronicles/how-to-favicon-in-2021-six-files-that-fit-most-needs)。

## 使用代码生成图标（.js、.ts、.tsx）

除了使用[实际的图片文件](#image-files-ico-jpg-png)之外，你还可以通过代码以编程方式**生成**图标。

通过创建一个默认导出函数的 `icon` 或 `apple-icon` 路由来生成应用图标。

| 文件约定     | 支持的文件类型       |
| ------------ | -------------------- |
| `icon`       | `.js`, `.ts`, `.tsx` |
| `apple-icon` | `.js`, `.ts`, `.tsx` |

生成图标最简单的方式是使用 `next/og` 中的 [`ImageResponse`](../../functions/image-response.md) API。

**TypeScript**

```tsx title="app/icon.tsx" 
import { ImageResponse } from 'next/og'

// Image metadata
export const size = {
  width: 32,
  height: 32,
}
export const contentType = 'image/png'

// Image generation
export default function Icon() {
  return new ImageResponse(
    (
      // ImageResponse JSX element
      <div
        style={{
          fontSize: 24,
          background: 'black',
          width: '100%',
          height: '100%',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          color: 'white',
        }}
      >
        A
      </div>
    ),
    // ImageResponse options
    {
      // For convenience, we can re-use the exported icons size metadata
      // config to also set the ImageResponse's width and height.
      ...size,
    }
  )
}
```

**JavaScript**

```jsx title="app/icon.js" 
import { ImageResponse } from 'next/og'

// Image metadata
export const size = {
  width: 32,
  height: 32,
}
export const contentType = 'image/png'

// Image generation
export default function Icon() {
  return new ImageResponse(
    (
      // ImageResponse JSX element
      <div
        style={{
          fontSize: 24,
          background: 'black',
          width: '100%',
          height: '100%',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          color: 'white',
        }}
      >
        A
      </div>
    ),
    // ImageResponse options
    {
      // For convenience, we can re-use the exported icons size metadata
      // config to also set the ImageResponse's width and height.
      ...size,
    }
  )
}
```

```html title="<head> output"
<link rel="icon" href="/icon?<generated>" type="image/png" sizes="32x32" />
```

> **Good to know:**
>
> - 默认情况下，生成的图标会被[**静态优化**](../../../glossary.md#prerendering)（在构建时生成并缓存），除非它们使用[请求时 API](../../../glossary.md#request-time-apis) 或未缓存的数据。
> - 你可以使用 [`generateImageMetadata`](../../functions/generate-image-metadata.md) 在同一个文件中生成多个图标。
> - 你无法生成 `favicon` 图标。请改用 [`icon`](#icon) 或 [favicon.ico](#favicon) 文件。
> - 应用图标是特殊路由处理器，默认会被缓存，除非它们使用[请求时 API](../../../glossary.md#request-time-apis) 或[动态配置](../../../guides/caching-without-cache-components.md#dynamic)选项。

### Props

默认导出函数接收以下 props：

#### `params`（可选）

一个 Promise，解析为一个对象，其中包含从根段一直到 `icon` 或 `apple-icon` 所在的段的[动态路由参数](../dynamic-routes.md)对象。

> **Good to know:**
>
> 如果你使用 [`generateImageMetadata`](../../functions/generate-image-metadata.md)，该函数还会接收一个 `id` prop，它是一个 Promise，解析为 `generateImageMetadata` 返回的某一项中的 `id` 值。

**TypeScript**

```tsx title="app/shop/[slug]/icon.tsx" 
export default async function Icon({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  // ...
}
```

**JavaScript**

```jsx title="app/shop/[slug]/icon.js" 
export default async function Icon({ params }) {
  const { slug } = await params
  // ...
}
```

| 路由                            | URL         | `params`                           |
| ------------------------------- | ----------- | ---------------------------------- |
| `app/shop/icon.js`              | `/shop`     | `undefined`                        |
| `app/shop/[slug]/icon.js`       | `/shop/1`   | `Promise<{ slug: '1' }>`           |
| `app/shop/[tag]/[item]/icon.js` | `/shop/1/2` | `Promise<{ tag: '1', item: '2' }>` |

### 返回值

默认导出函数应返回 `Blob` | `ArrayBuffer` | `TypedArray` | `DataView` | `ReadableStream` | `Response`。

> **Good to know:**
>
> `ImageResponse` 符合该返回类型。

### 配置导出

你可以通过在 `icon` 或 `apple-icon` 路由中导出 `size` 和 `contentType` 变量，选择性地配置图标的元数据。

| 选项                          | 类型                                                                                                            |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------- |
| [`size`](#size)               | `{ width: number; height: number }`                                                                             |
| [`contentType`](#contenttype) | `string` - [图片 MIME 类型](https://developer.mozilla.org/docs/Web/HTTP/Basics_of_HTTP/MIME_types#image_types)   |

#### `size`

**TypeScript**

```tsx title="icon.tsx | apple-icon.tsx" 
export const size = { width: 32, height: 32 }

export default function Icon() {}
```

**JavaScript**

```jsx title="icon.js | apple-icon.js" 
export const size = { width: 32, height: 32 }

export default function Icon() {}
```

```html title="<head> output"
<link rel="icon" sizes="32x32" />
```

#### `contentType`

**TypeScript**

```tsx title="icon.tsx | apple-icon.tsx" 
export const contentType = 'image/png'

export default function Icon() {}
```

**JavaScript**

```jsx title="icon.js | apple-icon.js" 
export const contentType = 'image/png'

export default function Icon() {}
```

```html title="<head> output"
<link rel="icon" type="image/png" />
```

#### 路由段配置

`icon` 和 `apple-icon` 是特殊的[路由处理器](../route.md)，可以使用与页面和布局相同的[路由段配置](../route-segment-config.md)选项。

## 疑难解答

### 在通配段中使用图标

`icon` 和 `apple-icon` 文件不能放在[通配段](../dynamic-routes.md#catch-all-segments)（`[...slug]`）或[可选通配段](../dynamic-routes.md#optional-catch-all-segments)（`[[...slug]]`）内。通配段必须是路由的最后一段，因此像 `/docs/[...slug]/icon` 这样的图标路由永远无法被匹配。Next.js 会针对这些文件报告错误。

请改为把图标放在通配段之外的父段中，或从[路由处理器](../route.md)提供它，并在 [`generateMetadata`](../../functions/generate-metadata.md#icons) 的 `icons` 字段中引用它。[`opengraph-image` 文档](./opengraph-image.md#using-an-image-in-a-catch-all-segment)展示了 Open Graph 图片的相同模式。

## 版本历史

| 版本      | 变更                                                  |
| --------- | ----------------------------------------------------- |
| `v16.0.0` | `params` 现在是解析为对象的 Promise                   |
| `v13.3.0` | 引入 `favicon`、`icon` 和 `apple-icon`                |
