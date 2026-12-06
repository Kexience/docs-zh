---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/distDir
source_hash: sha256:4d27d7ecdb1cbc7be58019da9662d7ebb22a6287c8e4a82e7a4a138f7ff398cd
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# distDir

你可以指定一个用于自定义构建目录的名称，以替代 `.next`。

打开 `next.config.js` 并添加 `distDir` 配置：

```js title="next.config.js"
module.exports = {
  distDir: 'build',
}
```

现在如果你运行 `next build`，Next.js 将使用 `build` 而不是默认的 `.next` 文件夹。

> **Good to know:**
>
> Next.js 会接管 `distDir`，并有时会删除其中的内容。请把它指向仅供 Next.js 使用的目录。

`distDir` 相对于包含 `next.config.js` 的目录解析，并且可以指向包含它的工作区内部的一个专用目录。在 monorepo 中，位于 `apps/web` 的应用可以构建到 `../.next`。

为防止数据丢失，当 `distDir` 解析到应用和工作区之外，或者它就是应用目录本身或其某个上级目录时，Next.js 会拒绝使用该目录，并以 [Invalid distDir](https://nextjs.org/docs/messages/invalid-dist-dir) 错误失败。
