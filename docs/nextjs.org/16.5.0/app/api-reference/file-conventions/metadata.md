---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/metadata
source_hash: sha256:23e19bd7e96bae4207029bd82adeaaca1b175dd115d2357dce26fb7983aadc1c
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 元数据文件 API 参考

文档本节介绍**元数据文件约定**。通过向路由段添加特殊的元数据文件，可以定义基于文件的元数据。

每种文件约定都可以用静态文件（例如 `opengraph-image.jpg`）定义，也可以使用动态变体，通过代码生成该文件（例如 `opengraph-image.js`）。

定义文件之后，Next.js 会自动提供该文件（生产环境中会带哈希以便缓存），并更新相关的 head 元素及正确的元数据，例如资源的 URL、文件类型和图片尺寸。

> **Good to know:**
>
> - 页面显式的 `openGraph.images` 或 `twitter.images` 元数据会覆盖对应的基于文件的图片，包括同一段中的文件。参见[图片优先级](metadata/opengraph-image.md#precedence-with-metadata-exports)。
> - 诸如 [`sitemap.ts`](metadata/sitemap.md)、[`opengraph-image.tsx`](metadata/opengraph-image.md) 和 [`icon.tsx`](metadata/app-icons.md) 之类的特殊路由处理器，以及其他[元数据文件](./metadata.md)默认都会被缓存。
> - 如果与 [`proxy.ts`](./proxy.md) 一起使用，请[配置 matcher](./proxy.md#matcher) 以排除这些元数据文件。

- [favicon、icon 和 apple-icon](metadata/app-icons.md)：Favicon、Icon 和 Apple Icon 文件约定的 API 参考。
- [manifest.json](metadata/manifest.md)：manifest.json 文件的 API 参考。
- [opengraph-image 和 twitter-image](metadata/opengraph-image.md)：Open Graph Image 和 Twitter Image 文件约定的 API 参考。
- [robots.txt](metadata/robots.md)：robots.txt 文件的 API 参考。
- [sitemap.xml](metadata/sitemap.md)：sitemap.xml 文件的 API 参考。
