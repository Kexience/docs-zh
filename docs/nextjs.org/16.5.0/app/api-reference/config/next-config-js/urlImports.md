---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/urlImports
source_hash: sha256:fc4e7f24d5a41654229b7eb0d65f4ed1c2d92bffbe3763c0f93b47d7d1b1c9b3
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# urlImports

> 此功能目前处于实验阶段，可能发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上反馈意见。

URL 导入是一项实验性功能，允许你直接从外部服务器（而不是本地磁盘）导入模块。

> **Warning:**
>
> 只使用你信任、可下载并在你的机器上执行的域名。在该功能被标记为稳定之前，请谨慎行事。

要选择启用，请在 `next.config.js` 中添加允许的 URL 前缀：

```js title="next.config.js"
module.exports = {
  experimental: {
    urlImports: ['https://example.com/assets/', 'https://cdn.skypack.dev'],
  },
}
```

之后，你就可以直接从 URL 导入模块：

```js
import { a, b, c } from 'https://example.com/assets/some/module.js'
```

URL 导入可以在普通包导入可用的任何地方使用。

## 安全模型

该功能在设计时以**安全为首要优先级**。首先，我们添加了一个实验性标志，强制你显式允许接受 URL 导入的域名。我们正在进一步改进，通过[边缘运行时](../../edge.md)将 URL 导入的执行限制在浏览器沙箱中。

## 锁文件

使用 URL 导入时，Next.js 会创建一个 `next.lock` 目录，其中包含锁文件和已获取的资源。
该目录**必须提交到 Git**，不能被 `.gitignore` 忽略。

- 运行 `next dev` 时，Next.js 会下载所有新发现的 URL 导入并添加到你的锁文件中。
- 运行 `next build` 时，Next.js 仅使用锁文件为生产环境构建应用。

通常不需要任何网络请求，任何过期的锁文件都会导致构建失败。
一个例外是响应 `Cache-Control: no-cache` 的资源。
这些资源会在锁文件中有一条 `no-cache` 记录，并在每次构建时始终从网络获取。

## 示例

### Skypack

```js
import confetti from 'https://cdn.skypack.dev/canvas-confetti'
import { useEffect } from 'react'

export default () => {
  useEffect(() => {
    confetti()
  })
  return <p>Hello</p>
}
```

### 静态图片导入

```js
import Image from 'next/image'
import logo from 'https://example.com/assets/logo.png'

export default () => (
  <div>
    <Image src={logo} placeholder="blur" />
  </div>
)
```

### CSS 中的 URL

```css
.className {
  background: url('https://example.com/assets/hero.jpg');
}
```

### 资源导入

```js
const logo = new URL('https://example.com/assets/file.txt', import.meta.url)

console.log(logo.pathname)

// prints "/_next/static/media/file.a9727b5d.txt"
```
