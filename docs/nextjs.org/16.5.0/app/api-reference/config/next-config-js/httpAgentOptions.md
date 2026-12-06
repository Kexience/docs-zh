---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/httpAgentOptions
source_hash: sha256:1c097b3d25009559f6e2b28b9c137614dbad814f33e8add17703d07b3b44ad6f
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# httpAgentOptions

在 18 之前的 Node.js 版本中，Next.js 会自动用 [undici](../../../../architecture/supported-browsers.md#polyfills) 为 `fetch()` 提供 polyfill，并默认启用 [HTTP Keep-Alive](https://developer.mozilla.org/docs/Web/HTTP/Headers/Keep-Alive)。

要为服务端所有 `fetch()` 调用禁用 HTTP Keep-Alive，请打开 `next.config.js` 并添加 `httpAgentOptions` 配置：

```js title="next.config.js"
module.exports = {
  httpAgentOptions: {
    keepAlive: false,
  },
}
```
