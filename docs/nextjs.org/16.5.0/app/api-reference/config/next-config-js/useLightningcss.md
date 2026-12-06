---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/useLightningcss
source_hash: sha256:828e74ee7ea1a37bd9d37b7896263262f4a853f375adb927db176e132ee0e0e6
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# useLightningcss

> 此功能目前处于实验阶段，可能随时变更，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享你的反馈。

在 webpack 中使用 [Lightning CSS](https://lightningcss.dev) 的实验性支持。Lightning CSS 是一个用 Rust 编写的快速 CSS 转换器和压缩器。

如果未设置此选项，Next.js 在 webpack 上默认使用 [PostCSS](https://postcss.org/) 和 [`postcss-preset-env`](https://www.npmjs.com/package/postcss-preset-env)。

自 Next 14.2 起，Turbopack 默认使用 Lightning CSS。此配置选项对 Turbopack 没有影响，Turbopack 始终使用 Lightning CSS。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    useLightningcss: false, // default, ignored on Turbopack
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    useLightningcss: true, // disables PostCSS on webpack
  },
}

module.exports = nextConfig
```

## `lightningCssFeatures`

默认情况下，Lightning CSS 会根据你的 [browserslist](https://browsersl.ist/) 目标决定要转换哪些 CSS 特性。`lightningCssFeatures` 选项允许你覆盖这一行为，强制指定特性始终被转换（`include`）或从不被转换（`exclude`），而不管浏览器是否支持。

这同时适用于 webpack（启用 `useLightningcss` 时）和 Turbopack。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    useLightningcss: true,
    lightningCssFeatures: {
      // Always transpile these features, even if targets support them
      include: ['light-dark', 'oklab-colors'],
      // Never transpile these features, even if targets don't support them
      exclude: ['nesting'],
    },
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    useLightningcss: true,
    lightningCssFeatures: {
      // Always transpile these features, even if targets support them
      include: ['light-dark', 'oklab-colors'],
      // Never transpile these features, even if targets don't support them
      exclude: ['nesting'],
    },
  },
}

module.exports = nextConfig
```

### 选项

| 选项      | 类型       | 描述                                                 |
| --------- | ---------- | ---------------------------------------------------- |
| `include` | `string[]` | 无论浏览器目标如何都始终转换的特性。                 |
| `exclude` | `string[]` | 即使浏览器目标需要也从不转换的特性。                 |

### 可用特性

单个特性：

| 特性名称                            | 描述                                               |
| ----------------------------------- | -------------------------------------------------- |
| `nesting`                           | [CSS 嵌套](https://drafts.csswg.org/css-nesting/)  |
| `not-selector-list`                 | 带多个选择器的 `:not`                              |
| `dir-selector`                      | `:dir()` 选择器                                    |
| `lang-selector-list`                | 带多种语言的 `:lang()`                             |
| `is-selector`                       | `:is()` 选择器                                     |
| `text-decoration-thickness-percent` | `text-decoration-thickness` 中的百分比值           |
| `media-interval-syntax`             | 媒体查询范围区间语法                               |
| `media-range-syntax`                | 媒体查询范围语法（`width >= 600px`）               |
| `custom-media-queries`              | `@custom-media` 规则                               |
| `clamp-function`                    | `clamp()` 函数                                     |
| `color-function`                    | `color()` 函数                                     |
| `oklab-colors`                      | `oklab()` 和 `oklch()` 颜色                        |
| `lab-colors`                        | `lab()` 和 `lch()` 颜色                            |
| `p3-colors`                         | Display P3 颜色                                    |
| `hex-alpha-colors`                  | 带 alpha 通道的 4 位和 8 位十六进制颜色            |
| `space-separated-color-notation`    | 空格分隔的颜色写法（`rgb(0 0 0)`）                 |
| `font-family-system-ui`             | `system-ui` 字体族                                 |
| `double-position-gradients`         | 双位置渐变停止点                                   |
| `vendor-prefixes`                   | 带厂商前缀的属性和值                               |
| `logical-properties`                | 逻辑属性和值                                       |
| `light-dark`                        | `light-dark()` 颜色函数                            |

复合分组（一次性启用多个特性的简写）：

| 分组名称        | 包含                                                                                                                            |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `selectors`     | `nesting`、`not-selector-list`、`dir-selector`、`lang-selector-list`、`is-selector`                                             |
| `media-queries` | `media-interval-syntax`、`media-range-syntax`、`custom-media-queries`                                                           |
| `colors`        | `color-function`、`oklab-colors`、`lab-colors`、`p3-colors`、`hex-alpha-colors`、`space-separated-color-notation`、`light-dark` |

## 版本历史

| 版本     | 变更                                                                                                                                                                                         |
| -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `16.2.0` | 新增 `lightningCssFeatures`。                                                                                                                                                                |
| `15.1.0` | 从 Turbopack 中移除了对 `useSwcCss` 的支持。                                                                                                                                                 |
| `14.2.0` | Turbopack 的默认 CSS 处理器从 `@swc/css` 改为 Lightning CSS。`useLightningcss` 在 Turbopack 上被忽略，并新增了旧版 `experimental.turbo.useSwcCss` 选项。                                      |
