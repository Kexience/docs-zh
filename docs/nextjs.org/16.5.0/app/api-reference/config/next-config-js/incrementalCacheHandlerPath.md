---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/incrementalCacheHandlerPath
source_hash: sha256:7bc8d2016cb5f138b08a4c19ba6e90550c59e0823df8a9204662cdf953f7ef2a
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 自定义 Next.js 缓存处理器

如果你想把缓存的页面和数据持久化到持久存储，或者在多个容器或多个 Next.js 应用实例之间共享缓存，可以配置 Next.js 的缓存位置。

> **Good to know:**
>
> `cacheHandler`（单数）配置专供 Next.js 用于服务器缓存操作，例如存储并重新验证 ISR、路由处理器响应和优化后的图片。它**不**用于 `'use cache'` 指令。对于 `'use cache'` 指令，请改用 [`cacheHandlers`](./cacheHandlers.md)（复数）。[`cacheMaxMemorySize`](./cacheMaxMemorySize.md) 与两者都独立，它用于设置各自的内存缓存大小。

```js title="next.config.js"
module.exports = {
  cacheHandler: require.resolve('./cache-handler.js'),
  cacheMaxMemorySize: 0, // disable default in-memory caching
}
```

关于可用的实现，参见 [Redis `cacheHandler` 示例](https://github.com/vercel/next.js/tree/canary/examples/cache-handler-redis)；关于由共享存储支撑的处理器需要什么，参见[配置缓存](../../../guides/self-hosting.md#configuring-caching)。

## API 参考

缓存处理器可以实现以下方法：`get`、`set`、`revalidateTag` 和 `resetRequestCache`。

### `get()`

| 参数 | 类型     | 描述                             |
| --------- | -------- | --------------------------------------- |
| `key`     | `string` | 缓存值的键。            |
| `ctx`     | `object` | 上下文，包含缓存条目的类型。 |

`ctx` 参数包含一个 `kind` 属性，指示正在获取的缓存条目类型。可能的取值包括 `'APP_PAGE'`、`'APP_ROUTE'`、`'PAGES'`、`'FETCH'` 和 `'IMAGE'`。

缓存键是不透明的标识符。读取和写入条目时要保留完整的键；键并不是请求的 pathname。

响应键包含响应类型以及源路由的 SHA-256 哈希，以避免不同路由共享条目。Pages Router 的源使用路由定义的规范 `pathname`，因此同一个 index 模块在两个打包器中身份相同。App Router 的源使用完整的 `page` 模块名，包括路由组和并行插槽。例如，由 `/blog/[slug]` 生成的 `/blog/post` 的 Pages Router 响应使用 `/route-cache/PAGES/<route-hash>/$/blog/post`，其中 `<route-hash>` 是 UTF-8 源字符串 `/blog/[slug]` 的 64 位十六进制 SHA-256 摘要。这限制了增加的目录深度，并避免在磁盘上展开 Unicode 源名称。请求的 pathname 保持可读；源路由无法从其哈希恢复。以前把键当作 pathname 解释的处理器必须考虑这一命名空间。Fetch 缓存键保持不变。

没有构建适配器时，预渲染响应仍位于其历史上的 `server/pages` 和 `server/app` 路径。它们的元数据标识出产生每个不可变构建种子的确切限定键、源所有者和回退状态。内置文件系统缓存在读取历史种子之前会校验该元数据，然后把完整响应提升到 `server/route-cache`，同时保留原始产物及其年龄。配置了适配器时，构建期响应产物会直接写入其限定范围内的 `server/route-cache` 键，这样冲突的路由在适配器打包之前不会互相覆盖。静态的 `output: 'export'` 仍会输出常规的公共导出文件。运行时的读写只使用限定范围内的键。自定义缓存处理器收到的是不透明的限定键，绝不会用历史 pathname 去查询它们；外部响应缓存必须原样保留该键。

运行时打包必须在预渲染清单中保留现有的源路由元数据。Next.js 也会用它来校验所选路由的允许参数和渲染模式。

在调用 Next.js 之前读取缓存响应的集成，在选择条目时也必须保留源路由的归属。移除路由命名空间或回退到仅按 pathname 的缓存条目会破坏这种隔离。

返回缓存值，若未找到则返回 `null`。

### `set()`

| 参数 | 类型           | 描述                      |
| --------- | -------------- | -------------------------------- |
| `key`     | `string`       | 用于存储数据的键。 |
| `data`    | Data 或 `null` | 要缓存的数据。           |
| `ctx`     | `{ tags: [] }` | 提供的缓存标签。         |

`data` 对象包含一个 `kind` 属性，指示缓存条目的类型。对于图片优化，`kind` 会是 `'IMAGE'`，数据会包含 `buffer`、`etag`、`extension` 和 `revalidate` 等属性。

返回 `Promise<void>`。

### `revalidateTag()`

| 参数 | 类型                   | 描述                   |
| --------- | ---------------------- | ----------------------------- |
| `tag`     | `string` 或 `string[]` | 要重新验证的缓存标签。 |

返回 `Promise<void>`。了解更多关于[重新验证数据](../../../guides/incremental-static-regeneration.md)或 [`revalidateTag()`](../../functions/revalidateTag.md) 函数的内容。

### `resetRequestCache()`

该方法在下一个请求之前重置单个请求的临时内存缓存。

返回 `void`。

**Good to know:**

- `revalidatePath` 是缓存标签之上的便利层。调用 `revalidatePath` 会调用你的 `revalidateTag` 函数，随后你可以自行决定是否要基于路径为缓存键打标签。

## 图片优化缓存

`cacheHandler` 也可以用来缓存 `next/image` 优化后的图片。要启用它，请在 `next.config.js` 中把 `images.customCacheHandler` 设为 `true`：

```js title="next.config.js"
module.exports = {
  cacheHandler: require.resolve('./cache-handler.js'),
  images: {
    customCacheHandler: true,
  },
}
```

> **Good to know:**
>
> 该选择加入标志将在下一个大版本中成为默认行为。现在设置它，可以让你为图片优化条目准备好缓存处理器。

你可以使用 `kind` 属性区分缓存条目类型，并在需要时单独处理图片，例如实现淘汰策略或把图片存放到不同位置。

处理图片缓存条目时，`kind` 会是 `'IMAGE'`，数据会包含 `buffer`、`etag`、`extension` 和 `revalidate` 属性。

## 平台支持

| 部署选项                                                   | 是否支持         |
| ------------------------------------------------------------------- | ----------------- |
| [Node.js 服务器](../../../getting-started/deploying.md#nodejs-server) | 是               |
| [Docker 容器](../../../getting-started/deploying.md#docker)      | 是               |
| [静态导出](../../../getting-started/deploying.md#static-export)  | 否                |
| [适配器](../../../getting-started/deploying.md#adapters)            | 视平台而定 |

了解自托管 Next.js 时如何[配置 ISR](../../../guides/self-hosting.md#caching-and-isr)。

## 版本历史

| 版本   | 变更                                                      |
| --------- | ------------------------------------------------------------ |
| `v16.2.0` | `cacheHandler` 支持图片优化缓存。       |
| `v14.1.0` | 更名为 `cacheHandler` 并转为稳定。                 |
| `v13.4.0` | `incrementalCacheHandlerPath` 支持 `revalidateTag`。   |
| `v13.4.0` | `incrementalCacheHandlerPath` 支持独立输出。 |
| `v12.2.0` | 新增实验性的 `incrementalCacheHandlerPath`。            |
