---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/deploymentId
source_hash: sha256:4daec0bf4ef6c29c8c3af98ca907e326e84161d3ccd84baa1f8a722a10462387
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# deploymentId

`deploymentId` 选项允许你为部署设置一个标识符。该标识符用于在滚动部署期间进行[版本偏移（version skew）](../../../guides/self-hosting.md#version-skew)防护和缓存失效处理。

```js title="next.config.js"
module.exports = {
  deploymentId: 'my-deployment-id',
}
```

你也可以通过 `NEXT_DEPLOYMENT_ID` 环境变量设置部署 ID：

```bash
NEXT_DEPLOYMENT_ID=my-deployment-id next build
```

> **Good to know:**
>
> 非空的 `NEXT_DEPLOYMENT_ID` 环境变量优先于 `next.config.js` 中的 `deploymentId` 值。

## 工作原理

配置了 `deploymentId` 后，Next.js 会：

1. 在静态资源 URL（JavaScript、CSS、图片）后追加 `?dpl=<deploymentId>`
2. 为客户端导航请求添加 `x-deployment-id` 标头
3. 为导航响应添加 `x-nextjs-deployment-id` 标头
4. 在 `<html>` 元素上注入 `data-dpl-id` 属性
5. 在 [`'use cache'` 缓存键](../../directives/use-cache.md#cache-keys)中用 `deploymentId` 替代构建 ID。当缓存键包含构建 ID 时，更改部署 ID 会使这些缓存条目失效

当客户端检测到自己的部署 ID 与服务器的不一致（通过响应标头判断）时，它会触发一次硬导航（整页重新加载）而不是客户端导航。这确保用户始终从一致的部署版本获取资源和服务器函数。

> **Good to know:**
>
> Next.js 不会读取传入请求中的 `?dpl=` 查询参数。该查询参数用于缓存失效（确保浏览器和 CDN 获取最新资源），而不是用于路由。如果你需要具备版本感知的路由，请查阅你的托管服务商或 CDN 的文档，了解如何实现基于部署的路由。

## 使用场景

### 滚动部署

在滚动部署期间，一些服务器实例可能正在运行新版本，而另一些仍在运行旧版本。没有部署 ID 时，用户可能会拿到新旧混合的资源，从而导致错误。

为每次部署设置一致的 `deploymentId` 可以确保：

- 客户端始终从匹配的部署版本请求资源
- 不匹配时会触发整页重新加载以获取正确的资源
- 服务器函数可以跨部署边界正常工作

### 多服务器环境

当你在负载均衡器后面运行多个 Next.js 应用实例时，同一次部署的所有实例都应使用相同的 `deploymentId`。

```js title="next.config.js"
module.exports = {
  deploymentId: process.env.DEPLOYMENT_VERSION || process.env.GIT_SHA,
}
```

只有请求也按部署进行路由时，按部署取值才能真正避免偏移。Next.js 不会基于 `?dpl=` 进行路由，因此这种路由来自你的主机或 CDN。如果缺少它，在发布过程中连接到属于另一次部署的实例的客户端会重新加载，而不是进行导航。

## 版本历史

| 版本    | 变更                                                                                                                                       |
| ---------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `v16.2.0`  | Pages Router 通过响应标头而不是构建 ID 检测版本偏移，并且设置 `deploymentId` 后构建 ID 保持不变。 |
| `v14.1.4`  | `deploymentId` 稳定，成为顶层配置选项。                                                                                         |
| `v13.4.10` | 引入 `experimental.deploymentId`。                                                                                                       |

## 相关内容

- [自托管 - 版本偏移](../../../guides/self-hosting.md#version-skew)
- [generateBuildId](./generateBuildId.md)
