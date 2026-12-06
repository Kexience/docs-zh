---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/headers
source_hash: sha256:4905cd30999b3b9f10b2eca5e0defb562e9e17696f32af548e3670aa70a366c9
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# headers

Headers 让你可以为给定路径的传入请求响应设置自定义 HTTP 标头。

要设置自定义 HTTP 标头，你可以使用 `next.config.js` 中的 `headers` 键：

```js title="next.config.js"
module.exports = {
  headers() {
    return [
      {
        source: '/about',
        headers: [
          {
            key: 'x-custom-header',
            value: 'my custom header value',
          },
          {
            key: 'x-another-custom-header',
            value: 'my other custom header value',
          },
        ],
      },
    ]
  },
}
```

`headers` 可以定义为同步或异步函数。它应该返回（或解析为）一个对象数组，其中包含 `source` 和 `headers` 属性：

- `source` 是传入请求的路径模式。
- `headers` 是响应标头对象数组，包含 `key` 和 `value` 属性。
- `basePath`：`false` 或 `undefined` - 如果为 false，匹配时不会包含 basePath，只能用于外部重写。
- `locale`：`false` 或 `undefined` - 匹配时是否不应包含 locale。
- `has` 是 [has 对象](#header-cookie-and-query-matching)数组，包含 `type`、`key` 和 `value` 属性。
- `missing` 是 [missing 对象](#header-cookie-and-query-matching)数组，包含 `type`、`key` 和 `value` 属性。

Headers 会在文件系统（包括页面和 `/public` 文件）之前被检查。

## 标头覆盖行为

如果两个标头匹配同一路径并设置了相同的标头键，后一个标头键会覆盖前一个。使用下面的标头，路径 `/hello` 会得到 `x-hello` 为 `world`，因为最后设置的标头值是 `world`。

```js title="next.config.js"
module.exports = {
  headers() {
    return [
      {
        source: '/:path*',
        headers: [
          {
            key: 'x-hello',
            value: 'there',
          },
        ],
      },
      {
        source: '/hello',
        headers: [
          {
            key: 'x-hello',
            value: 'world',
          },
        ],
      },
    ]
  },
}
```

## 路径匹配

Headers 匹配 `source` 路径时不区分大小写，并且 `next.config.js` 没有让它区分大小写的稳定选项。例如，source 为 `/blog/:slug` 的标头也会被设置到 `/Blog/first-post` 和 `/BLOG/first-post` 上。

要匹配某一种确切写法，请在 [Proxy](../../file-conventions/proxy.md) 中检查 `request.nextUrl.pathname`，并在那里改为在响应上设置标头。

允许路径匹配，例如 `/blog/:slug` 会匹配 `/blog/first-post`（不匹配嵌套路径）：

```js title="next.config.js"
module.exports = {
  headers() {
    return [
      {
        source: '/blog/:slug',
        headers: [
          {
            key: 'x-slug',
            value: ':slug', // Matched parameters can be used in the value
          },
          {
            key: 'x-slug-:slug', // Matched parameters can be used in the key
            value: 'my other custom header value',
          },
        ],
      },
    ]
  },
}
```

模式 `/blog/:slug` 匹配 `/blog/first-post` 和 `/blog/post-1`，但不匹配 `/blog/a/b` 这样的嵌套路径。模式锚定在开头，`/blog/:slug` 不会匹配 `/archive/blog/first-post`。

你可以在参数上使用修饰符：`*`（零个或多个）、`+`（一个或多个）、`?`（零个或一个）。例如，`/blog/:slug*` 会匹配 `/blog`、`/blog/a` 和 `/blog/a/b/c`。

更多细节请阅读 [path-to-regexp](https://github.com/pillarjs/path-to-regexp) 文档。

### 通配符路径匹配

要匹配通配符路径，你可以在参数后使用 `*`，例如 `/blog/:slug*` 会匹配 `/blog/a/b/c/d/hello-world`：

```js title="next.config.js"
module.exports = {
  headers() {
    return [
      {
        source: '/blog/:slug*',
        headers: [
          {
            key: 'x-slug',
            value: ':slug*', // Matched parameters can be used in the value
          },
          {
            key: 'x-slug-:slug*', // Matched parameters can be used in the key
            value: 'my other custom header value',
          },
        ],
      },
    ]
  },
}
```

### 正则路径匹配

要匹配正则路径，你可以把正则包在参数后的括号中，例如 `/blog/:slug(\\d{1,})` 会匹配 `/blog/123` 但不匹配 `/blog/abc`：

```js title="next.config.js"
module.exports = {
  headers() {
    return [
      {
        source: '/blog/:post(\\d{1,})',
        headers: [
          {
            key: 'x-post',
            value: ':post',
          },
        ],
      },
    ]
  },
}
```

以下字符 `(`、`)`、`{`、`}`、`:`、`*`、`+`、`?` 用于正则路径匹配，因此当它们在 `source` 中作为非特殊值使用时，必须在其前面加上 `\` 进行转义：

```js title="next.config.js"
module.exports = {
  headers() {
    return [
      {
        // this will match `/english(default)/something` being requested
        source: '/english\\(default\\)/:slug',
        headers: [
          {
            key: 'x-header',
            value: 'value',
          },
        ],
      },
    ]
  },
}
```

## 标头、Cookie 和查询匹配

要想只在标头、cookie 或查询值也匹配 `has` 字段或与 `missing` 字段不匹配时才应用某个标头，可以使用这些字段。必须同时满足 `source` 和所有 `has` 项匹配、并且所有 `missing` 项都不匹配，该标头才会被应用。

`has` 和 `missing` 项可以包含以下字段：

- `type`：`String` - 必须是 `header`、`cookie`、`host` 或 `query` 之一。
- `key`：`String` - 所选类型中用于匹配的键。
- `value`：`String` 或 `undefined` - 要检查的值，如果为 undefined 则任何值都会匹配。可以使用类似正则的字符串捕获值中的特定部分，例如若对 `first-second` 使用值 `first-(?<paramName>.*)`，那么在目标中就可以用 `:paramName` 引用 `second`。

```js title="next.config.js"
module.exports = {
  headers() {
    return [
      // if the header `x-add-header` is present,
      // the `x-another-header` header will be applied
      {
        source: '/:path*',
        has: [
          {
            type: 'header',
            key: 'x-add-header',
          },
        ],
        headers: [
          {
            key: 'x-another-header',
            value: 'hello',
          },
        ],
      },
      // if the header `x-no-header` is not present,
      // the `x-another-header` header will be applied
      {
        source: '/:path*',
        missing: [
          {
            type: 'header',
            key: 'x-no-header',
          },
        ],
        headers: [
          {
            key: 'x-another-header',
            value: 'hello',
          },
        ],
      },
      // if the source, query, and cookie are matched,
      // the `x-authorized` header will be applied
      {
        source: '/specific/:path*',
        has: [
          {
            type: 'query',
            key: 'page',
            // the page value will not be available in the
            // header key/values since value is provided and
            // doesn't use a named capture group e.g. (?<page>home)
            value: 'home',
          },
          {
            type: 'cookie',
            key: 'authorized',
            value: 'true',
          },
        ],
        headers: [
          {
            key: 'x-authorized',
            value: ':authorized',
          },
        ],
      },
      // if the header `x-authorized` is present and
      // contains a matching value, the `x-another-header` will be applied
      {
        source: '/:path*',
        has: [
          {
            type: 'header',
            key: 'x-authorized',
            value: '(?<authorized>yes|true)',
          },
        ],
        headers: [
          {
            key: 'x-another-header',
            value: ':authorized',
          },
        ],
      },
      // if the host is `example.com`,
      // this header will be applied
      {
        source: '/:path*',
        has: [
          {
            type: 'host',
            value: 'example.com',
          },
        ],
        headers: [
          {
            key: 'x-another-header',
            value: ':authorized',
          },
        ],
      },
    ]
  },
}
```

## 支持 basePath 的 Headers

在 headers 配合 [`basePath` 支持](./basePath.md)使用时，每个 `source` 都会自动加上 `basePath` 前缀，除非你为该标头添加 `basePath: false`：

```js title="next.config.js"
module.exports = {
  basePath: '/docs',

  headers() {
    return [
      {
        source: '/with-basePath', // becomes /docs/with-basePath
        headers: [
          {
            key: 'x-hello',
            value: 'world',
          },
        ],
      },
      {
        source: '/without-basePath', // is not modified since basePath: false is set
        headers: [
          {
            key: 'x-hello',
            value: 'world',
          },
        ],
        basePath: false,
      },
    ]
  },
}
```

## 支持 i18n 的 Headers

在 headers 配合 [`i18n` 支持](../../../guides/internationalization.md)使用时，每个 `source` 都会自动加上前缀以处理配置的 `locales`，除非你为该标头添加 `locale: false`。如果使用了 `locale: false`，你必须为 `source` 加上 locale 前缀才能正确匹配。

```js title="next.config.js"
module.exports = {
  i18n: {
    locales: ['en', 'fr', 'de'],
    defaultLocale: 'en',
  },

  headers() {
    return [
      {
        source: '/with-locale', // automatically handles all locales
        headers: [
          {
            key: 'x-hello',
            value: 'world',
          },
        ],
      },
      {
        // does not handle locales automatically since locale: false is set
        source: '/nl/with-locale-manual',
        locale: false,
        headers: [
          {
            key: 'x-hello',
            value: 'world',
          },
        ],
      },
      {
        // this matches '/' since `en` is the defaultLocale
        source: '/en',
        locale: false,
        headers: [
          {
            key: 'x-hello',
            value: 'world',
          },
        ],
      },
      {
        // this gets converted to /(en|fr|de)/(.*) so will not match the top-level
        // `/` or `/fr` routes like /:path* would
        source: '/(.*)',
        headers: [
          {
            key: 'x-hello',
            value: 'world',
          },
        ],
      },
    ]
  },
}
```

## Cache-Control

对于真正不可变的资源，Next.js 会把 `Cache-Control` 标头设置为 `public, max-age=31536000, immutable`。它无法被覆盖。这些不可变文件的文件名中包含 SHA 哈希，因此可以安全地无限期缓存。例如[静态图片导入](../../../getting-started/images.md#local-images)。你无法在 `next.config.js` 中为这些资源设置 `Cache-Control` 标头。

不过，你可以为其他响应或数据设置 `Cache-Control` 标头。

在 App Router 中了解更多关于[缓存](../../../getting-started/caching.md)的内容。

## 选项

### CORS

[跨源资源共享（CORS）](https://developer.mozilla.org/docs/Web/HTTP/CORS)是一项安全功能，允许你控制哪些站点可以访问你的资源。你可以设置 `Access-Control-Allow-Origin` 标头，允许特定源访问你的路由处理器。

```js
headers() {
    return [
      {
        source: "/api/:path*",
        headers: [
          {
            key: "Access-Control-Allow-Origin",
            value: "*", // Set your origin
          },
          {
            key: "Access-Control-Allow-Methods",
            value: "GET, POST, PUT, DELETE, OPTIONS",
          },
          {
            key: "Access-Control-Allow-Headers",
            value: "Content-Type, Authorization",
          },
        ],
      },
    ];
  },
```

### X-DNS-Prefetch-Control

[此标头](https://developer.mozilla.org/docs/Web/HTTP/Headers/X-DNS-Prefetch-Control)控制 DNS 预取，允许浏览器主动对外部链接、图片、CSS、JavaScript 等进行域名解析。这种预取在后台进行，因此当需要引用这些项时，[DNS](https://developer.mozilla.org/docs/Glossary/DNS) 更可能已完成解析。这减少了用户点击链接时的延迟。

```js
{
  key: 'X-DNS-Prefetch-Control',
  value: 'on'
}
```

### Strict-Transport-Security

[此标头](https://developer.mozilla.org/docs/Web/HTTP/Headers/Strict-Transport-Security)告知浏览器只能通过 HTTPS 而不是 HTTP 访问。使用下面的配置，所有当前和未来的子域都将在 2 年的 `max-age` 内使用 HTTPS。这会阻止访问只能通过 HTTP 提供的页面或子域。

```js
{
  key: 'Strict-Transport-Security',
  value: 'max-age=63072000; includeSubDomains; preload'
}
```

### X-Frame-Options

[此标头](https://developer.mozilla.org/docs/Web/HTTP/Headers/X-Frame-Options)指示是否允许站点在 `iframe` 中显示。这可以防止点击劫持攻击。

**此标头已被 CSP 的 `frame-ancestors` 选项取代**，后者在现代浏览器中支持更好（配置细节见[内容安全策略](../../../guides/content-security-policy.md)）。

```js
{
  key: 'X-Frame-Options',
  value: 'SAMEORIGIN'
}
```

### Permissions-Policy

[此标头](https://developer.mozilla.org/docs/Web/HTTP/Headers/Permissions-Policy)允许你控制浏览器中可以使用哪些功能和 API。它以前名为 `Feature-Policy`。

```js
{
  key: 'Permissions-Policy',
  value: 'camera=(), microphone=(), geolocation=(), browsing-topics=()'
}
```

### X-Content-Type-Options

[此标头](https://developer.mozilla.org/docs/Web/HTTP/Headers/X-Content-Type-Options)阻止浏览器在未显式设置 `Content-Type` 标头时尝试猜测内容类型。这可以为允许用户上传和共享文件的网站防止 XSS 漏洞。

例如，用户试图下载一张图片，但它被当作另一种 `Content-Type`（如可执行文件）处理，而这可能是恶意的。此标头同样适用于下载浏览器扩展。该标头唯一有效的值是 `nosniff`。

```js
{
  key: 'X-Content-Type-Options',
  value: 'nosniff'
}
```

### Referrer-Policy

[此标头](https://developer.mozilla.org/docs/Web/HTTP/Headers/Referrer-Policy)控制浏览器在从当前网站（源）导航到另一个网站时包含多少信息。

```js
{
  key: 'Referrer-Policy',
  value: 'origin-when-cross-origin'
}
```

### Content-Security-Policy

了解更多关于为应用添加[内容安全策略](../../../guides/content-security-policy.md)的内容。

## 版本历史

| 版本   | 变更          |
| --------- | ---------------- |
| `v13.3.0` | 新增 `missing`。 |
| `v10.2.0` | 新增 `has`。     |
| `v9.5.0`  | 新增 Headers。   |
