---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/allowedDevOrigins
source_hash: sha256:3d1351958b4829faadc09e2c3ded41f719e0e2cf37e052fd9fa4355acca4bebc
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# allowedDevOrigins

为防止未授权访问，Next.js 在开发期间默认阻止对仅开发用资源和端点的跨源请求。

要配置 Next.js 应用允许来自服务器初始化时所用主机名（默认是 `localhost`）之外的其他来源的请求，请使用 `allowedDevOrigins` 配置项。

`allowedDevOrigins` 让你设置可在开发模式下请求开发服务器的额外来源。例如，要使用 `local-origin.dev` 而不只是 `localhost`，请打开 `next.config.js` 并添加 `allowedDevOrigins` 配置：

```js title="next.config.js"
module.exports = {
  allowedDevOrigins: ['local-origin.dev', '*.local-origin.dev'],
}
```

只有请求 `Origin` 头的 [`hostname`](https://developer.mozilla.org/en-US/docs/Web/API/URL/hostname) 会与你的条目进行匹配。对于来自 `http://local-origin.dev:3000/dashboard?tab=1` 的请求，该主机名是 `local-origin.dev`。协议、端口、路径和查询字符串都会被忽略。你的条目也应按这种方式书写，不带 `https://`，也不带端口。

no-cors 的跨站请求（例如用 script 标签加载开发资源）不会发送 `Origin` 头。这类请求改为按 `Referer` 的主机名进行匹配。

条目还可以通过两种通配符扩展：`*` 代表主机名中恰好一个标签，`**` 代表一个或多个标签。这就是上面示例中列出了两个条目（一个用于裸主机名，一个用于其子域）的原因。

| 条目 | 匹配 | 不匹配 |
| --------------------- | --------------------------------------------------- | ---------------------------------------------- |
| `local-origin.dev`    | `local-origin.dev`                                  | `team.local-origin.dev`                        |
| `*.local-origin.dev`  | `team.local-origin.dev`                             | `local-origin.dev`, `team.eu.local-origin.dev` |
| `**.local-origin.dev` | `team.local-origin.dev`, `team.eu.local-origin.dev` | `local-origin.dev`                             |

不支持部分替换。请写 `*.local-origin.dev`，而不是 `team-*.local-origin.dev`。`**` 只支持用在模式的开头。

开发服务器已经允许 `localhost`、其子域以及启动时所用的主机名。任何其他主机名都需要条目，例如用于远程开发的隧道：

```js title="next.config.js"
module.exports = {
  allowedDevOrigins: ['*.tunnel.example.com'],
}
```
