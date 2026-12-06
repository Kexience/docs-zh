---
source_url: https://nextjs.org/docs/app/getting-started/images
source_hash: sha256:e83749c887b76e1e24531f2f3d6e4fb674e19ed0149016c74297ea0ea4e8808d
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 图片优化

Next.js 的 [`<Image>`](../api-reference/components/image.md) 组件扩展了 HTML 的 `<img>` 元素，提供以下能力：

- **尺寸优化：** 自动为每台设备返回尺寸正确的图片，并使用 WebP 等现代图片格式。
- **视觉稳定性：** 在图片加载时自动防止[布局偏移](https://web.dev/articles/cls)。
- **更快的页面加载：** 通过浏览器原生的懒加载，仅在图片进入视口时加载，并可选支持模糊占位图。
- **资源灵活性：** 按需调整图片尺寸，即使是存放在远程服务器上的图片。

要开始使用 `<Image>`，请从 `next/image` 导入它并在组件中渲染。

**TypeScript**

```tsx title="app/page.tsx" 
import Image from 'next/image'

export default function Page() {
  return <Image src="" alt="" />
}
```

**JavaScript**

```jsx title="app/page.js" 
import Image from 'next/image'

export default function Page() {
  return <Image src="" alt="" />
}
```

`src` 属性可以是[本地](#local-images)或[远程](#remote-images)图片。

> **🎥 观看：**
>
> 进一步了解如何使用 `next/image` → [YouTube（9 分钟）](https://youtu.be/IU_qq_c_lKA)。

## 本地图片

你可以把图片和字体等静态文件存放在根目录下名为 [`public`](../api-reference/file-conventions/public-folder.md) 的文件夹中。`public` 内的文件可以在代码中以基础 URL（`/`）为起点引用。

![展示 app 和 public 文件夹的目录结构](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/public-folder.png)

**TypeScript**

```tsx title="app/page.tsx" 
import Image from 'next/image'

export default function Page() {
  return (
    <Image
      src="/profile.png"
      alt="Picture of the author"
      width={500}
      height={500}
    />
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Image from 'next/image'

export default function Page() {
  return (
    <Image
      src="/profile.png"
      alt="Picture of the author"
      width={500}
      height={500}
    />
  )
}
```

如果图片是静态导入的，Next.js 会自动确定其固有[`width`](../api-reference/components/image.md#width-and-height)和[`height`](../api-reference/components/image.md#width-and-height)。这些值用于确定图片比例，并在图片加载期间防止[累积布局偏移](https://web.dev/articles/cls)。

**TypeScript**

```tsx title="app/page.tsx" 
import Image from 'next/image'
import ProfileImage from './profile.png'

export default function Page() {
  return (
    <Image
      src={ProfileImage}
      alt="Picture of the author"
      // width={500} automatically provided
      // height={500} automatically provided
      // blurDataURL="data:..." automatically provided
      // placeholder="blur" // Optional blur-up while loading
    />
  )
}
```

**JavaScript**

```jsx title="app/page.js" 
import Image from 'next/image'
import ProfileImage from './profile.png'

export default function Page() {
  return (
    <Image
      src={ProfileImage}
      alt="Picture of the author"
      // width={500} automatically provided
      // height={500} automatically provided
      // blurDataURL="data:..." automatically provided
      // placeholder="blur" // Optional blur-up while loading
    />
  )
}
```

### 不使用静态导入的图片

如果你无法对图片使用静态 `import`，可以在服务器组件中使用动态 `import()`，同样能获得自动的 `width`、`height` 和 `blurDataURL`：

**TypeScript**

```tsx title="app/blog/[slug]/page.tsx" 
import Image from 'next/image'

async function PostImage({
  imageFilename,
  alt,
}: {
  imageFilename: string
  alt: string
}) {
  const { default: image } = await import(
    `../content/blog/images/${imageFilename}`
  )
  // image contains width, height, and blurDataURL
  return <Image src={image} alt={alt} />
}
```

**JavaScript**

```jsx title="app/blog/[slug]/page.js" 
import Image from 'next/image'

async function PostImage({ imageFilename, alt }) {
  const { default: image } = await import(
    `../content/blog/images/${imageFilename}`
  )
  // image contains width, height, and blurDataURL
  return <Image src={image} alt={alt} />
}
```

如果你配置了[路径别名](https://www.typescriptlang.org/tsconfig/#paths)（例如 `@/`），可以用它代替相对路径：

```tsx
const { default: image } = await import(
  `@/content/blog/images/${imageFilename}`
)
```

路径必须包含静态前缀（例如 `../content/blog/images/`）。请尽可能具体，因为匹配该前缀的**所有**文件都会被打包。只有你指定目录中的文件会被包含，因此外部输入无法访问该目录之外的路径。

## 远程图片

要使用远程图片，可以为 `src` 属性提供一个 URL 字符串。

**TypeScript**

```tsx title="app/page.tsx" 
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

**JavaScript**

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

由于 Next.js 在构建过程中无法访问远程文件，你需要手动提供 [`width`](../api-reference/components/image.md#width-and-height)、[`height`](../api-reference/components/image.md#width-and-height) 以及可选的 [`blurDataURL`](../api-reference/components/image.md#blurdataurl) 属性。`width` 和 `height` 用于推断图片的正确宽高比，避免图片加载时产生布局偏移。或者，你可以使用 [`fill` 属性](../api-reference/components/image.md#fill) 让图片填满父元素的大小。

要安全地允许来自远程服务器的图片，你需要在 [`next.config.js`](../api-reference/config/next-config-js.md) 中定义受支持的 URL 模式列表。请尽可能具体，以防被恶意利用。例如，下面的配置只允许来自某个特定 AWS S3 存储桶的图片：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const config: NextConfig = {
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

export default config
```

**JavaScript**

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

## API 参考

阅读 API 参考以了解 Next.js Image 的完整特性。

- [Image 组件](../api-reference/components/image.md)：使用内置的 `next/image` 组件在 Next.js 应用中优化图片。
