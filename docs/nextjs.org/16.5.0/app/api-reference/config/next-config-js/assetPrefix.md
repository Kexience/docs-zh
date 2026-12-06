---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/assetPrefix
source_hash: sha256:3442ec39528d0700df3590fa90f510dd2893b3b3f0e5cea9064c1cdcdb724009
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# assetPrefix

> **Attention:**
>
> [部署到 Vercel](../../../getting-started/deploying.md)会自动为你的 Next.js 项目配置全球 CDN。
> 你无需手动设置 Asset Prefix。

> **Good to know:**
>
> Next.js 9.5+ 增加了对可自定义的[基础路径](./basePath.md)的支持，它更适合
> 把你的应用托管在诸如 `/docs` 这样的子路径下。
> 对于这种用例，我们不建议你使用自定义 Asset Prefix。

## 设置 CDN

要设置 [CDN](https://en.wikipedia.org/wiki/Content_delivery_network)，你可以配置一个资源前缀，并把 CDN 的源配置为解析到托管 Next.js 的域名。

打开 `next.config.mjs`，并根据 [phase](../next-config-js.md#async-configuration) 添加 `assetPrefix` 配置：

```js title="next.config.mjs"
// @ts-check
import { PHASE_DEVELOPMENT_SERVER } from 'next/constants'

export default (phase) => {
  const isDev = phase === PHASE_DEVELOPMENT_SERVER
  /**
   * @type {import('next').NextConfig}
   */
  const nextConfig = {
    assetPrefix: isDev ? undefined : 'https://cdn.mydomain.com',
  }
  return nextConfig
}
```

Next.js 会自动将其从 `/_next/` 路径（`.next/static/` 文件夹）加载的 JavaScript 和 CSS 文件使用你的资源前缀。例如，使用上述配置后，下面这个针对 JS chunk 的请求：

```
/_next/static/chunks/4b9b41aaa062cbbfeff4add70f256968c51ece5d.4d708494b3aed70c04f0.js
```

会变为：

```
https://cdn.mydomain.com/_next/static/chunks/4b9b41aaa062cbbfeff4add70f256968c51ece5d.4d708494b3aed70c04f0.js
```

把文件上传到特定 CDN 的确切配置取决于你选择的 CDN。你需要在 CDN 上托管的唯一文件夹是 `.next/static/` 的内容，如上方的 URL 请求所示，它应被上传为 `_next/static/`。**不要上传 `.next/` 文件夹的其余部分**，因为你不应把服务端代码和其他配置暴露给公众。

虽然 `assetPrefix` 涵盖对 `_next/static` 的请求，但它不影响以下路径：

- [public](../../file-conventions/public-folder.md) 文件夹中的文件；如果你想通过 CDN 提供这些资源，就需要自己加上前缀
