---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/useOffline
source_hash: sha256:31698716d894bf885c4a78b1ae247b89f9faee7b73afd6a1f76961f2f5efaf26
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# useOffline

> 此功能目前处于实验阶段，可能随时变更，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享你的反馈。

`useOffline` 配置选项可启用离线连接检测，并自动重试失败的导航、预取和服务器操作请求。启用后，它还会提供 [`useOffline`](../../functions/use-offline.md) hook，供客户端组件读取当前离线状态。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: {
    useOffline: true,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
module.exports = {
  experimental: {
    useOffline: true,
  },
}
```

启用后，Next.js 将会：

- 监听浏览器的 [`offline`](https://developer.mozilla.org/en-US/docs/Web/API/Window/offline_event) 和 [`online`](https://developer.mozilla.org/en-US/docs/Web/API/Window/online_event) 事件以跟踪连接状态。
- 检测导航、预取和服务器操作请求中的网络故障。
- 离线期间使用 [`HEAD`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/HEAD) 请求轮询连接状态，并采用退避策略。
- 连接恢复后自动重试被阻塞的请求。
- 从 `next/offline` 提供 [`useOffline`](../../functions/use-offline.md) hook。

## 重试机制

进入离线状态有两条路径：

- **浏览器事件。** Next.js 注册 `window.addEventListener('offline', ...)` 监听器。当操作系统报告网络接口断开时，离线状态立即开启。
- **框架请求失败。** 任何导航、预取或服务器操作请求，如果以非中止、非超时的错误被拒绝，就会调用离线模块。这可以覆盖浏览器仍报告 `navigator.onLine === true`、但实际请求无法到达源站的情况（强制门户、DNS 故障、上游服务失效）。

> **Good to know:**
>
> - 你自己的 `fetch()` 调用失败时不会进入离线状态，也不会被重试。只有导航、预取和服务器操作请求会被处理。
> - 框架请求如果没有收到响应就失败，无论原因如何，都会启动连接检查。这包括被浏览器阻止的请求，例如重定向到另一个源站时 CORS 失败。检查随后会成功，请求也会被重试。对于重定向到其他源站的链接，请使用 `<a>` 标签。参见[链接到路由处理器和下载](../../components/link.md#linking-to-route-handlers-and-downloads)。

一旦进入离线状态，轮询循环就会尝试确认连接是否已恢复。

### 连接检查

每次检查都会向当前页面的 URL 发送一个 `HEAD` 请求，并带上 RSC 请求头，使用的端点与导航相同。请求会在 200 毫秒后被中止。

两种结果都算作“在线”：

1. fetch 正常完成。
2. 200 毫秒超时中止了请求。真正离线的请求几乎会立即失败（DNS 或 TCP 错误），因此如果到 200 毫秒时它仍未完成，说明 TCP 握手成功，服务器可达。

任何其他拒绝都会安排下一次检查。离线期间一次成功的框架请求（导航、预取、服务器操作）也会将状态切回在线。

### 退避

检查之间的延迟是阶梯式的，而非指数增长，上限为 3 秒：

| 尝试次数 | 下次检查前的延迟 |
| -------- | ---------------- |
| 1        | 500 毫秒         |
| 2        | 1 秒             |
| 3        | 2 秒             |
| 4 次及以后 | 3 秒           |

浏览器的 `online` 事件会中断当前等待，立即执行一次连接检查。无需等待下一个预定时间点即可检测到重新连接。

### 放弃

轮询循环永远不会自行放弃。它会以 3 秒的上限持续进行，直到某次检查成功或页面卸载。设备离线数小时后重新获得连接时，其轮询循环会恢复并正常完成。

### 框架请求的重试

离线状态激活期间，任何导航、预取或服务器操作都会等待下一次连接检查成功，无论该检查是连接断开后新发起的，还是当时已在执行中。检查成功后，请求会执行一次，不再额外退避。

如果它以网络错误失败，应用会重新进入离线状态，轮询循环也会重新开始。

### 重新连接时的流量

单个客户端不会对其源站产生失控的流量突发：

- 客户端离线时，失败的 `fetch()` 会在浏览器的网络层本地被拒绝，请求永远不会到达源站。
- 轮询循环一次只发送一个 `HEAD` 请求，延迟上限为 3 秒。离线期间不会向源站发送其他框架请求。
- 连接恢复后，每个待处理的导航和服务器操作都会触发一次。只有最后一次导航尝试会保持待处理，典型的表单按钮在其操作待处理期间会被禁用。
- 预取会通过[现有的预取队列](../../../guides/prefetching.md#prefetch-scheduling)执行，而不是一次性全部发出。

在实践中，此功能不太可能淹没你的服务器。它为每个离线用户产生的额外流量只有 HEAD 轮询，并且一旦连接恢复就会停止。预取、服务器操作和导航的触发次数与没有中断时相同，只是被延迟了。

## 版本历史

| 版本      | 变更                                              |
| --------- | ------------------------------------------------- |
| `v16.x.0` | 引入 `experimental.useOffline` 配置选项。         |

- [useOffline](../../functions/use-offline.md)：useOffline hook 的 API 参考。
- [PWAs](../../../guides/progressive-web-apps.md)：了解如何使用 Next.js 构建渐进式 Web 应用（PWA）。
