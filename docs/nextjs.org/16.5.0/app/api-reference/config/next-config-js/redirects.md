---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/redirects
source_hash: sha256:64a3bf0f235d694591727dadb82d812f4e99618f6fc3700e287c6ddbcfef6476
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# redirects

重定向允许你将传入的请求路径重定向到另一个目标路径。

要使用重定向，你可以在 `next.config.js` 中使用 `redirects` 键：

```js title="next.config.js"
module.exports = {
  redirects() {
    return [
      {
        source: '/about',
        destination: '/',
        permanent: true,
      },
    ]
  },
}
```

`redirects` 可以定义为同步或异步函数。它应返回（或 resolve 为）一个对象数组，每个对象包含 `source`、`destination` 和 `permanent` 属性：

- `source` 是用于匹配传入请求的[路径模式](#path-matching)。
- `destination` 是你想要路由到的路径。
- `permanent` 取 `true` 或 `false` —— 如果为 `true`，将使用 308 状态码，指示客户端/搜索引擎永久缓存该重定向；如果为 `false`，将使用 307 状态码，该状态码是临时的且不会被缓存。

> **为什么 Next.js 使用 307 和 308？** 传统上，302 用于临时重定向，301 用于永久重定向，但许多浏览器会把重定向的请求方法改为 `GET`，而不顾原始方法。例如，如果浏览器向 `POST /v1/users` 发起请求，返回状态码 `302` 且 location 为 `/v2/users`，那么后续请求可能是 `GET /v2/users` 而不是预期的 `POST /v2/users`。Next.js 使用 307 临时重定向和 308 永久重定向状态码，以明确保留所使用的请求方法。

- `basePath`：`false` 或 `undefined` —— 如果为 false，匹配时不包含 `basePath`，仅可用于外部重定向。
- `locale`：`false` 或 `undefined` —— 是否在匹配时不包含区域设置。
- `has` 是由 [has 对象](#header-cookie-and-query-matching)组成的数组，包含 `type`、`key` 和 `value` 属性。
- `missing` 是由 [missing 对象](#header-cookie-and-query-matching)组成的数组，包含 `type`、`key` 和 `value` 属性。

重定向会在文件系统（包括页面和 `/public` 文件）之前检查。

使用 Pages Router 时，重定向不会应用于客户端路由（`Link`、`router.push`），除非 [Proxy](../../file-conventions/proxy.md) 存在且匹配该路径。

应用重定向时，请求中提供的所有查询值都会传递到重定向目标。例如，请看以下重定向配置：

```js
{
  source: '/old-blog/:path*',
  destination: '/blog/:path*',
  permanent: false
}
```

> **Good to know:**
>
> 请记住在 `source` 和 `destination` 路径的路径参数中，冒号 `:` 前要包含正斜杠 `/`，否则该路径会被当作字面字符串处理，可能造成无限重定向。

当请求 `/old-blog/post-1?hello=world` 时，客户端将被重定向到 `/blog/post-1?hello=world`。

## 路径匹配

重定向对 `source` 路径的匹配不区分大小写，且 `next.config.js` 没有可用于改为区分大小写的稳定选项。例如，从 `/About` 到 `/about` 的重定向也会匹配 `/about`，导致目标重定向到自身。[Rewrites](./rewrites.md#path-matching) 和 [headers](./headers.md#path-matching) 以同样的方式匹配它们的 `source`。

要只匹配一种确切拼写，例如仅改变字母大小写的重定向，请用 [Proxy 中的重定向](../../../guides/redirecting.md#nextresponseredirect-in-proxy)替换 `next.config.js` 规则。在重定向前检查 `request.nextUrl.pathname === '/About'`，这样小写路径会继续进入该页面。

允许路径匹配，例如 `/old-blog/:slug` 会匹配 `/old-blog/first-post`（不支持嵌套路径）：

```js title="next.config.js"
module.exports = {
  redirects() {
    return [
      {
        source: '/old-blog/:slug',
        destination: '/news/:slug', // Matched parameters can be used in the destination
        permanent: true,
      },
    ]
  },
}
```

模式 `/old-blog/:slug` 匹配 `/old-blog/first-post` 和 `/old-blog/post-1`，但不匹配 `/old-blog/a/b`（不支持嵌套路径）。模式锚定在开头：`/old-blog/:slug` 不会匹配 `/archive/old-blog/first-post`。

你可以在参数上使用修饰符：`*`（零个或多个）、`+`（一个或多个）、`?`（零个或一个）。例如，`/blog/:slug*` 匹配 `/blog`、`/blog/a` 和 `/blog/a/b/c`。

更多细节请参阅 [path-to-regexp](https://github.com/pillarjs/path-to-regexp) 文档。

### 通配符路径匹配

要匹配通配符路径，可以在参数后使用 `*`，例如 `/blog/:slug*` 将匹配 `/blog/a/b/c/d/hello-world`：

```js title="next.config.js"
module.exports = {
  redirects() {
    return [
      {
        source: '/blog/:slug*',
        destination: '/news/:slug*', // Matched parameters can be used in the destination
        permanent: true,
      },
    ]
  },
}
```

### 正则路径匹配

要匹配正则路径，可以将正则表达式包在参数后的圆括号中，例如 `/post/:slug(\\d{1,})` 会匹配 `/post/123`，但不匹配 `/post/abc`：

```js title="next.config.js"
module.exports = {
  redirects() {
    return [
      {
        source: '/post/:slug(\\d{1,})',
        destination: '/news/:slug', // Matched parameters can be used in the destination
        permanent: false,
      },
    ]
  },
}
```

以下字符 `(`、`)`、`{`、`}`、`:`、`*`、`+`、`?` 用于正则路径匹配，因此当它们在 `source` 中作为非特殊值使用时，必须在前面加上 `\` 进行转义：

```js title="next.config.js"
module.exports = {
  redirects() {
    return [
      {
        // this will match `/english(default)/something` being requested
        source: '/english\\(default\\)/:slug',
        destination: '/en-us/:slug',
        permanent: false,
      },
    ]
  },
}
```

## 请求头、Cookie 与查询匹配

如果还要在请求头、Cookie 或查询值与 `has` 字段匹配、或与 `missing` 字段不匹配时才应用重定向，可以使用这两个字段。`source` 和所有 `has` 项都必须匹配，并且所有 `missing` 项都必须不匹配，重定向才会生效。

`has` 和 `missing` 项可以包含以下字段：

- `type`：`String` —— 必须是 `header`、`cookie`、`host` 或 `query`。
- `key`：`String` —— 所选类型中用于匹配的键。
- `value`：`String` 或 `undefined` —— 要检查的值，如果为 undefined 则任意值都会匹配。可以使用类正则字符串来捕获值的特定部分，例如，如果对 `first-second` 使用值 `first-(?<paramName>.*)`，那么在 `destination` 中就可以用 `:paramName` 引用 `second`。

```js title="next.config.js"
module.exports = {
  redirects() {
    return [
      // if the header `x-redirect-me` is present,
      // this redirect will be applied
      {
        source: '/:path((?!another-page$).*)',
        has: [
          {
            type: 'header',
            key: 'x-redirect-me',
          },
        ],
        permanent: false,
        destination: '/another-page',
      },
      // if the header `x-do-not-redirect` is present,
      // this redirect will NOT be applied
      {
        source: '/:path((?!another-page$).*)',
        missing: [
          {
            type: 'header',
            key: 'x-do-not-redirect',
          },
        ],
        permanent: false,
        destination: '/another-page',
      },
      // if the source, query, and cookie are matched,
      // this redirect will be applied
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
        permanent: false,
        destination: '/another/:path*',
      },
      // if the header `x-authorized` is present and
      // contains a matching value, this redirect will be applied
      {
        source: '/',
        has: [
          {
            type: 'header',
            key: 'x-authorized',
            value: '(?<authorized>yes|true)',
          },
        ],
        permanent: false,
        destination: '/home?authorized=:authorized',
      },
      // if the host is `example.com`,
      // this redirect will be applied
      {
        source: '/:path((?!another-page$).*)',
        has: [
          {
            type: 'host',
            value: 'example.com',
          },
        ],
        permanent: false,
        destination: '/another-page',
      },
    ]
  },
}
```

### 支持 basePath 的重定向

在重定向中使用 [`basePath` 支持](./basePath.md)时，除非为重定向添加 `basePath: false`，否则每个 `source` 和 `destination` 都会自动加上 `basePath` 前缀：

```js title="next.config.js"
module.exports = {
  basePath: '/docs',

  redirects() {
    return [
      {
        source: '/with-basePath', // automatically becomes /docs/with-basePath
        destination: '/another', // automatically becomes /docs/another
        permanent: false,
      },
      {
        // does not add /docs since basePath: false is set
        source: '/without-basePath',
        destination: 'https://example.com',
        basePath: false,
        permanent: false,
      },
    ]
  },
}
```

### 支持 i18n 的重定向

在 App Router 中实现国际化重定向时，你可以在 `next.config.js` 的重定向中包含区域设置，但只能是硬编码的路径。

对于动态或按请求处理区域设置的情况，请使用[动态路由段和代理](../../../guides/internationalization.md)，它可以根据用户的首选语言进行重定向。

```js title="next.config.js"
module.exports = {
  redirects() {
    return [
      {
        // Manually handle locale prefixes for App Router
        source: '/en/old-path',
        destination: '/en/new-path',
        permanent: false,
      },
      {
        // Redirect for all locales using a parameter
        source: '/:locale/old-path',
        destination: '/:locale/new-path',
        permanent: false,
      },
      {
        // Redirect from one locale to another
        source: '/de/old-path',
        destination: '/en/new-path',
        permanent: false,
      },
      {
        // Catch-all redirect for multiple locales
        source: '/:locale(en|fr|de)/:path*',
        destination: '/:locale/new-section/:path*',
        permanent: false,
      },
    ]
  },
}
```

在少数情况下，你可能需要为较旧的 HTTP 客户端指定自定义状态码才能正确重定向。在这些情况下，你可以使用 `statusCode` 属性代替 `permanent` 属性，但不能同时使用两者。为确保兼容 IE11，当使用 308 状态码时会自动添加 `Refresh` 响应头。

## 其他重定向

- 在 [API 路由](https://nextjs.org/docs/pages/building-your-application/routing/api-routes)和[路由处理器](../../file-conventions/route.md)中，你可以根据传入的请求进行重定向。
- 在 [`getStaticProps`](https://nextjs.org/docs/pages/building-your-application/data-fetching/get-static-props) 和 [`getServerSideProps`](https://nextjs.org/docs/pages/building-your-application/data-fetching/get-server-side-props) 中，你可以在请求时重定向特定页面。

## 版本历史

| 版本      | 变更               |
| --------- | ------------------ |
| `v13.3.0` | 新增 `missing`。   |
| `v10.2.0` | 新增 `has`。       |
| `v9.5.0`  | 新增 `redirects`。 |
