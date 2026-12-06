---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/compress
source_hash: sha256:5624e4b19b502526f87c671d56236bfa5e55b0e7e1038e354f8ccc726eba4ab3
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# compress

默认情况下，使用 `next start` 或自定义服务器时，Next.js 会用 `gzip` 压缩渲染内容和静态文件。这是为没有配置压缩的应用提供的优化。如果你*已经*通过自定义服务器为应用配置了压缩，Next.js 就不会再添加压缩。

你可以查看响应中的 [`Accept-Encoding`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Accept-Encoding)（浏览器接受的选项）和 [`Content-Encoding`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Encoding)（当前使用的编码）标头，来确认压缩是否已启用以及使用的是哪种算法。

## 禁用压缩

要禁用**压缩**，请把 `compress` 配置选项设为 `false`：

```js title="next.config.js"
module.exports = {
  compress: false,
}
```

我们**不建议禁用压缩**，除非你的服务器上已配置了压缩，因为压缩可以减少带宽占用并提升应用性能。例如，你使用 [nginx](https://nginx.org/) 并希望改用 `brotli`，此时把 `compress` 选项设为 `false`，让 nginx 来处理压缩。
