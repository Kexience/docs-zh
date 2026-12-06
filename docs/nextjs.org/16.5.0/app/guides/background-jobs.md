---
source_url: https://nextjs.org/docs/app/guides/background-jobs
source_hash: sha256:3df19fa56af140bed694ab62f231a0c9f3e993c36d7404ae1372f7454927064a
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何运行后台作业和长时间运行的任务

有些工作不应该让用户等待：记录分析数据、发送邮件、处理上传、调用 AI 模型，或与另一个服务同步数据。Next.js 提供了两种在请求之外运行这些工作的方式：

- [`after`](../api-reference/functions/after.md) 在响应发送之后、于同一请求内运行一个回调。
- [Workflow SDK](https://workflow-sdk.dev) 在队列上运行后台作业，重试失败的步骤，并保存进度，使作业即使在崩溃和部署之后也能完成。

本指南说明何时使用哪一种方式，以及如何在 Next.js 应用中设置 Workflow SDK。

关于把工作流进度流式传输到页面的完整应用，请参阅 [Workflow 示例](https://github.com/vercel/next.js/tree/canary/examples/workflow)。

## 选择方案

|                             | `after`                                                                                                      | Workflow SDK                                                           |
| --------------------------- | ------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------- |
| **运行位置**                | 在同一请求内，响应发送之后                                                                                   | 在队列上，位于发起它的请求之外                                          |
| **可运行多长时间**          | 最长可达路由的 [`maxDuration`](../api-reference/file-conventions/route-segment-config/maxDuration.md)     | 几分钟、几天或几个月，被拆分为多个步骤                                   |
| **出错时**                  | 回调失败，工作丢失                                                                                           | 失败的步骤会重试，已完成的步骤不会重复执行                               |
| **崩溃与部署**              | 尚未完成的工作丢失                                                                                           | 作业从最后一个完成的步骤恢复                                             |
| **可见性**                  | 依赖你自己的日志                                                                                             | 每次运行、每个步骤和每次重试都会被记录并可检查                           |
| **适用场景**                | 日志记录、分析以及其他尽力而为的副作用                                                                       | 邮件、支付、数据处理、AI 代理和多步骤流程                                |

一条好的经验法则是：如果丢失该工作会构成 bug，就使用工作流。

## 使用 `after` 执行尽力而为的工作

对于不应拖延响应的小型副作用，使用 [`after`](../api-reference/functions/after.md)：

**TypeScript**

```ts title="app/api/posts/route.ts" 
import { after } from 'next/server'
import { db } from '@/lib/db'
import { logEvent } from '@/lib/analytics'

export async function POST(request: Request) {
  const post = await db.post.create({ data: await request.json() })

  after(async () => {
    await logEvent('post_created', { postId: post.id })
  })

  return Response.json(post)
}
```

**JavaScript**

```js title="app/api/posts/route.js" 
import { after } from 'next/server'
import { db } from '@/lib/db'
import { logEvent } from '@/lib/analytics'

export async function POST(request) {
  const post = await db.post.create({ data: await request.json() })

  after(async () => {
    await logEvent('post_created', { postId: post.id })
  })

  return Response.json(post)
}
```

`after` 是尽力而为的。回调与请求运行在同一进程中，不会被重试，也不会保存到任何地方。以下情况下工作会丢失：

- 回调抛出错误。
- 请求达到其 [`maxDuration`](../api-reference/file-conventions/route-segment-config/maxDuration.md)。
- 服务器或无服务器实例崩溃、被缩容，或被新的部署替换。

## 使用 Workflow SDK 执行持久化的工作

[Workflow SDK](https://workflow-sdk.dev) 是一个用于持久化后台作业的开源库。你像编写普通的异步函数那样编写作业，并用两个指令标记它：

- `'use workflow'` 标记负责协调作业的函数。
- `'use step'` 标记每个工作单元。步骤运行时拥有完整的 Node.js 访问权限，其结果会在完成时保存。

当某个步骤失败时，Workflow SDK 会重试它。当进程停止时，作业会从最后一个完成的步骤恢复，而不是重新开始。

### 步骤 1：安装 Workflow SDK

安装 `workflow` 包：

**pnpm**

```bash
pnpm add workflow
```

**npm**

```bash
npm install workflow
```

**yarn**

```bash
yarn add workflow
```

**bun**

```bash
bun add workflow
```

然后用 `withWorkflow` 包裹你的 Next.js 配置：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'
import { withWorkflow } from 'workflow/next'

const nextConfig: NextConfig = {
  // Your Next.js config
}

export default withWorkflow(nextConfig)
```

**JavaScript**

```js title="next.config.js" 
const { withWorkflow } = require('workflow/next')

/** @type {import('next').NextConfig} */
const nextConfig = {
  // Your Next.js config
}

module.exports = withWorkflow(nextConfig)
```

`withWorkflow` 会编译你的工作流，并在 `/.well-known/workflow/` 下添加运行它们的路由。如果你的应用有[代理](../api-reference/file-conventions/proxy.md)，请把这些路由从其匹配器中排除：

```ts title="proxy.ts"
export const config = {
  matcher: [
    '/((?!_next/static|_next/image|favicon.ico|.well-known/workflow/).*)',
  ],
}
```

> **Good to know:**
>
> `withWorkflow` 在构建时处理 `"use workflow"` 和 `"use step"` 指令，其输出像任何其他路由处理器一样运行。因此你可以在任何能运行 Next.js 的地方部署应用。关于 Workflow SDK 在各平台上把运行记录存放在何处，请参阅[部署](#deploying)。

### 步骤 2：编写工作流

创建一个工作流：注册用户、发送欢迎邮件，并在三天后发送一封跟进邮件：

**TypeScript**

```ts title="workflows/onboarding.ts" 
import { sleep } from 'workflow'
import { db } from '@/lib/db'
import { sendEmail } from '@/lib/email'

export async function onboardUser(email: string) {
  'use workflow'

  const user = await createUser(email)
  await sendWelcomeEmail(user.email)

  // Pauses the workflow without using any compute
  await sleep('3d')

  await sendFollowUpEmail(user.email)

  return { userId: user.id }
}

async function createUser(email: string) {
  'use step'
  // Upsert, so a retry after a lost result reuses the same user
  return db.user.upsert({
    where: { email },
    create: { email },
    update: {},
  })
}

async function sendWelcomeEmail(email: string) {
  'use step'
  // If the email provider fails, this step is retried
  await sendEmail({ to: email, template: 'welcome' })
}

async function sendFollowUpEmail(email: string) {
  'use step'
  await sendEmail({ to: email, template: 'follow-up' })
}
```

**JavaScript**

```js title="workflows/onboarding.js" 
import { sleep } from 'workflow'
import { db } from '@/lib/db'
import { sendEmail } from '@/lib/email'

export async function onboardUser(email) {
  'use workflow'

  const user = await createUser(email)
  await sendWelcomeEmail(user.email)

  // Pauses the workflow without using any compute
  await sleep('3d')

  await sendFollowUpEmail(user.email)

  return { userId: user.id }
}

async function createUser(email) {
  'use step'
  // Upsert, so a retry after a lost result reuses the same user
  return db.user.upsert({
    where: { email },
    create: { email },
    update: {},
  })
}

async function sendWelcomeEmail(email) {
  'use step'
  // If the email provider fails, this step is retried
  await sendEmail({ to: email, template: 'welcome' })
}

async function sendFollowUpEmail(email) {
  'use step'
  await sendEmail({ to: email, template: 'follow-up' })
}
```

> **Good to know:**
>
> - 工作流函数在你应用内部的一个确定性 Node.js VM 中运行，而不是在单独的机器上，并通过重放来恢复状态。请把数据库调用和网络请求之类的副作用放在步骤中。请参阅 [Workflows and steps](https://workflow-sdk.dev/docs/how-it-works/understanding-directives#workflows-and-steps-primer)。
> - 每个步骤都在单次函数调用内运行，因此请把耗时超过平台最大函数时长的拆分为多个步骤。
> - 工作流参数和步骤结果会被保存，因此它们必须是可序列化的。
> - 一个步骤可能运行不止一次，例如在写入数据库之后、结果保存之前失败时。编写步骤时要确保再次运行是安全的。请参阅 [Idempotency](https://workflow-sdk.dev/docs/foundations/idempotency)。
> - 若要阻止步骤重试，请抛出 [`FatalError`](https://workflow-sdk.dev/docs/foundations/errors-and-retries)。

### 步骤 3：启动工作流

从[路由处理器](../api-reference/file-conventions/route.md)或[服务器函数](../getting-started/mutating-data.md)中调用 `start`。它把作业加入队列并立即返回，不等待工作流完成：

**TypeScript**

```ts title="app/api/signup/route.ts" 
import { start } from 'workflow/api'
import { onboardUser } from '@/workflows/onboarding'

export async function POST(request: Request) {
  const { email } = await request.json()
  const run = await start(onboardUser, [email])

  return Response.json({ runId: run.runId })
}
```

```ts title="app/actions.ts" 
'use server'

import { start } from 'workflow/api'
import { onboardUser } from '@/workflows/onboarding'

export async function signUp(formData: FormData) {
  const email = formData.get('email') as string
  await start(onboardUser, [email])
}
```

**JavaScript**

```js title="app/api/signup/route.js" 
import { start } from 'workflow/api'
import { onboardUser } from '@/workflows/onboarding'

export async function POST(request) {
  const { email } = await request.json()
  const run = await start(onboardUser, [email])

  return Response.json({ runId: run.runId })
}
```

```js title="app/actions.js" 
'use server'

import { start } from 'workflow/api'
import { onboardUser } from '@/workflows/onboarding'

export async function signUp(formData) {
  const email = formData.get('email')
  await start(onboardUser, [email])
}
```

### 步骤 4：查看运行状态

使用 `start` 返回的 `runId`，通过 `getRun` 查询运行记录。例如，一个可被页面轮询的路由处理器：

**TypeScript**

```ts title="app/api/runs/[runId]/route.ts" 
import { getRun } from 'workflow/api'

export async function GET(
  request: Request,
  { params }: RouteContext<'/api/runs/[runId]'>
) {
  const { runId } = await params
  const run = getRun(runId)

  if (!(await run.exists)) {
    return Response.json({ error: 'Run not found' }, { status: 404 })
  }

  return Response.json({ status: await run.status })
}
```

**JavaScript**

```js title="app/api/runs/[runId]/route.js" 
import { getRun } from 'workflow/api'

export async function GET(request, { params }) {
  const { runId } = await params
  const run = getRun(runId)

  if (!(await run.exists)) {
    return Response.json({ error: 'Run not found' }, { status: 404 })
  }

  return Response.json({ status: await run.status })
}
```

要在工作流运行期间把进度发送到 UI，请从某个步骤写入该运行的流，并用 `run.getReadable()` 读取。请参阅 [Streaming](https://workflow-sdk.dev/docs/foundations/streaming)。

### 步骤 5：等待事件

工作流可以暂停，直到外部发生了某件事，例如审批或 webhook。用稍后可以重建的 token 创建一个 hook，然后等待它：

**TypeScript**

```ts title="workflows/refund.ts" 
import { createHook } from 'workflow'
import { refundOrder } from '@/lib/payments'

export async function refundRequest(orderId: string) {
  'use workflow'

  const hook = createHook<{ approved: boolean }>({
    token: `refund:${orderId}`,
  })

  // Pauses until the hook is resumed, without using any compute
  const { approved } = await hook

  if (approved) {
    await issueRefund(orderId)
  }
}

async function issueRefund(orderId: string) {
  'use step'
  await refundOrder(orderId)
}
```

**JavaScript**

```js title="workflows/refund.js" 
import { createHook } from 'workflow'
import { refundOrder } from '@/lib/payments'

export async function refundRequest(orderId) {
  'use workflow'

  const hook = createHook({
    token: `refund:${orderId}`,
  })

  // Pauses until the hook is resumed, without using any compute
  const { approved } = await hook

  if (approved) {
    await issueRefund(orderId)
  }
}

async function issueRefund(orderId) {
  'use step'
  await refundOrder(orderId)
}
```

从服务器函数中使用 `resumeHook` 恢复工作流。该 token 用于标识运行记录，但不对调用方进行授权，因此请先验证用户：

**TypeScript**

```ts title="app/actions.ts" 
'use server'

import { resumeHook } from 'workflow/api'
import { verifyAdmin } from '@/lib/auth'

export async function reviewRefund(orderId: string, approved: boolean) {
  await verifyAdmin()
  await resumeHook(`refund:${orderId}`, { approved })
}
```

**JavaScript**

```js title="app/actions.js" 
'use server'

import { resumeHook } from 'workflow/api'
import { verifyAdmin } from '@/lib/auth'

export async function reviewRefund(orderId, approved) {
  await verifyAdmin()
  await resumeHook(`refund:${orderId}`, { approved })
}
```

若要改为接收来自另一个服务的 HTTP 请求，请使用 [webhook](https://workflow-sdk.dev/docs/foundations/hooks#understanding-webhooks)。

## 检查运行记录

Workflow SDK 会记录每次运行、每个步骤、每次重试和每次休眠。在开发期间，运行 `next dev` 并打开本地仪表盘：

```bash title="Terminal"
npx workflow web
```

部署到 Vercel 后，运行记录会出现在项目的仪表盘中。你的托管服务商可能有专门的工作流仪表盘。

## 部署

Workflow SDK 把运行记录和队列中的作业存放在一个名为 World 的可插拔后端中。World 与你的[部署适配器](../getting-started/deploying.md#adapters)是分开的：适配器像部署任何其他路由处理器一样部署工作流路由，而 World 负责存放运行记录，并在有工作入队时调用这些路由。

- **Vercel**：无需配置。工作流在 [Vercel Workflow](https://vercel.com/docs/workflows) 上运行。
- **Node.js 服务器或 Docker 容器**：使用 [Postgres World](https://workflow-sdk.dev/worlds/postgres)。它的 worker 需要一个长时间运行的进程，你可以从 [`instrumentation.ts`](./instrumentation.md) 启动它。它的工作流执行路由默认不进行身份验证，因此在公开应用之前，请[在你的入口或反向代理上限制访问](https://workflow-sdk.dev/worlds/postgres#security)。
- **无服务器平台**：使用队列通过 HTTP 调用你的应用的 World。请参阅 [Worlds](https://workflow-sdk.dev/worlds)。

通过 `WORKFLOW_TARGET_WORLD` 环境变量选择 World。在 Vercel 之外，除非你自行设置，Workflow SDK 会使用本地 World。本地 World 把运行记录保存在服务器的文件系统上，仅用于开发。

## 下一步

本指南涵盖了基础知识。关于完整应用，请参阅 [Workflow 示例](https://github.com/vercel/next.js/tree/canary/examples/workflow)。要了解更多，请参阅 [Workflow SDK 文档](https://workflow-sdk.dev/docs)：

- [Workflows and steps](https://workflow-sdk.dev/docs/foundations/workflows-and-steps)
- [Errors and retries](https://workflow-sdk.dev/docs/foundations/errors-and-retries)
- [Hooks and webhooks](https://workflow-sdk.dev/docs/foundations/hooks)
- [Idempotency](https://workflow-sdk.dev/docs/foundations/idempotency)
- [`withWorkflow` 选项](https://workflow-sdk.dev/docs/api-reference/workflow-next/with-workflow)，包括 `basePath` 和路由前缀

## 下一步

进一步了解本指南中用到的 API。

- [after](../api-reference/functions/after.md)：after 函数的 API 参考。
- [maxDuration](../api-reference/file-conventions/route-segment-config/maxDuration.md)：maxDuration 路由段配置项的 API 参考。
- [自托管](./self-hosting.md)：了解如何在 Node.js 服务器、Docker 镜像或静态 HTML 文件（静态导出）上自托管 Next.js 应用。
