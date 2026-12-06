---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/trailingSlash
source_hash: sha256:4313de2e833c4acba7e419b4cd6f207f2e125ac5d32595f16c6e1780a2566d79
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# trailingSlash

默认情况下，Next.js 会将带结尾斜杠的 URL 重定向到不带结尾斜杠的对应 URL。例如 `/about/` 会重定向到 `/about`。你可以将此行为配置为相反的方式，即不带结尾斜杠的 URL 会重定向到带结尾斜杠的对应 URL。

打开 `next.config.js` 并添加 `trailingSlash` 配置：

```js title="next.config.js"
module.exports = {
  trailingSlash: true,
}
```

设置该选项后，像 `/about` 这样的 URL 会重定向到 `/about/`。

使用 `trailingSlash: true` 时，某些 URL 属于例外，不会追加结尾斜杠：

- 静态文件 URL，例如带扩展名的文件。
- `.well-known/` 下的任何路径。

例如，以下 URL 将保持不变：`/file.txt`、`images/photos/picture.png` 和 `.well-known/subfolder/config.json`。

与 [`output: "export"`](../../../guides/static-exports.md) 配置一起使用时，`/about` 页面会输出 `/about/index.html`（而不是默认的 `/about.html`）。

## 版本历史

| 版本     | 变更                    |
| -------- | ----------------------- |
| `v9.5.0` | 新增 `trailingSlash`。  |
