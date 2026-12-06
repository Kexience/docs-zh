---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/rewrites
source_hash: sha256:f911d896481e4bdd4308f3303ccd0a4689000da0f00439d05c05fac0fec481d9
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# rewrites

重写允许你将传入的请求路径映射到另一个目标路径。

重写相当于一个 URL 代理，会掩藏目标路径，让用户看起来仍停留在站点上的原位置。相比之下，[重定向](./redirects.md)会重新路由到新页面并显示 URL 变化。

要使用重写，你可以在 `next.config.js` 中使用 `rewrites` 键：

```js title="next.config.js"
module.exports = {
  rewrites() {
    return [
      {
        source: '/about',
        destination: '/',
      },
    ]
  },
}
```

重写会应用于客户端路由。在上面的示例中，导航到 `<Link href="/about">` 会以 `/` 的内容提供服务，同时保持 URL 为 `/about`。

`rewrites` 可以定义为同步或异步函数。它应返回（或 resolve 为）一个数组，或由数组组成的对象（见下文），其中包含具有 `source` 和 `destination` 属性的对象：

- `source`：`String` —— 传入的请求路径模式。
- `destination`：`String` 是你想要路由到的路径。
- `basePath`：`false` 或 `undefined` —— 如果为 false，匹配时不包含 basePath，仅可用于外部重写。
- `locale`：`false` 或 `undefined` —— 是否在匹配时不包含区域设置。
- `has` 是由 [has 对象](#header-cookie-and-query-matching)组成的数组，包含 `type`、`key` 和 `value` 属性。
- `missing` 是由 [missing 对象](#header-cookie-and-query-matching)组成的数组，包含 `type`、`key` 和 `value` 属性。

当 `rewrites` 函数返回数组时，重写在检查文件系统（页面和 `/public` 文件）之后、动态路由之前应用。当 `rewrites` 函数返回具有特定结构的由数组组成的对象时，从 Next.js `v10.1` 起可以改变这一行为并进行更精细的控制：

```js title="next.config.js"
module.exports = {
  rewrites() {
    return {
      beforeFiles: [
        // These rewrites are checked after headers/redirects
        // and before all files including _next/static and public files which
        // allows overriding page files
        {
          source: '/some-page',
          destination: '/somewhere-else',
          has: [{ type: 'query', key: 'overrideMe' }],
        },
      ],
      afterFiles: [
        // These rewrites are checked after pages/public files
        // are checked but before dynamic routes
        {
          source: '/non-existent',
          destination: '/somewhere-else',
        },
      ],
      fallback: [
        // These rewrites are checked after both pages/public files
        // and dynamic routes are checked
        {
          source: '/:path*',
          destination: `https://my-old-site.com/:path*`,
        },
      ],
    }
  },
}
```

> **Good to know:**
>
> `beforeFiles` 中的重写在匹配到 source 后不会立即检查文件系统/动态路由，而是继续检查，直到所有 `beforeFiles` 都被检查完。

Next.js 检查路由的顺序如下：

1. 检查/应用 [headers](./headers.md)
2. 检查/应用 [redirects](./redirects.md)
3. [proxy](../../file-conventions/proxy.md)
4. `beforeFiles` 重写：对每个条目，如果 `source`、`has` 和 `missing` 匹配该请求，就将其重写为 `destination`。
5. 检查/提供[公共目录](../../file-conventions/public-folder.md)中的静态文件、`_next/static` 文件以及非动态页面
6. 按顺序尝试 `afterFiles` 重写。如果 `source`、`has` 和 `missing` 匹配该请求，就将其重写为 `destination`；第一个解析为静态文件、页面或动态路由的重写会以该结果提供服务。
7. 将动态路由（例如 `app/blog/[slug]/page.tsx`）与当前路径进行匹配
8. 检查/应用 `fallback` 重写，这些重写在渲染 404 页面之前、动态路由/所有静态资源检查完毕之后应用。如果你在 `getStaticPaths` 中使用 [fallback: true/'blocking'](https://nextjs.org/docs/pages/api-reference/functions/get-static-paths#fallback-true)，这些动态路由会优先于 `next.config.js` 中定义的 fallback `rewrites`。

## 重写参数

在重写中使用参数时，如果 `destination` 中没有使用任何参数，这些参数默认会通过查询字符串传递。

```js title="next.config.js"
module.exports = {
  rewrites() {
    return [
      {
        source: '/old-about/:path*',
        destination: '/about', // The :path parameter isn't used here so will be automatically passed in the query
      },
    ]
  },
}
```

如果 `destination` 中使用了某个参数，则不会自动通过查询字符串传递任何参数。

```js title="next.config.js"
module.exports = {
  rewrites() {
    return [
      {
        source: '/docs/:path*',
        destination: '/:path*', // The :path parameter is used here so will not be automatically passed in the query
      },
    ]
  },
}
```

如果 `destination` 中已经使用了某个参数，你仍可以在 `destination` 中指定查询字符串来手动传递参数。

```js title="next.config.js"
module.exports = {
  rewrites() {
    return [
      {
        source: '/:first/:second',
        destination: '/:first?second=:second',
        // Since the :first parameter is used in the destination the :second parameter
        // will not automatically be added in the query although we can manually add it
        // as shown above
      },
    ]
  },
}
```

> **Good to know:**
>
> 来自[自动静态优化](https://nextjs.org/docs/pages/building-your-application/rendering/automatic-static-optimization)或[预渲染](https://nextjs.org/docs/pages/building-your-application/data-fetching/get-static-props)的静态页面，其重写参数会在水合后由客户端解析并提供到查询字符串中。

## 路径匹配

重写在 `beforeFiles`、`afterFiles` 和 `fallback` 中对 `source` 路径的匹配不区分大小写，且 `next.config.js` 没有可用于改为区分大小写的稳定选项。例如，source 为 `/blog/:slug` 的重写也会匹配 `/Blog/first-post` 和 `/BLOG/first-post`。

要只匹配一种确切拼写，请在 [Proxy](../../file-conventions/proxy.md) 中检查 `request.nextUrl.pathname`，并在那里调用 `NextResponse.rewrite()`。

允许路径匹配，例如 `/blog/:slug` 会匹配 `/blog/first-post`（不支持嵌套路径）：

```js title="next.config.js"
module.exports = {
  rewrites() {
    return [
      {
        source: '/blog/:slug',
        destination: '/news/:slug', // Matched parameters can be used in the destination
      },
    ]
  },
}
```

模式 `/blog/:slug` 匹配 `/blog/first-post` 和 `/blog/post-1`，但不匹配 `/blog/a/b`（不支持嵌套路径）。模式锚定在开头：`/blog/:slug` 不会匹配 `/archive/blog/first-post`。

你可以在参数上使用修饰符：`*`（零个或多个）、`+`（一个或多个）、`?`（零个或一个）。例如，`/blog/:slug*` 匹配 `/blog`、`/blog/a` 和 `/blog/a/b/c`。

更多细节请参阅 [path-to-regexp](https://github.com/pillarjs/path-to-regexp) 文档。

### 通配符路径匹配

要匹配通配符路径，可以在参数后使用 `*`，例如 `/blog/:slug*` 将匹配 `/blog/a/b/c/d/hello-world`：

```js title="next.config.js"
module.exports = {
  rewrites() {
    return [
      {
        source: '/blog/:slug*',
        destination: '/news/:slug*', // Matched parameters can be used in the destination
      },
    ]
  },
}
```

### 正则路径匹配

要匹配正则路径，可以将正则表达式包在参数后的圆括号中，例如 `/blog/:slug(\\d{1,})` 会匹配 `/blog/123`，但不匹配 `/blog/abc`：

```js title="next.config.js"
module.exports = {
  rewrites() {
    return [
      {
        source: '/old-blog/:post(\\d{1,})',
        destination: '/blog/:post', // Matched parameters can be used in the destination
      },
    ]
  },
}
```

以下字符 `(`、`)`、`{`、`}`、`[`、`]`、`|`、``、`^`、`.`、`:`、`*`、`+`、`-`、`?`、`$` 用于正则路径匹配，因此当它们在 `source` 中作为非特殊值使用时，必须在前面加上 `\` 进行转义：

```js title="next.config.js"
module.exports = {
  rewrites() {
    return [
      {
        // this will match `/english(default)/something` being requested
        source: '/english\\(default\\)/:slug',
        destination: '/en-us/:slug',
      },
    ]
  },
}
```

## 请求头、Cookie 与查询匹配

如果还要在请求头、Cookie 或查询值与 `has` 字段匹配、或与 `missing` 字段不匹配时才应用重写，可以使用这两个字段。`source` 和所有 `has` 项都必须匹配，并且所有 `missing` 项都必须不匹配，重写才会生效。

`has` 和 `missing` 项可以包含以下字段：

- `type`：`String` —— 必须是 `header`、`cookie`、`host` 或 `query`。
- `key`：`String` —— 所选类型中用于匹配的键。
- `value`：`String` 或 `undefined` —— 要检查的值，如果为 undefined 则任意值都会匹配。可以使用类正则字符串来捕获值的特定部分，例如，如果对 `first-second` 使用值 `first-(?<paramName>.*)`，那么在 `destination` 中就可以用 `:paramName` 引用 `second`。

```js title="next.config.js"
module.exports = {
  rewrites() {
    return [
      // if the header `x-rewrite-me` is present,
      // this rewrite will be applied
      {
        source: '/:path*',
        has: [
          {
            type: 'header',
            key: 'x-rewrite-me',
          },
        ],
        destination: '/another-page',
      },
      // if the header `x-rewrite-me` is not present,
      // this rewrite will be applied
      {
        source: '/:path*',
        missing: [
          {
            type: 'header',
            key: 'x-rewrite-me',
          },
        ],
        destination: '/another-page',
      },
      // if the source, query, and cookie are matched,
      // this rewrite will be applied
      {
        source: '/specific/:path*',
        has: [
          {
            type: 'query',
            key: 'page',
            // the page value will not be available in the
            // destination since value is provided and doesn't
            // use a named capture group e.g. (?<page>home)
            value: 'home',
          },
          {
            type: 'cookie',
            key: 'authorized',
            value: 'true',
          },
        ],
        destination: '/:path*/home',
      },
      // if the header `x-authorized` is present and
      // contains a matching value, this rewrite will be applied
      {
        source: '/:path*',
        has: [
          {
            type: 'header',
            key: 'x-authorized',
            value: '(?<authorized>yes|true)',
          },
        ],
        destination: '/home?authorized=:authorized',
      },
      // if the host is `example.com`,
      // this rewrite will be applied
      {
        source: '/:path*',
        has: [
          {
            type: 'host',
            value: 'example.com',
          },
        ],
        destination: '/another-page',
      },
    ]
  },
}
```

## 重写到外部 URL

**示例**

- [使用多个 Zone](https://github.com/vercel/next.js/tree/canary/examples/with-zones)

重写允许你将请求重写到外部 URL。这在渐进式采用 Next.js 时特别有用。下面是一个示例重写，将主应用的 `/blog` 路由重定向到外部站点。

```js title="next.config.js"
module.exports = {
  rewrites() {
    return [
      {
        source: '/blog',
        destination: 'https://example.com/blog',
      },
      {
        source: '/blog/:slug',
        destination: 'https://example.com/blog/:slug', // Matched parameters can be used in the destination
      },
    ]
  },
}
```

如果你使用 `trailingSlash: true`，还需要在 `source` 参数中插入结尾斜杠。如果目标服务器也期望结尾斜杠，同样应在 `destination` 参数中包含它。

```js title="next.config.js"
module.exports = {
  trailingSlash: true,
  rewrites() {
    return [
      {
        source: '/blog/',
        destination: 'https://example.com/blog/',
      },
      {
        source: '/blog/:path*/',
        destination: 'https://example.com/blog/:path*/',
      },
    ]
  },
}
```

### 渐进式采用 Next.js

你还可以让 Next.js 在检查完所有 Next.js 路由后，回退为代理到现有网站。

这样在将更多页面迁移到 Next.js 时，就不必更改重写配置。

```js title="next.config.js"
module.exports = {
  rewrites() {
    return {
      fallback: [
        {
          source: '/:path*',
          destination: `https://custom-routes-proxying-endpoint.vercel.app/:path*`,
        },
      ],
    }
  },
}
```

### 支持 basePath 的重写

在重写中使用 [`basePath` 支持](./basePath.md)时，除非为重写添加 `basePath: false`，否则每个 `source` 和 `destination` 都会自动加上 `basePath` 前缀：

```js title="next.config.js"
module.exports = {
  basePath: '/docs',

  rewrites() {
    return [
      {
        source: '/with-basePath', // automatically becomes /docs/with-basePath
        destination: '/another', // automatically becomes /docs/another
      },
      {
        // does not add /docs to /without-basePath since basePath: false is set
        // Note: this cannot be used for internal rewrites e.g. `destination: '/another'`
        source: '/without-basePath',
        destination: 'https://example.com',
        basePath: false,
      },
    ]
  },
}
```

## 版本历史

| 版本      | 变更             |
| --------- | ---------------- |
| `v13.3.0` | 新增 `missing`。 |
| `v10.2.0` | 新增 `has`。     |
| `v9.5.0`  | 新增 Headers。   |
