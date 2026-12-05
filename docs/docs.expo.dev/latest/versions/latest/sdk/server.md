---
source_url: https://docs.expo.dev/versions/latest/sdk/server
source_hash: sha256:fdba37c148aef6707f65aa4e81b75b3860ad3595d0fe4240288ecd65ff8a5bd8
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Server

面向 Expo Router 项目的服务端 API 与运行时。

Server

推荐版本：~58.1.1

`expo-server` 是面向 Expo Router 的服务端 API 与运行时库。它提供了可在 Expo Router API 路由或其他服务端代码中使用的辅助函数，并包含用于运行 Expo Router 服务端导出的适配器。

## 安装

```sh
# npm
npx expo install expo-server

# yarn
yarn expo install expo-server

# pnpm
pnpm expo install expo-server

# bun
bun expo install expo-server
```

要在你的项目中使用 `expo-server`，你需要把 Expo Router 项目配置为以 `server` 模式导出。请遵循 Expo Router API 路由指南中的说明：

[API 路由](https://docs.expo.dev/router/web/api-routes.md) —— 了解如何用 Expo Router 创建服务端端点。

## 用法

`expo-server` 的运行时 API 只能在服务端代码中使用，它们让你可以访问服务端的运行时环境。运行时 API 暴露了一些函数，可以在请求处理器的异步上下文中调用，用来获取当前请求的信息，或调度与入站请求并发运行的任务。

### 访问请求元数据

```ts
import { origin, environment } from 'expo-server';

export async function GET() {
  return Response.json({
    isProduction: environment() == null,
    isStaging: environment() === 'staging',
    origin: origin(),
  });
}
```

### 调度任务

```ts
import { runTask, deferTask } from 'expo-server';

export async function GET() {
  runTask(async () => {
    console.log('will run immediately.');
  });

  deferTask(async () => {
    console.log('will run after the response resolved.');
  });

  return Response.json({ success: true });
}
```

## 适配器

`expo-server` 暴露了一些适配器，用于在不同环境或不同云厂商的 serverless 函数上运行 Expo Router 的服务端导出。通常每个运行时都需要自己的适配器才能与 `expo-server` 运行时配合工作。在部署到这些厂商之前，最好先熟悉 [`npx expo export`](https://docs.expo.dev/more/expo-cli.md#exporting) 命令的基础用法。

| Adapter | Provider |
| --- | --- |
| `expo-server/adapter/bun` | [Bun](https://bun.com/docs) |
| `expo-server/adapter/express` | [Express](https://expressjs.com/en/5x/api.html) |
| `expo-server/adapter/http` | [Node.js](https://nodejs.org/api/http.html) |
| `expo-server/adapter/netlify` | [Netlify Functions](https://docs.netlify.com/build/functions/overview/) |
| `expo-server/adapter/vercel` | [Vercel Functions](https://vercel.com/docs/functions) |
| `expo-server/adapter/workerd` | [Cloudflare Workers](https://developers.cloudflare.com/pages/functions/) |

要了解如何在不同的第三方服务上托管 API 路由，请遵循 Expo Router API 路由指南中的说明：

[API 路由](https://docs.expo.dev/router/web/api-routes.md#hosting-on-third-party-services) —— 了解如何在第三方服务上托管 API 路由。

按照约定，所有适配器都导出 `createRequestHandler` 函数，它接受一个参数对象。该对象接受一个 `build` 参数，必须把它设为 `npx expo export` 生成的 `dist/server` 输出目录的相对路径。某些适配器还可能接受更多值，用于配置运行时 API。

```ts
import path from 'node:path';
import { createRequestHandler } from 'expo-server/adapter/http';

const onRequest = createRequestHandler({
  build: path.join(process.cwd(), 'dist/server'),
  environment: process.env.NODE_ENV,
});
```

## API

## 类

### `StatusError`

支持的平台：Server。

类型：Class，继承自 [Error](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)

一种错误响应的表示形式，可以在服务端代码的任何位置抛出。

`StatusError` 可以由请求处理器抛出，会被 `expo-server` 运行时捕获，并替换为一个带有所传给 `StatusError` 的 `status` 与 `body` 的 `Response`。

示例

```ts
import { StatusError } from 'expo-server';

export function GET(request, { postId }) {
  if (!postId) {
    throw new StatusError(400, 'postId parameter is required');
  }
}
```

StatusError Properties

### `body`

支持的平台：Server。

类型：`string`

### `status`

支持的平台：Server。

类型：`number`

## 方法

### `createServerLoader(fn)`

支持的平台：Server。

| Parameter | Type |
| --- | --- |
| `fn` | (request: [ImmutableRequest](./server.md#immutablerequest), params: Record<string, string \| string[]\>) => T \| [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<T\> |

  

为需要访问入站 HTTP 请求的路由创建 loader 函数。服务端 loader 在 SSR 期间会在每个请求上运行。如果在没有可用请求的 SSG 期间被调用，它会抛出错误。

返回：`LoaderFunction<T>`

> **参见：**[数据 loader](https://docs.expo.dev/router/web/data-loaders.md)了解更多信息。

示例

```ts
import { createServerLoader } from 'expo-server';

export const loader = createServerLoader(async (request, params) => {
  const authHeader = request.headers.get('Authorization');
  return { authenticated: !!authHeader };
});
```

### `createStaticLoader(fn)`

支持的平台：Server。

| Parameter | Type |
| --- | --- |
| `fn` | (params: Record<string, string \| string[]\>) => T \| [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<T\> |

  

为只需要路由参数来加载数据的路由创建 loader 函数。回调不会收到请求对象，因此对 SSG 和 SSR 都安全。

返回：`LoaderFunction<T>`

> **参见：**[数据 loader](https://docs.expo.dev/router/web/data-loaders.md)了解更多信息。

示例

```ts
import { createStaticLoader } from 'expo-server';

export const loader = createStaticLoader(async (params) => {
  const post = await fetchPost(params.id);
  return { post };
});
```

### `deferTask(fn)`

支持的平台：Server。

| Parameter | Type | Description |
| --- | --- | --- |
| `fn` | () => void \| [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<unknown\> | 在请求处理器结束后执行的任务函数。 |

  

把任务延迟到响应发送完成之后再执行。

只有当请求处理器完成 `Response` 的解析后，它才会调用该任务函数，并保持请求处理器存活直到任务完成。这适用于在请求处理器之后运行非关键任务，例如记录分析数据点。如果请求处理器以错误被拒绝，延迟任务不会被执行。

返回：`void`

### `environment()`

支持的平台：Server。

如果服务端运行时支持，返回请求的环境。

在 Expo Hosting 中，返回的环境名称是[别名或部署标识符](https://docs.expo.dev/eas/hosting/deployments-and-aliases.md)，但在其他厂商那里该值可能不同。

返回：`string | null`

请求的环境名称，生产环境为 `null`。

### `origin()`

支持的平台：Server。

返回当前请求的 URL。

它通常返回请求的 URL，在某些平台上返回请求的 origin。在开发环境中它不使用 `Origin` 请求头，因为该头可能包含不可信的值。

返回：`string | null`

请求的 origin

### `requestHeaders()`

支持的平台：Server。

返回当前请求头的不可变副本。

返回：`ImmutableHeaders`

### `runTask(fn)`

支持的平台：Server。

| Parameter | Type | Description |
| --- | --- | --- |
| `fn` | () => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<unknown\> | 要执行的任务函数。请求处理器会保持存活，直到该任务结束。 |

  

立即运行任务，并指示运行时等待该任务完成。

请求处理器可能在客户端读完整个 `Response` 后立即被终止，未处理的 promise 拒绝也可能无法被正确记录。要让任务与请求处理器并发运行、并保持请求存活直到任务完成，请改为向 `runTask` 传入任务函数。请求处理器会保持存活，直到任务完成。

返回：`void`

### `setResponseHeaders(updateHeaders)`

支持的平台：Server。

| Parameter | Type | Description |
| --- | --- | --- |
| `updateHeaders` | [Headers](https://developer.mozilla.org/en-US/docs/Web/API/Headers) \| Record<string, string \| string[]\> \| (headers: [Headers](https://developer.mozilla.org/en-US/docs/Web/API/Headers)) => void \| [Headers](https://developer.mozilla.org/en-US/docs/Web/API/Headers) | 一个 `Headers` 对象、一个请求头 record，或一个接收 `Headers` 用于更新、或可返回一个将被合并进响应头的 `Headers` 对象的函数。 |

  

在请求处理器将要返回的 `Response` 上设置请求头。

只有当请求处理器结束并解析出 `Response` 后，它才会更新请求头。它会接收一组 `Headers` 或包含请求头的等价对象，并在响应返回时把这些头合并进响应的请求头。

返回：`void`

## 接口

### `ImmutableHeaders`

支持的平台：Server。

继承自：`_ImmutableHeaders`

Fetch API 的 `Headers` 对象的不可变版本。它不能被变更或修改。

### `ImmutableRequest`

支持的平台：Server。

继承自：`_ImmutableRequest`

Fetch API 的 `Request` 对象的不可变版本。它不能被变更或修改，其请求头是不可变的，你也无法访问请求体。

| Property | Type | Description |
| --- | --- | --- |
| method | `string` | Request 接口的只读属性 **`method`** 包含请求的方法（GET、POST 等）。[MDN 参考](https://developer.mozilla.org/docs/Web/API/Request/method) |
| url | `string` | Request 接口的只读属性 **`url`** 包含请求的 URL。[MDN 参考](https://developer.mozilla.org/docs/Web/API/Request/url) |

### `MiddlewareMatcher`

支持的平台：Server。

用于限制中间件在特定条件下运行的中间件匹配器设置。

| Property | Type | Description |
| --- | --- | --- |
| methods(optional) | `string[]` | 把它设为一组 HTTP 方法，以在这些方法上按条件运行中间件。默认情况下，中间件会匹配所有 HTTP 方法。示例：`['POST', 'PUT', 'DELETE']` |
| patterns(optional) | (string \| [RegExp](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp))[] | 把它设为一组路径模式，以在这些路径上按条件运行中间件。可以是精确路径、包含参数段或全捕获段（`'/posts/[postId]'` 或 `'/blog/[...slug]'`）的路径，或匹配路径的正则表达式。示例：`['/api', '/posts/[id]', '/blog/[...slug]']` |

### `MiddlewareSettings`

支持的平台：Server。

从 `+middleware.ts` 文件导出，用于配置服务端中间件函数。

> **参见：**[https://docs.expo.dev/router/web/middleware/](https://docs.expo.dev/router/web/middleware.md)

示例

```ts
import type { MiddlewareSettings } from 'expo-server';

export const unstable_settings: MiddlewareSettings = {
  matcher: {
    methods: ['GET'],
    patterns: ['/api', '/admin/[...path]'],
  },
};
```

| Property | Type | Description |
| --- | --- | --- |
| matcher(optional) | [MiddlewareMatcher](./server.md#middlewarematcher) | 用于限制中间件在特定条件下运行的匹配器定义。 |

## 类型

### `GenerateMetadataFunction(request, params)`

支持的平台：Server。

| Parameter | Type |
| --- | --- |
| `request` | [ImmutableRequest](./server.md#immutablerequest) \| undefined |
| `params` | `Record<string, string \| string[]>` |

返回：

[Metadata](./server.md#metadata) | null | undefined | [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[Metadata](./server.md#metadata) | null | undefined\>

### `LoaderFunction(request, params)`

支持的平台：Server。

路由 loader 的函数类型。loader 在 SSR/SSG 期间在服务端执行，用于获取路由所需的数据。

在 SSG（静态站点生成）期间，`request` 参数为 `undefined`，因为构建时没有 HTTP 请求。

> **参见：**[数据 loader](https://docs.expo.dev/router/web/data-loaders.md)了解更多信息。

示例

```ts
import type { LoaderFunction } from 'expo-server';

export const loader: LoaderFunction = async (request, params) => {
  const data = await fetchData(params.id);
  return { data };
};
```

| Parameter | Type | Description |
| --- | --- | --- |
| `request` | [ImmutableRequest](./server.md#immutablerequest) \| undefined | 一个只读请求头、不可访问请求体的 `ImmutableRequest`。在 SSG 中为 `undefined` |
| `params` | `Record<string, string \| string[]>` | 从 URL 路径中提取的路由参数 |

返回：

[Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<T\> | T

### `Metadata`

支持的平台：Server。

| Property | Type | Description |
| --- | --- | --- |
| alternates(optional) | `MetadataAlternates` | - |
| appleWebApp(optional) | `MetadataAppleWebApp` | - |
| applicationName(optional) | `string` | - |
| appLinks(optional) | `MetadataAppLinks` | - |
| archives(optional) | `string[]` | - |
| assets(optional) | `string[]` | - |
| authors(optional) | `MetadataAuthor \| MetadataAuthor[]` | - |
| bookmarks(optional) | `string[]` | - |
| category(optional) | `string` | - |
| creator(optional) | `string` | - |
| description(optional) | `string` | - |
| facebook(optional) | `MetadataFacebook` | - |
| formatDetection(optional) | `MetadataFormatDetection` | - |
| generator(optional) | `string` | - |
| icons(optional) | `MetadataIcons` | - |
| itunes(optional) | `MetadataItunes` | - |
| keywords(optional) | `string \| string[]` | - |
| manifest(optional) | `string` | - |
| openGraph(optional) | `MetadataOpenGraph` | - |
| other(optional) | Record<string, [MetadataValue](./server.md#metadatavalue) \| [MetadataValueArray](./server.md#metadatavaluearray) \| null \| undefined\> | - |
| pinterest(optional) | `MetadataPinterest` | - |
| publisher(optional) | `string` | - |
| referrer(optional) | `'no-referrer' \| 'no-referrer-when-downgrade' \| 'origin' \| 'origin-when-cross-origin' \| 'same-origin' \| 'strict-origin' \| 'strict-origin-when-cross-origin' \| 'unsafe-url'` | - |
| robots(optional) | `MetadataRobots` | - |
| title(optional) | `string` | - |
| twitter(optional) | `MetadataTwitter` | - |
| verification(optional) | `MetadataVerification` | - |

### `MetadataIconDescriptor`

支持的平台：Server。

类型：`string` 或 `object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| media(optional) | `string` | - |
| rel(optional) | `string` | - |
| sizes(optional) | `string` | - |
| type(optional) | `string` | - |
| url | `string` | - |

### `MetadataImage`

支持的平台：Server。

类型：`string` 或 `object`，结构如下：

| Property | Type | Description |
| --- | --- | --- |
| alt(optional) | `string` | - |
| height(optional) | `number` | - |
| secureUrl(optional) | `string` | - |
| type(optional) | `string` | - |
| url | `string` | - |
| width(optional) | `number` | - |

### `MetadataValue`

支持的平台：Server。

字面量类型：`union`

可接受的值为：`string` | `number` | `boolean`

### `MetadataValueArray`

支持的平台：Server。

类型：[MetadataValue[]](https://docs.expo.dev/versions/latest/sdk/server.md#metadatavalue)

### `MiddlewareFunction(request)`

支持的平台：Server。

中间件函数类型。中间件会为应用中的每个请求运行，或按照 [`MiddlewareMatcher`](./server.md#middlewarematcher) 只在指定的条件匹配方法与路径模式上运行。

> **参见：**[服务端中间件](https://docs.expo.dev/router/web/middleware.md)了解更多信息。

示例

```ts
import type { MiddlewareFunction } from 'expo-server';

const middleware: MiddlewareFunction = async (request) => {
  console.log(`Middleware executed for: ${request.url}`);
};

export default middleware;
```

| Parameter | Type | Description |
| --- | --- | --- |
| `request` | [ImmutableRequest](./server.md#immutablerequest) | 一个只读请求头、不可访问请求体的 `ImmutableRequest` |

返回：

[Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[Response](https://developer.mozilla.org/en-US/docs/Web/API/Response) | void\> | [Response](https://developer.mozilla.org/en-US/docs/Web/API/Response) | void
