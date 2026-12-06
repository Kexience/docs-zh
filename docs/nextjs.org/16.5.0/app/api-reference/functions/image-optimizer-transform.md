---
source_url: https://nextjs.org/docs/app/api-reference/functions/image-optimizer-transform
source_hash: sha256:e18ccf538407c2c1c72f081bcebdb2d88035b51bf89ac0918b9b50f1672332e9
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# next/experimental/image-optimizer-transform

> 此功能目前处于实验阶段，可能会发生变化，不建议用于生产环境。你可以试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享反馈。

`next/experimental/image-optimizer-transform` 模块把 Next.js [图片优化](../components/image.md)的转换步骤暴露为一个独立的 Node.js 模块，依赖图很小，因此图片缩放和格式转换（由 [sharp](https://sharp.pixelplumbing.com/) 提供支持）可以在主服务器进程之外运行。

**TypeScript**

```ts highlight={1,3} title="optimize.ts" 
import { imageOptimizerTransform } from 'next/experimental/image-optimizer-transform'

const result = await imageOptimizerTransform(
  {
    buffer: upstreamBuffer, // Buffer of the source image
    contentType: null,
    cacheControl: 'public, max-age=120',
    etag: 'source-etag',
  },
  { href: '/me.png', width: 64, quality: 75, mimeType: 'image/webp' },
  { minimumCacheTTL: 60 }
)
// result.contentType === 'image/webp'
```

**JavaScript**

```js highlight={1,3} title="optimize.js" 
import { imageOptimizerTransform } from 'next/experimental/image-optimizer-transform'

const result = await imageOptimizerTransform(
  {
    buffer: upstreamBuffer, // Buffer of the source image
    contentType: null,
    cacheControl: 'public, max-age=120',
    etag: 'source-etag',
  },
  { href: '/me.png', width: 64, quality: 75, mimeType: 'image/webp' },
  { minimumCacheTTL: 60 }
)
// result.contentType === 'image/webp'
```

## 参考

### imageOptimizerTransform

```ts
async function imageOptimizerTransform(
  imageUpstream: ImageUpstream,
  paramsResult: ImageOptimizerTransformParams,
  opts?: ImageOptimizerTransformOptions
): Promise<ImageOptimizerResult>
```

校验上游图片，用 sharp 或 `@next/safe-image-optimization` 优化它，并返回结果及缓存元数据。

#### imageUpstream

| 字段           | 类型                          | 描述                                                                                       |
| -------------- | ----------------------------- | ------------------------------------------------------------------------------------------ |
| `buffer`       | `Buffer`                      | 源图片字节。                                                                               |
| `contentType`  | `string \| null \| undefined` | 上游报告的 content type。不被信任；类型会从 buffer 中检测。                                |
| `cacheControl` | `string \| null \| undefined` | 上游的 `Cache-Control` 响应头。用于计算 `maxAge`。                                         |
| `etag`         | `string`                      | 上游 ETag。会作为 `upstreamEtag` 返回，当跳过优化时也会作为 `etag` 返回。                  |

#### paramsResult

| 字段       | 类型     | 描述                                                         |
| ---------- | -------- | ------------------------------------------------------------ |
| `href`     | `string` | 图片的源 URL。用于日志和错误消息。                           |
| `width`    | `number` | 目标宽度（像素）。                                           |
| `quality`  | `number` | 目标质量，1 到 100 之间的整数。                              |
| `mimeType` | `string` | 请求的输出 MIME 类型。空字符串表示没有偏好。                 |

#### opts

所有字段都是可选的。

| 字段                    | 类型              | 默认值      | 描述                                                                                                                                                                                                        |
| ----------------------- | ----------------- | ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `dangerouslyAllowSVG`   | `boolean`         | `false`     | 允许 SVG 源。为 `false` 时，SVG 源会抛出 `ImageError`。                                                                                                                                                     |
| `minimumCacheTTL`       | `number`          | `0`         | 结果的最小 `maxAge`，以秒为单位。                                                                                                                                                                           |
| `concurrency`           | `number \| null`  | `undefined` | 使用 sharp 时，每张图片使用的 libvips 线程数。使用 `safeImageOptimization` 时，并行优化的最大图片数。默认值由可用的 CPU 核心数推导。                                                                       |
| `operationCache`        | `boolean \| null` | `undefined` | 启用或禁用 libvips 操作缓存。不是布尔值时使用 sharp 的默认值。仅由 sharp 使用。                                                                                                                             |
| `maxInputPixels`        | `number`          | `undefined` | 源图片的最大像素数。省略时使用 sharp 的默认值 `268402689`。                                                                                                                                                 |
| `sequentialRead`        | `boolean \| null` | `undefined` | 作为 [`sequentialRead`] 传给 sharp。仅由 sharp 使用。                                                                                                                                                       |
| `timeoutInSeconds`      | `number`          | `7`         | 单张图片的处理超时时间。                                                                                                                                                                                    |
| `mozjpeg`               | `boolean`         | `true`      | 用 mozjpeg 编码 JPEG 输出。速度慢很多，但生成的文件更小。                                                                                                                                                   |
| `safeImageOptimization` | `boolean`         | `false`     | 使用 `@next/safe-image-optimization` 而不是 sharp 进行优化。                                                                                                                                                |
| `logger`                | `object`          | `undefined` | 带有 `error(...args)` 和 `warnOnce(message)` 的 logger。省略时不会记录任何日志。                                                                                                                            |

[`sequentialRead`]: https://sharp.pixelplumbing.com/api-constructor/#new
这些字段对应于 `next.config.js` 中的 [`images`](../config/next-config-js/images.md) 和 `experimental.imgOpt*` 选项，但默认值并不相同。例如，Next.js 把 `images.minimumCacheTTL` 默认为 `14400`。`safeImageOptimization` 对应于 `experimental.imgOptSafeMode.nextImage`。

当 `safeImageOptimization` 为 `true` 时，仅支持 WebP、PNG、JPEG 和 GIF 输出。请求其他输出类型会返回上游图片，并设置 `error`。`operationCache` 和 `sequentialRead` 会被忽略。

#### 返回值

`Promise<ImageOptimizerResult>`，包含以下字段：

| 字段           | 类型      | 描述                                                                     |
| -------------- | --------- | ------------------------------------------------------------------------ |
| `buffer`       | `Buffer`  | 优化后的图片，或者在跳过优化或优化失败时的上游图片。                     |
| `contentType`  | `string`  | `buffer` 的 MIME 类型。                                                  |
| `maxAge`       | `number`  | 缓存时长，以秒为单位。                                                   |
| `etag`         | `string`  | 所返回 buffer 的 ETag。                                                  |
| `upstreamEtag` | `string`  | 上游图片的 ETag。                                                        |
| `optimized`    | `boolean` | `buffer` 被转换时为 `true`，返回上游图片时为 `false`。                   |
| `error`        | `unknown` | 仅在优化失败并改为返回上游图片时存在。                                   |

该函数按顺序执行以下步骤：

1. 把 `maxAge` 计算为 `opts.minimumCacheTTL` 与上游 `Cache-Control` 的 `s-maxage` 或 `max-age` 指令两者中的较大值。
2. 从 `imageUpstream.buffer` 的 magic bytes 检测 content type。
3. 当 buffer 不是可识别的图片，或图片是 SVG 而 `opts.dangerouslyAllowSVG` 为 `false` 时，抛出 `statusCode` 为 400 的 `ImageError`。
4. 对动态 WebP、PNG 和 GIF 源原样返回，不进行优化，并调用 `logger.warnOnce`。
5. 对 SVG、ICO、ICNS、BMP、JXL 和 HEIC 源不作修改地返回。
6. 选择输出类型：`paramsResult.mimeType` 非空时使用它；WebP 或 AVIF 源未请求类型时使用 `image/jpeg`；否则使用检测到的源类型。
7. 缩放并重新编码图片。输出会根据源图片的 EXIF 方向自动旋转。
8. 失败时返回上游的 buffer 和 content type，`maxAge` 设为 `opts.minimumCacheTTL`，捕获到的值放到 `result.error`。失败不会抛出。

### getMaxAge

```ts
function getMaxAge(cacheControl: string | null | undefined): number
```

解析 `Cache-Control` 响应头的值，以整数秒返回 `s-maxage` 指令；若没有 `s-maxage`，则返回 `max-age` 指令。两个指令都不存在或其值不是数字时返回 `0`。这与图片优化器在计算 `maxAge` 时对上游响应所做的解析完全相同。

```ts
const maxAge = getMaxAge('public, max-age=120') // 120
```

### getSharp

```ts
function getSharp(
  concurrency: number | null | undefined,
  operationCache: boolean | null | undefined
): typeof import('sharp').default
```

只加载一次 `sharp` 模块，应用配置，并返回记忆化的实例。

| 参数             | 类型                           | 描述                                                                                                                                                                       |
| ---------------- | ------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `concurrency`    | `number \| null \| undefined`  | libvips 线程池大小。不是数字时，默认为当前并发数在开发模式下除以 4、生产模式下除以 2，且最小为 1。                                                                         |
| `operationCache` | `boolean \| null \| undefined` | 为布尔值时传给 `sharp.cache()`，以启用或禁用 libvips 操作缓存。                                                                                                            |

首次加载时，`getSharp` 会把 libvips 的图片加载器限制为 HEIF（AVIF）、JPEG、GIF、PNG、SVG、TIFF 和 WebP。如果未安装 `sharp`，它会抛出一个建议运行 `npm install --cpu=wasm32 sharp` 的错误。

### ImageError

```ts
class ImageError extends Error {
  statusCode: number
  constructor(statusCode: number, message: string)
}
```

`imageOptimizerTransform` 针对无效输入抛出的错误类型。`statusCode` 为 400 或更大时会保留，任何更小的值都会被替换为 500。

## Good to know

- `sharp` 是必需的，会在首次调用 `getSharp` 或 `imageOptimizerTransform` 优化第一张图片时延迟加载。之后会复用同一个实例。
- 启用 `safeImageOptimization` 时不使用 `sharp`。
- 该模块刻意只引入很少的内容，以便在独立进程（例如 worker 或子进程）中快速加载。它的文件位置和导出是稳定的公开约定。
- `imageUpstream` 的 `contentType` 字段不用于检测。content type 是从 buffer 的前几个字节检测出来的。
- 优化失败不会抛出。`imageOptimizerTransform` 会返回上游 buffer，并在结果上设置 `error`。
- 动态 WebP、PNG 和 GIF 图片会原样返回，不进行优化。SVG、ICO、ICNS、BMP、JXL 和 HEIC 图片始终直接透传，不做优化。

## 示例

### 优化抓取到的图片

抓取一张上游图片并将其转换为 WebP，使用响应头作为上游元数据。

**TypeScript**

```ts title="optimize.ts" 
import { imageOptimizerTransform } from 'next/experimental/image-optimizer-transform'

const logger = {
  error: (...args: unknown[]) => console.error(...args),
  warnOnce: (message: string) => console.warn(message),
}

const upstream = await fetch('https://example.com/me.png')

const result = await imageOptimizerTransform(
  {
    buffer: Buffer.from(await upstream.arrayBuffer()),
    contentType: upstream.headers.get('content-type'),
    cacheControl: upstream.headers.get('cache-control'),
    etag: upstream.headers.get('etag') ?? 'unknown',
  },
  {
    href: 'https://example.com/me.png',
    width: 64,
    quality: 75,
    mimeType: 'image/webp',
  },
  { minimumCacheTTL: 60, timeoutInSeconds: 10, logger }
)

if (result.error) {
  // Optimization failed. result.buffer contains the upstream image.
}
```

**JavaScript**

```js title="optimize.js" 
import { imageOptimizerTransform } from 'next/experimental/image-optimizer-transform'

const logger = {
  error: (...args) => console.error(...args),
  warnOnce: (message) => console.warn(message),
}

const upstream = await fetch('https://example.com/me.png')

const result = await imageOptimizerTransform(
  {
    buffer: Buffer.from(await upstream.arrayBuffer()),
    contentType: upstream.headers.get('content-type'),
    cacheControl: upstream.headers.get('cache-control'),
    etag: upstream.headers.get('etag') ?? 'unknown',
  },
  {
    href: 'https://example.com/me.png',
    width: 64,
    quality: 75,
    mimeType: 'image/webp',
  },
  { minimumCacheTTL: 60, timeoutInSeconds: 10, logger }
)

if (result.error) {
  // Optimization failed. result.buffer contains the upstream image.
}
```

### 用 getSharp 配置 sharp

使用 `getSharp` 加载 sharp，其加载器限制和并发限制与 Next.js 图片优化器一致。

**TypeScript**

```ts title="metadata.ts" 
import { getSharp } from 'next/experimental/image-optimizer-transform'

const sharp = getSharp(1, false)
const metadata = await sharp(buffer).metadata()
```

**JavaScript**

```js title="metadata.js" 
import { getSharp } from 'next/experimental/image-optimizer-transform'

const sharp = getSharp(1, false)
const metadata = await sharp(buffer).metadata()
```
