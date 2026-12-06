---
source_url: https://nextjs.org/docs/app/api-reference/functions/next-request
source_hash: sha256:e9c321a4e6440c895427b4a9ba198163bd0e682497a5a586bf7371347dddfdee
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# NextRequest

NextRequest 扩展了 [Web Request API](https://developer.mozilla.org/docs/Web/API/Request)，并提供了额外的便捷方法。

## `cookies`

读取或修改请求的 [`Set-Cookie`](https://developer.mozilla.org/docs/Web/HTTP/Headers/Set-Cookie) 头。

### `set(name, value)`

给定名称，在请求上设置带有给定值的 cookie。

```ts
// Given incoming request /home
// Set a cookie to hide the banner
// request will have a `Set-Cookie:show-banner=false;path=/home` header
request.cookies.set('show-banner', 'false')
```

### `get(name)`

给定 cookie 名称，返回该 cookie 的值。找不到 cookie 时返回 `undefined`。找到多个 cookie 时返回第一个。

```ts
// Given incoming request /home
// { name: 'show-banner', value: 'false', Path: '/home' }
request.cookies.get('show-banner')
```

### `getAll()`

给定 cookie 名称，返回该 cookie 的各个值。未提供名称时，返回请求上的所有 cookie。

```ts
// Given incoming request /home
// [
//   { name: 'experiments', value: 'new-pricing-page', Path: '/home' },
//   { name: 'experiments', value: 'winter-launch', Path: '/home' },
// ]
request.cookies.getAll('experiments')
// Alternatively, get all cookies for the request
request.cookies.getAll()
```

### `delete(name)`

给定 cookie 名称，从请求中删除该 cookie。

```ts
// Returns true for deleted, false is nothing is deleted
request.cookies.delete('experiments')
```

### `has(name)`

给定 cookie 名称，如果请求上存在该 cookie 则返回 `true`。

```ts
// Returns true if cookie exists, false if it does not
request.cookies.has('experiments')
```

### `clear()`

移除请求上的所有 cookie。

```ts
request.cookies.clear()
```

## `nextUrl`

扩展了原生 [`URL`](https://developer.mozilla.org/docs/Web/API/URL) API，并提供了额外的便捷方法，包括 Next.js 特有的属性。

```ts
// Given a request to /home, pathname is /home
request.nextUrl.pathname
// Given a request to /home?name=lee, searchParams is { 'name': 'lee' }
request.nextUrl.searchParams
```

提供以下选项：

| 属性           | 类型                    | 描述                                                                                                   |
| -------------- | ----------------------- | ------------------------------------------------------------------------------------------------------ |
| `basePath`     | `string`                | URL 的[基础路径](../config/next-config-js/basePath.md)。                              |
| `buildId`      | `string` \| `undefined` | Next.js 应用的构建标识符。可以[自定义](../config/next-config-js/generateBuildId.md)。 |
| `pathname`     | `string`                | URL 的路径名。                                                                                          |
| `searchParams` | `Object`                | URL 的搜索参数。                                                                                        |

> **Note:**
>
> 来自 Pages Router 的国际化属性在 App Router 中不可用。进一步了解 [App Router 的国际化](../../guides/internationalization.md)。

## 版本历史

| 版本      | 变更                     |
| --------- | ------------------------ |
| `v15.0.0` | 移除 `ip` 和 `geo`。     |
