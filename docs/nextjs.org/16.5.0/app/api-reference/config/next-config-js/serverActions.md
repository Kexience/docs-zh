---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/serverActions
source_hash: sha256:aac669a6224e77ed84a72e7d237e23af169fe6c669c526df2a67512204820d5b
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# serverActions

用于配置 Next.js 应用中服务器操作行为的选项。有关服务器操作如何工作（包括这些选项所调校的安全边界）的说明，请参阅[服务器操作指南](../../../guides/server-actions.md)。

## `allowedOrigins`

`experimental.serverActions.allowedOrigins` 是一个列表，包含可调用服务器操作的其他受信任主机。

为防止跨站请求伪造（CSRF），Next.js 会将请求 `Origin` 头中的主机与 `x-forwarded-host` 比较，当 `x-forwarded-host` 不存在时与 `host` 比较。如果源主机与 `allowedOrigins` 中的条目不匹配，该请求将被拒绝。没有 `Origin` 头的请求会跳过此比较。

> **Good to know:**
>
> 服务器操作在 Next.js 14 及更高版本中已稳定并默认启用。`allowedOrigins` 和 `bodySizeLimit` 选项仍属实验性，必须在 `experimental.serverActions` 下配置。

```js title="next.config.js"
/** @type {import('next').NextConfig} */

module.exports = {
  experimental: {
    serverActions: {
      allowedOrigins: ['my-proxy.com', '*.my-proxy.com'],
    },
  },
}
```

### 主机匹配

只会将请求 `Origin` 头中的 [`host`](https://developer.mozilla.org/en-US/docs/Web/API/URL/host) 与你的条目进行匹配，即主机名，以及 URL 带有端口时的端口。对于来自 `https://my-proxy.com/checkout` 的请求，它是 `my-proxy.com`；对于来自 `https://my-proxy.com:8443/checkout` 的请求，它是 `my-proxy.com:8443`。请按同样的方式书写你的条目。

条目还可以通过两种通配符进行扩展：`*` 代表主机的恰好一个标签，`**` 代表一个或多个标签。这就是上面的示例列出两个条目的原因，一个用于裸主机，一个用于其子域。

| 条目                | 匹配                                      | 不匹配                                  |
| ------------------- | ----------------------------------------- | --------------------------------------- |
| `my-proxy.com`      | `my-proxy.com`                            | `my-proxy.com:8443`、`app.my-proxy.com` |
| `*.my-proxy.com`    | `app.my-proxy.com`                        | `my-proxy.com`、`app.my-proxy.com:8443` |
| `**.my-proxy.com`   | `app.my-proxy.com`、`app.eu.my-proxy.com` | `my-proxy.com`                          |
| `my-proxy.com:8443` | `my-proxy.com:8443`                       | `my-proxy.com`                          |

不支持部分替换。请写 `*.my-proxy.com`，而不是 `app-*.my-proxy.com`。`**` 仅支持出现在模式开头。端口不能使用通配符，因此需要完整写出：`my-proxy.com:8443`，或其子域的 `*.my-proxy.com:8443`。

### 反向代理与开发隧道

在反向代理之后，只要代理在 `x-forwarded-host` 中转发公共主机，就不需要任何条目。当代理转发的是它自己的主机时，浏览器发送的是 `my-proxy.com`，而服务器报告的类似 `localhost:3000`，这种不匹配正是这个列表要解决的问题：应添加浏览器地址栏中可见的主机，而不是服务器报告的内部主机。

该检查在生产环境和开发环境中都会运行，因此这个列表适用于你已部署的应用，而不只适用于本地开发。

顶层的 [`allowedDevOrigins`](./allowedDevOrigins.md) 选项单独控制对开发服务器资源和端点的访问。如果访问这些资源被阻止，请在那里添加隧道主机名。如果服务器操作未通过主机比较，则将其添加到 `experimental.serverActions.allowedOrigins`。对于同时需要两项设置的隧道：

```js title="next.config.js"
/** @type {import('next').NextConfig} */

module.exports = {
  allowedDevOrigins: ['*.tunnel.example.com'],
  experimental: {
    serverActions: {
      allowedOrigins: ['*.tunnel.example.com'],
    },
  },
}
```

## `bodySizeLimit`

默认情况下，发送到服务器操作的请求体最大为 1MB，以防止在解析大量数据时消耗过多服务器资源，并防止潜在的 DDoS 攻击。

不过，你可以使用 `experimental.serverActions.bodySizeLimit` 选项配置该限制。它可以接受字节数或 bytes 支持的任何字符串格式，例如 `1000`、`'500kb'` 或 `'3mb'`。

```js title="next.config.js"
/** @type {import('next').NextConfig} */

module.exports = {
  experimental: {
    serverActions: {
      bodySizeLimit: '2mb',
    },
  },
}
```

该限制作用于原始 HTTP 请求体，包括 `multipart/form-data` 为边界、分片头和字段元数据添加的字节。如果你预计上传大小接近配置值，请为这部分额外开销留出余量。对于典型的多部分上传，额外 10–20 KB 是合理的经验值。

## 启用服务器操作（v13）

服务器操作在 Next.js 14 中成为稳定功能并默认启用。不过，如果你使用的是较早版本的 Next.js，可以通过将 `experimental.serverActions` 设为 `true` 来启用它们。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const config = {
  experimental: {
    serverActions: true,
  },
}

module.exports = config
```

- [服务器操作](../../../guides/server-actions.md)：服务器操作在 Next.js 中如何工作，包括单次往返响应模型、顺序派发、安全性以及缓存集成。
