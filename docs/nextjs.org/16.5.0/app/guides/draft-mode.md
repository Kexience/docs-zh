---
source_url: https://nextjs.org/docs/app/guides/draft-mode
source_hash: sha256:59c3bf259a9bdeee8746c1b7974051112a82104de0d35adb94d0d2a2ffeb12a1
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何在 Next.js 中使用 Draft Mode 预览内容

**Draft Mode** 让编辑者无需等待重新验证，就能看到草稿或进行中的内容在站点上的渲染效果。编辑者处于 Draft Mode 时，缓存或预渲染的内容会被绕过，直接从上游数据源获取。其他访客仍然看到页面缓存或预渲染的版本。

如果你的 CMS 从同一 URL 提供草稿和已发布内容，你的数据获取代码无需改动。否则，参见[当你的 CMS 使用单独的草稿端点](#when-your-cms-uses-a-separate-draft-endpoint)。

## Draft Mode 的作用

当某个请求启用了 Draft Mode：

- `fetch()` 调用会跳过 Next.js 的 fetch 缓存，直接访问网络。
- [`'use cache'`](../api-reference/directives/use-cache.md)内部的组件和函数会在每次请求时重新执行，其结果不会保存到缓存。
- [`unstable_cache`](../api-reference/functions/unstable_cache.md)的读取和写入同样被绕过。
- 该页面会被排除在 ISR 响应缓存之外，并以 `Cache-Control: private, no-cache, no-store, max-age=0, must-revalidate` 提供服务。

无论页面是静态生成、从缓存提供，还是通过 ISR 重新验证，这一效果都会生效。

## 本指南涵盖的内容

本指南假设：

- 你的无头 CMS 支持可配置的预览 URL（大多数都支持）。
- 编辑者点击 “Preview” 时，CMS 会在新标签页中打开类似 `/api/draft?secret=XXX&slug=/posts/foo` 的 URL。secret 是共享令牌；slug 是要预览的路径。
- 你的 Next.js 应用校验该 secret，启用 Draft Mode，然后重定向到 slug。

基于这一约定，本指南的其余部分将依次介绍：

1. 创建一个通过设置 cookie 启用 Draft Mode 的路由处理器。
2. 使用来自 CMS 的共享 secret 和 slug 保护该处理器。
3. 渲染读取最新草稿的页面。
4. 显示带退出表单的预览横幅。

然后，根据你的设置：

- [配合 Cache Components 使用 Draft Mode](#draft-mode-with-cache-components)，以便从 `'use cache'` 边界暴露预览状态。
- [当你的 CMS 使用单独的草稿端点](#when-your-cms-uses-a-separate-draft-endpoint)，以便根据 `isEnabled` 分支切换 fetch URL。

> **Good to know:**
>
> `GET` 本应是安全的只读方法。会影响后续请求的操作，例如通过 cookie 启用 Draft Mode，应使用 `POST`。这里入口处理器使用 `GET`，是因为我们假设这是 CMS 预览集成：CMS 会在新的浏览器标签页中打开该 URL，而这是 `GET` 请求。第 4 步中的退出流程使用 `POST`（通过[服务器操作](../getting-started/mutating-data.md)或 `POST` 路由处理器）。

## 第 1 步：创建路由处理器

创建一个设置 Draft Mode cookie 的[路由处理器](../api-reference/file-conventions/route.md)。文件名可以任意，例如 `app/api/draft/route.ts`。

**TypeScript**

```ts title="app/api/draft/route.ts" 
import { draftMode } from 'next/headers'

export async function GET(request: Request) {
  const draft = await draftMode()
  draft.enable()
  return new Response('Draft mode is enabled')
}
```

**JavaScript**

```js title="app/api/draft/route.js" 
import { draftMode } from 'next/headers'

export async function GET(request) {
  const draft = await draftMode()
  draft.enable()
  return new Response('Draft mode is enabled')
}
```

`draft.enable()` 会设置一个名为 `__prerender_bypass` 的 cookie。后续携带该 cookie 的请求会跳过上面列出的所有缓存层。

你可以访问 `/api/draft` 并查看浏览器的开发者工具来手动测试这一点。注意响应头中的 `Set-Cookie`。

按目前的写法，该处理器是公开的：任何访问 `/api/draft` 的人都能为自己启用 Draft Mode。第 2 步用共享 secret 修补这一点，使只有你的 CMS 才能调用它。

## 第 2 步：从无头 CMS 访问路由处理器

> 这些步骤假设你使用的无头 CMS 支持设置**自定义草稿 URL**。如果不支持，你仍然可以用这种方法保护草稿 URL，但需要手动构造并访问草稿 URL。具体步骤因你所用的无头 CMS 而异。

要从无头 CMS 安全地访问路由处理器：

1. 使用你选择的令牌生成器创建一个**密钥令牌字符串**。该 secret 只有你的 Next.js 应用和无头 CMS 知道。
2. 如果你的无头 CMS 支持设置自定义草稿 URL，请指定一个草稿 URL（这里假设你的路由处理器位于 `app/api/draft/route.ts`）。例如：

```bash title="Terminal"
https://<your-site>/api/draft?secret=<token>&slug=<path>
```

> - `<your-site>` 应为你的部署域名。
> - `<token>` 应替换为你生成的密钥令牌。
> - `<path>` 应为你想要查看的页面路径。如果你想查看 `/posts/one`，则应使用 `&slug=/posts/one`。
>
> 你的无头 CMS 可能允许在草稿 URL 中包含变量，从而根据 CMS 的数据动态设置 `<path>`，例如：`&slug=/posts/{entry.fields.slug}`

3. 在路由处理器中，检查 secret 是否匹配以及 `slug` 参数是否存在（否则请求应当失败），调用 `draft.enable()` 设置 cookie，然后把浏览器重定向到 `slug` 指定的路径：

**TypeScript**

```ts title="app/api/draft/route.ts" 
import { draftMode } from 'next/headers'
import { redirect } from 'next/navigation'

export async function GET(request: Request) {
  const { searchParams } = new URL(request.url)
  const secret = searchParams.get('secret')
  const slug = searchParams.get('slug')

  // This secret should only be known to this Route Handler and the CMS
  if (secret !== 'MY_SECRET_TOKEN' || !slug) {
    return new Response('Invalid token', { status: 401 })
  }

  // Verify the slug exists in the CMS before enabling Draft Mode
  const post = await getPostBySlug(slug)
  if (!post) {
    return new Response('Invalid slug', { status: 401 })
  }

  const draft = await draftMode()
  draft.enable()

  // Redirect to the path from the fetched post, not from searchParams,
  // to avoid open redirect vulnerabilities
  redirect(post.slug)
}
```

**JavaScript**

```js title="app/api/draft/route.js" 
import { draftMode } from 'next/headers'
import { redirect } from 'next/navigation'

export async function GET(request) {
  const { searchParams } = new URL(request.url)
  const secret = searchParams.get('secret')
  const slug = searchParams.get('slug')

  if (secret !== 'MY_SECRET_TOKEN' || !slug) {
    return new Response('Invalid token', { status: 401 })
  }

  const post = await getPostBySlug(slug)
  if (!post) {
    return new Response('Invalid slug', { status: 401 })
  }

  const draft = await draftMode()
  draft.enable()

  redirect(post.slug)
}
```

如果成功，浏览器会被重定向到目标路径，并已设置 Draft Mode cookie。

## 第 3 步：预览草稿内容

由于 Draft Mode 会自动绕过缓存，你的页面无需知道 Draft Mode 是否开启，就能获取最新内容。按平常的方式获取即可：

**TypeScript**

```tsx title="app/posts/[slug]/page.tsx" 
async function getPost(slug: string) {
  const res = await fetch(`https://cms.example.com/posts/${slug}`)
  return res.json()
}

export default async function Page({ params }: PageProps<'/posts/[slug]'>) {
  const { slug } = await params
  const post = await getPost(slug)

  return (
    <main>
      <h1>{post.title}</h1>
      <article>{post.content}</article>
    </main>
  )
}
```

**JavaScript**

```jsx title="app/posts/[slug]/page.js" 
async function getPost(slug) {
  const res = await fetch(`https://cms.example.com/posts/${slug}`)
  return res.json()
}

export default async function Page({ params }) {
  const { slug } = await params
  const post = await getPost(slug)

  return (
    <main>
      <h1>{post.title}</h1>
      <article>{post.content}</article>
    </main>
  )
}
```

存在 Draft Mode cookie 时，上面的 `fetch` 会跳过 Next.js 的 fetch 缓存，向你的 CMS 请求当前的草稿。不存在时，同样的请求可以照常从缓存提供。

如果你的 CMS 使用不同的 URL 提供草稿，而不是从同一端点提供，参见[当你的 CMS 使用单独的草稿端点](#when-your-cms-uses-a-separate-draft-endpoint)。

## 第 4 步：显示预览指示器

`isEnabled` 最有用的地方是作为给编辑者的信号：一个确认他们正在查看草稿内容的横幅，以及一个退出方式。在根布局中渲染指示器，使其出现在每个预览页面上。

**TypeScript**

```tsx title="app/preview-banner.tsx" 
import { draftMode } from 'next/headers'
import { redirect } from 'next/navigation'

async function exitPreview() {
  'use server'
  const draft = await draftMode()
  draft.disable()
  redirect('/')
}

export async function PreviewBanner() {
  const { isEnabled } = await draftMode()
  if (!isEnabled) return null

  return (
    <aside role="status">
      Preview mode is on.{' '}
      <form action={exitPreview}>
        <button type="submit">Exit preview</button>
      </form>
    </aside>
  )
}
```

**JavaScript**

```jsx title="app/preview-banner.js" 
import { draftMode } from 'next/headers'
import { redirect } from 'next/navigation'

async function exitPreview() {
  'use server'
  const draft = await draftMode()
  draft.disable()
  redirect('/')
}

export async function PreviewBanner() {
  const { isEnabled } = await draftMode()
  if (!isEnabled) return null

  return (
    <aside role="status">
      Preview mode is on.{' '}
      <form action={exitPreview}>
        <button type="submit">Exit preview</button>
      </form>
    </aside>
  )
}
```

退出 Draft Mode 也可以用 `GET` 路由处理器实现，但 `POST` 在语义上更正确，例如通过[服务器操作](../getting-started/mutating-data.md)提交表单，或提交到 `POST` 路由处理器。

如果你确实使用 `GET` 路由处理器，请从 `<form method="GET">` 触发它，而不是从 [`<Link>`](../api-reference/components/link.md)。Next.js 默认会预取 `<Link>` 组件，这会在编辑者点击之前就清除 cookie。表单无论使用哪种方法都不会被预取。

## 配合 Cache Components 使用 Draft Mode

你可以在 [`'use cache'`](../api-reference/directives/use-cache.md)作用域内读取 `isEnabled`，从而从缓存组件渲染预览指示器。缓存绕过仍然生效，因此该组件会在每次草稿请求时用最新数据重新执行。

**TypeScript**

```tsx title="app/posts/[slug]/page.tsx" 
import { draftMode } from 'next/headers'

async function Post({ slug }: { slug: string }) {
  'use cache'

  const post = await fetch(`https://cms.example.com/posts/${slug}`).then((r) =>
    r.json()
  )
  const { isEnabled } = await draftMode()

  return (
    <article>
      {isEnabled && <p role="status">Draft preview</p>}
      <h1>{post.title}</h1>
      <div>{post.content}</div>
    </article>
  )
}
```

**JavaScript**

```jsx title="app/posts/[slug]/page.js" 
import { draftMode } from 'next/headers'

async function Post({ slug }) {
  'use cache'

  const post = await fetch(`https://cms.example.com/posts/${slug}`).then((r) =>
    r.json()
  )
  const { isEnabled } = await draftMode()

  return (
    <article>
      {isEnabled && <p role="status">Draft preview</p>}
      <h1>{post.title}</h1>
      <div>{post.content}</div>
    </article>
  )
}
```

> **Good to know:**
>
> `draftMode().enable()` 和 `draftMode().disable()` 不能在缓存指令作用域内调用；请改为从[路由处理器](../api-reference/file-conventions/route.md)或[服务器操作](../getting-started/mutating-data.md)切换 Draft Mode。

## 当你的 CMS 使用单独的草稿端点

如果你的 CMS 在其他 URL 暴露草稿内容，或需要不同的凭证，请根据 `isEnabled` 分支处理 fetch：

**TypeScript**

```tsx title="app/posts/[slug]/page.tsx" 
import { draftMode } from 'next/headers'

async function getPost(slug: string) {
  const { isEnabled } = await draftMode()
  const baseUrl = isEnabled
    ? 'https://cms.example.com/preview'
    : 'https://cms.example.com/published'

  const res = await fetch(`${baseUrl}/posts/${slug}`)
  return res.json()
}
```

**JavaScript**

```jsx title="app/posts/[slug]/page.js" 
import { draftMode } from 'next/headers'

async function getPost(slug) {
  const { isEnabled } = await draftMode()
  const baseUrl = isEnabled
    ? 'https://cms.example.com/preview'
    : 'https://cms.example.com/published'

  const res = await fetch(`${baseUrl}/posts/${slug}`)
  return res.json()
}
```

缓存绕过对两个分支仍然生效；这个分支只决定从哪里读取。

## 下一步

查看 API 参考，了解有关如何使用 Draft Mode 的更多信息。

- [draftMode](../api-reference/functions/draft-mode.md)：draftMode 函数的 API 参考。
