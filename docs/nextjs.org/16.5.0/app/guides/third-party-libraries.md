---
source_url: https://nextjs.org/docs/app/guides/third-party-libraries
source_hash: sha256:7461a35a0352925b17f6accb13efb899d4268c34b9c46ac071272d06dbbf7c63
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何优化第三方库

**`@next/third-parties`** 是一个库，提供了一系列组件和工具，用于改善在 Next.js 应用中加载常用第三方库时的性能和开发体验。

`@next/third-parties` 提供的所有第三方集成都在性能和易用性方面做过优化。

## 快速开始

首先安装 `@next/third-parties` 库：

**pnpm**

```bash
pnpm add @next/third-parties@latest next@latest
```

**npm**

```bash
npm install @next/third-parties@latest next@latest
```

**yarn**

```bash
yarn add @next/third-parties@latest next@latest
```

**bun**

```bash
bun add @next/third-parties@latest next@latest
```

`@next/third-parties` 目前仍是一个**实验性**库，正在积极开发中。在我们继续添加更多第三方集成期间，建议使用 **latest** 或 **canary** 标签安装。

## Google 第三方服务

Google 提供的所有受支持的第三方库都可以从 `@next/third-parties/google` 导入。

### Google Tag Manager

`GoogleTagManager` 组件可用于在页面中实例化一个 [Google Tag Manager](https://developers.google.com/tag-platform/tag-manager) 容器。默认情况下，它会在页面完成水合后再获取原始的内联脚本。

要为所有路由加载 Google Tag Manager，请直接在根布局中引入该组件，并传入你的 GTM 容器 ID：

**TypeScript**

```tsx title="app/layout.tsx" 
import { GoogleTagManager } from '@next/third-parties/google'

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <GoogleTagManager gtmId="GTM-XYZ" />
      <body>{children}</body>
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import { GoogleTagManager } from '@next/third-parties/google'

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <GoogleTagManager gtmId="GTM-XYZ" />
      <body>{children}</body>
    </html>
  )
}
```

要为单个路由加载 Google Tag Manager，请把该组件加入对应页面的文件：

```jsx title="app/page.js"
import { GoogleTagManager } from '@next/third-parties/google'

export default function Page() {
  return <GoogleTagManager gtmId="GTM-XYZ" />
}
```

#### 发送事件

`sendGTMEvent` 函数可用于通过 `dataLayer` 对象发送事件，从而跟踪页面上的用户交互。要让它生效，`<GoogleTagManager />` 组件必须被引入到父级布局、页面或组件中，或直接放在同一个文件里。

```jsx title="app/page.js"
'use client'

import { sendGTMEvent } from '@next/third-parties/google'

export function EventButton() {
  return (
    <div>
      <button
        onClick={() => sendGTMEvent({ event: 'buttonClicked', value: 'xyz' })}
      >
        Send Event
      </button>
    </div>
  )
}
```

关于可以传入该函数的各种变量和事件，请参阅 Tag Manager 的[开发者文档](https://developers.google.com/tag-platform/tag-manager/datalayer)。

#### 服务端标签

如果你使用服务端标签管理器，并从标签服务器提供 `gtm.js` 脚本，可以用 `gtmScriptUrl` 选项指定该脚本的 URL。

#### 选项

传给 Google Tag Manager 的选项。完整选项列表请阅读 [Google Tag Manager 文档](https://developers.google.com/tag-platform/tag-manager/datalayer)。

| 名称            | 类型     | 说明                                                                    |
| --------------- | -------- | ----------------------------------------------------------------------- |
| `gtmId`         | 必填\*   | 你的 GTM 容器 ID，通常以 `GTM-` 开头。                                  |
| `gtmScriptUrl`  | 可选\*   | GTM 脚本 URL，默认为 `https://www.googletagmanager.com/gtm.js`。        |
| `dataLayer`     | 可选     | 用于实例化容器的 data layer 对象。                                      |
| `dataLayerName` | 可选     | data layer 的名称，默认为 `dataLayer`。                                 |
| `auth`          | 可选     | 环境代码段使用的认证参数（`gtm_auth`）的值。                            |
| `preview`       | 可选     | 环境代码段使用的预览参数（`gtm_preview`）的值。                          |

\*当提供了 `gtmScriptUrl` 以支持 [Google tag gateway for advertisers](https://developers.google.com/tag-platform/tag-manager/gateway/setup-guide?setup=manual) 时，可以省略 `gtmId`。

### Google Analytics

`GoogleAnalytics` 组件可用于通过 Google tag（`gtag.js`）在页面中引入 [Google Analytics 4](https://developers.google.com/analytics/devguides/collection/ga4)。默认情况下，它会在页面完成水合后再获取原始脚本。

> **推荐做法：**
>
> 如果你的应用已经引入了 Google Tag Manager，你可以
> 直接通过它来配置 Google Analytics，而不必把 Google Analytics 作为单独的
> 组件引入。关于 Tag Manager 与 `gtag.js` 的区别，
> 请参阅[文档](https://developers.google.com/analytics/devguides/collection/ga4/tag-options#what-is-gtm)
> 以了解更多。

要为所有路由加载 Google Analytics，请直接在根布局中引入该组件，并传入你的测量 ID：

**TypeScript**

```tsx title="app/layout.tsx" 
import { GoogleAnalytics } from '@next/third-parties/google'

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
      <GoogleAnalytics gaId="G-XYZ" />
    </html>
  )
}
```

**JavaScript**

```jsx title="app/layout.js" 
import { GoogleAnalytics } from '@next/third-parties/google'

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
      <GoogleAnalytics gaId="G-XYZ" />
    </html>
  )
}
```

要为单个路由加载 Google Analytics，请把该组件加入对应页面的文件：

```jsx title="app/page.js"
import { GoogleAnalytics } from '@next/third-parties/google'

export default function Page() {
  return <GoogleAnalytics gaId="G-XYZ" />
}
```

#### 发送事件

`sendGAEvent` 函数可用于通过 `dataLayer` 对象发送事件，从而衡量页面上的用户交互。要让它生效，`<GoogleAnalytics />` 组件必须被引入到父级布局、页面或组件中，或直接放在同一个文件里。

```jsx title="app/page.js"
'use client'

import { sendGAEvent } from '@next/third-parties/google'

export function EventButton() {
  return (
    <div>
      <button
        onClick={() => sendGAEvent('event', 'buttonClicked', { value: 'xyz' })}
      >
        Send Event
      </button>
    </div>
  )
}
```

关于事件参数的更多信息，请参阅 Google Analytics 的[开发者文档](https://developers.google.com/analytics/devguides/collection/ga4/event-parameters)。

#### 跟踪页面浏览

当浏览器历史状态发生变化时，Google Analytics 会自动跟踪页面浏览。这意味着在 Next.js 路由之间的客户端导航会自动发送页面浏览数据，无需任何配置。

要确认客户端导航被正确衡量，请检查管理面板中是否启用了[*"Enhanced Measurement"*](https://support.google.com/analytics/answer/9216061#enable_disable)属性，并勾选了*"Page changes based on browser history events"*复选框。

> **Note:**
>
> 如果你决定手动发送页面浏览事件，请务必禁用默认的
> 页面浏览衡量，以避免数据重复。请参阅 Google Analytics 的
> [开发者文档](https://developers.google.com/analytics/devguides/collection/ga4/views?client_type=gtag#manual_pageviews)
> 以了解更多。

#### 选项

传给 `<GoogleAnalytics>` 组件的选项。

| 名称            | 类型 | 说明                                                                                        |
| --------------- | ---- | ------------------------------------------------------------------------------------------- |
| `gaId`          | 必填 | 你的[测量 ID](https://support.google.com/analytics/answer/12270356)，通常以 `G-` 开头。      |
| `dataLayerName` | 可选 | data layer 的名称，默认为 `dataLayer`。                                                     |
| `debugMode`     | 可选 | 启用 Google Analytics 的[调试模式](https://support.google.com/analytics/answer/7201382)。    |
| `nonce`         | 可选 | 一个 [nonce](./content-security-policy.md#nonces)。                             |

### Google Maps Embed

`GoogleMapsEmbed` 组件可用于在页面中添加 [Google Maps Embed](https://developers.google.com/maps/documentation/embed/embedding-map)。默认情况下，它使用 `loading` 属性对首屏之下的嵌入内容做懒加载。

```jsx title="app/page.js"
import { GoogleMapsEmbed } from '@next/third-parties/google'

export default function Page() {
  return (
    <GoogleMapsEmbed
      apiKey="XYZ"
      height={200}
      width="100%"
      mode="place"
      q="Brooklyn+Bridge,New+York,NY"
    />
  )
}
```

#### 选项

传给 Google Maps Embed 的选项。完整选项列表请阅读 [Google Map Embed 文档](https://developers.google.com/maps/documentation/embed/embedding-map)。

| 名称              | 类型 | 说明                                                                                                     |
| ----------------- | ---- | -------------------------------------------------------------------------------------------------------- |
| `apiKey`          | 必填 | 你的 api key。                                                                                           |
| `mode`            | 必填 | [地图模式](https://developers.google.com/maps/documentation/embed/embedding-map#choosing_map_modes)        |
| `height`          | 可选 | 嵌入内容的高度，默认为 `auto`。                                                                          |
| `width`           | 可选 | 嵌入内容的宽度，默认为 `auto`。                                                                          |
| `style`           | 可选 | 将样式传给 iframe。                                                                                      |
| `allowfullscreen` | 可选 | 允许地图的某些部分进入全屏的属性。                                                                       |
| `loading`         | 可选 | 默认为懒加载。如果你确定嵌入内容位于首屏之内，可以考虑修改。                                             |
| `q`               | 可选 | 定义地图标记的位置。*该选项是否必填取决于地图模式*。                                                      |
| `center`          | 可选 | 定义地图视图的中心。                                                                                     |
| `zoom`            | 可选 | 设置地图的初始缩放级别。                                                                                 |
| `maptype`         | 可选 | 定义要加载的地图瓦片类型。                                                                               |
| `language`        | 可选 | 定义 UI 元素和地图瓦片上标签显示所使用的语言。                                                            |
| `region`          | 可选 | 根据地缘政治敏感性定义要显示的边界和标签。                                                                |

### YouTube Embed

`YouTubeEmbed` 组件可用于加载并显示 YouTube 嵌入内容。该组件在底层使用 [`lite-youtube-embed`](https://github.com/paulirish/lite-youtube-embed)，因此加载更快。

```jsx title="app/page.js"
import { YouTubeEmbed } from '@next/third-parties/google'

export default function Page() {
  return <YouTubeEmbed videoid="ogfYd705cRs" height={400} params="controls=0" />
}
```

#### 选项

| 名称        | 类型 | 说明                                                                                                                                                                                              |
| ----------- | ---- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `videoid`   | 必填 | YouTube 视频 id。                                                                                                                                                                                   |
| `width`     | 可选 | 视频容器的宽度，默认为 `auto`                                                                                                                                                                       |
| `height`    | 可选 | 视频容器的高度，默认为 `auto`                                                                                                                                                                       |
| `playlabel` | 可选 | 为提升无障碍性而提供给播放按钮的视觉隐藏标签。                                                                                                                                                       |
| `params`    | 可选 | 在[这里](https://developers.google.com/youtube/player_parameters#Parameters)定义的视频播放器参数。<br />参数以查询参数字符串的形式传入。<br />例如：`params="controls=0&start=10&end=30"`          |
| `style`     | 可选 | 用于给视频容器应用样式。                                                                                                                                                                            |
