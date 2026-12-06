---
source_url: https://nextjs.org/docs/app/api-reference/functions/generate-image-metadata
source_hash: sha256:9ccfa936e69760334dfcfa2a15aa215a3eb35177bc8b16756fae633de9711747
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# generateImageMetadata

你可以用 `generateImageMetadata` 为同一个路由段生成同一张图片的多个版本，或返回多张图片。当你不想硬编码 metadata 值（例如图标）时，这很有用。

## 参数

`generateImageMetadata` 函数接受以下参数：

#### `params`（可选）

一个对象，包含从根段到调用 `generateImageMetadata` 所在段的[动态路由参数](../file-conventions/dynamic-routes.md)对象。

**TypeScript**

```tsx title="icon.tsx" 
export function generateImageMetadata({
  params,
}: {
  params: { slug: string }
}) {
  // ...
}
```

**JavaScript**

```jsx title="icon.js" 
export function generateImageMetadata({ params }) {
  // ...
}
```

| 路由                           | URL         | `params`                  |
| ------------------------------- | ----------- | ------------------------- |
| `app/shop/icon.js`              | `/shop`     | `undefined`               |
| `app/shop/[slug]/icon.js`       | `/shop/1`   | `{ slug: '1' }`           |
| `app/shop/[tag]/[item]/icon.js` | `/shop/1/2` | `{ tag: '1', item: '2' }` |

## 返回值

`generateImageMetadata` 函数应返回一个对象数组，其中包含图片的 metadata，例如 `alt` 和 `size`。此外，每一项**必须**包含 `id` 值，它会作为 promise 传给图片生成函数的 props。

| 图片 Metadata 对象 | 类型                                |
| --------------------- | ----------------------------------- |
| `id`                  | `string`（必填）                 |
| `alt`                 | `string`                            |
| `size`                | `{ width: number; height: number }` |
| `contentType`         | `string`                            |

**TypeScript**

```tsx title="icon.tsx" 
import { ImageResponse } from 'next/og'

export function generateImageMetadata() {
  return [
    {
      contentType: 'image/png',
      size: { width: 48, height: 48 },
      id: 'small',
    },
    {
      contentType: 'image/png',
      size: { width: 72, height: 72 },
      id: 'medium',
    },
  ]
}

export default async function Icon({ id }: { id: Promise<string | number> }) {
  const iconId = await id
  return new ImageResponse(
    (
      <div
        style={{
          width: '100%',
          height: '100%',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          fontSize: 88,
          background: '#000',
          color: '#fafafa',
        }}
      >
        Icon {iconId}
      </div>
    )
  )
}
```

**JavaScript**

```jsx title="icon.js" 
import { ImageResponse } from 'next/og'

export function generateImageMetadata() {
  return [
    {
      contentType: 'image/png',
      size: { width: 48, height: 48 },
      id: 'small',
    },
    {
      contentType: 'image/png',
      size: { width: 72, height: 72 },
      id: 'medium',
    },
  ]
}

export default async function Icon({ id }) {
  const iconId = await id
  return new ImageResponse(
    (
      <div
        style={{
          width: '100%',
          height: '100%',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          fontSize: 88,
          background: '#000',
          color: '#fafafa',
        }}
      >
        Icon {iconId}
      </div>
    )
  )
}
```

## 图片生成函数的 props

使用 `generateImageMetadata` 时，默认导出的图片生成函数会接收以下 props：

#### `id`

一个 promise，解析为 `generateImageMetadata` 返回的某一项中的 `id` 值。`id` 是 `string` 还是 `number`，取决于 `generateImageMetadata` 返回的内容。

**TypeScript**

```tsx title="icon.tsx" 
export default async function Icon({ id }: { id: Promise<string | number> }) {
  const iconId = await id
  // Use iconId to generate the image
}
```

**JavaScript**

```jsx title="icon.js" 
export default async function Icon({ id }) {
  const iconId = await id
  // Use iconId to generate the image
}
```

#### `params`（可选）

一个 promise，解析为包含从根段到图片所在段的[动态路由参数](../file-conventions/dynamic-routes.md)的对象。

**TypeScript**

```tsx title="icon.tsx" 
export default async function Icon({
  params,
}: {
  params: Promise<{ slug: string }>
}) {
  const { slug } = await params
  // Use slug to generate the image
}
```

**JavaScript**

```jsx title="icon.js" 
export default async function Icon({ params }) {
  const { slug } = await params
  // Use slug to generate the image
}
```

### 示例

#### 使用外部数据

这个示例使用 `params` 对象和外部数据，为一个路由段生成多张 [Open Graph 图片](../file-conventions/metadata/opengraph-image.md)。

**TypeScript**

```tsx title="app/products/[id]/opengraph-image.tsx" 
import { ImageResponse } from 'next/og'
import { getCaptionForImage, getOGImages } from '@/app/utils/images'

export async function generateImageMetadata({
  params,
}: {
  params: { id: string }
}) {
  const images = await getOGImages(params.id)

  return images.map((image, idx) => ({
    id: idx,
    size: { width: 1200, height: 600 },
    alt: image.text,
    contentType: 'image/png',
  }))
}

export default async function Image({
  params,
  id,
}: {
  params: Promise<{ id: string }>
  id: Promise<number>
}) {
  const productId = (await params).id
  const imageId = await id
  const text = await getCaptionForImage(productId, imageId)

  return new ImageResponse(
    (
      <div
        style={
          {
            // ...
          }
        }
      >
        {text}
      </div>
    )
  )
}
```

**JavaScript**

```jsx title="app/products/[id]/opengraph-image.js" 
import { ImageResponse } from 'next/og'
import { getCaptionForImage, getOGImages } from '@/app/utils/images'

export async function generateImageMetadata({ params }) {
  const images = await getOGImages(params.id)

  return images.map((image, idx) => ({
    id: idx,
    size: { width: 1200, height: 600 },
    alt: image.text,
    contentType: 'image/png',
  }))
}

export default async function Image({ params, id }) {
  const productId = (await params).id
  const imageId = await id
  const text = await getCaptionForImage(productId, imageId)

  return new ImageResponse(
    (
      <div
        style={
          {
            // ...
          }
        }
      >
        {text}
      </div>
    )
  )
}
```

## 版本历史

| 版本   | 变更                                                                                             |
| --------- | --------------------------------------------------------------------------------------------------- |
| `v16.0.0` | 传给图片生成函数的 `id` 现在是解析为 `string` 或 `number` 的 promise |
| `v16.0.0` | 传给图片生成函数的 `params` 现在是解析为对象的 promise        |
| `v13.3.0` | 引入 `generateImageMetadata`。                                                                 |

## 下一步

查看所有 Metadata API 选项。

- [Metadata 文件](../file-conventions/metadata.md)：metadata 文件约定的 API 文档。
