---
source_url: https://nextjs.org/docs/app/api-reference/components/image
source_hash: sha256:536a03c82b78a0988d9d337cdc10156078242bfafa2aa06604a486783cc2c514
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# Image 组件

Next.js 的 Image 组件扩展了 HTML `<img>` 元素，用于自动优化图片。

```jsx title="app/page.js"
import Image from 'next/image'

export default function Page() {
  return (
    <Image
      src="/profile.png"
      width={500}
      height={500}
      alt="Picture of the author"
    />
  )
}
```

## 参考

### Props

可用的 props 如下：

| Prop                                      | 示例                                     | 类型            | 状态       |
| ----------------------------------------- | ---------------------------------------- | --------------- | ---------- |
| [`src`](#src)                             | `src="/profile.png"`                     | String          | 必填       |
| [`alt`](#alt)                             | `alt="Picture of the author"`            | String          | 必填       |
| [`width`](#width-and-height)              | `width={500}`                            | 整数（px）    | -          |
| [`height`](#width-and-height)             | `height={500}`                           | 整数（px）    | -          |
| [`fill`](#fill)                           | `fill={true}`                            | Boolean         | -          |
| [`loader`](#loader)                       | `loader={imageLoader}`                   | Function        | -          |
| [`sizes`](#sizes)                         | `sizes="(max-width: 768px) 100vw, 33vw"` | String          | -          |
| [`quality`](#quality)                     | `quality={80}`                           | Integer (1-100) | -          |
| [`preload`](#preload)                     | `preload={true}`                         | Boolean         | -          |
| [`placeholder`](#placeholder)             | `placeholder="blur"`                     | String          | -          |
| [`style`](#style)                         | `style={{objectFit: "contain"}}`         | Object          | -          |
| [`onLoadingComplete`](#onloadingcomplete) | `onLoadingComplete={img => done())}`     | Function        | 已弃用     |
| [`onLoad`](#onload)                       | `onLoad={event => done())}`              | Function        | -          |
| [`onError`](#onerror)                     | `onError(event => fail()}`               | Function        | -          |
| [`loading`](#loading)                     | `loading="lazy"`                         | String          | -          |
| [`blurDataURL`](#blurdataurl)             | `blurDataURL="data:image/jpeg..."`       | String          | -          |
| [`unoptimized`](#unoptimized)             | `unoptimized={true}`                     | Boolean         | -          |
| [`overrideSrc`](#overridesrc)             | `overrideSrc="/seo.png"`                 | String          | -          |
| [`decoding`](#decoding)                   | `decoding="async"`                       | String          | -          |

#### `src`

图片的来源。可以是以下之一：

一个内部路径字符串。

```jsx
<Image src="/profile.png" />
```

一个绝对的外部 URL（必须通过 [remotePatterns](#remotepatterns) 配置）。

```jsx
<Image src="https://example.com/profile.png" />
```

一个静态导入。

```jsx
import profile from './profile.png'

export default function Page() {
  return <Image src={profile} />
}
```

> **Good to know:**
>
> 出于安全考虑，使用默认 [loader](#loader) 的图片优化 API 在获取 `src` 图片时*不会*转发请求头。
> 如果 `src` 图片需要认证，请考虑使用 [unoptimized](#unoptimized) 属性来禁用图片优化。

#### `alt`

`alt` 属性用于向屏幕阅读器和搜索引擎描述图片。当图片被禁用或加载图片时发生错误，它也是后备文本。

它应包含能够在[不改变页面含义](https://html.spec.whatwg.org/multipage/images.html#general-guidelines)的前提下替换图片的文字。它的目的不是补充图片，也不应重复图片上方或下方说明文字中已提供的信息。

如果图片是[纯装饰性的](https://html.spec.whatwg.org/multipage/images.html#a-purely-decorative-image-that-doesn't-add-any-information)或[并非面向用户](https://html.spec.whatwg.org/multipage/images.html#an-image-not-intended-for-the-user)，`alt` 属性应为空字符串（`alt=""`）。

> 进一步了解[图片无障碍指南](https://html.spec.whatwg.org/multipage/images.html#alt)。

#### `width` 和 `height`

`width` 和 `height` 属性表示图片的[固有](https://developer.mozilla.org/en-US/docs/Glossary/Intrinsic_Size)像素尺寸。该属性用于推断正确的**宽高比**，供浏览器为图片预留空间，避免加载过程中的布局偏移。它并不决定图片的*渲染尺寸*，后者由 CSS 控制。

```jsx
<Image src="/profile.png" width={500} height={500} />
```

你**必须**同时设置 `width` 和 `height` 属性，除非：

- 图片是静态导入的。
- 图片使用了 [`fill` 属性](#fill)

如果高度和宽度未知，建议使用 [`fill` 属性](#fill)。

#### `fill`

一个布尔值，使图片扩展到父元素的大小。

```js
<Image src="/profile.png" fill={true} />
```

**定位**：

- 父元素**必须**设置 `position: "relative"`、`"fixed"` 或 `"absolute"`。
- 默认情况下，`<img>` 元素使用 `position: "absolute"`。

**Object Fit**：

如果未对图片应用任何样式，图片将被拉伸以填充容器。你可以使用 `objectFit` 控制裁剪与缩放。

- `"contain"`：图片会被缩小以适应容器，并保持宽高比。
- `"cover"`：图片会填满容器并被裁剪。

> 进一步了解 [`position`](https://developer.mozilla.org/en-US/docs/Web/CSS/position) 和 [`object-fit`](https://developer.mozilla.org/docs/Web/CSS/object-fit)。

#### `loader`

用于生成图片 URL 的自定义函数。该函数接收以下参数，并返回图片的 URL 字符串：

- [`src`](#src)
- [`width`](#width-and-height)
- [`quality`](#quality)

```js
'use client'

import Image from 'next/image'

const imageLoader = ({ src, width, quality }) => {
  return `https://example.com/${src}?w=${width}&q=${quality || 75}`
}

export default function Page() {
  return (
    <Image
      loader={imageLoader}
      src="me.png"
      alt="Picture of the author"
      width={500}
      height={500}
    />
  )
}
```

> **Good to know:**
>
> 使用 `onLoad` 这类接受函数的 prop 时，需要使用[客户端组件](https://react.dev/reference/rsc/use-client)来序列化传入的函数。

或者，你可以在 `next.config.js` 中使用 [loaderFile](#loaderfile) 配置，为应用中的每个 `next/image` 实例进行配置，而无需传入 prop。

`next.config.js` 中的大多数 `images` 选项配置的是内置的图片优化 API，不会应用于由自定义 loader 提供的图片。这包括与安全相关的选项 [`images.remotePatterns`](#remotepatterns)、[`images.localPatterns`](#localpatterns)、[`images.dangerouslyAllowLocalIP`](#dangerouslyallowlocalip)、[`images.dangerouslyAllowSVG`](#dangerouslyallowsvg)、[`images.contentDispositionType`](#contentdispositiontype) 和 [`images.contentSecurityPolicy`](#contentsecuritypolicy)。实现类似保护措施的责任在于 loader。

#### `sizes`

定义图片在不同断点下的尺寸。浏览器用它从生成的 `srcset` 中选择最合适的尺寸。

```jsx
import Image from 'next/image'

export default function Page() {
  return (
    <div className="grid-element">
      <Image
        fill
        src="/example.png"
        sizes="(max-width: 768px) 100vw, (max-width: 1200px) 50vw, 33vw"
      />
    </div>
  )
}
```

在以下情况应使用 `sizes`：

- 图片使用了 [`fill`](#fill) prop
- 使用 CSS 使图片响应式

如果缺少 `sizes`，浏览器会假定图片宽度与视口相同（`100vw`）。这可能导致下载不必要的大图片。

此外，`sizes` 会影响 `srcset` 的生成方式：

- 没有 `sizes` 时，对于带有 `width` 的图片：Next.js 生成一个有限的 `srcset`（例如 1x、2x），适用于固定尺寸的图片。
- 没有 `sizes` 时，对于 `fill` 图片：Next.js 仅根据 [`deviceSizes`](#devicesizes) 生成 `srcset`，就像图片占满整个视口一样。
- 有 `sizes` 时：Next.js 生成完整的 `srcset`（例如 640w、750w 等），针对响应式布局进行优化。

> 在 [web.dev](https://web.dev/learn/design/responsive-images/#sizes) 和 [mdn](https://developer.mozilla.org/docs/Web/HTML/Element/img#sizes) 上进一步了解 `srcset` 和 `sizes`。

#### `quality`

一个介于 `1` 和 `100` 之间的整数，用于设置优化后图片的质量。较高的值会增加文件大小和视觉保真度。较低的值会减小文件大小，但可能影响清晰度。

```jsx
// Default quality is 75
<Image quality={75} />
```

如果你在 `next.config.js` 中配置了 [qualities](#qualities)，超出该列表的值会被强制转换为最接近的允许项。例如，当 `qualities: [50, 75, 100]` 时，`quality` 为 `80` 会按 `75` 提供。开发环境会记录一条警告，以便你将该值加入允许列表。

> **Good to know:**
>
> 如果原图质量已经很低，设置较高的质量值只会增加文件大小，而不会改善外观。

#### `style`

允许向底层的图片元素传递 CSS 样式。

```jsx
const imageStyle = {
  borderRadius: '50%',
  border: '1px solid #fff',
  width: '100px',
  height: 'auto',
}

export default function ProfileImage() {
  return <Image src="..." style={imageStyle} />
}
```

> **Good to know:**
>
> 如果你使用 `style` prop 设置自定义宽度，请务必同时设置 `height: 'auto'` 以保持图片的宽高比。

#### `preload`

一个布尔值，指示是否应预加载图片。

```jsx
// Default preload is false
<Image preload={false} />
```

- `true`：通过在 `<head>` 中插入 `<link>` 来[预加载](https://web.dev/preload-responsive-images/)图片。
- `false`：不预加载图片。

**何时使用：**

当你希望浏览器在 `<body>` 中发现 `<img>` 元素之前就开始加载已知的 [Largest Contentful Paint (LCP)](https://nextjs.org/learn/seo/web-performance/lcp) 图片（例如首屏大图）时，使用 `preload`。

**何时不使用：**

- 当你有多个图片都可能被视为 [Largest Contentful Paint (LCP)](https://nextjs.org/learn/seo/web-performance/lcp) 元素，具体取决于视口时。
- 当使用了 `loading` 属性时。

`preload` 不会设置获取优先级。单独使用时，图片及其预加载提示使用浏览器的默认优先级。如果你同时设置了 [`fetchPriority`](https://developer.mozilla.org/docs/Web/API/HTMLImageElement/fetchPriority)，Next.js 会将该值同时转发给 `<img>` 元素和预加载提示，因此当图片还需要优先于其他请求时，你可以将 `preload` 与 `fetchPriority="high"` 组合使用。

在大多数情况下，对于首屏图片，使用 [`loading="eager"`](#loading) 来禁用懒加载。添加 [`fetchPriority="high"`](https://developer.mozilla.org/docs/Web/API/HTMLImageElement/fetchPriority) 以请求浏览器优先处理该请求。仅靠 `fetchPriority` 并不会禁用懒加载。

React 也可能在服务器渲染期间自动预加载急切加载的图片。进一步了解 [React 的图片预加载行为](https://react.dev/reference/react-dom/components/img#controlling-image-preloading-during-server-rendering)。

#### `priority`

从 Next.js 16 开始，`priority` 属性已弃用。使用 [`preload`](#preload) 可以保留相同的预加载行为，如果你只需要禁用懒加载，则使用 [`loading="eager"`](#loading)。

#### `loading`

控制图片应何时开始加载。

```jsx
// Defaults to lazy
<Image loading="lazy" />
```

- `lazy`：延迟加载图片，直到其达到距离视口的计算距离。
- `eager`：立即加载图片，无论其在页面中的位置如何。

仅当你希望确保图片立即加载时才使用 `eager`。

> 进一步了解 [`loading` 属性](https://developer.mozilla.org/docs/Web/HTML/Element/img#loading)。

#### `placeholder`

指定图片加载期间使用的占位符，以改善感知的加载性能。

```jsx
// defaults to empty
<Image placeholder="empty" />
```

- `empty`：图片加载期间不显示占位符。
- `blur`：使用图片的模糊版本作为占位符。必须与 [`blurDataURL`](#blurdataurl) 属性一起使用。
- `data:image/...`：使用 [Data URL](https://developer.mozilla.org/docs/Web/HTTP/Basics_of_HTTP/Data_URIs) 作为占位符。

**示例：**

- [`blur` 占位符](https://image-component.nextjs.gallery/placeholder)
- [使用 data URL `placeholder` prop 的微光效果](https://image-component.nextjs.gallery/shimmer)
- [使用 `blurDataURL` prop 的颜色效果](https://image-component.nextjs.gallery/color)

> 进一步了解 [`placeholder` 属性](https://developer.mozilla.org/docs/Web/HTML/Element/img#placeholder)。

#### `blurDataURL`

一个 [Data URL](https://developer.mozilla.org/docs/Web/HTTP/Basics_of_HTTP/Data_URIs)，在图片成功加载之前用作占位图片。可以自动设置，或与 [`placeholder="blur"`](#placeholder) 属性一起使用。

```jsx
<Image placeholder="blur" blurDataURL="..." />
```

图片会被自动放大并模糊，因此建议使用非常小的图片（10px 或更小）。

**自动**

如果 `src` 是 `jpg`、`png`、`webp` 或 `avif` 文件的静态导入，`blurDataURL` 会自动添加——除非图片是动态的。

**手动设置**

如果图片是动态的或远程的，你必须自己提供 `blurDataURL`。生成方式可以使用：

- [像 png-pixel.com 这样的在线工具](https://png-pixel.com)
- [像 Plaiceholder 这样的库](https://github.com/joe-bell/plaiceholder)

过大的 blurDataURL 可能损害性能。请保持其小巧简单。

**示例：**

- [默认 `blurDataURL` prop](https://image-component.nextjs.gallery/placeholder)
- [使用 `blurDataURL` prop 的颜色效果](https://image-component.nextjs.gallery/color)

#### `onLoad`

一个回调函数，在图片完全加载且[占位符](#placeholder)被移除后调用。

```jsx
<Image onLoad={(e) => console.log(e.target.naturalWidth)} />
```

该回调函数会以一个参数被调用，即事件对象，其 `target` 引用底层的 `<img>` 元素。

> **Good to know:**
>
> 使用 `onLoad` 这类接受函数的 prop 时，需要使用[客户端组件](https://react.dev/reference/rsc/use-client)来序列化传入的函数。

#### `onError`

一个回调函数，在图片加载失败时调用。

```jsx
<Image onError={(e) => console.error(e.target.id)} />
```

> **Good to know:**
>
> 使用 `onError` 这类接受函数的 prop 时，需要使用[客户端组件](https://react.dev/reference/rsc/use-client)来序列化传入的函数。

#### `unoptimized`

一个布尔值，指示图片是否应跳过图片优化 API 并按原样提供。这对于无法从优化中获益的图片很有用，例如小图片（小于 1KB）、矢量图片（SVG）或动画图片（GIF）。

```js
import Image from 'next/image'

const UnoptimizedImage = (props) => {
  // Default is false
  return <Image {...props} unoptimized />
}
```

- `true`：源图片将从 `src` 按原样提供，不改变质量、大小或格式。
- `false`：源图片将被优化。

从 Next.js 12.3.0 开始，可以通过以下配置更新 `next.config.js`，将该 prop 分配给所有图片：

```js title="next.config.js"
module.exports = {
  images: {
    unoptimized: true,
  },
}
```

`next.config.js` 中的大多数 `images` 选项配置的是内置的图片优化 API，不适用于未优化的图片。这包括 [`contentDispositionType`](#contentdispositiontype) 和 [`contentSecurityPolicy`](#contentsecuritypolicy)。

#### `overrideSrc`

当为 `<Image>` 组件提供 `src` prop 时，生成的 `<img>` 会自动生成 `srcset` 和 `src` 属性。

```jsx title="input.js"
<Image src="/profile.jpg" />
```

```html title="output.html"
<img
  srcset="
    /_next/image?url=%2Fprofile.jpg&w=640&q=75 1x,
    /_next/image?url=%2Fprofile.jpg&w=828&q=75 2x
  "
  src="/_next/image?url=%2Fprofile.jpg&w=828&q=75"
/>
```

在某些情况下，不希望生成 `src` 属性，你可能希望使用 `overrideSrc` prop 覆盖它。

例如，当将现有网站从 `<img>` 升级到 `<Image>` 时，你可能希望为了 SEO 目的（如图片排名或避免重新抓取）保持相同的 `src` 属性。

```jsx title="input.js"
<Image src="/profile.jpg" overrideSrc="/override.jpg" />
```

```html title="output.html"
<img
  srcset="
    /_next/image?url=%2Fprofile.jpg&w=640&q=75 1x,
    /_next/image?url=%2Fprofile.jpg&w=828&q=75 2x
  "
  src="/override.jpg"
/>
```

#### `decoding`

向浏览器提供的提示，指示它是否应等待图片解码完成后再呈现其他内容更新。

```jsx
// Default is async
<Image decoding="async" />
```

- `async`：异步解码图片，并允许在解码完成前渲染其他内容。
- `sync`：同步解码图片，以便与其他内容原子性地一起呈现。
- `auto`：无偏好。由浏览器选择最佳方式。

> 进一步了解 [`decoding` 属性](https://developer.mozilla.org/docs/Web/HTML/Element/img#decoding)。

### 其他 Props

`<Image />` 组件上的其他属性将被传递给底层的 `img` 元素，但以下属性除外：

- `srcSet`：请改用[设备尺寸](#devicesizes)。

### 已弃用的 props

#### `onLoadingComplete`

> **Warning:**
>
> 在 Next.js 14 中已弃用，请改用 [`onLoad`](#onload)。

一个回调函数，在图片完全加载且[占位符](#placeholder)被移除后调用。

该回调函数会以一个参数被调用，即对底层 `<img>` 元素的引用。

```jsx
'use client'

<Image onLoadingComplete={(img) => console.log(img.naturalWidth)} />
```

> **Good to know:**
>
> 使用 `onLoadingComplete` 这类接受函数的 prop 时，需要使用[客户端组件](https://react.dev/reference/rsc/use-client)来序列化传入的函数。

### 配置选项

你可以在 `next.config.js` 中配置 Image 组件。可用的选项如下：

#### `localPatterns`

在 `next.config.js` 文件中使用 `localPatterns`，允许优化来自特定本地路径的图片，并阻止所有其他路径。

```js title="next.config.js"
module.exports = {
  images: {
    localPatterns: [
      {
        pathname: '/assets/images/**',
        search: '',
      },
    ],
  },
}
```

上面的示例会确保 `next/image` 的 `src` 属性必须以 `/assets/images/` 开头，且不能带有查询字符串。尝试优化任何其他路径将返回 `400` Bad Request 错误。

> **Good to know:**
>
> 省略 `search` 属性会允许所有搜索参数，这可能让恶意行为者优化你并不打算优化的 URL。请尝试使用具体值，例如 `search: '?v=2'`，以确保精确匹配。

#### `remotePatterns`

在 `next.config.js` 文件中使用 `remotePatterns`，允许来自特定外部路径的图片，并阻止所有其他路径。这确保只有来自你账户的外部图片可以被提供。

```js title="next.config.js"
module.exports = {
  images: {
    remotePatterns: [new URL('https://example.com/account123/**')],
  },
}
```

你也可以使用对象形式配置 `remotePatterns`：

```js title="next.config.js"
module.exports = {
  images: {
    remotePatterns: [
      {
        protocol: 'https',
        hostname: 'example.com',
        port: '',
        pathname: '/account123/**',
        search: '',
      },
    ],
  },
}
```

上面的示例会确保 `next/image` 的 `src` 属性必须以 `https://example.com/account123/` 开头，且不能带有查询字符串。任何其他协议、主机名、端口或不匹配的路径都将返回 `400` Bad Request。

**通配符模式：**

通配符模式可用于 `pathname` 和 `hostname`，语法如下：

- `*` 匹配单个路径段或子域
- `**` 匹配末尾的任意数量路径段或开头的任意数量子域。该语法不能用于模式的中间位置。

```js title="next.config.js"
module.exports = {
  images: {
    remotePatterns: [
      {
        protocol: 'https',
        hostname: '**.example.com',
        port: '',
        search: '',
      },
    ],
  },
}
```

这允许像 `image.example.com` 这样的子域。查询字符串和自定义端口仍会被阻止。

> **Good to know:**
>
> 省略 `protocol`、`port`、`pathname` 或 `search` 时，会隐式使用通配符 `**`。不推荐这样做，因为可能让恶意行为者优化你并不打算优化的 url。

**查询字符串**：

你还可以使用 `search` 属性限制查询字符串：

```js title="next.config.js"
module.exports = {
  images: {
    remotePatterns: [
      {
        protocol: 'https',
        hostname: 'assets.example.com',
        search: '?v=1727111025337',
      },
    ],
  },
}
```

上面的示例会确保 `next/image` 的 `src` 属性必须以 `https://assets.example.com` 开头，并且必须带有精确的查询字符串 `?v=1727111025337`。任何其他协议或查询字符串都将返回 `400` Bad Request。

请注意，任何被允许的 `remotePatterns` 如果返回重定向，会跟随来自远程图片服务器的重定向，而不会在重定向目标位置再次验证 `remotePatterns`。你可以通过配置 [maximumRedirects](#maximumredirects) 来减少或禁用重定向。

#### `loaderFile`

`loaderFile` 允许你使用自定义图片优化服务，而不是 Next.js。

```js title="next.config.js"
module.exports = {
  images: {
    loader: 'custom',
    loaderFile: './my/image/loader.js',
  },
}
```

路径必须相对于项目根目录。该文件必须导出一个返回 URL 字符串的默认函数：

```js title="my/image/loader.js"
'use client'

export default function myImageLoader({ src, width, quality }) {
  return `https://example.com/${src}?w=${width}&q=${quality || 75}`
}
```

**示例：**

- [自定义图片 Loader 配置](../config/next-config-js/images.md#example-loader-configuration)

> 或者，你可以使用 [`loader` prop](#loader) 为每个 `next/image` 实例进行配置。

#### `path`

`path` 设置 `next/image` 用于优化后图片的 URL。`path` 的默认值为 `/_next/image`。

```js title="next.config.js"
module.exports = {
  images: {
    path: '/my-prefix/_next/image',
  },
}
```

使用上面的示例，`next/image` 会渲染类似 `/my-prefix/_next/image?url=...&w=...&q=...` 的 `src` 值。

`path` 不会改变 Next.js 提供图片优化 API 的位置。服务器始终在 `/_next/image` 提供该 API，如果你设置了 [`basePath`](../config/next-config-js/basePath.md)，则会加上该前缀。Next.js 不会把 `basePath` 加到自定义 `path` 上。当你更改 `path` 时，Next.js 前面的某个环节（例如反向代理或 CDN）必须将该路径的请求以相同的查询字符串路由到 `/_next/image`，如果你设置了 `basePath`，则路由到 `<basePath>/_next/image`。否则这些请求会返回 `404`。

#### `deviceSizes`

`deviceSizes` 允许你指定一组设备宽度断点。当 `next/image` 组件使用 [`sizes`](#sizes) prop，或使用不带 `sizes` 的 [`fill`](#fill) prop 时，会使用这些宽度以确保为用户设备提供正确的图片。

如果未提供配置，则使用以下默认值：

```js title="next.config.js"
module.exports = {
  images: {
    deviceSizes: [640, 750, 828, 1080, 1200, 1920, 2048, 3840],
  },
}
```

#### `imageSizes`

`imageSizes` 允许你指定一组图片宽度。这些宽度会与[设备尺寸](#devicesizes)数组拼接，构成用于生成图片 [srcset](https://developer.mozilla.org/docs/Web/API/HTMLImageElement/srcset) 的完整尺寸数组。

如果未提供配置，则使用以下默认值：

```js title="next.config.js"
module.exports = {
  images: {
    imageSizes: [32, 48, 64, 96, 128, 256, 384],
  },
}
```

`imageSizes` 仅用于提供了 [`sizes`](#sizes) prop 的图片，这表示图片宽度小于屏幕的完整宽度。因此，`imageSizes` 中的尺寸都应小于 `deviceSizes` 中最小的尺寸。

#### `qualities`

`qualities` 允许你指定一组图片质量值。

如果未提供配置，则使用以下默认值：

```js title="next.config.js"
module.exports = {
  images: {
    qualities: [75],
  },
}
```

> **Good to know:**
>
> 从 Next.js 16 开始，该字段是必填的，因为不受限制的访问可能让恶意行为者优化比你预期更多的质量值。

你可以向允许列表中添加更多图片质量值，例如：

```js title="next.config.js"
module.exports = {
  images: {
    qualities: [25, 50, 75, 100],
  },
}
```

在上面的示例中，只允许四种质量：25、50、75 和 100。

如果 [`quality`](#quality) prop 与该数组中的任何值都不匹配，将使用最接近的允许值。

如果直接访问 REST API 且质量值不匹配该数组中的任何值，服务器将返回 400 Bad Request 响应。

#### `formats`

`formats` 允许你指定要使用的图片格式列表。

```js title="next.config.js"
module.exports = {
  images: {
    // Default
    formats: ['image/webp'],
  },
}
```

Next.js 会通过请求的 `Accept` 头自动检测浏览器支持的图片格式，以确定最佳输出格式。

如果 `Accept` 头匹配多个已配置的格式，则使用数组中第一个匹配项。因此，数组顺序很重要。如果没有匹配项（或源图片是动态的），则使用原图的格式。

你可以启用 AVIF 支持，当浏览器[不支持 AVIF](https://caniuse.com/avif) 时，会回退到 src 图片的原始格式：

```js title="next.config.js"
module.exports = {
  images: {
    formats: ['image/avif'],
  },
}
```

你也可以同时启用 AVIF 和 WebP 格式。对于支持 AVIF 的浏览器将优先使用 AVIF，WebP 作为回退：

```js title="next.config.js"
module.exports = {
  images: {
    formats: ['image/avif', 'image/webp'],
  },
}
```

> **Good to know:**
>
> - 对大多数用例，我们仍然推荐使用 WebP。
> - AVIF 编码通常需要多花 50% 的时间，但与 WebP 相比压缩后体积小 20%。这意味着图片第一次被请求时通常会较慢，但后续命中缓存的请求会更快。
> - 使用多种格式时，Next.js 会分别缓存每种格式。这意味着相比使用单一格式，存储需求会增加，因为需要为不同的浏览器支持分别存储 AVIF 和 WebP 版本的图片。
> - 如果你在 Next.js 前面使用 Proxy/CDN 自托管，必须配置 Proxy 转发 `Accept` 头。

#### `minimumCacheTTL`

`minimumCacheTTL` 允许你配置缓存优化图片的生存时间（TTL），单位为秒。在许多情况下，更好的做法是使用[静态图片导入](../../getting-started/images.md#local-images)，它会自动对文件内容进行哈希，并使用长期有效的 `immutable` `Cache-Control` 头缓存图片。

如果未提供配置，则使用以下默认值。

```js title="next.config.js"
module.exports = {
  images: {
    minimumCacheTTL: 14400, // 4 hours
  },
}
```

你可以增大 TTL 以减少重新验证的次数，并可能降低成本：

```js title="next.config.js"
module.exports = {
  images: {
    minimumCacheTTL: 2678400, // 31 days
  },
}
```

优化图片的过期时间（更准确地说，Max Age）由 `minimumCacheTTL` 或上游图片的 `Cache-Control` 头中较大的那个定义。

如果你需要按图片更改缓存行为，可以配置 [`headers`](../config/next-config-js/headers.md) 在上游图片（例如 `/some-asset.jpg`，而不是 `/_next/image` 本身）上设置 `Cache-Control` 头。

目前没有使缓存失效的机制，因此最好保持 `minimumCacheTTL` 较低。否则你可能需要手动更改 [`src`](#src) prop 或删除缓存文件 `<distDir>/cache/images`。

#### `disableStaticImages`

`disableStaticImages` 允许你禁用静态图片导入。

默认行为允许你导入静态文件，例如 `import icon from './icon.png'`，然后将其传递给 `src` 属性。在某些情况下，如果该功能与其他期望导入表现不同的插件冲突，你可能希望禁用它。

你可以在 `next.config.js` 中禁用静态图片导入：

```js title="next.config.js"
module.exports = {
  images: {
    disableStaticImages: true,
  },
}
```

#### `maximumRedirects`

默认的图片优化 loader 在获取本地或远程图片时会跟随 HTTP 重定向，最多 3 次。

```js title="next.config.js"
module.exports = {
  images: {
    maximumRedirects: 3,
  },
}
```

为方便起见，这些重定向不需要满足 [remotePatterns](#remotepatterns)。

你可以配置获取图片时要跟随的重定向次数。将该值设为 `0` 将禁用跟随重定向。

```js title="next.config.js"
module.exports = {
  images: {
    maximumRedirects: 0,
  },
}
```

#### `maximumDiskCacheSize`

默认的图片优化 loader 会将优化后的图片写入磁盘，以便后续请求可以从磁盘缓存中更快地提供。

你可以配置磁盘缓存的最大大小（字节），例如 500 MB：

```js title="next.config.js"
module.exports = {
  images: {
    maximumDiskCacheSize: 500_000_000,
  },
}
```

你也可以将该值设为 `0` 来完全禁用磁盘缓存。

```js title="next.config.js"
module.exports = {
  images: {
    maximumDiskCacheSize: 0,
  },
}
```

如果未配置值，默认行为是在启动时检查一次当前可用磁盘空间，并使用其中的 50%。

当磁盘缓存超出配置的大小时，最近最少使用的优化图片会被删除，直到缓存再次低于限制。

或者，你可以使用 [`cacheHandler`](../config/next-config-js/incrementalCacheHandlerPath.md) 实现自己的缓存处理器，此时会忽略 `maximumDiskCacheSize` 配置。

#### `maximumResponseBody`

默认的图片优化 loader 会获取最大 50 MB 的源图片。

```js title="next.config.js"
module.exports = {
  images: {
    maximumResponseBody: 50_000_000,
  },
}
```

如果你确定所有源图片都很小，可以将其减小到更小的值（例如 5 MB）以保护内存受限的服务器。

```js title="next.config.js"
module.exports = {
  images: {
    maximumResponseBody: 5_000_000,
  },
}
```

#### `dangerouslyAllowLocalIP`

在极少数情况下，当你在私有网络中自托管 Next.js 时，可能希望允许优化来自同一网络的本地 IP 地址的图片。不推荐大多数用户这样做，因为它可能让恶意用户访问你内部网络中的内容。

默认情况下，该值为 false。

```js title="next.config.js"
module.exports = {
  images: {
    dangerouslyAllowLocalIP: false,
  },
}
```

如果你需要优化托管在本地网络其他位置的远程图片，可以将该值设为 true。

```js title="next.config.js"
module.exports = {
  images: {
    dangerouslyAllowLocalIP: true,
  },
}
```

当你在使用拆分解析 DNS 的 VPC 中托管 Next.js 并收到 400 Bad Request 状态时，这可能是有必要的。只有在你了解 SSRF 风险后才应启用。

#### `dangerouslyAllowSVG`

Next.js 从不会调整 SVG 图片的大小或对其进行压缩。SVG 是矢量格式，意味着浏览器可以在不损失质量的情况下调整图片大小。无需服务器端栅格化。

SVG 具有许多与 HTML/CSS 相同的特性，包括对内联 `<script>` 标签的支持。使用默认 [`loader`](#loader) 的图片优化 API 会通过与应用相同的域名提供图片。当不受信任的 SVG 以你应用的源提供时，如果没有恰当的 [`contentDispositionType`](#contentdispositiontype) 和 [内容安全策略（CSP）](#contentsecuritypolicy)头，可能会引入漏洞。

与使用 `dangerouslyAllowSVG` 相比，我们推荐在 [`src`](#src) prop 为 SVG 时使用 [`unoptimized`](#unoptimized) prop。当 `src` 以 `".svg"` 结尾时会自动这样做。

```jsx
<Image src="/my-image.svg" unoptimized />
```

这会跳过图片优化 API，直接从来源提供 SVG。

使用 [`unoptimized`](#unoptimized) 时，Next.js 不会通过你的域名代理不受信任的远程图片。由于[同源策略](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Same-origin_policy)，这降低了 [XSS 风险](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/XSS)。你绝不能从自己的域名提供不受信任的 SVG。

如果你无法使用 [`unoptimized`](#unoptimized) prop 并且了解相关风险，可以通过 `dangerouslyAllowSVG: true` 在图片优化 API 中启用 SVG 透传。SVG 会被原样通过你的域名代理。

使用 `dangerouslyAllowSVG` 时，强烈建议保持默认的 `contentDispositionType: 'attachment'` 以强制浏览器下载图片，同时保持默认的 [`contentSecurityPolicy`](#contentsecuritypolicy) 以防止图片中嵌入的脚本执行。

```js title="next.config.js"
module.exports = {
  images: {
    dangerouslyAllowSVG: true,
  },
}
```

`dangerouslyAllowSVG` 的默认值为 `false`。

#### `contentDispositionType`

`contentDispositionType` 允许你配置 [`Content-Disposition`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Disposition) 头。

默认值为 `attachment`，会强制浏览器在直接访问时下载图片。当 [`dangerouslyAllowSVG`](#dangerouslyallowsvg) 为 true 时，这一点尤为重要，因为该 API 可以提供任意远程图片。

你可以选择配置 `inline`，允许浏览器在直接访问时渲染图片而不下载它。

```js title="next.config.js"
module.exports = {
  images: {
    contentDispositionType: 'inline',
  },
}
```

该选项仅适用于图片优化 API，不适用于 [`unoptimized`](#unoptimized) 图片或使用自定义 [`loader`](#loader) 的图片。

#### `contentSecurityPolicy`

`contentSecurityPolicy` 允许你配置图片的 [`Content-Security-Policy`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) 头。

默认值可防止使用 [`dangerouslyAllowSVG`](#dangerouslyallowsvg) 提供的 SVG 文件在未配置 [`contentDispositionType: 'attachment'`](#contentdispositiontype) 而被直接访问时执行脚本或包含 iframe。

```js title="next.config.js"
module.exports = {
  images: {
    contentSecurityPolicy: "script-src 'none'; frame-src 'none'; sandbox;", // default value
  },
}
```

你可以配置更严格的策略，例如同时将图片、样式和字体等其他资源限制在你应用的源：

```js title="next.config.js"
module.exports = {
  images: {
    contentSecurityPolicy:
      "default-src 'self'; script-src 'none'; frame-src 'none'; sandbox;",
  },
}
```

该选项仅适用于图片优化 API，不适用于 [`unoptimized`](#unoptimized) 图片或使用自定义 [`loader`](#loader) 的图片。

### 已弃用的配置选项

#### `domains`

> **Warning:**
>
> 自 Next.js 14 起已弃用，改用严格的 [`remotePatterns`](#remotepatterns)，以保护你的应用免受恶意用户攻击。

与 [`remotePatterns`](#remotepatterns) 类似，`domains` 配置可用于提供外部图片允许的主机名列表。但是，`domains` 配置不支持通配符模式匹配，也无法限制协议、端口或路径名。

由于大多数远程图片服务器在多个租户之间共享，使用 `remotePatterns` 来确保只优化预期的图片更安全。

以下是 `next.config.js` 文件中 `domains` 属性的示例：

```js title="next.config.js"
module.exports = {
  images: {
    domains: ['assets.acme.com'],
  },
}
```

## 函数

### `getImageProps`

`getImageProps` 函数可用于获取将传递给底层 `<img>` 元素的 props，并将它们改为传递给另一个组件、样式、canvas 等。

```jsx
import { getImageProps } from 'next/image'

const { props } = getImageProps({
  src: 'https://example.com/image.jpg',
  alt: 'A scenic mountain view',
  width: 1200,
  height: 800,
})

function ImageWithCaption() {
  return (
    <figure>
      <img {...props} />
      <figcaption>A scenic mountain view</figcaption>
    </figure>
  )
}
```

这还可以避免调用 React 的 `useState()`，从而带来更好的性能，但它不能与 [`placeholder`](#placeholder) prop 一起使用，因为占位符将永远不会被移除。

## 已知的浏览器缺陷

此 `next/image` 组件使用浏览器原生的[懒加载](https://caniuse.com/loading-lazy-attr)，在 Safari 15.4 之前的旧浏览器中可能回退为急切加载。使用模糊占位符时，Safari 12 之前的旧浏览器会回退为空占位符。当使用 `width`/`height` 为 `auto` 的样式时，在 Safari 15 之前不[保持宽高比](https://caniuse.com/mdn-html_elements_img_aspect_ratio_computed_from_attributes)的旧浏览器上可能造成[布局偏移](https://web.dev/cls/)。更多细节请参见[这段 MDN 视频](https://www.youtube.com/watch?v=4-d_SoCHeWE)。

- [Safari 15 - 16.3](https://bugs.webkit.org/show_bug.cgi?id=243601) 在加载时显示灰色边框。Safari 16.4 [修复了此问题](https://webkit.org/blog/13966/webkit-features-in-safari-16-4/#:~:text=Now%20in%20Safari%2016.4%2C%20a%20gray%20line%20no%20longer%20appears%20to%20mark%20the%20space%20where%20a%20lazy%2Dloaded%20image%20will%20appear%20once%20it%E2%80%99s%20been%20loaded.)。可能的解决方案：
  - 使用 CSS `@supports (font: -apple-system-body) and (-webkit-appearance: none) { img[loading="lazy"] { clip-path: inset(0.6px) } }`
  - 如果图片在首屏，使用 [`loading="eager"`](#loading)
- [Firefox 67+](https://bugzilla.mozilla.org/show_bug.cgi?id=1556156) 在加载时显示白色背景。可能的解决方案：
  - 启用 [AVIF `formats`](#formats)
  - 使用 [`placeholder`](#placeholder)

## 示例

### 为图片设置样式

为 Image 组件设置样式与为普通 `<img>` 元素设置样式类似，但有几点指引需要牢记：

使用 `className` 或 `style`，而不是 `styled-jsx`。在大多数情况下，我们推荐使用 `className` prop。它可以是导入的 [CSS Module](../../getting-started/css.md)、[全局样式表](../../getting-started/css.md#global-css)等。

```jsx
import styles from './styles.module.css'

export default function MyImage() {
  return <Image className={styles.image} src="/my-image.png" alt="My Image" />
}
```

你也可以使用 `style` prop 分配内联样式。

```jsx
export default function MyImage() {
  return (
    <Image style={{ borderRadius: '8px' }} src="/my-image.png" alt="My Image" />
  )
}
```

使用 `fill` 时，父元素必须定位，即设置 `position: relative`、`fixed` 或 `absolute`。图片本身使用 `position: absolute`，因此会相对于最近的有定位的祖先元素确定尺寸。

```jsx
<div style={{ position: 'relative' }}>
  <Image fill src="/my-image.png" alt="My Image" />
</div>
```

你不能使用 [styled-jsx](../../guides/css-in-js.md)，因为它的作用域仅限于当前组件（除非你将样式标记为 `global`）。

### 使用静态导出的响应式图片

当你导入静态图片时，Next.js 会根据文件自动设置其宽度和高度。你可以通过设置样式使图片响应式：

![响应式图片填满父容器的宽度和高度](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/responsive-image.png)

```jsx
import Image from 'next/image'
import mountains from '../public/mountains.jpg'

export default function Responsive() {
  return (
    <div style={{ display: 'flex', flexDirection: 'column' }}>
      <Image
        alt="Mountains"
        // Importing an image will
        // automatically set the width and height
        src={mountains}
        sizes="100vw"
        // Make the image display full width
        // and preserve its aspect ratio
        style={{
          width: '100%',
          height: 'auto',
        }}
      />
    </div>
  )
}
```

### 使用远程 URL 的响应式图片

如果源图片是动态的或来自远程 URL，你必须提供 width 和 height props，以便 Next.js 计算宽高比：

```jsx title="components/page.js"
import Image from 'next/image'

export default function Page({ photoUrl }) {
  return (
    <Image
      src={photoUrl}
      alt="Picture of the author"
      sizes="100vw"
      style={{
        width: '100%',
        height: 'auto',
      }}
      width={500}
      height={300}
    />
  )
}
```

试一试：

- [演示响应视口的图片](https://image-component.nextjs.gallery/responsive)

### 使用 `fill` 的响应式图片

如果你不知道图片的宽高比，可以添加 [`fill` prop](#fill) 并将 `objectFit` prop 设为 `cover`。这会使图片填满父容器的完整宽度。

![填满父容器宽度的图片网格](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/fill-container.png)

```jsx
import Image from 'next/image'
import mountains from '../public/mountains.jpg'

export default function Fill() {
  return (
    <div
      style={{
        display: 'grid',
        gridGap: '8px',
        gridTemplateColumns: 'repeat(auto-fit, minmax(400px, auto))',
      }}
    >
      <div style={{ position: 'relative', width: '400px' }}>
        <Image
          alt="Mountains"
          src={mountains}
          fill
          sizes="(min-width: 808px) 50vw, 100vw"
          style={{
            objectFit: 'cover', // cover, contain, none
          }}
        />
      </div>
      {/* And more images in the grid... */}
    </div>
  )
}
```

### 背景图片

使用 `fill` prop 使图片覆盖整个屏幕区域：

![占据页面完整宽度和高度的背景图片](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/background-image.png)

```jsx
import Image from 'next/image'
import mountains from '../public/mountains.jpg'

export default function Background() {
  return (
    <Image
      alt="Mountains"
      src={mountains}
      placeholder="blur"
      quality={100}
      fill
      sizes="100vw"
      style={{
        objectFit: 'cover',
      }}
    />
  )
}
```

有关 Image 组件与各种样式搭配使用的示例，请参见 [Image 组件演示](https://image-component.nextjs.gallery)。

### 远程图片

要使用远程图片，`src` 属性应为 URL 字符串。

```jsx title="app/page.js"
import Image from 'next/image'

export default function Page() {
  return (
    <Image
      src="https://s3.amazonaws.com/my-bucket/profile.png"
      alt="Picture of the author"
      width={500}
      height={500}
    />
  )
}
```

由于 Next.js 在构建过程中无法访问远程文件，你需要手动提供 [`width`](./image.md#width-and-height)、[`height`](./image.md#width-and-height) 以及可选的 [`blurDataURL`](./image.md#blurdataurl) props。

`width` 和 `height` 属性用于推断图片的正确宽高比，避免图片加载进来时产生布局偏移。`width` 和 `height` *不会*决定图片文件的渲染尺寸。

为了安全地允许优化图片，请在 `next.config.js` 中定义一组受支持的 URL 模式。请尽可能具体，以防恶意使用。例如，以下配置只允许来自特定 AWS S3 存储桶的图片：

```js title="next.config.js"
module.exports = {
  images: {
    remotePatterns: [
      {
        protocol: 'https',
        hostname: 's3.amazonaws.com',
        port: '',
        pathname: '/my-bucket/**',
        search: '',
      },
    ],
  },
}
```

### 主题检测

如果你想为浅色和深色模式显示不同的图片，可以创建一个新组件，包裹两个 `<Image>` 组件，并根据 CSS 媒体查询显示正确的那一个。

```css title="components/theme-image.module.css"
.imgDark {
  display: none;
}

@media (prefers-color-scheme: dark) {
  .imgLight {
    display: none;
  }
  .imgDark {
    display: unset;
  }
}
```

**TypeScript**

```tsx title="components/theme-image.tsx" 
import styles from './theme-image.module.css'
import Image, { ImageProps } from 'next/image'

type Props = Omit<ImageProps, 'src' | 'preload' | 'loading'> & {
  srcLight: string
  srcDark: string
}

const ThemeImage = (props: Props) => {
  const { srcLight, srcDark, ...rest } = props

  return (
    <>
      <Image {...rest} src={srcLight} className={styles.imgLight} />
      <Image {...rest} src={srcDark} className={styles.imgDark} />
    </>
  )
}
```

**JavaScript**

```jsx title="components/theme-image.js" 
import styles from './theme-image.module.css'
import Image from 'next/image'

const ThemeImage = (props) => {
  const { srcLight, srcDark, ...rest } = props

  return (
    <>
      <Image {...rest} src={srcLight} className={styles.imgLight} />
      <Image {...rest} src={srcDark} className={styles.imgDark} />
    </>
  )
}
```

> **Good to know:**
>
> `loading="lazy"` 的默认行为确保只加载正确的图片。你不能使用 `preload` 或 `loading="eager"`，因为这会导致两张图片都被加载。你可以改为使用 [`fetchPriority="high"`](https://developer.mozilla.org/docs/Web/API/HTMLImageElement/fetchPriority)。

试一试：

- [演示浅色/深色模式主题检测](https://image-component.nextjs.gallery/theme)

### 艺术指导

如果你想为移动端和桌面端显示不同的图片（有时称为[艺术指导](https://developer.mozilla.org/en-US/docs/Learn/HTML/Multimedia_and_embedding/Responsive_images#art_direction)），可以向 `getImageProps()` 提供不同的 `src`、`width`、`height` 和 `quality` props。

```jsx title="app/page.js"
import { getImageProps } from 'next/image'

export default function Home() {
  const common = { alt: 'Art Direction Example', sizes: '100vw' }
  const {
    props: { srcSet: desktop },
  } = getImageProps({
    ...common,
    width: 1440,
    height: 875,
    quality: 80,
    src: '/desktop.jpg',
  })
  const {
    props: { srcSet: mobile, ...rest },
  } = getImageProps({
    ...common,
    width: 750,
    height: 1334,
    quality: 70,
    src: '/mobile.jpg',
  })

  return (
    <picture>
      <source media="(min-width: 1000px)" srcSet={desktop} />
      <source media="(min-width: 500px)" srcSet={mobile} />
      <img {...rest} style={{ width: '100%', height: 'auto' }} />
    </picture>
  )
}
```

### 背景 CSS

你甚至可以将 `srcSet` 字符串转换为 [`image-set()`](https://developer.mozilla.org/en-US/docs/Web/CSS/image/image-set) CSS 函数，以优化背景图片。

```jsx title="app/page.js"
import { getImageProps } from 'next/image'

function getBackgroundImage(srcSet = '') {
  const imageSet = srcSet
    .split(', ')
    .map((str) => {
      const [url, dpi] = str.split(' ')
      return `url("${url}") ${dpi}`
    })
    .join(', ')
  return `image-set(${imageSet})`
}

export default function Home() {
  const {
    props: { srcSet },
  } = getImageProps({ alt: '', width: 128, height: 128, src: '/img.png' })
  const backgroundImage = getBackgroundImage(srcSet)
  const style = { height: '100vh', width: '100vw', backgroundImage }

  return (
    <main style={style}>
      <h1>Hello World</h1>
    </main>
  )
}
```

## 版本历史

| 版本       | 变更                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `v16.1.7`  | 新增 `maximumDiskCacheSize` 配置。                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `v16.1.2`  | 新增 `maximumResponseBody` 配置。                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `v16.0.0`  | `qualities` 默认配置改为 `[75]`，新增 `preload` prop，`priority` prop 弃用，新增 `dangerouslyAllowLocalIP` 配置，新增 `maximumRedirects` 配置。                                                                                                                                                                                                                                                                                                                                            |
| `v15.3.0`  | `remotePatterns` 新增支持 `URL` 对象数组。                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `v15.0.0`  | `contentDispositionType` 配置默认值改为 `attachment`。                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `v14.2.23` | 新增 `qualities` 配置。                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `v14.2.15` | 新增 `decoding` prop，新增 `localPatterns` 配置。                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `v14.2.14` | 新增 `remotePatterns.search` prop。                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `v14.2.0`  | 新增 `overrideSrc` prop。                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `v14.1.0`  | `getImageProps()` 已稳定。                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `v14.0.0`  | `onLoadingComplete` prop 和 `domains` 配置弃用。                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `v13.4.14` | `placeholder` prop 支持 `data:/image...`                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `v13.2.0`  | 新增 `contentDispositionType` 配置。                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `v13.0.6`  | 新增 `ref` prop。                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `v13.0.0`  | `next/image` 导入被重命名为 `next/legacy/image`。`next/future/image` 导入被重命名为 `next/image`。[提供了 codemod](../../guides/upgrading/codemods.md#next-image-to-legacy-image)，可安全自动地重命名你的导入。移除了 `<span>` 包裹元素。移除了 `layout`、`objectFit`、`objectPosition`、`lazyBoundary`、`lazyRoot` props。`alt` 为必填。`onLoadingComplete` 接收对 `img` 元素的引用。移除了内置 loader 配置。 |
| `v12.3.0`  | `remotePatterns` 和 `unoptimized` 配置已稳定。                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `v12.2.0`  | 新增实验性的 `remotePatterns` 和实验性的 `unoptimized` 配置。移除 `layout="raw"`。                                                                                                                                                                                                                                                                                                                                                                                                         |
| `v12.1.1`  | 新增 `style` prop。新增对 `layout="raw"` 的实验性支持。                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `v12.1.0`  | 新增 `dangerouslyAllowSVG` 和 `contentSecurityPolicy` 配置。                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `v12.0.9`  | 新增 `lazyRoot` prop。                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `v12.0.0`  | 新增 `formats` 配置。<br />新增 AVIF 支持。<br />包裹元素从 `<div>` 改为 `<span>`。                                                                                                                                                                                                                                                                                                                                                                                                        |
| `v11.1.0`  | 新增 `onLoadingComplete` 和 `lazyBoundary` props。                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `v11.0.0`  | `src` prop 支持静态导入。<br />新增 `placeholder` prop。<br />新增 `blurDataURL` prop。                                                                                                                                                                                                                                                                                                                                                                                                    |
| `v10.0.5`  | 新增 `loader` prop。                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `v10.0.1`  | 新增 `layout` prop。                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `v10.0.0`  | 引入 `next/image`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
