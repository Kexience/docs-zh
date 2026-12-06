---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/metadata/manifest
source_hash: sha256:4c9bc0a9cf4c3f76d8fb3bf3e70a467fc4f5a55c88d56e7b5a89429a112d7712
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# manifest.json

在 `app` 目录的**根目录**添加或生成一个符合 [Web Manifest 规范](https://developer.mozilla.org/docs/Web/Manifest)的 `manifest.(json|webmanifest)` 文件，以便向浏览器提供关于你的 Web 应用的信息。

## 静态 Manifest 文件

```json title="app/manifest.json | app/manifest.webmanifest"
{
  "name": "My Next.js Application",
  "short_name": "Next.js App",
  "description": "An application built with Next.js",
  "start_url": "/"
  // ...
}
```

## 生成 Manifest 文件

添加一个 `manifest.js` 或 `manifest.ts` 文件，返回一个 [`Manifest` 对象](#manifest-object)。

> Good to know：`manifest.js` 是一种特殊路由处理器，默认会被缓存，除非它使用了[请求时 API](../../../glossary.md#request-time-apis) 或[动态配置](../../../guides/caching-without-cache-components.md#dynamic)选项。

**TypeScript**

```ts title="app/manifest.ts" 
import type { MetadataRoute } from 'next'

export default function manifest(): MetadataRoute.Manifest {
  return {
    name: 'Next.js App',
    short_name: 'Next.js App',
    description: 'Next.js App',
    start_url: '/',
    display: 'standalone',
    background_color: '#fff',
    theme_color: '#fff',
    icons: [
      {
        src: '/favicon.ico',
        sizes: 'any',
        type: 'image/x-icon',
      },
    ],
  }
}
```

**JavaScript**

```js title="app/manifest.js" 
export default function manifest() {
  return {
    name: 'Next.js App',
    short_name: 'Next.js App',
    description: 'Next.js App',
    start_url: '/',
    display: 'standalone',
    background_color: '#fff',
    theme_color: '#fff',
    icons: [
      {
        src: '/favicon.ico',
        sizes: 'any',
        type: 'image/x-icon',
      },
    ],
  }
}
```

### Manifest 对象

manifest 对象包含大量选项，这些选项可能会因新的 Web 标准而更新。关于当前所有选项的信息，如果你使用 [TypeScript](../../config/typescript.md#ide-plugin)，可以在代码编辑器中查看 `MetadataRoute.Manifest` 类型，或参见 [MDN](https://developer.mozilla.org/docs/Web/Manifest) 文档。
