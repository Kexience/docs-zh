---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/supportsImmutableAssets
source_hash: sha256:2aa5a34a6d4365d21efcf74e85991fb6a239913c7b2bd26826c63960365b425b
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# supportsImmutableAssets

> **Attention:**
>
> 该选项主要面向[适配器](../../adapters.md)作者。
> 应用开发者只应在排查适配器特定问题时才设置它。
>
> **在你的提供商或适配器不支持该功能时启用它，可能导致部署损坏。**

启用偏移保护（skew protection）后，静态资源请求会带有一个与部署相关的查询参数，例如：

```text
GET https://foo.com/_next/static/chunks/0d_ks0ow7ur6m.js?dpl=<unique-deployment-id>
```

一个缺点是，即使静态资源没有变化，浏览器在每次新部署后也必须重新下载它们。

不可变静态资源允许对保证不可变且以文件名做内容寻址的静态资源省略 `?dpl` 查询参数。这让浏览器可以无限期缓存这些资源，并在后续部署上传文件时跳过未变化的静态资源：

```text
GET https://foo.com/_next/static/immutable/chunks/0d_ks0ow7ur6m.js
```

当你的适配器已启用对不可变静态资源的支持时，你可以使用该配置选项选择退出该功能。如果你的适配器没有启用此功能，该选项不会产生任何效果：

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  supportsImmutableAssets: false,
}

module.exports = nextConfig
```

关于如何在适配器中支持该功能的更多信息，请参阅[支持不可变静态资源](../../adapters/immutable-static-assets.md)。

## 版本历史

| 版本      | 变更                                   |
| --------- | -------------------------------------- |
| `v16.3.0` | 新增对不可变静态资源的支持。           |
