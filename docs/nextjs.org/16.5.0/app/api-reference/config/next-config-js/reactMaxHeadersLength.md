---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/reactMaxHeadersLength
source_hash: sha256:dfbc9c33872d27cf491cafc59b4bc750004af85c9c0fbbdc92ceb229e49b21ba
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# reactMaxHeadersLength

在预渲染过程中，React 可以发出可添加到响应中的响应头。通过让浏览器预加载字体、脚本和样式表等资源，这些响应头可以用来提升性能。默认值为 `6000`，但你可以在 `next.config.js` 中配置 `reactMaxHeadersLength` 选项来覆盖该值：

```js title="next.config.js"
module.exports = {
  reactMaxHeadersLength: 1000,
}
```

> **Good to know:**
>
> 该选项仅在 App Router 中可用。

根据浏览器与服务器之间代理的类型，响应头可能会被截断。例如，如果你使用的反向代理不支持较长的响应头，就应设置一个较小的值，以确保响应头不会被截断。
