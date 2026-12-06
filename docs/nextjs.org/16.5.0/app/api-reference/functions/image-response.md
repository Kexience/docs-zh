---
source_url: https://nextjs.org/docs/app/api-reference/functions/image-response
source_hash: sha256:4294b5a90c2f972c1a1745dfcc52dee8a3db91a43f286a9c77f4045700823971
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# ImageResponse

`ImageResponse` 构造函数让你可以用 JSX 和 CSS 生成动态图片。这适合生成社交媒体图片，例如 Open Graph 图片、Twitter card 等。

## 参考

### 参数

`ImageResponse` 提供以下参数：

```jsx
import { ImageResponse } from 'next/og'

new ImageResponse(
  element: ReactElement,
  options: {
    width?: number = 1200
    height?: number = 630
    emoji?: 'twemoji' | 'blobmoji' | 'noto' | 'openmoji' = 'twemoji',
    fonts?: {
      name: string,
      data: ArrayBuffer,
      weight: number,
      style: 'normal' | 'italic'
    }[]
    debug?: boolean = false

    // Options that will be passed to the HTTP response
    status?: number = 200
    statusText?: string
    headers?: Record<string, string>
  },
)
```

> 示例见 [Vercel OG Playground](https://og-playground.vercel.app/)。

### 支持的 HTML 和 CSS 特性

`ImageResponse` 支持常见的 CSS 属性，包括 flexbox 和绝对定位、自定义字体、文本换行、居中以及嵌套图片。

受支持的 HTML 和 CSS 特性列表请参阅 [Satori 的文档](https://github.com/vercel/satori#css)。

## 行为

- `ImageResponse` 使用 [@vercel/og](https://vercel.com/docs/og-image-generation)、[Satori](https://github.com/vercel/satori) 和 Resvg 把 HTML 和 CSS 转换成 PNG。
- 仅支持 flexbox 和一部分 CSS 属性。高级布局（例如 `display: grid`）无法正常工作。
- 打包体积上限为 `500KB`。体积包含你的 JSX、CSS、字体、图片以及任何其他资源。如果超出限制，请考虑减小资源体积或在运行时抓取。
- 仅支持 `ttf`、`otf` 和 `woff` 字体格式。为了最大化字体解析速度，推荐使用 `ttf` 或 `otf` 而不是 `woff`。

## 示例

### 路由处理器

`ImageResponse` 可以在路由处理器中使用，在请求时动态生成图片。

```jsx title="app/api/route.js"
import { ImageResponse } from 'next/og'

export async function GET() {
  try {
    return new ImageResponse(
      (
        <div
          style={{
            height: '100%',
            width: '100%',
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            justifyContent: 'center',
            backgroundColor: 'white',
            padding: '40px',
          }}
        >
          <div
            style={{
              fontSize: 60,
              fontWeight: 'bold',
              color: 'black',
              textAlign: 'center',
            }}
          >
            Welcome to My Site
          </div>
          <div
            style={{
              fontSize: 30,
              color: '#666',
              marginTop: '20px',
            }}
          >
            Generated with Next.js ImageResponse
          </div>
        </div>
      ),
      {
        width: 1200,
        height: 630,
      }
    )
  } catch (e) {
    console.log(`${e.message}`)
    return new Response(`Failed to generate the image`, {
      status: 500,
    })
  }
}
```

### 基于文件的 Metadata

你可以在 [`opengraph-image.tsx`](../file-conventions/metadata/opengraph-image.md) 文件中使用 `ImageResponse`，在构建时或请求时动态生成 Open Graph 图片。

```tsx title="app/opengraph-image.tsx"
import { ImageResponse } from 'next/og'

// Image metadata
export const alt = 'My site'
export const size = {
  width: 1200,
  height: 630,
}

export const contentType = 'image/png'

// Image generation
export default async function Image() {
  return new ImageResponse(
    (
      // ImageResponse JSX element
      <div
        style={{
          fontSize: 128,
          background: 'white',
          width: '100%',
          height: '100%',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        My site
      </div>
    ),
    // ImageResponse options
    {
      // For convenience, we can re-use the exported opengraph-image
      // size config to also set the ImageResponse's width and height.
      ...size,
    }
  )
}
```

### 自定义字体

你可以在选项里提供 `fonts` 数组，在 `ImageResponse` 中使用自定义字体。字体不依赖请求数据，因此在模块作用域中读取一次即可。参见[可预测的值](../../getting-started/caching.md#predictable-values)。

```tsx title="app/opengraph-image.tsx"
import { ImageResponse } from 'next/og'
import { readFile } from 'node:fs/promises'
import { join } from 'node:path'

// Image metadata
export const alt = 'My site'
export const size = {
  width: 1200,
  height: 630,
}

export const contentType = 'image/png'

const interSemiBold = await readFile(
  join(process.cwd(), 'assets/Inter-SemiBold.ttf')
)

// Image generation
export default async function Image() {
  return new ImageResponse(
    (
      // ...
    ),
    // ImageResponse options
    {
      // For convenience, we can re-use the exported opengraph-image
      // size config to also set the ImageResponse's width and height.
      ...size,
      fonts: [
        {
          name: 'Inter',
          data: interSemiBold,
          style: 'normal',
          weight: 400,
        },
      ],
    }
  )
}
```

## 版本历史

| 版本      | 变更                                                   |
| --------- | ------------------------------------------------------ |
| `v14.0.0` | `ImageResponse` 从 `next/server` 移至 `next/og`        |
| `v13.3.0` | `ImageResponse` 可以从 `next/server` 导入。            |
| `v13.0.0` | 通过 `@vercel/og` 包引入 `ImageResponse`。             |
