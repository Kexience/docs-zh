---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/turbopackLocalPostcssConfig
source_hash: sha256:56af1280204c7fa7200d6d77a69bfae2059e8b86b4f775767f7741cfeef994ef
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# turbopackLocalPostcssConfig

`turbopackLocalPostcssConfig` 选项会改变 Turbopack 解析 `postcss.config.js` 文件的方式。启用后，Turbopack 会先从 CSS 文件自身所在的目录开始搜索配置，然后再回退到项目根目录。默认情况下，Turbopack 会先检查项目根目录，这意味着根目录的 `postcss.config.js` 总是优先于子目录中的配置。

该选项仅在使用 Turbopack（`next dev` 或 `next build`）时才有意义。

## 用法

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    turbopackLocalPostcssConfig: true,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    turbopackLocalPostcssConfig: true,
  },
}

module.exports = nextConfig
```

## 行为

| 设置                | 配置解析顺序                        |
| ------------------- | ----------------------------------- |
| `false`（默认）     | 项目根目录 → CSS 文件所在目录       |
| `true`              | CSS 文件所在目录 → 项目根目录       |

采用默认行为时，项目根目录的 `postcss.config.js` 会用于所有 CSS 文件，只有在不存在根配置时才会应用各目录的配置。启用 `turbopackLocalPostcssConfig` 则会反转这一点：各目录配置优先，根配置作为回退。

## 示例

这对于需要在不同目录中使用不同 PostCSS 转换的项目很有用，例如包含多个应用或设计系统包的 monorepo：

```
my-app/
├── postcss.config.js          ← fallback (applied if no local config is found)
├── app/
│   └── page.module.css        ← uses root config
└── packages/
    └── ui/
        ├── postcss.config.js  ← takes precedence for files in this directory
        └── button.module.css  ← uses packages/ui/postcss.config.js
```

## 版本历史

| 版本      | 变更                                       |
| --------- | ------------------------------------------ |
| `v16.3.0` | 引入 `turbopackLocalPostcssConfig`。       |
