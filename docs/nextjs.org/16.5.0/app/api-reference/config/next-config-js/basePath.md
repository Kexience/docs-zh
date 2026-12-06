---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/basePath
source_hash: sha256:f6e55c535b9cc0945f638920623501e80d5076b6901e7fa9e2506cced111be4b
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# basePath

要把 Next.js 应用部署到域名的子路径下，你可以使用 `basePath` 配置项。

`basePath` 允许你为应用设置路径前缀。例如，要使用 `/docs` 而不是 `''`（空字符串，默认值），请打开 `next.config.js` 并添加 `basePath` 配置：

```js title="next.config.js"
module.exports = {
  basePath: '/docs',
}
```

> **Good to know:**
>
> 该值必须在构建时设置，且不重新构建就无法更改，因为它被内联到客户端包中。

### 链接

使用 `next/link` 和 `next/router` 链接到其他页面时，`basePath` 会自动应用。

例如，当 `basePath` 设为 `/docs` 时，使用 `/about` 会自动变成 `/docs/about`。

```js
export default function HomePage() {
  return (
    <>
      <Link href="/about">About Page</Link>
    </>
  )
}
```

输出的 HTML：

```html
<a href="/docs/about">About Page</a>
```

这确保你在更改 `basePath` 值时无需改动应用中的所有链接。

### 图片

使用 [`next/image`](../../components/image.md) 组件时，你需要在 `src` 前面加上 `basePath`。

例如，当 `basePath` 设为 `/docs` 时，使用 `/docs/me.png` 才能正确提供你的图片。

```jsx
import Image from 'next/image'

function Home() {
  return (
    <>
      <h1>My Homepage</h1>
      <Image
        src="/docs/me.png"
        alt="Picture of the author"
        width={500}
        height={500}
      />
      <p>Welcome to my homepage!</p>
    </>
  )
}

export default Home
```
