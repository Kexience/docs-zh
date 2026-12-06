---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/crossOrigin
source_hash: sha256:7c06ce0843504e9035ec382cdba8c25200f400501917729f9e44bcfec9752599
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# crossOrigin

使用 `crossOrigin` 选项可以为 [`next/script`](../../../guides/scripts.md) 组件生成的所有 `<script>` 标签添加 [`crossOrigin` 属性](https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/crossorigin)，并定义应如何处理跨源请求。

```js title="next.config.js"
module.exports = {
  crossOrigin: 'anonymous',
}
```

## 选项

- `'anonymous'`：添加 [`crossOrigin="anonymous"`](https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/crossorigin#anonymous) 属性。
- `'use-credentials'`：添加 [`crossOrigin="use-credentials"`](https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/crossorigin#use-credentials)。
