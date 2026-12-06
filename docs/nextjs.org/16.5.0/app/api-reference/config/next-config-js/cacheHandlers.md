---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/cacheHandlers
source_hash: sha256:7be33e230837e545f2fc17239823635cc1acd871f8d445a3799da0f7e17480e0
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# cacheHandlers

`cacheHandlers` 配置允许你为 [`'use cache'`](../../directives/use-cache.md) 和 [`'use cache: remote'`](../../directives/use-cache-remote.md) 定义自定义的缓存存储实现。这让你可以把缓存的组件和函数存放在外部服务中，或自定义缓存行为。[`'use cache: private'`](../../directives/use-cache-private.md) 不可配置。

## 何时使用自定义缓存处理器

**大多数应用不需要自定义缓存处理器。** 默认的内存缓存在典型场景下工作良好。

自定义缓存处理器适用于需要跨多个实例共享缓存，或改变缓存存储位置的高级场景。例如，你可以为外部存储（如键值存储）配置自定义的 `remote` 处理器，然后在代码中用 `'use cache'` 做内存缓存、用 `'use cache: remote'` 做外部存储，从而在同一应用中使用不同的缓存策略。

**跨实例共享缓存**

默认的内存缓存隔离在每个 Next.js 进程内。如果你运行多个服务器或容器，每个实例都会有自己的缓存，不与其它实例共享，并且重启后会丢失。

自定义处理器让你可以接入共享存储系统（如 Redis、Memcached 或 DynamoDB），所有 Next.js 实例都能访问。

**改变存储类型**

你可能希望以不同于默认内存方式存储缓存。你可以实现自定义处理器，把缓存存放在磁盘、数据库或外部缓存服务中。原因包括：重启后保持持久、减少内存占用，或与现有基础设施集成。

## 用法

要配置自定义缓存处理器：

1. 在一个单独的文件中定义缓存处理器，实现细节参见[示例](#examples)。
2. 在 Next 配置文件中引用该文件路径

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  cacheHandlers: {
    default: require.resolve('./cache-handlers/default-handler.js'),
    remote: require.resolve('./cache-handlers/remote-handler.js'),
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
module.exports = {
  cacheHandlers: {
    default: require.resolve('./cache-handlers/default-handler.js'),
    remote: require.resolve('./cache-handlers/remote-handler.js'),
  },
}
```

### 处理器类型

- **`default`**：由 `'use cache'` 指令使用
- **`remote`**：由 `'use cache: remote'` 指令使用

如果你没有配置 `cacheHandlers`，Next.js 会为 `default` 和 `remote` 都使用内存 LRU（最近最少使用）缓存。你可以参考[默认实现](https://github.com/vercel/next.js/blob/canary/packages/next/src/server/lib/cache-handlers/default.ts)。

你也可以定义额外的具名处理器（例如 `sessions`、`analytics`），并通过 `'use cache: <name>'` 引用它们。

注意 `'use cache: private'` 不使用缓存处理器，也无法自定义。

## CacheEntry 类型

缓存处理器存储并返回 `CacheEntry` 对象。该类型与 `CacheHandler` 都从 `next/cache` 导出：

```ts
import type { CacheHandler, CacheEntry } from 'next/cache'
```

条目具有以下结构：

```ts
interface CacheEntry {
  value: ReadableStream<Uint8Array>
  tags: string[]
  stale: number
  timestamp: number
  expire: number
  revalidate: number
}
```

| 属性     | 类型                         | 描述                                                  |
| ------------ | ---------------------------- | ------------------------------------------------------------ |
| `value`      | `ReadableStream<Uint8Array>` | 缓存的数据，为一次性使用的流。                      |
| `tags`       | `string[]`                   | 缓存标签（不包括软标签）。                            |
| `stale`      | `number`                     | 客户端可视为过期的时长（秒）。               |
| `timestamp`  | `number`                     | 条目的创建时间（毫秒时间戳）。                      |
| `expire`     | `number`                     | 条目允许被使用的时长（秒）。       |
| `revalidate` | `number`                     | 距条目应被重新验证还有多久（秒）。 |

## 条目的值流

每个处理器都通过 [`set()`](#set) 写入条目，并通过 [`get()`](#get) 提供条目。这两个方法都操作条目的序列化值，它以 [`ReadableStream<Uint8Array>`](https://developer.mozilla.org/docs/Web/API/ReadableStream) 的形式传入。该流的两个特性约束了每一个实现：

- **它只能被读取一次。** 在 [`set()`](#set) 中消费它，并在每次 [`get()`](#get) 中基于你存储的数据构建新的流。已被读取过的流无法再服务于第二个读取者：它不会输出数据，或者如果第一个读取者仍持有锁则会抛错。
- **它属于产生该条目的请求。** 一旦 `set()` resolve，就不要保留它。该流持有对该请求的引用，因此保留它会让请求的内存一直被占用，直到你的条目被淘汰。`pendingEntry` promise 同理。Next.js 会为渲染保留自己的一份值副本，因此你的处理器可以随意消费它收到的流。

如何持久化数据由你决定。缓冲该流，或在数据块到达时把它管道传输到你的存储，都可以，只要恰好消费一次即可。大条目值得用管道传输：一个页面可能序列化出大量字节，而类 S3 的后端可以接收它们，而无需你的处理器再持有一份副本。

还有两种情况需要提前规划：

- **扇出。** 如果单个条目需要送达两个目的地，例如本地存储和一个远程存储，请使用 [`.tee()`](https://developer.mozilla.org/docs/Web/API/ReadableStream/tee) 并在 `set()` resolve 之前消费两个分支。分流并不是保留该值的手段。被存储的分支确实能服务下一次读取，但它会持有源流、其缓冲的数据块以及产生它们的请求，而这些都不会出现在你的存储所统计的大小里。
- **被中断的值。** 流可能在渲染过程中途出错，使你持有一个不完整的值。你需要决定是保留还是丢弃它。丢弃更安全，因为不完整的值会产生不完整的页面。这与只写入一部分的存储条目是两回事，后者由[错误处理](#error-handling)覆盖。

## API 参考

缓存处理器必须实现 `CacheHandler` 接口，其中包含以下五个方法。

### `set()`

为给定的缓存键存储一个缓存条目。

```ts
set(cacheKey: string, pendingEntry: Promise<CacheEntry>): Promise<void>
```

| 参数      | 类型                  | 描述                                 |
| -------------- | --------------------- | ------------------------------------------- |
| `cacheKey`     | `string`              | 用于存储条目的唯一键。    |
| `pendingEntry` | `Promise<CacheEntry>` | 解析为缓存条目的 promise。 |

返回 `Promise<void>`。

调用 `set()` 时条目可能仍在生成中，因此请先 await `pendingEntry`。然后消费值流并持久化它输出的内容，如[条目的值流](#the-entry-value-stream)所述。

下面的示例进行缓冲，这是更简单的做法，也是内存存储的合适选择。远程处理器则可以改为把 `entry.value` 管道传输到一次上传中。

```js
const cacheHandler = {
  async set(cacheKey, pendingEntry) {
    // Wait for the entry to be ready
    const entry = await pendingEntry

    // Consume the stream, then keep the data rather than the stream
    const value = new Uint8Array(await new Response(entry.value).arrayBuffer())

    // Store in your cache system
    cache.set(cacheKey, { ...entry, value })
  },
}
```

### `get()`

为给定的缓存键获取一个缓存条目。

```ts
get(cacheKey: string, softTags: string[]): Promise<CacheEntry | undefined>
```

| 参数  | 类型       | 描述                                                                                 |
| ---------- | ---------- | ------------------------------------------------------------------------------------------- |
| `cacheKey` | `string`   | 缓存条目的唯一键。                                                         |
| `softTags` | `string[]` | 由路由路径推导出的隐式标签。用法参见[软标签](#soft-tags)。 |

如果存有条目则返回 `CacheEntry` 对象，否则返回 `undefined`。

你的 `get` 方法应从存储中获取缓存条目，在没有存储内容时返回 `undefined`。

你不需要检查条目有多旧。Next.js 在每次读取时都会把 `timestamp` 与条目自身的 `expire` 比较，并把过旧的条目视为未命中。当结果即将被写入另一个服务器缓存时，它会对 `revalidate` 做同样的检查；在开发服务器上它会稍微多保留一段时间，以便重新加载保持快速。你自己再做一次年龄检查只会重复第一项检查。

这两种时间对于你的意义，取决于 Next.js 会怎么处理你返回的条目：

- 超过 **`expire`** 后，条目被丢弃并重新生成值。
- 超过 **`revalidate`** 但在 `expire` 之内，条目会被提供，同时在后台生成新的条目。

更早地丢弃条目是策略选择而非要求。[内置处理器](https://github.com/vercel/next.js/blob/canary/packages/next/src/server/lib/cache-handlers/default.ts)会在 `revalidate` 时丢弃，因为对内存条目来说，预热一个替代条目往往是白费功夫，它很可能在任何读取之前就被淘汰。共享存储没有这个问题，可以一直服务到 `expire`。

不过淘汰要由你负责。Next.js 从不会从你的存储中删除，因此请使用某种机制回收不再被读取的条目：基于 `expire` 的 TTL，或像内置处理器那样的有大小上限的 LRU。在提供条目时检查其年龄不算淘汰，因为它只会触达仍在被读取的键。

失效与这两种时间都是分开的。当某个标签告诉你条目已过期时，你有两个选择：

- 返回 `undefined`。该条目被视为缺失，Next.js 会立即重新生成它。
- 返回条目并带上 `revalidate: -1`。Next.js 会提供它并在后台重新生成，因为负的 `revalidate` 永远处于过去。

关于这些失效来自哪里，参见[软标签](#soft-tags)和[分布式标签协调](#distributed-tag-coordination)。

每次命中时都要用一个新的流包装你存储的数据，绝不要使用你在 `set()` 中收到的那个流。

```js
const cacheHandler = {
  async get(cacheKey, softTags) {
    const entry = cache.get(cacheKey)
    if (!entry) return undefined

    // No age check: Next.js compares `timestamp` against `expire` itself.
    // `entry.value` holds the stored bytes, so wrap them in a fresh stream
    return {
      ...entry,
      value: new ReadableStream({
        start(controller) {
          controller.enqueue(entry.value)
          controller.close()
        },
      }),
    }
  },
}
```

### `refreshTags()`

每个请求调用一次，在该类处理器首次缓存读取之前调用，以便处理器从外部服务同步标签状态。

```ts
refreshTags(): Promise<void>
```

返回 `Promise<void>`。

对于内存缓存，这可以是空操作。对于分布式缓存，用它从外部服务或数据库读取标签状态，好让本实例在从其自有存储提供任何内容之前，先了解到其他实例所做的失效。不从该处理器读取任何内容的请求不会调用它。

```js
const cacheHandler = {
  async refreshTags() {
    // For in-memory cache, no action needed
    // For distributed cache, sync tag state from external service
  },
}
```

### `getExpiration()`

获取一组标签的最大重新验证时间戳。

```ts
getExpiration(tags: string[]): Promise<number>
```

| 参数 | 类型       | 描述                            |
| --------- | ---------- | -------------------------------------- |
| `tags`    | `string[]` | 要检查过期情况的标签数组。 |

返回：

- 如果这些标签从未被重新验证过，返回 `0`
- 一个表示最近一次重新验证的时间戳（毫秒）
- `Infinity` 表示应在 `get` 方法中改为检查软标签

如果你不跟踪标签的重新验证时间戳，返回 `0`。否则，在所有提供的标签中找出最近的重新验证时间戳。如果你更愿意在 `get` 方法中处理软标签检查，就返回 `Infinity`。

```js
const cacheHandler = {
  async getExpiration(tags) {
    // Return 0 if not tracking tag revalidation
    return 0

    // Or return the most recent revalidation timestamp
    // return Math.max(...tags.map(tag => tagTimestamps.get(tag) || 0));
  },
}
```

### `updateTags()`

在标签被重新验证或过期时调用。

```ts
updateTags(tags: string[], durations?: { expire?: number }): Promise<void>
```

| 参数   | 类型                  | 描述                                                                     |
| ----------- | --------------------- | ------------------------------------------------------------------------------- |
| `tags`      | `string[]`            | 要更新的标签数组。                                                        |
| `durations` | `{ expire?: number }` | 在基于配置文件的重新验证时出现；携带该配置文件的 `expire` 秒数。 |

你的处理器应更新其内部状态，把这些标签标记为失效。

`durations` 是否存在告诉你这是哪种失效：

- **不出现**：立即失效。携带这些标签的条目不应再被提供。`updateTag()` 和带单个参数的 `revalidateTag()` 走这条路径，调用方期望自己的下一次读取会未命中。
- **出现**：标签现在变为过期，但携带它们的条目仍可在后台刷新的同时被提供，直到 `durations.expire` 秒过去。`revalidateTag(tag, 'max')` 走这条路径。

返回 `Promise<void>`。

你的处理器应记录每个标签被失效的时间。[`get()`](#get) 会把这些时间与条目的 `timestamp` 比较，[`getExpiration()`](#getexpiration) 对[软标签](#soft-tags)做同样的事。软标签不会存储在条目的 `tags` 中，因此删除携带某标签的条目并不能覆盖 [`revalidatePath()`](../../functions/revalidatePath.md) 的场景。

```js
const cacheHandler = {
  async updateTags(tags, durations) {
    const now = Date.now()
    for (const tag of tags) {
      const timestamps = tagTimestamps.get(tag) ?? {}
      if (durations) {
        // Serve while refreshing, and expire after `durations.expire` seconds
        timestamps.stale = now
        if (durations.expire !== undefined) {
          timestamps.expired = now + durations.expire * 1000
        }
      } else {
        // Expire immediately
        timestamps.expired = now
      }
      tagTimestamps.set(tag, timestamps)
    }
  },
}
```

## 软标签

软标签是 Next.js 根据路由路径自动生成的隐式标签。路径中的每个段都会得到一个布局标签，再加上叶子路由本身。例如，路由 `/blog/hello` 会为 `/layout`、`/blog/layout`、`/blog/hello/layout` 和 `/blog/hello` 生成软标签。这些标签在内部会加上 `_N_T_` 前缀。

软标签让 [`revalidatePath()`](../../functions/revalidatePath.md) 能通过同一套基于标签的缓存系统工作。当调用 `revalidatePath('/blog/hello')` 时，它会失效与该路径软标签关联的所有缓存条目。

在缓存处理器 API 中，软标签作为 `softTags` 参数传给 [`get()`](#get) 方法。你的处理器应检查是否有任何软标签在缓存条目的 `timestamp` 之后被失效（通过 `getExpiration()` 或直接比较时间戳）。

如果某个失效比条目更晚，请用 [`get()`](#get) 中描述的任一方式把该条目报告为过期。内置处理器两者都用：对已失效的标签返回 `undefined`，对已过期的标签返回 `revalidate: -1`。

## 分布式标签协调

在运行多个 Next.js 实例时，标签失效必须跨实例协调。默认的内存处理器只在本地跟踪标签，因此在一个实例上调用 `revalidateTag()` 不会影响其他实例。

要跨实例协调标签：

1. 调用 `revalidateTag()` 时会调用 **`updateTags()`**。你的处理器应把失效时间戳写入共享存储。
2. **`refreshTags()`** 每个请求运行一次，在该处理器首次读取之前。你的处理器应从共享存储读取最近的失效事件并更新本地标签状态。
3. **`getExpiration()`** 返回所有提供标签中最近的重新验证时间戳。默认实现返回 `Math.max(...timestamps, 0)`。

以下是一个使用 Redis 进行分布式标签协调的示例：

```js title="cache-handlers/distributed-tags.js"
const { createClient } = require('redis')

const client = createClient({ url: process.env.REDIS_URL })
client.connect()

// Local cache of tag timestamps, synced via refreshTags
const localTagTimestamps = new Map()

module.exports = {
  // ... get() and set() methods ...

  async refreshTags() {
    // Sync tag invalidation timestamps from Redis
    // Using a dedicated set to track tag keys avoids scanning the keyspace
    const tagKeys = await client.sMembers('revalidated-tags')
    if (tagKeys.length > 0) {
      const values = await client.mGet(tagKeys.map((k) => `tag:${k}`))
      for (let i = 0; i < tagKeys.length; i++) {
        localTagTimestamps.set(tagKeys[i], Number(values[i]))
      }
    }
  },

  async getExpiration(tags) {
    const timestamps = tags.map((tag) => localTagTimestamps.get(tag) || 0)
    return Math.max(...timestamps, 0)
  },

  async updateTags(tags, durations) {
    const now = Date.now()
    const pipeline = client.multi()
    for (const tag of tags) {
      pipeline.set(`tag:${tag}`, String(now))
      pipeline.sAdd('revalidated-tags', tag)
      localTagTimestamps.set(tag, now)
    }
    await pipeline.exec()
  },
}
```

关于标签架构的完整说明（包括软标签和多实例考量），参见[重新验证的工作方式](../../../guides/how-revalidation-works.md)。

## 错误处理

缓存操作应以防御性方式实现：

- **`set()` 失败**：响应仍会提供给用户，因为 `set()` 是在响应流已经开始流动之后异步调用的。缓存条目会丢失，下一次请求会触发一次全新的渲染。即便如此也应捕获自己的错误：被拒绝的 `set()` 会加入该请求待处理的重新验证工作，在那里它表现为后台任务失败而不是渲染错误。
- **`get()` 失败**：你的处理器应捕获内部错误并返回 `undefined`（即"缓存未命中"信号）。框架不会把 `get()` 包在 try/catch 中，因此来自 `get()` 的未处理异常会作为渲染错误向上传播。
- **部分写入**：如果缓存条目被部分写入然后被读取，行为是未定义的。请使用原子写入或先写后重命名的模式，以避免提供部分条目。

## 示例

下面的示例展示处理器如何满足 API 约定。它们省略了生产环境处理器必须添加的淘汰、错误处理和多实例协调。[`cache-handler-redis` 示例](https://github.com/vercel/next.js/tree/canary/examples/cache-handler-redis)是两套缓存 API 更完整的 Redis 实现，其 README 列出了覆盖更多场景的社区处理器。

### 用于学习和调试的内存处理器

该处理器把条目保存在一个 `Map` 中，因此很适合用来记录或查看 Next.js 存储了什么、标签如何使其失效。它按进程运行，没有淘汰机制。[内置处理器](https://github.com/vercel/next.js/blob/canary/packages/next/src/server/lib/cache-handlers/default.ts)同样基于内存，并额外提供了有大小上限的 LRU 和错误处理。

```js title="cache-handlers/memory-handler.js"
// Entries hold the serialized bytes, never the stream they arrived on
const cache = new Map()
const pendingSets = new Map()
// Tag invalidation times in milliseconds: { stale, expired }
const tagTimestamps = new Map()

function streamFromBytes(bytes) {
  return new ReadableStream({
    start(controller) {
      controller.enqueue(bytes)
      controller.close()
    },
  })
}

module.exports = {
  async get(cacheKey, softTags) {
    // Wait for any pending set operation to complete
    const pendingPromise = pendingSets.get(cacheKey)
    if (pendingPromise) {
      await pendingPromise
    }

    const entry = cache.get(cacheKey)
    if (!entry) {
      return undefined
    }

    // No age check: Next.js compares `timestamp` against `expire` itself.
    // Soft tags are checked by Next.js through `getExpiration()`.
    // This `Map` also has no eviction, which a real handler needs.
    let revalidate = entry.revalidate
    for (const tag of entry.tags) {
      const { stale = 0, expired = 0 } = tagTimestamps.get(tag) ?? {}
      if (expired > entry.timestamp && expired <= Date.now()) {
        return undefined
      }
      if (stale > entry.timestamp) {
        revalidate = -1
      }
    }

    // Every hit gets its own stream over the stored bytes
    return { ...entry, revalidate, value: streamFromBytes(entry.value) }
  },

  async set(cacheKey, pendingEntry) {
    // Create a promise to track this set operation
    let resolvePending
    const pendingPromise = new Promise((resolve) => {
      resolvePending = resolve
    })
    pendingSets.set(cacheKey, pendingPromise)

    try {
      // Wait for the entry to be ready
      const entry = await pendingEntry

      // An in-memory store buffers the stream. Storing the stream itself, or
      // a branch of it, keeps the request that produced the entry alive.
      const value = new Uint8Array(
        await new Response(entry.value).arrayBuffer()
      )

      cache.set(cacheKey, { ...entry, value })
    } finally {
      resolvePending()
      pendingSets.delete(cacheKey)
    }
  },

  async refreshTags() {
    // Tag state lives in this process, so there is nothing to sync
  },

  async getExpiration(tags) {
    return Math.max(
      ...tags.map((tag) => tagTimestamps.get(tag)?.expired ?? 0),
      0
    )
  },

  async updateTags(tags, durations) {
    const now = Date.now()
    for (const tag of tags) {
      const timestamps = tagTimestamps.get(tag) ?? {}
      if (durations) {
        // Serve while refreshing, and expire after `durations.expire` seconds
        timestamps.stale = now
        if (durations.expire !== undefined) {
          timestamps.expired = now + durations.expire * 1000
        }
      } else {
        // Expire immediately
        timestamps.expired = now
      }
      tagTimestamps.set(tag, timestamps)
    }
  },
}
```

### 外部存储模式

由 Redis 或数据库支撑的处理器必须序列化每个条目。在 `set()` 中排空流，在 `get()` 中根据存储的字节重建一个：

```js title="cache-handlers/redis-handler.js"
const { createClient } = require('redis')

const client = createClient({ url: process.env.REDIS_URL })
client.connect()

module.exports = {
  async get(cacheKey, softTags) {
    // Retrieve from Redis
    const stored = await client.get(cacheKey)
    if (!stored) return undefined

    // Deserialize the entry
    const data = JSON.parse(stored)

    // Reconstruct the ReadableStream from stored data
    return {
      value: new ReadableStream({
        start(controller) {
          controller.enqueue(Buffer.from(data.value, 'base64'))
          controller.close()
        },
      }),
      tags: data.tags,
      stale: data.stale,
      timestamp: data.timestamp,
      expire: data.expire,
      revalidate: data.revalidate,
    }
  },

  async set(cacheKey, pendingEntry) {
    const entry = await pendingEntry

    // Read the stream to get the data
    const reader = entry.value.getReader()
    const chunks = []

    try {
      while (true) {
        const { done, value } = await reader.read()
        if (done) break
        chunks.push(value)
      }
    } finally {
      reader.releaseLock()
    }

    // Combine chunks and serialize for Redis storage
    const data = Buffer.concat(chunks.map((chunk) => Buffer.from(chunk)))

    await client.set(
      cacheKey,
      JSON.stringify({
        value: data.toString('base64'),
        tags: entry.tags,
        stale: entry.stale,
        timestamp: entry.timestamp,
        expire: entry.expire,
        revalidate: entry.revalidate,
      }),
      // `EX` needs a positive integer.
      // By definition `expire: Infinity` ("never expire")
      // maps to no TTL at all, so omit `EX` and let Redis persist the key.
      Number.isFinite(entry.expire)
        ? { EX: Math.max(1, Math.ceil(entry.expire)) }
        : {}
    )
  },

  // refreshTags(), getExpiration(), and updateTags() also need shared state.
  // See Distributed Tag Coordination for that half of the handler.
}
```

## 平台支持

| 部署选项                                                   | 是否支持         |
| ------------------------------------------------------------------- | ----------------- |
| [Node.js 服务器](../../../getting-started/deploying.md#nodejs-server) | 是               |
| [Docker 容器](../../../getting-started/deploying.md#docker)      | 是               |
| [静态导出](../../../getting-started/deploying.md#static-export)  | 否                |
| [适配器](../../../getting-started/deploying.md#adapters)            | 视平台而定 |

## 版本历史

| 版本   | 变更                                                                                                         |
| --------- | --------------------------------------------------------------------------------------------------------------- |
| `v16.0.0` | `cacheHandlers` 稳定，并从 `experimental.cacheHandlers` 移至顶层 `cacheHandlers` 选项。 |

## 相关内容

查看相关 API 参考。

- [use cache](../../directives/use-cache.md)：了解如何使用 "use cache" 指令在你的 Next.js 应用中缓存数据。
- [use cache: remote](../../directives/use-cache-remote.md)：了解如何使用 "use cache: remote" 指令，通过远程缓存处理器实现持久化的共享缓存。
- [use cache: private](../../directives/use-cache-private.md)：了解如何使用 "use cache: private" 指令缓存访问运行时请求 API 的函数。
- [cacheLife](./cacheLife.md)：了解如何在 Next.js 中配置 cacheLife。
