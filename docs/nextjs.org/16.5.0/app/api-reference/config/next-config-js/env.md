---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/env
source_hash: sha256:b2a83793a70c508b538305434a1066434329c3246646b75369cd1e9c44aab809
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# env

> 这是一个旧版 API，不再推荐使用。为向后兼容它仍受支持。

> 自 [Next.js 9.4](https://nextjs.org/blog/next-9-4) 发布以来，我们在[添加环境变量](../../../guides/environment-variables.md)方面有了更直观、更符合人体工程学的体验。不妨一试！

> **Good to know:**
>
> 以这种方式指定的环境变量**总是**会被包含进 JavaScript 包，给环境变量名加上 `NEXT_PUBLIC_` 前缀只有在[通过环境或 .env 文件](../../../guides/environment-variables.md)指定时才会生效。

要把环境变量加入 JavaScript 包，请打开 `next.config.js` 并添加 `env` 配置：

```js title="next.config.js"
module.exports = {
  env: {
    customKey: 'my-value',
  },
}
```

现在你可以在代码中访问 `process.env.customKey`。例如：

```jsx
function Page() {
  return <h1>The value of customKey is: {process.env.customKey}</h1>
}

export default Page
```

Next.js 会在构建时把 `process.env.customKey` 替换为 `'my-value'`。由于 webpack [DefinePlugin](https://webpack.js.org/plugins/define-plugin/) 的特性，尝试对 `process.env` 变量进行解构是行不通的。

例如，下面这行代码：

```jsx
return <h1>The value of customKey is: {process.env.customKey}</h1>
```

最终会变成：

```jsx
return <h1>The value of customKey is: {'my-value'}</h1>
```
