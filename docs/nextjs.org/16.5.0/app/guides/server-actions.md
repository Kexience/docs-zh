---
source_url: https://nextjs.org/docs/app/guides/server-actions
source_hash: sha256:7c8e7c1baf5c200497b4fb7b06da9f799326526d49955b33b64f3a80eb9dd240
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 服务器操作与数据变更

**服务器操作**（Server Action）是通过 React 的操作机制调用的 [React 服务器函数](https://react.dev/reference/rsc/server-functions)，例如 `<form action>`、`<button formAction>` 或客户端过渡。

你通过添加 [`'use server'`](../api-reference/directives/use-server.md) 指令来创建一个服务器操作，然后从表单中调用它，或从包裹在 `startTransition` 中的事件处理器或 `useEffect` 中调用。关于创建和调用服务器函数的基础知识，请参阅[数据变更](../getting-started/mutating-data.md)和[表单指南](./forms.md)。

本页介绍服务器操作中 Next.js 特有的部分：它们通常如何映射到数据变更、响应如何同时携带返回数据和重新渲染的 UI、客户端如何派发它们、框架强制执行的安全边界，以及可用的配置。

## 客户端上的顺序派发

Next.js 对每个客户端一次只派发一个服务器操作。如果用户快速连续触发三个操作，第二个会等第一个完成，第三个再等第二个。这能让重新渲染的服务器树与产生它的操作结果保持一致。

由此得出一个推论：不要依赖 `Promise.all` 从客户端并行执行服务器操作。如果你需要并行工作，请在单个服务器操作内部完成，或从[服务器组件](../getting-started/fetching-data.md#server-components)并行获取，或对非变更请求使用[路由处理器](./backend-for-frontend.md#manipulating-data)。

> **Good to know:**
>
> 这是客户端派发器的特性，而不是服务器函数本身的特性。服务器不会对服务器操作排队。每个操作到达时都在自己的请求中运行，可以做任何异步函数能做的事。

## 单个响应同时携带数据与 UI

当服务器操作触发即时重新验证时，Next.js 会在一个 HTTP 请求内完成工作：先运行该操作，然后在服务端重新渲染当前路由。返回的响应在同一个 Flight 流中同时包含两部分：

- 操作的返回值，由客户端的 `useActionState` 或所等待的 promise 消费。
- 当前路由新渲染的 [RSC Payload](../glossary.md#rsc-payload)，客户端将其作为一次带种子的导航提交。

你的应用代码不需要额外的请求就能看到当前页面更新后的 UI。

当操作执行以下任一动作时，重新渲染会被包含在同一个响应中：

- 调用 [`updateTag`](../api-reference/functions/updateTag.md) 或 [`revalidatePath`](../api-reference/functions/revalidatePath.md) 立即让缓存数据失效。
- 调用 [`revalidateTag`](../api-reference/functions/revalidateTag.md#client-cache-behavior)，其配置解析为 `expire: 0`，包括 `{ expire: 0 }`。
- 调用 [`refresh`](../api-reference/functions/refresh.md) 重新获取当前路由的 RSC Payload。
- 通过 [`cookies()`](../api-reference/functions/cookies.md#understanding-cookie-behavior-in-server-functions) 变更 cookie。设置或删除 cookie 会自动重新渲染当前页面，以便 UI 反映新值。
- 调用 [`redirect`](../api-reference/functions/redirect.md)。响应会导航路由并流式发送目标位置的 RSC Payload。

```ts title="app/posts/actions.ts"
'use server'

import { revalidatePath } from 'next/cache'
import { auth } from '@/lib/auth'
import { db } from '@/lib/db'

export async function createPost(formData: FormData) {
  const session = await auth()
  if (!session?.user) throw new Error('Unauthorized')

  await db.post.create({
    data: {
      title: String(formData.get('title')),
      authorId: session.user.id,
    },
  })

  revalidatePath('/posts')
}
```

数据变更、缓存失效和页面重新渲染都在一次往返中完成。由于 [`redirect`](../api-reference/functions/redirect.md#behavior) 抛出一个控制流异常，它之后的任何代码都不会执行。如果目标位置需要最新数据，请把重新验证调用放在 `redirect` 之前。

使用 stale-while-revalidate 配置调用 [`revalidateTag`](../api-reference/functions/revalidateTag.md) 是例外：它把该 tag 标记为后台刷新，且**不会**在操作响应中包含重新渲染。页面会在之后的某次读取时反映变更。上述动作都不执行的操作只携带其返回值，当前路由不会被重新渲染。

## 安全

服务器操作以针对调用它的页面的 POST 请求运行。在构建时，`'use server'` 指令告诉编译器把客户端打包产物中该函数的实现替换为一个引用（一个 action ID 加一个派发器），该引用会向服务器回发 POST 请求。实现留在服务器上，但任何能发送同样 POST 请求的人都能到达该路由。请把每个操作都视为不可信的入口点。

Next.js 强制执行若干框架级防护：

- **CSRF 检查。** 请求的 `Origin` 会与 `Host`（或 `X-Forwarded-Host`）比较，不匹配的请求会被拒绝。为代理或 CDN 域名配置 [`experimental.serverActions.allowedOrigins`](../api-reference/config/next-config-js/serverActions.md#allowedorigins)。
- **请求体大小限制。** 操作请求默认上限为 1MB。接受更大负载时请配置 [`experimental.serverActions.bodySizeLimit`](../api-reference/config/next-config-js/serverActions.md#bodysizelimit)。
- **加密的 action ID 与死代码消除。** 操作引用在构建时被加密，未使用的服务器函数会从客户端打包产物中剔除，因此它们没有公开端点。请参阅[内置的服务器操作安全特性](./data-security.md#built-in-server-actions-security-features)。
- **闭包变量加密。** 内联操作捕获的变量在发送到客户端之前会被加密。对于多实例和自托管部署，请把 `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` 设置为各实例共享的稳定密钥。请参阅[闭包与加密](./data-security.md#closures-and-encryption)。

框架防护不能替代应用层的检查。在每个操作内部：

- **进行身份验证与授权。** 渲染时的门控（只在已通过身份验证的页面上渲染表单）不是安全边界，因为请求可以绕过 UI 直接发送。
- **校验输入。** 把 `FormData`、查询参数和请求头都视为不可信。
- **约束返回值。** 操作的返回值会被序列化并发送到客户端。请按 UI 渲染所需来组织它们，而不是直接返回原始数据库记录。

关于包含数据访问层、返回值污染处理和速率限制的端到端模式，请参阅[数据安全指南](./data-security.md#mutating-data)。

删除之类的破坏性操作可能需要更强的处理，例如提权会话检查或重新认证，并在这些检查未通过时给出明确的失败。

```ts highlight={6,7,8} title="app/posts/actions.ts"
'use server'

import { auth } from '@/lib/auth'

export async function deletePost(postId: string) {
  const session = await auth()
  if (!session?.user) throw new Error('Unauthorized')
  if (!(await canDelete(session.user, postId))) throw new Error('Forbidden')

  await db.post.delete({ where: { id: postId } })
}
```

如果你已启用实验性的 [`authInterrupts`](../api-reference/config/next-config-js/authInterrupts.md) 标志，则可以改为从 `next/navigation` 抛出 [`unauthorized()`](../api-reference/functions/unauthorized.md) 和 [`forbidden()`](../api-reference/functions/forbidden.md)，这样 Next.js 会自动渲染对应的 `unauthorized.tsx` / `forbidden.tsx` UI 段。

例如，客户端可以合法地告诉服务器要操作*哪个*条目，但它不应提供该行的内容或归属信息。请发送一个引用（通常是一个 ID）加上用户的变更，并使用会话从可信来源重新读取其余部分。模式校验（zod 或类似工具）只检查输入的*形状*。一个格式良好的 `Item` 对象仍然可能指向调用者并不拥有的行。

```ts title="app/items/actions.ts"
'use server'

import { auth } from '@/lib/auth'
import { db } from '@/lib/db'

// Unsafe: no auth, no ownership check. The whole item, including its id, comes
// from the client, so anyone who can POST here can mark any item complete.
export async function completeItemUnsafe(item: Item) {
  await db.item.update({ where: { id: item.id }, data: { completed: true } })
}

// Safe: take only the change, derive identity from the session, look up by ownership.
export async function completeItem(itemId: string) {
  const session = await auth()
  if (!session?.user) return

  const item = await db.item.findFirst({
    where: { id: itemId, ownerId: session.user.id },
  })
  if (!item) return

  await db.item.update({ where: { id: item.id }, data: { completed: true } })
}
```

## 选择缓存更新方式

变更数据之后，按需重新验证会更新服务器缓存、客户端路由，或两者都更新。请根据需要变更的内容来选择：

- [`updateTag`](../api-reference/functions/updateTag.md)：立即让某个 tag 过期。下一次读取（包括随操作响应一起下发的路由重新渲染）会等待新数据。适用于操作需要**读写一致**（read-your-own-writes），让用户立即看到自己的变更。仅限服务器操作。
- [`revalidateTag`](../api-reference/functions/revalidateTag.md)：按诸如 `'max'` 的缓存生命周期配置对某个 tag 做 stale-while-revalidate 刷新。后续读取会拿到旧值，同时后台进行新的获取。该调用**不会**触发立即重新渲染。立即过期的配置见[客户端缓存行为](../api-reference/functions/updateTag.md#client-cache-behavior)。
- [`revalidatePath`](../api-reference/functions/revalidatePath.md)：按 URL 路径失效。适用于只有一条路由受影响、打 tag 过于繁琐的场景。
- [`refresh`](../api-reference/functions/refresh.md)：重新获取当前路由的 RSC Payload，但不使缓存数据失效。适用于视图依赖操作刚刚改动过的缓存外部状态的情况。

当 `updateTag`、`revalidatePath` 或 `refresh` 运行时，Next.js 会在服务端重新渲染当前路由，并在操作响应中包含新渲染的 [RSC Payload](../glossary.md#rsc-payload)，因此页面能在同一次往返中反映变更。带有 stale-while-revalidate 配置的 `revalidateTag` 会有意跳过这种立即重新渲染。

与 [`redirect`](../api-reference/functions/redirect.md) 不同，这些函数都不会抛出异常，因此操作可以调用它们并向调用者返回值。底层模型请参阅[重新验证如何工作](./how-revalidation-works.md)。

## 配置

`next.config.js` 中的 [`experimental.serverActions`](../api-reference/config/next-config-js/serverActions.md) 选项控制框架级行为：

```js title="next.config.js"
/** @type {import('next').NextConfig} */
module.exports = {
  experimental: {
    serverActions: {
      allowedOrigins: ['my-proxy.com', '*.my-proxy.com'],
      bodySizeLimit: '2mb',
    },
  },
}
```

> **Good to know:**
>
> 服务器操作在 Next.js 14 及以后版本中是稳定的，并且默认启用。`experimental.serverActions` 下的配置 API 仍属实验性。

关于闭包加密密钥，请在部署环境中设置 `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY`。部署相关的具体说明请参阅[自托管：服务器函数加密密钥](./self-hosting.md#server-functions-encryption-key)。

## 部署注意事项

每个服务器操作都由其构建产物中的 [action ID](#security) 标识。新的部署通常会生成新的 ID（即使在源码未变的情况下，Next.js 也最多每 14 天轮换一次），因此仍在运行上一个构建的客户端可能调用一个已不存在的 action ID。该错误会表现为 "[Failed to find Server Action](https://nextjs.org/docs/messages/failed-to-find-server-action)"。

为尽量减少中断：

- 当活跃用户很可能正处于变更过程中时，优先使用滚动部署而不是突然切换。
- 在各实例之间保持 `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` 稳定，使操作引用在任何地方都能被解密。
- 在 UI 中把该错误呈现为一条重试路径，而不是硬失败，这样用户刷新一次就能恢复。

## 后续步骤

进一步了解如何创建、保护和配置服务器操作。

- [数据变更](../getting-started/mutating-data.md)：了解如何在 Next.js 中使用服务器函数和服务器操作进行数据变更。
- [表单](./forms.md)：了解如何在 Next.js 中使用 React 服务器操作创建表单。
- [数据安全](./data-security.md)：了解 Next.js 内置的数据安全特性，以及保护应用数据的最佳实践。
- [use server](../api-reference/directives/use-server.md)：了解如何使用 use server 指令在服务器上执行代码。
- [revalidatePath](../api-reference/functions/revalidatePath.md)：revalidatePath 函数的 API 参考。
- [revalidateTag](../api-reference/functions/revalidateTag.md)：revalidateTag 函数的 API 参考。
- [redirect](../api-reference/functions/redirect.md)：redirect 函数的 API 参考。
- [refresh](../api-reference/functions/refresh.md)：refresh 函数的 API 参考。
- [serverActions](../api-reference/config/next-config-js/serverActions.md)：在 Next.js 应用中配置服务器操作的行为。
