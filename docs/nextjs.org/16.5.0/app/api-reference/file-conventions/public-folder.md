---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/public-folder
source_hash: sha256:d69ee7a2c32519e10f73af8efdc7beefae145e1cf40212a2e1bddbc3dbda44c5
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# public 文件夹

Next.js 可以在根目录下名为 `public` 的文件夹中提供图片等静态文件。`public` 内的文件随后可以在代码中以基础 URL（`/`）为起点引用。

例如，访问 `/avatars/me.png` 路径即可查看文件 `public/avatars/me.png`。显示该图片的代码可能如下：

```jsx title="avatar.js"
import Image from 'next/image'

export function Avatar({ id, alt }) {
  return <Image src={`/avatars/${id}.png`} alt={alt} width="64" height="64" />
}

export function AvatarOfMe() {
  return <Avatar id="me" alt="A portrait of me" />
}
```

## 缓存

Next.js 无法安全地缓存 `public` 文件夹中的资源，因为它们可能发生变化。默认应用的缓存头为：

```text
Cache-Control: public, max-age=0
```

## Robots、Favicons 及其他

对于 `robots.txt`、`favicon.ico` 等静态元数据文件，你应当使用 `app` 文件夹内的[特殊元数据文件](./metadata.md)。
