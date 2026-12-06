---
source_url: https://nextjs.org/docs/app/guides/videos
source_hash: sha256:85dcfd9c09f40a33b99e7fccc4c841c5328460bd12093de69e2ff2df611e076d
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何使用和优化视频

本页介绍如何在 Next.js 应用中使用视频，展示如何在不影响性能的前提下存储和展示视频文件。

## 使用 `<video>` 和 `<iframe>`

可以使用 HTML 的 **`<video>`** 标签嵌入直接托管的视频文件，用 **`<iframe>`** 嵌入外部平台托管的视频。

### `<video>`

HTML 的 [`<video>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/video) 标签可以嵌入自托管或直接提供的视频内容，让你完全控制播放和外观。

```jsx title="app/ui/video.jsx"
export function Video() {
  return (
    <video
      width="320"
      height="240"
      poster="/path/to/poster.jpg"
      controls
      preload="none"
    >
      <source src="/path/to/video.mp4" type="video/mp4" />
      <track
        src="/path/to/captions.vtt"
        kind="subtitles"
        srcLang="en"
        label="English"
      />
      Your browser does not support the video tag.
    </video>
  )
}
```

### 常见的 `<video>` 标签属性

| 属性          | 说明                                                                           | 示例值                               |
| ------------- | ------------------------------------------------------------------------------ | ------------------------------------ |
| `src`         | 指定视频文件的来源。                                                           | `<video src="/path/to/video.mp4" />` |
| `width`       | 设置视频播放器的宽度。                                                         | `<video width="320" />`              |
| `height`      | 设置视频播放器的高度。                                                         | `<video height="240" />`             |
| `controls`    | 如果存在，则显示默认的一组播放控件。                                           | `<video controls />`                 |
| `autoPlay`    | 页面加载后自动开始播放视频。注意：自动播放策略因浏览器而异。                    | `<video autoPlay />`                 |
| `loop`        | 循环播放视频。                                                                 | `<video loop />`                     |
| `muted`       | 默认静音。常与 `autoPlay` 一起使用。                                            | `<video muted />`                    |
| `poster`      | 在首帧可用之前，视频区域内显示的图片。                                         | `<video poster="/poster.jpg" />`     |
| `preload`     | 指定视频的预加载方式。取值：`none`、`metadata`、`auto`。                        | `<video preload="none" />`           |
| `playsInline` | 在 iOS 设备上启用内联播放，通常是在 iOS Safari 上实现自动播放所必需的。         | `<video playsInline />`              |

> **Good to know:**
>
> 使用 `autoPlay` 属性时，务必同时包含 `muted` 属性，以确保视频在大多数浏览器中能自动播放；并包含 `playsInline` 属性，以兼容 iOS 设备。

视频属性的完整列表请参阅 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/video#attributes)。

### 视频最佳实践

- **尺寸：**设置 `width` 和 `height`，或使用 CSS 的 `aspect-ratio`，让浏览器在文件加载前就预留出区域。没有尺寸的视频会先塌缩，随后把页面其余部分推下去，这会记入[累积布局偏移](https://web.dev/articles/cls)。
- **海报图：**使用 `poster` 在视频加载期间填充预留的区域，尤其是配合 `preload="none"` 时，在开始播放前不会获取任何帧。
- **回退内容：**使用 `<video>` 标签时，在标签内包含回退内容，供不支持视频播放的浏览器显示。
- **字幕：**为失聪或听障用户提供字幕。在 `<video>` 元素中使用 [`<track>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/track) 标签指定字幕文件来源。
- **无障碍控件：**推荐使用标准 HTML5 视频控件，以获得键盘导航和屏幕阅读器兼容性。若有更高要求，可以考虑 [react-player](https://github.com/cookpete/react-player) 或 [video.js](https://videojs.com/) 等第三方播放器，它们提供无障碍控件和一致的浏览器体验。

### `<iframe>`

HTML 的 `<iframe>` 标签允许你嵌入来自 YouTube、Vimeo 等外部平台的视频。

```jsx title="app/page.jsx"
export default function Page() {
  return (
    <iframe src="https://www.youtube.com/embed/19g66ezsKAg" allowFullScreen />
  )
}
```

### 常见的 `<iframe>` 标签属性

| 属性              | 说明                                                    | 示例值                                 |
| ----------------- | ------------------------------------------------------- | -------------------------------------- |
| `src`             | 要嵌入的页面的 URL。                                    | `<iframe src="https://example.com" />` |
| `width`           | 设置 iframe 的宽度。                                    | `<iframe width="500" />`               |
| `height`          | 设置 iframe 的高度。                                    | `<iframe height="300" />`              |
| `allowFullScreen` | 允许 iframe 内容以全屏模式显示。                        | `<iframe allowFullScreen />`           |
| `sandbox`         | 对 iframe 内的内容启用一组额外的限制。                   | `<iframe sandbox />`                   |
| `loading`         | 优化加载行为（例如懒加载）。                            | `<iframe loading="lazy" />`            |
| `style`           | 应用 CSS，例如用 `aspect-ratio` 让区域保持固定形状。     | `<iframe style={{ border: 0 }} />`     |
| `title`           | 为 iframe 提供标题，以支持无障碍性。                    | `<iframe title="Description" />`       |

与视频一样，没有尺寸的 iframe 在内容加载前会塌缩。请为它设置 `width` 和 `height` 或 `aspect-ratio`，尤其是配合 `loading="lazy"` 时，嵌入内容可能在周围页面绘制完成很久之后才解析出来。

iframe 属性的完整列表请参阅 [MDN 文档](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/iframe#attributes)。

### 选择视频嵌入方式

在 Next.js 应用中有两种嵌入视频的方式：

- **自托管或直接的视频文件：**对于需要对播放器功能和外观做精细控制的场景，使用 `<video>` 标签嵌入自托管视频。这种在 Next.js 内部的集成方式允许你自定义和控制视频内容。
- **使用视频托管服务（YouTube、Vimeo 等）：**对于 YouTube 或 Vimeo 这类视频托管服务，你将使用 `<iframe>` 标签嵌入它们基于 iframe 的播放器。这种方式对播放器的控制较少，但使用简单，并能获得这些平台提供的功能。

请选择与应用需求以及你期望交付的用户体验相符的嵌入方式。

### 嵌入外部托管的视频

要嵌入来自外部平台的视频，你可以使用 Next.js 获取视频信息，并用 React Suspense 处理加载期间的回退状态。

**1. 创建一个用于嵌入视频的服务器组件**

第一步是创建一个[服务器组件](../getting-started/server-and-client-components.md)，用于生成适合嵌入该视频的 iframe。该组件会获取视频的源 URL 并渲染 iframe。

```jsx title="app/ui/video-component.jsx"
export default async function VideoComponent() {
  const src = await getVideoSrc()

  return <iframe src={src} allowFullScreen />
}
```

**2. 使用 React Suspense 流式渲染该视频组件**

创建好用于嵌入视频的服务器组件后，下一步是对该组件进行[流式渲染](../api-reference/file-conventions/loading.md)，这里使用 [React Suspense](https://react.dev/reference/react/Suspense)。

```jsx title="app/page.jsx"
import { Suspense } from 'react'
import VideoComponent from '../ui/VideoComponent.jsx'

export default function Page() {
  return (
    <section>
      <Suspense fallback={<p>Loading video...</p>}>
        <VideoComponent />
      </Suspense>
      {/* Other content of the page */}
    </section>
  )
}
```

> **Good to know:**
>
> 嵌入来自外部平台的视频时，请考虑以下最佳实践：
>
> - 确保视频嵌入是响应式的。使用 CSS 让 iframe 或视频播放器适配不同的屏幕尺寸。
> - 根据网络状况实施[视频加载策略](https://yoast.com/site-speed-tips-for-faster-video/)，尤其是对流量套餐有限的用户。

这种方式能带来更好的用户体验，因为它避免了页面阻塞，用户可以在视频组件流式加载的同时与页面交互。

为了获得更具吸引力、信息更充分的加载体验，可以考虑使用加载骨架作为回退 UI。这样就不必显示一条简单的加载提示，而是显示一个类似视频播放器的骨架，如下所示：

```jsx title="app/page.jsx"
import { Suspense } from 'react'
import VideoComponent from '../ui/VideoComponent.jsx'
import VideoSkeleton from '../ui/VideoSkeleton.jsx'

export default function Page() {
  return (
    <section>
      <Suspense fallback={<VideoSkeleton />}>
        <VideoComponent />
      </Suspense>
      {/* Other content of the page */}
    </section>
  )
}
```

## 自托管视频

自托管视频可能在以下几方面更可取：

- **完全掌控与独立：**自托管让你可以直接管理视频内容，从播放到外观，确保完全的所有权和控制权，不受外部平台限制。
- **针对特定需求定制：**非常适合动态背景视频等独特需求，可以按设计和功能需求做针对性定制。
- **性能与可扩展性考量：**选择既高性能又可扩展的存储方案，以有效支撑不断增长的流量和内容体积。
- **成本与集成：**在存储和带宽成本与轻松集成到 Next.js 框架及更广泛技术生态的需求之间取得平衡。

### 使用 Vercel Blob 托管视频

[Vercel Blob](https://vercel.com/docs/vercel-blob?utm_source=next-site\&utm_medium=docs\&utm_campaign=next-website) 提供了一种高效的视频托管方式，它是一个可扩展的云存储方案，与 Next.js 配合良好。下面介绍如何使用 Vercel Blob 托管视频：

**1. 将视频上传到 Vercel Blob**

在 Vercel 控制台中，进入 "Storage" 标签页，选择你的 [Vercel Blob](https://vercel.com/docs/vercel-blob?utm_source=next-site\&utm_medium=docs\&utm_campaign=next-website) 存储。在 Blob 表格的右上角找到并点击 "Upload" 按钮，然后选择要上传的视频文件。上传完成后，视频文件会出现在 Blob 表格中。

或者，你也可以使用服务器操作上传视频。详细说明请参阅 Vercel 关于[服务端上传](https://vercel.com/docs/vercel-blob/server-upload)的文档。Vercel 也支持[客户端上传](https://vercel.com/docs/vercel-blob/client-upload)。在某些场景下，这种方式可能更合适。

**2. 在 Next.js 中展示视频**

视频上传并存储后，你就可以在 Next.js 应用中展示它。下面的示例展示了如何使用 `<video>` 标签和 React Suspense 来实现：

```jsx title="app/page.jsx"
import { Suspense } from 'react'
import { list } from '@vercel/blob'

export default function Page() {
  return (
    <Suspense fallback={<p>Loading video...</p>}>
      <VideoComponent fileName="my-video.mp4" />
    </Suspense>
  )
}

async function VideoComponent({ fileName }) {
  const { blobs } = await list({
    prefix: fileName,
    limit: 1,
  })
  const { url } = blobs[0]

  return (
    <video controls preload="none" aria-label="Video player">
      <source src={url} type="video/mp4" />
      Your browser does not support the video tag.
    </video>
  )
}
```

在这种方式中，页面使用视频的 `@vercel/blob` URL，通过 `VideoComponent` 展示视频。React Suspense 用于在视频 URL 获取完成、视频可以展示之前显示回退内容。

### 为视频添加字幕

如果你的视频有字幕文件，可以很容易地通过 `<video>` 标签内的 `<track>` 元素添加。你可以像获取视频文件那样，从 [Vercel Blob](https://vercel.com/docs/vercel-blob?utm_source=next-site\&utm_medium=docs\&utm_campaign=next-website) 获取字幕文件。下面介绍如何更新 `<VideoComponent>` 以包含字幕。

```jsx title="app/page.jsx"
async function VideoComponent({ fileName }) {
  const { blobs } = await list({
    prefix: fileName,
    limit: 2,
  })
  const { url } = blobs[0]
  const { url: captionsUrl } = blobs[1]

  return (
    <video controls preload="none" aria-label="Video player">
      <source src={url} type="video/mp4" />
      <track src={captionsUrl} kind="subtitles" srcLang="en" label="English" />
      Your browser does not support the video tag.
    </video>
  )
}
```

按照这种方式，你可以有效地自托管并把视频集成到 Next.js 应用中。

## 资源

要继续深入了解视频优化和最佳实践，请参阅以下资源：

- **理解视频格式与编解码器：**为你的视频需求选择合适的格式和编解码器，例如为兼容性选择 MP4，为 Web 优化选择 WebM。更多细节请参阅 [Mozilla 的视频编解码器指南](https://developer.mozilla.org/en-US/docs/Web/Media/Formats/Video_codecs)。
- **视频压缩：**使用 FFmpeg 等工具有效压缩视频，在画质与文件大小之间取得平衡。可在 [FFmpeg 官网](https://www.ffmpeg.org/)了解压缩技术。
- **分辨率与码率调整：**根据观看平台调整[分辨率和码率](https://www.dacast.com/blog/bitrate-vs-resolution/#:~:text=The%20two%20measure%20different%20aspects,yield%20different%20qualities%20of%20video)，移动设备可使用更低的设置。
- **内容分发网络（CDN）：**利用 CDN 提升视频分发速度并应对高流量。使用某些存储方案（如 Vercel Blob）时，CDN 功能会自动为你处理。了解 CDN 及其优势的[更多信息](https://vercel.com/docs/cdn?utm_source=next-site\&utm_medium=docs\&utm_campaign=next-website)。

探索以下视频流媒体平台，把视频集成到你的 Next.js 项目中：

### 开源的 `next-video` 组件

- 为 Next.js 提供 `<Video>` 组件，兼容 [Vercel Blob](https://vercel.com/docs/vercel-blob?utm_source=next-site\&utm_medium=docs\&utm_campaign=next-website)、S3、Backblaze 和 Mux 等多种托管服务。
- [详细文档](https://next-video.dev/docs)介绍如何在不同托管服务中使用 `next-video.dev`。

### Cloudinary 集成

- 使用 Cloudinary 配合 Next.js 的官方[文档和集成指南](https://next.cloudinary.dev/)。
- 包含用于[开箱即用的视频支持](https://next.cloudinary.dev/cldvideoplayer/basic-usage)的 `<CldVideoPlayer>` 组件。
- 查看将 Cloudinary 与 Next.js 集成的[示例](https://github.com/cloudinary-community/cloudinary-examples/?tab=readme-ov-file#nextjs)，其中包含[自适应码率流](https://github.com/cloudinary-community/cloudinary-examples/tree/main/examples/nextjs-cldvideoplayer-abr)。
- 还提供其他 [Cloudinary 库](https://cloudinary.com/documentation)，包括 Node.js SDK。

### Mux Video API

- Mux 提供了[起始模板](https://github.com/muxinc/video-course-starter-kit)，用于使用 Mux 和 Next.js 创建视频课程。
- 了解 Mux 关于为[你的 Next.js 应用嵌入高性能视频](https://www.mux.com/for/nextjs)的建议。
- 探索一个展示 Mux 与 Next.js 配合使用的[示例项目](https://with-mux-video.vercel.app/)。

### Fastly

- 深入了解如何把 Fastly 的[视频点播](https://www.fastly.com/products/streaming-media/video-on-demand)和流媒体解决方案集成到 Next.js 中。

### ImageKit.io 集成

- 查看将 ImageKit 与 Next.js 集成的[官方快速开始指南](https://imagekit.io/docs/integration/nextjs)。
- 该集成提供 `<IKVideo>` 组件，带来[无缝的视频支持](https://imagekit.io/docs/integration/nextjs#rendering-videos)。
- 你也可以探索其他 [ImageKit 库](https://imagekit.io/docs)，例如同样可用的 Node.js SDK。
