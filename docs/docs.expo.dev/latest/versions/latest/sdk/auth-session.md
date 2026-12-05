---
source_url: https://docs.expo.dev/versions/latest/sdk/auth-session
source_hash: sha256:67292ad48689169c4a576e046b496ce94dc4d1bc488ba0f69129db555ba024f8
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo AuthSession

一个通用库，提供用于处理基于浏览器的身份验证的 API。

Android、iOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.20

`AuthSession` 通过利用 [WebBrowser](./webbrowser.md) 和 [Crypto](./crypto.md)，在你的应用中实现基于 Web 浏览器的身份验证（例如基于浏览器的 OAuth 流程）。实现细节请参阅本文档，用法请参阅 [Authentication](https://docs.expo.dev/guides/authentication.md) 指南。

> **注意：** `AuthSession` 支持通用的 OAuth 和 OpenID Connect 基于浏览器的身份验证流程。在可用的情况下，我们建议使用你的身份提供方提供的库，因为它会处理该提供方特有的实现细节。例如，Google 身份验证请使用 [`@react-native-google-signin/google-signin`](https://docs.expo.dev/guides/google-authentication.md)，Facebook 身份验证请使用 [`react-native-fbsdk-next`](https://docs.expo.dev/guides/facebook-authentication.md)。更多信息请参阅 [Authentication](https://docs.expo.dev/develop/authentication.md) 概览。

## 安装

> `expo-crypto` 是 peer 依赖，必须与 `expo-auth-session` 一起安装。

```sh
# npm
npx expo install expo-auth-session expo-crypto

# yarn
yarn expo install expo-auth-session expo-crypto

# pnpm
pnpm expo install expo-auth-session expo-crypto

# bun
bun expo install expo-auth-session expo-crypto
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 配置

#### 你是在现有的 React Native 应用中使用这个库吗？

要使用这个库，你需要在应用中通过设置 `scheme` 来配置深度链接。可以使用 [`uri-scheme` CLI](https://www.npmjs.com/package/uri-scheme) 工具来方便地添加、删除、列出和打开你的 URI。

例如，要让你的原生应用处理 `mycoolredirect://`，运行：

```sh
npx uri-scheme add mycoolredirect
```

现在，运行以下命令应该就能看到项目所有 scheme 的列表：

```sh
npx uri-scheme list
```

你可以这样测试并确认它能正常工作：

```sh
# Rebuild the native apps, be sure to use an emulator
yarn android
yarn ios

# Open a URI scheme
npx uri-scheme open mycoolredirect://some/redirect
```

### 在独立应用中使用

```json app.json
{
  "expo": {
    "scheme": "mycoolredirect"
  }
}
```

为了能深度链接回你的应用，你需要为项目配置里的 `scheme` 设置，然后构建独立应用（它无法通过更新来修改）。如果你没有设置 scheme，身份验证流程会完成，但无法把信息回传到应用，用户只能手动退出身份验证模态框（结果会产生一个取消事件）。

## 指南

> 指南已迁移：[Authentication 指南](https://docs.expo.dev/guides/authentication.md)。

## 基于 Web 浏览器的身份验证流程是如何工作的

移动应用中基于浏览器的身份验证典型流程如下：

-   **发起**：用户按下登录按钮
-   **打开 Web 浏览器**：应用打开一个 Web 浏览器，进入身份验证提供方的登录页面。为登录页面打开的 url 通常包含用于标识应用的信息，以及一个成功时用于重定向的 URL。_注意：Web 浏览器应与系统的 Web 浏览器共享 cookie，这样如果用户已在系统浏览器中通过身份验证，就无需再次登录 —— Expo 的 [WebBrowser](./webbrowser.md) API 会处理这一点。_
-   **身份验证提供方重定向**：身份验证成功后，提供方应通过重定向到应用在登录页面查询参数中提供的 URL 来跳回应用（[进一步了解移动应用中的链接工作原理](https://docs.expo.dev/linking/overview.md)），_前提是该 URL 在允许的重定向 URL 白名单中_。将重定向 URL 加入白名单很重要，可以防止恶意方冒充你的应用。重定向会在 URL 中携带数据（例如用户 id 和 token），可能位于 location hash、查询参数中，或两者都有。
-   **应用处理重定向**：重定向由应用处理，并从重定向 URL 中解析出数据。

## 安全注意事项

-   **绝不要把任何密钥放进应用代码，没有任何安全的方式可以这样做！** 相反，你应该把密钥存放在服务器上，并暴露一个端点来为客户端调用 API 并回传数据。

## API

```js
import * as AuthSession from 'expo-auth-session';
```

## Hooks

### `useAuthRequest(config, discovery)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `config` | [AuthRequestConfig](./auth-session.md#authrequestconfig) | 一个有效的 [`AuthRequestConfig`](./auth-session.md#authrequestconfig)，用于指定使用哪个提供方。 |
| `discovery` | [DiscoveryDocument](./auth-session.md#discoverydocument) \| null | 一个已加载的 [`DiscoveryDocument`](./auth-session.md#discoverydocument)，包含用于身份验证的端点。请求授权码时只需要 `authorizationEndpoint`。 |

  

加载用于获取授权码的授权请求。当 prompt 方法完成后，response 会被填充。

> 在 Web 上要关闭弹出窗口，你需要调用 `WebBrowser.maybeCompleteAuthSession()`。更多信息参见 [GitHub 示例](https://docs.expo.dev/guides/authentication.md#github)。

如果使用了隐式授权流程，你可以把 `response.params` 传给 `TokenResponse.fromQueryParams()`，得到一个 `TokenResponse` 实例，从而方便地刷新 token。

返回：`[AuthRequest | null, AuthSessionResult | null, (options: AuthRequestPromptOptions) => Promise<AuthSessionResult>]`

返回一个数组，依次包含已加载的 request、response 和 prompt 方法，顺序如下：

-   `request` - 一个 [`AuthRequest`](./auth-session.md#authrequest) 实例，可用于提示用户进行授权。在授权请求加载完成前，它为 `null`。
-   `response` - 在调用 `promptAsync` 之前为 `null`。填充后会返回授权相关信息。
-   `promptAsync` - 调用时会打开 Web 浏览器并提示用户进行身份验证。接受一个 [`AuthRequestPromptOptions`](./auth-session.md#authrequestpromptoptions) 对象，用于指定 prompt 的执行方式。

示例

```ts
const [request, response, promptAsync] = useAuthRequest({ ... }, { ... });
```

### `useAuthRequestResult(request, discovery, customOptions)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `request` | [AuthRequest](./auth-session.md#authrequest) \| null |
| `discovery` | [DiscoveryDocument](./auth-session.md#discoverydocument) \| null |
| `customOptions`(optional) | [AuthRequestPromptOptions](./auth-session.md#authrequestpromptoptions) |

  

返回：`[AuthSessionResult | null, PromptMethod]`

### `useAutoDiscovery(issuerOrDiscovery)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `issuerOrDiscovery` | [IssuerOrDiscovery](./auth-session.md#issuerordiscovery) | 使用 `https` scheme 的 URL，不带查询参数或片段组件，由 OP 声明为其 Issuer Identifier。 |

  

给定一个 OpenID Connect issuer URL，它会从资源提供方获取并返回 [`DiscoveryDocument`](./auth-session.md#discoverydocument)（一组 URL 的集合）。

返回：`DiscoveryDocument | null`

在从给定 issuer URL 获取到 [`DiscoveryDocument`](./auth-session.md#discoverydocument) 之前返回 `null`。

示例

```ts
const discovery = useAutoDiscovery('https://example.com/auth');
```

### `useLoadedAuthRequest(config, discovery, AuthRequestInstance)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `config` | [AuthRequestConfig](./auth-session.md#authrequestconfig) |
| `discovery` | [DiscoveryDocument](./auth-session.md#discoverydocument) \| null |
| `AuthRequestInstance` | `AuthRequest` |

  

返回：`AuthRequest | null`

## 类

### `AccessTokenRequest`

支持平台：Android、iOS、Web。

类型：Class extends [TokenRequest](./auth-session.md#tokenrequest)<[AccessTokenRequestConfig](./auth-session.md#accesstokenrequestconfig)\> implements [AccessTokenRequestConfig](./auth-session.md#accesstokenrequestconfig)

访问令牌请求。用授权码换取用户访问令牌。

[Section 4.1.3](https://tools.ietf.org/html/rfc6749#section-4.1.3)

AccessTokenRequest 属性

### `grantType`

支持平台：Android、iOS、Web。

类型：[GrantType](./auth-session.md#granttype)

AccessTokenRequest 方法

### `getHeaders()`

支持平台：Android、iOS、Web。

返回：`Headers`

### `getQueryBody()`

支持平台：Android、iOS、Web。

返回：`Record<string, string>`

### `getRequestConfig()`

支持平台：Android、iOS、Web。

返回：`{ clientId: string, clientSecret: string | undefined, code: string, extraHeaders: Record<string, string> | undefined, extraParams: Record<string, string> | undefined, grantType: GrantType, redirectUri: string, scopes: string[] | undefined }`

### `performAsync(discovery)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `discovery` | [Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<ServiceConfig.DiscoveryDocument, 'tokenEndpoint'\> |

  

返回：`Promise<TokenResponse>`

### `AuthError`

支持平台：Android、iOS、Web。

类型：Class extends [ResponseError](./auth-session.md#responseerror)

表示授权响应错误：[Section 5.2](https://tools.ietf.org/html/rfc6749#section-5.2)。提供方常常无法为某个错误码返回合适的错误信息。这个错误方法会补上缺失的描述，以提供更多关于出错原因的上下文。

AuthError 属性

### `code`

支持平台：Android、iOS、Web。

类型：`string`

### `description`

支持平台：Android、iOS、Web。

可选 • 类型：`string`

用于帮助客户端开发者理解发生的错误。

### `info`

支持平台：Android、iOS、Web。

可选 • 类型：`any`

### `params`

支持平台：Android、iOS、Web。

类型：`Record<string, string>`

错误的原始结果。

### `state`

支持平台：Android、iOS、Web。

可选 • 类型：`string`

仅在初始请求中使用了 state 时才需要。

### `uri`

支持平台：Android、iOS、Web。

可选 • 类型：`string`

一个指向人类可读网页的 URI，该网页包含关于该错误的信息，用于向客户端开发者提供错误的附加信息。

### `AuthRequest`

支持平台：Android、iOS、Web。

类型：Class implements [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[AuthRequestConfig](./auth-session.md#authrequestconfig), 'state'\>

用于按 OAuth 规范管理授权请求：[Section 4.1.1](https://tools.ietf.org/html/rfc6749#section-4.1.1)。你可以直接使用这个类来获取更多与授权相关的信息。

**常见用例：**

-   用 `parseReturnUrlAsync()` 解析授权服务器返回的 URL。
-   用 `makeAuthUrlAsync()` 获取构建好的授权 URL。
-   用 `getAuthRequestConfigAsync()` 获取已加载加密 state 的授权请求的 JSON 表示。

示例

```ts
// Create a request.
const request = new AuthRequest({ ... });

// Prompt for an auth code
const result = await request.promptAsync(discovery);

// Get the URL to invoke
const url = await request.makeAuthUrlAsync(discovery);

// Get the URL to invoke
const parsed = await request.parseReturnUrlAsync("<URL From Server>");
```

AuthRequest 属性

### `codeVerifier`

支持平台：Android、iOS、Web。

可选 • 类型：`string`

### `state`

支持平台：Android、iOS、Web。

类型：`string`

用于防御 [跨站请求伪造](https://tools.ietf.org/html/rfc6749#section-10.12)。

### `url`

支持平台：Android、iOS、Web。

字面量类型：`union` • 默认值：`null`

可接受的值：`string` | `null`

AuthRequest 方法

### `getAuthRequestConfigAsync()`

支持平台：Android、iOS、Web。

基于输入的 config 加载并返回一个有效的授权请求。

返回：`Promise<AuthRequestConfig>`

### `makeAuthUrlAsync(discovery)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `discovery` | [AuthDiscoveryDocument](./auth-session.md#authdiscoverydocument) |

  

创建用于授权的 URL。

返回：`Promise<string>`

### `parseReturnUrl(url)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `url` | `string` |

  

返回：`AuthSessionResult`

### `promptAsync(discovery, promptOptions)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `discovery` | [AuthDiscoveryDocument](./auth-session.md#authdiscoverydocument) |
| `promptOptions`(optional) | [AuthRequestPromptOptions](./auth-session.md#authrequestpromptoptions) |

  

提示用户授权以获取授权码。

返回：`Promise<AuthSessionResult>`

### `RefreshTokenRequest`

支持平台：Android、iOS、Web。

类型：Class extends [TokenRequest](./auth-session.md#tokenrequest)<[RefreshTokenRequestConfig](./auth-session.md#refreshtokenrequestconfig)\> implements [RefreshTokenRequestConfig](./auth-session.md#refreshtokenrequestconfig)

刷新请求。

[Section 6](https://tools.ietf.org/html/rfc6749#section-6)

RefreshTokenRequest 属性

### `grantType`

支持平台：Android、iOS、Web。

类型：[GrantType](./auth-session.md#granttype)

RefreshTokenRequest 方法

### `getHeaders()`

支持平台：Android、iOS、Web。

返回：`Headers`

### `getQueryBody()`

支持平台：Android、iOS、Web。

返回：`Record<string, string>`

### `getRequestConfig()`

支持平台：Android、iOS、Web。

返回：`{ clientId: string, clientSecret: string | undefined, extraHeaders: Record<string, string> | undefined, extraParams: Record<string, string> | undefined, grantType: GrantType, refreshToken: string | undefined, scopes: string[] | undefined }`

### `performAsync(discovery)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `discovery` | [Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<ServiceConfig.DiscoveryDocument, 'tokenEndpoint'\> |

  

返回：`Promise<TokenResponse>`

### `Request`

支持平台：Android、iOS、Web。

Request 方法

### `getQueryBody()`

支持平台：Android、iOS、Web。

返回：`Record<string, string>`

### `getRequestConfig()`

支持平台：Android、iOS、Web。

返回：`T`

### `performAsync(discovery)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `discovery` | [DiscoveryDocument](./auth-session.md#discoverydocument) |

  

返回：`Promise<B>`

### `ResponseError`

支持平台：Android、iOS、Web。

类型：Class extends `CodedError`

[Section 4.1.2.1](https://tools.ietf.org/html/rfc6749#section-4.1.2.1)

ResponseError 属性

### `code`

支持平台：Android、iOS、Web。

类型：`string`

### `description`

支持平台：Android、iOS、Web。

可选 • 类型：`string`

用于帮助客户端开发者理解发生的错误。

### `info`

支持平台：Android、iOS、Web。

可选 • 类型：`any`

### `params`

支持平台：Android、iOS、Web。

类型：`Record<string, string>`

错误的原始结果。

### `uri`

支持平台：Android、iOS、Web。

可选 • 类型：`string`

一个指向人类可读网页的 URI，该网页包含关于该错误的信息，用于向客户端开发者提供错误的附加信息。

### `RevokeTokenRequest`

支持平台：Android、iOS、Web。

类型：Class extends [Request](./auth-session.md#request)<[RevokeTokenRequestConfig](./auth-session.md#revoketokenrequestconfig), boolean\> implements [RevokeTokenRequestConfig](./auth-session.md#revoketokenrequestconfig)

给定 token 的撤销请求。

[Section 2.1](https://tools.ietf.org/html/rfc7009#section-2.1)

RevokeTokenRequest 方法

### `getHeaders()`

支持平台：Android、iOS、Web。

返回：`Headers`

### `getQueryBody()`

支持平台：Android、iOS、Web。

返回：`Record<string, string>`

### `getRequestConfig()`

支持平台：Android、iOS、Web。

返回：`{ clientId: string | undefined, clientSecret: string | undefined, extraHeaders: Record<string, string> | undefined, token: string, tokenTypeHint: TokenTypeHint | undefined }`

### `performAsync(discovery)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `discovery` | [Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<ServiceConfig.DiscoveryDocument, 'revocationEndpoint'\> | 提供方的 `revocationEndpoint`。 |

  

执行 token 撤销请求。

返回：`Promise<boolean>`

### `TokenError`

支持平台：Android、iOS、Web。

类型：Class extends [ResponseError](./auth-session.md#responseerror)

[Section 4.1.2.1](https://tools.ietf.org/html/rfc6749#section-4.1.2.1)

TokenError 属性

### `code`

支持平台：Android、iOS、Web。

类型：`string`

### `description`

支持平台：Android、iOS、Web。

可选 • 类型：`string`

用于帮助客户端开发者理解发生的错误。

### `info`

支持平台：Android、iOS、Web。

可选 • 类型：`any`

### `params`

支持平台：Android、iOS、Web。

类型：`Record<string, string>`

错误的原始结果。

### `uri`

支持平台：Android、iOS、Web。

可选 • 类型：`string`

一个指向人类可读网页的 URI，该网页包含关于该错误的信息，用于向客户端开发者提供错误的附加信息。

### `TokenRequest`

支持平台：Android、iOS、Web。

类型：Class extends [Request](./auth-session.md#request)<T, [TokenResponse](./auth-session.md#tokenresponse)\> implements [TokenRequestConfig](./auth-session.md#tokenrequestconfig)

通用的 token 请求。

TokenRequest 属性

### `grantType`

支持平台：Android、iOS、Web。

类型：[GrantType](./auth-session.md#granttype)

TokenRequest 方法

### `getHeaders()`

支持平台：Android、iOS、Web。

返回：`Headers`

### `getQueryBody()`

支持平台：Android、iOS、Web。

返回：`Record<string, string>`

### `getRequestConfig()`

支持平台：Android、iOS、Web。

返回：`T`

### `performAsync(discovery)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `discovery` | [Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<ServiceConfig.DiscoveryDocument, 'tokenEndpoint'\> |

  

返回：`Promise<TokenResponse>`

### `TokenResponse`

支持平台：Android、iOS、Web。

类型：Class implements [TokenResponseConfig](./auth-session.md#tokenresponseconfig)

Token 响应。

[Section 5.1](https://tools.ietf.org/html/rfc6749#section-5.1)

TokenResponse 属性

### `rawResponse`

支持平台：Android、iOS、Web。

可选 • 类型：`unknown`

包含未经处理的 token 响应。可以用它访问不属于 RFC 6749 的属性。

TokenResponse 方法

### `fromQueryParams(params)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `params` | `Record<string, any>` |

  

从 `AuthRequest` 返回的查询参数创建 `TokenResponse`。

返回：`TokenResponse`

### `getRequestConfig()`

支持平台：Android、iOS、Web。

返回：`TokenResponseConfig`

### `isTokenFresh(token, secondsMargin)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `token` | [Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[TokenResponse](./auth-session.md#tokenresponse), 'expiresIn' \| 'issuedAt'\> |
| `secondsMargin`(optional) | `number` |

  

判断是否必须发起 token 刷新请求来刷新 token

返回：`boolean`

### `refreshAsync(config, discovery)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `config` | [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[TokenRequestConfig](./auth-session.md#tokenrequestconfig), 'grantType' \| 'refreshToken'\> |
| `discovery` | [Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<ServiceConfig.DiscoveryDocument, 'tokenEndpoint'\> |

  

返回：`Promise<TokenResponse>`

### `shouldRefresh()`

支持平台：Android、iOS、Web。

返回：`boolean`

## 方法

### `AuthSession.dismiss()`

支持平台：Android、iOS、Web。

如果有处于活动状态的 `AuthSession`，则取消它。

返回：`void`

### `AuthSession.exchangeCodeAsync(config, discovery)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `config` | [AccessTokenRequestConfig](./auth-session.md#accesstokenrequestconfig) | 用于把授权码换成 token 的配置。 |
| `discovery` | [Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<ServiceConfig.DiscoveryDocument, 'tokenEndpoint'\> | 提供方的 `tokenEndpoint`。 |

  

用授权码换取访问令牌，该令牌可用于从提供方获取数据。

返回：`Promise<TokenResponse>`

返回一个包含有效 `tokenEndpoint` URL 的 discovery 文档。

### `AuthSession.fetchDiscoveryAsync(issuer)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `issuer` | `string` | 要从中获取的 `Issuer` URL。 |

  

从支持自动发现的知名资源提供方获取 `DiscoveryDocument`。

返回：`Promise<DiscoveryDocument>`

返回一个可用于身份验证的 discovery 文档。

### `AuthSession.fetchUserInfoAsync(config, discovery)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `config` | [Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[TokenResponse](./auth-session.md#tokenresponse), 'accessToken'\> | 用户的 `accessToken`，由授权码交换或授权请求返回。 |
| `discovery` | [Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<ServiceConfig.DiscoveryDocument, 'userInfoEndpoint'\> | 提供方的 `userInfoEndpoint`。 |

  

从提供方的 OpenID Connect `userInfoEndpoint`（如果支持）获取通用的用户信息。

返回：`Promise<Record<string, any>>`

> **参见：** [UserInfo](https://openid.net/specs/openid-connect-core-1_0.html#UserInfo)。

### `AuthSession.getCurrentTimeInSeconds()`

支持平台：Android、iOS、Web。

以秒为单位返回当前时间。

返回：`number`

### `AuthSession.getDefaultReturnUrl(urlPath, options)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `urlPath`(optional) | `string` |
| `options`(optional) | [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[CreateURLOptions](./linking.md#createurloptions), 'queryParams'\> |

  

返回：`string`

> **已废弃：** 请改用 `makeRedirectUri()`。

### `AuthSession.getRedirectUrl(path)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `path`(optional) | `string` |

  

获取你的身份验证提供方需要重定向到的 URL。例如：`https://auth.expo.io/@your-username/your-app-slug`。你可以传入一个额外的路径组件，它会被追加到默认重定向 URL 之后。

> **注意** 在原生平台上，这个方法在现有的 React Native 项目中会抛出异常。

返回：`string`

示例

```ts
const url = AuthSession.getRedirectUrl('redirect');

// Managed: https://auth.expo.io/@your-username/your-app-slug/redirect
// Web: https://localhost:19006/redirect
```

### `AuthSession.issuerWithWellKnownUrl(issuer)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `issuer` | `string` |

  

把一个 URL 追加 well known 资源路径和 OpenID connect discovery 文档路径 [https://tools.ietf.org/html/rfc5785](https://tools.ietf.org/html/rfc5785)

返回：`string`

### `AuthSession.loadAsync(config, issuerOrDiscovery)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `config` | [AuthRequestConfig](./auth-session.md#authrequestconfig) | 一个有效的 [`AuthRequestConfig`](./auth-session.md#authrequestconfig)，用于指定使用哪个提供方。 |
| `issuerOrDiscovery` | [IssuerOrDiscovery](./auth-session.md#issuerordiscovery) | 一个已加载的 [`DiscoveryDocument`](./auth-session.md#discoverydocument) 或 issuer URL。（请求授权码时只需要 `authorizationEndpoint`）。 |

  

构建一个 `AuthRequest` 并在返回前完成加载。

返回：`Promise<AuthRequest>`

返回一个 `AuthRequest` 实例，可用于提示用户进行授权。

### `AuthSession.makeRedirectUri(options)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [AuthSessionRedirectUriOptions](./auth-session.md#authsessionredirecturioptions) | 用于配置路径的附加选项。默认值：`{}` |

  

为当前平台和环境创建重定向 url。在现有的 React Native 项目或生产构建中，你需要手动定义将要使用的重定向，因为它无法自动推断。

-   **Web：** 基于当前的 `window.location` 生成路径。对于生产环境的 Web 应用，你也应该把 URL 硬编码。
-   **CNG 项目：** 使用应用配置中的 `scheme` 属性。
-   **现有的 React Native 应用：** 回退到使用 `native` 选项。

返回：`string`

在身份验证请求中使用的 `redirectUri`。

示例

```ts
const redirectUri = makeRedirectUri({
  scheme: 'my-scheme',
  path: 'redirect'
});
// Development Build: my-scheme://redirect
// Expo Go: exp://127.0.0.1:8081/--/redirect
// Web dev: https://localhost:19006/redirect
// Web prod: https://yourwebsite.com/redirect

const redirectUri2 = makeRedirectUri({
  scheme: 'scheme2',
  preferLocalhost: true,
  isTripleSlashed: true,
});
// Development Build: scheme2:///
// Expo Go: exp://localhost:8081
// Web dev: https://localhost:19006
// Web prod: https://yourwebsite.com
```

### `AuthSession.refreshAsync(config, discovery)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `config` | [RefreshTokenRequestConfig](./auth-session.md#refreshtokenrequestconfig) | 用于刷新给定访问令牌的配置。 |
| `discovery` | [Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<ServiceConfig.DiscoveryDocument, 'tokenEndpoint'\> | 提供方的 `tokenEndpoint`。 |

  

刷新访问令牌。

-   如果提供方没有返回 `refresh_token`，那么访问令牌可能无法刷新。
-   如果提供方没有返回 `expires_in`，则假定该 token 不会过期。
-   通过 `TokenResponse.isTokenFresh()` 或 `TokenResponse` 实例上的 `shouldRefresh()` 判断 token 是否需要刷新。

返回：`Promise<TokenResponse>`

返回一个包含有效 `tokenEndpoint` URL 的 discovery 文档。

> **参见：** [Section 6](https://tools.ietf.org/html/rfc6749#section-6)。

### `AuthSession.requestAsync(requestUrl, fetchRequest)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `requestUrl` | `string` |
| `fetchRequest` | [FetchRequest](./auth-session.md#fetchrequest) |

  

返回：`Promise<T>`

### `AuthSession.resolveDiscoveryAsync(issuerOrDiscovery)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `issuerOrDiscovery` | [IssuerOrDiscovery](./auth-session.md#issuerordiscovery) |

  

用于从 issuer 或对象解析 discovery 文档的工具方法。

返回：`Promise<DiscoveryDocument>`

### `AuthSession.revokeAsync(config, discovery)`

支持平台：Android、iOS、Web。

| Parameter | Type | Description |
| --- | --- | --- |
| `config` | [RevokeTokenRequestConfig](./auth-session.md#revoketokenrequestconfig) | 用于撤销 refresh token 或 access token 的配置。 |
| `discovery` | [Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<ServiceConfig.DiscoveryDocument, 'revocationEndpoint'\> | 提供方的 `revocationEndpoint`。 |

  

在提供方处撤销 token。这会使该 token 不可用，实际上要求用户重新登录。

返回：`Promise<boolean>`

当撤销请求完成时解析为 `true`。如果提供方未暴露 `revocationEndpoint` 或请求失败，则以错误拒绝。许多提供方不支持此功能。

## 类型

### `AccessTokenRequestConfig`

支持平台：Android、iOS、Web。

用于把授权码换成访问令牌的配置。

> **参见：** [Section 4.1.3](https://tools.ietf.org/html/rfc6749#section-4.1.3)

类型：[TokenRequestConfig](./auth-session.md#tokenrequestconfig)，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| code | `string` | 从授权服务器收到的授权码。 |
| redirectUri | `string` | 如果 `AuthRequest` 中包含了 `redirectUri` 参数，那么这里也必须提供它。[Section 3.1.2](https://tools.ietf.org/html/rfc6749#section-3.1.2) |

### `AuthDiscoveryDocument`

支持平台：Android、iOS、Web。

类型：[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[DiscoveryDocument](./auth-session.md#discoverydocument), 'authorizationEndpoint'\>

### `AuthErrorConfig`

支持平台：Android、iOS、Web。

类型：[ResponseErrorConfig](./auth-session.md#responseerrorconfig)，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| state(optional) | `string` | 仅在初始请求中使用了 state 时才需要。 |

### `AuthRequestConfig`

支持平台：Android、iOS、Web。

以 JSON 表示一个 OAuth 授权请求。

| Property | Type | Description |
| --- | --- | --- |
| clientId | `string` | 一个唯一字符串，表示客户端提供的注册信息。client identifier 不是密钥；它会暴露给资源所有者，不应单独用于客户端身份验证。client identifier 对授权服务器是唯一的。[Section 2.2](https://tools.ietf.org/html/rfc6749#section-2.2) |
| clientSecret(optional) | `string` | 身份验证提供方提供的 client secret。在客户端上没有安全的方式存储它。[Section 2.3.1](https://tools.ietf.org/html/rfc6749#section-2.3.1) |
| codeChallenge(optional) | `string` | 通过 `CodeChallengeMethod` 从 code verifier 派生而来。[Section 4.2](https://tools.ietf.org/html/rfc7636#section-4.2) |
| codeChallengeMethod(optional) | [CodeChallengeMethod](./auth-session.md#codechallengemethod) | 用于生成 code challenge 的方法。你绝不应该使用 `Plain`，因为它不足以提供安全的校验。默认值：`CodeChallengeMethod.S256` |
| extraParams(optional) | `Record<string, string>` | 会被添加到查询字符串的额外查询参数。 |
| prompt(optional) | [Prompt](./auth-session.md#prompt) \| [Prompt[]](https://docs.expo.dev/versions/latest/sdk/auth-session.md#prompt) | 告知服务器是否应提示用户重新登录或重新授权同意。这可以用于在用户已登录后弹出切换账号的对话框。[Section 3.1.2.1](https://openid.net/specs/openid-connect-core-1_0.html#AuthorizationRequest) |
| redirectUri | `string` | 与资源所有者完成交互后，服务器将重定向到这个 URI。进一步了解 [Expo 中的链接](https://docs.expo.dev/linking/overview.md)。[Section 3.1.2](https://tools.ietf.org/html/rfc6749#section-3.1.2) |
| responseType(optional) | [ResponseType](./auth-session.md#responsetype) \| string | 指定授权服务器返回的内容。[Section 3.1.1](https://tools.ietf.org/html/rfc6749#section-3.1.1)。默认值：`ResponseType.Code` |
| scopes(optional) | `string[]` | 请求访问权限的字符串列表。[Section 3.3](https://tools.ietf.org/html/rfc6749#section-3.3) |
| state(optional) | `string` | 用于防御 [跨站请求伪造](https://tools.ietf.org/html/rfc6749#section-10.12)。 |
| usePKCE(optional) | `boolean` | 是否应使用 [Proof Key for Code Exchange](https://oauth.net/2/pkce/)。默认值：`true` |

### `AuthRequestPromptOptions`

支持平台：Android、iOS、Web。

传给 `AuthRequest` 的 `promptAsync()` 方法的选项。可用于配置 Web 浏览器的外观和行为。

类型：[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[AuthSessionOpenOptions](./webbrowser.md#authsessionopenoptions), 'windowFeatures'\>，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| url(optional) | `string` | 提示用户时打开的 URL。这通常应在内部定义，大多数情况下保持为 `undefined`。 |
| windowFeatures(optional) | [WebBrowserWindowFeatures](./webbrowser.md#webbrowserwindowfeatures) | 支持平台：Web。与 `window.open()` 一起使用的特性。 |

### `AuthSessionRedirectUriOptions`

支持平台：Android、iOS、Web。

传给 `makeRedirectUri` 的选项。

| Property | Type | Description |
| --- | --- | --- |
| isTripleSlashed(optional) | `boolean` | URI 应使用三斜杠 `scheme:///path` 还是双斜杠 `scheme://path`。默认为 `false`。 |
| native(optional) | `string` | 在现有 React Native 项目和生产构建中手动指定的 scheme。优先级高于所有其他属性。你必须定义在自定义构建的原生应用或生产构建中将使用的 URI scheme。该值应与你的原生应用的 URI scheme 一致。你可以用 `npx uri-scheme list` 查看一致性。 |
| path(optional) | `string` | 可选的、要追加到 URI 的路径。它不会被添加到 `native` 中。 |
| preferLocalhost(optional) | `boolean` | 尝试把 Expo 服务器 IP 地址转换为 localhost。当你的 IP 经常变化时，这对测试很有用，仅适用于 iOS 模拟器。默认值：`false` |
| queryParams(optional) | `Record<string, string \| undefined>` | 可选的、必须内置于你的原生应用的原生 scheme URI 协议 `<scheme>://`。 |
| scheme(optional) | `string` | 必须内置于你的原生应用的 URI 协议 `<scheme>://`。 |

### `AuthSessionResult`

支持平台：Android、iOS、Web。

授权请求完成后返回的对象。

-   如果用户关闭浏览器取消了身份验证会话，结果为 `{ type: 'cancel' }`。
-   如果通过 `AuthSession.dismiss()` 手动关闭了身份验证，结果为 `{ type: 'dismiss' }`。
-   如果身份验证流程成功，结果为 `{ type: 'success', params: Object, event: Object }`。
-   如果身份验证流程返回错误，结果为 `{ type: 'error', params: Object, error: string, event: Object }`。

类型：形如下面的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| type | `'cancel' \| 'dismiss' \| 'opened' \| 'locked'` | 身份验证是如何完成的。 |

或者形如下面的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| authentication | [TokenResponse](./auth-session.md#tokenresponse) \| null | 当身份验证以 `access_token` 属性结束时返回。 |
| error(optional) | [AuthError](./auth-session.md#autherror) \| null | 如果身份验证以 `error` 类型失败，则可能存在的错误。 |
| errorCode | `string \| null` | 已废弃：旧的错误码查询参数，请改用 error。 |
| params | `Record<string, string>` | 来自 `url` 的查询参数，以对象形式表示。 |
| type | `'error' \| 'success'` | 身份验证是如何完成的。 |
| url | `string` | 已打开的授权 URL |

### `DiscoveryDocument`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| authorizationEndpoint(optional) | `string` | 用于与资源所有者交互并获取授权许可。[Section 3.1](https://tools.ietf.org/html/rfc6749#section-3.1) |
| discoveryDocument(optional) | [ProviderMetadata](./auth-session.md#providermetadata) | 关于提供方的所有元数据。 |
| endSessionEndpoint(optional) | `string` | OP 上的 URL，RP 可以向其执行重定向，以请求在 OP 上注销该最终用户。[OPMetadata](https://openid.net/specs/openid-connect-session-1_0-17.html#OPMetadata) |
| registrationEndpoint(optional) | `string` | OP 的 [动态客户端注册](https://openid.net/specs/openid-connect-discovery-1_0.html#OpenID.Registration)端点的 URL。 |
| revocationEndpoint(optional) | `string` | 用于撤销 token（通常用于登出）。规范要求提供撤销端点，但有些提供方（例如 Spotify）不支持。[Section 2.1](https://tools.ietf.org/html/rfc7009#section-2.1) |
| tokenEndpoint(optional) | `string` | 客户端通过出示其授权许可或 refresh token 来获取访问令牌时使用。除隐式授权类型外（因为访问令牌是直接签发的），每个授权许可都会使用 token endpoint。[Section 3.2](https://tools.ietf.org/html/rfc6749#section-3.2) |
| userInfoEndpoint(optional) | `string` | OP 的 UserInfo 端点 URL，用于返回已通过身份验证的用户的信息。[UserInfo](https://openid.net/specs/openid-connect-core-1_0.html#UserInfo) |

> **已废弃：** 参见 [Facebook 身份验证](https://docs.expo.dev/guides/facebook-authentication.md)。

### `FacebookAuthRequestConfig`

支持平台：Android、iOS、Web。

类型：[ProviderAuthRequestConfig](./auth-session.md#providerauthrequestconfig)，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| androidClientId(optional) | `string` | 用于开发构建和现有 React Native 项目的 Android 原生 client ID。 |
| iosClientId(optional) | `string` | 用于开发构建和现有 React Native 项目的 iOS 原生 client ID。 |
| webClientId(optional) | `string` | 用于浏览器的 Expo web client ID。 |

### `FetchRequest`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| body(optional) | `Record<string, string>` | - |
| dataType(optional) | `string` | - |
| headers(optional) | [Headers](./auth-session.md#headers) | - |
| method(optional) | `string` | - |

> **已废弃：** 参见 [Google 身份验证](https://docs.expo.dev/guides/google-authentication.md)。

### `GoogleAuthRequestConfig`

支持平台：Android、iOS、Web。

类型：[ProviderAuthRequestConfig](./auth-session.md#providerauthrequestconfig)，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| androidClientId(optional) | `string` | 用于生产构建和现有 React Native 项目的 Android 原生 client ID。 |
| iosClientId(optional) | `string` | 用于生产构建、现有 React Native 项目和开发构建的 iOS 原生 client ID。 |
| language(optional) | `string` | 语言代码，形式为 ISO 3166-1 alpha-2 区域代码，例如 'it' 或 'pt-PT'。 |
| loginHint(optional) | `string` | 如果事先知道用户的邮箱地址，可以提供它作为默认选项。如果用户过去已批准过此应用的访问权限，那么身份验证可能会在没有任何进一步交互的情况下返回。 |
| selectAccount(optional) | `boolean` | 当为 `true` 时，服务会允许用户在账号之间切换（如果可能）。默认值：`false.` |
| shouldAutoExchangeCode(optional) | `boolean` | hook 是否应自动把响应码换成身份验证 token。在使用 `ResponseType.Code`（默认值）时，在已安装的应用（Android、iOS）上默认为 `true`。 |
| webClientId(optional) | `string` | 用于浏览器的 Expo web client ID。 |

### `Headers`

支持平台：Android、iOS、Web。

类型：`Record<string, string>`，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| Accept(optional) | `string` | - |
| Authorization(optional) | `string` | - |
| Content-Type | `string` | - |

### `Issuer`

支持平台：Android、iOS、Web。

使用 `https` scheme 的 URL，不带查询参数或片段组件，由 OP 声明为其 Issuer Identifier。

类型：`string`

### `IssuerOrDiscovery`

支持平台：Android、iOS、Web。

字面量类型：`union`

可接受的值：[Issuer](./auth-session.md#issuer) | [DiscoveryDocument](./auth-session.md#discoverydocument)

### `PromptMethod(options)`

支持平台：Android、iOS、Web。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [AuthRequestPromptOptions](./auth-session.md#authrequestpromptoptions) |

返回：

[Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[AuthSessionResult](./auth-session.md#authsessionresult)\>

### `ProviderAuthRequestConfig`

支持平台：Android、iOS、Web。

类型：[AuthRequestConfig](./auth-session.md#authrequestconfig)，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| language(optional) | `string` | 登录界面的语言，形式为 ISO 639-1 语言代码，可选地后接一个短横线和 ISO 3166-1 alpha-2 区域代码，例如 'it' 或 'pt-PT'。仅当该值与系统默认值（可通过 expo-localization 获取）不同时才设置此值。 |

### `ProviderMetadata`

支持平台：Android、iOS、Web。

OpenID 提供方拥有描述其配置的元数据。[ProviderMetadata](https://openid.net/specs/openid-connect-discovery-1_0.html#ProviderMetadata)

类型：`Record<string, string | boolean | string[]>` [ProviderMetadataEndpoints](./auth-session.md#providermetadataendpoints)，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| backchannel_logout_session_supported(optional) | `boolean` | - |
| backchannel_logout_supported(optional) | `boolean` | - |
| check_session_iframe(optional) | `string` | - |
| claim_types_supported(optional) | `string[]` | OpenID 提供方支持的 Claim 类型列表。 |
| claims_locales_supported(optional) | `string[]` | 返回的 Claims 值所支持的语言和文字。 |
| claims_parameter_supported(optional) | `boolean` | 布尔值，指定 OP 是否支持使用 claims 参数，`true` 表示支持。默认值：`false` |
| claims_supported(optional) | `string[]` | OpenID 提供方可能为之提供值的 Claim 名称列表。请注意，出于隐私或其他原因，这可能不是详尽列表。 |
| code_challenge_methods_supported(optional) | [CodeChallengeMethod[]](https://docs.expo.dev/versions/latest/sdk/auth-session.md#codechallengemethod) | - |
| display_values_supported(optional) | `string[]` | OpenID 提供方支持的 `display` 参数值列表。 |
| frontchannel_logout_session_supported(optional) | `boolean` | - |
| frontchannel_logout_supported(optional) | `boolean` | - |
| grant_types_supported(optional) | `string[]` | JSON 数组，包含此 OP 支持的 OAuth 2.0 Grant Type 值列表。动态 OpenID 提供方必须支持 authorization_code 和 implicit Grant Type 值，并可以支持其他 Grant Type。如果省略，默认值为 ["authorization_code", "implicit"]。 |
| id_token_signing_alg_values_supported(optional) | `string[]` | JSON 数组，包含 OP 为 ID Token 编码 JWT 中的 Claims 所支持的 JWS 签名算法（alg 值）列表。必须包含算法 RS256。 |
| jwks_uri(optional) | `string` | OP 的 JSON Web Key Set [JWK](https://openid.net/specs/openid-connect-discovery-1_0.html#JWK) 文档的 URL。 |
| op_policy_uri(optional) | `string` | OpenID 提供方向注册客户端的用户提供的 URL，用于阅读 OP 关于依赖方可以如何使用 OP 所提供数据的要求。注册流程若获得该 URL，应向注册客户端的用户显示它。 |
| op_tos_uri(optional) | `string` | OpenID 提供方向注册客户端的用户提供的 URL，用于阅读 OpenID 提供方的服务条款。若获得该 URL，注册流程应向注册客户端的用户显示它。 |
| request_parameter_supported(optional) | `boolean` | 布尔值，指定 OP 是否支持使用 request 参数，`true` 表示支持。默认值：`false` |
| request_uri_parameter_supported(optional) | `boolean` | OP 是否支持使用 `request_uri` 参数，`true` 表示支持。默认值：`true` |
| require_request_uri_registration(optional) | `boolean` | OP 是否要求所使用的 `request_uri` 值必须事先通过 `request_uris` 注册参数注册。当该值为 `true` 时需要预先注册。默认值：`false` |
| response_modes_supported(optional) | `string[]` | JSON 数组，包含此 OP 支持的 OAuth 2.0 `response_mode` 值列表，如 [OAuth 2.0 Multiple Response Type Encoding Practices](https://openid.net/specs/openid-connect-discovery-1_0.html#OAuth.Responses) 中所规定。如果省略，动态 OpenID 提供方的默认值为 `["query", "fragment"]`。 |
| response_types_supported(optional) | `string[]` | JSON 数组，包含此 OP 支持的 OAuth 2.0 `response_type` 值列表。动态 OpenID 提供方必须支持 `code`、`id_token` 以及 `token` `id_token` Response Type 值 |
| scopes_supported(optional) | `string[]` | JSON 数组，包含此服务器支持的 OAuth 2.0 [RFC6749](https://openid.net/specs/openid-connect-discovery-1_0.html#RFC6749) scope 值。 |
| service_documentation(optional) | `string` | 指向一个页面的 URL，该页面包含开发人员在使用 OpenID 提供方时可能想了解或需要了解的人类可读信息。特别是，如果 OpenID 提供方不支持动态客户端注册，则该文档中需要提供如何注册客户端的信息。 |
| subject_types_supported(optional) | `string[]` | JSON 数组，包含此 OP 支持的 Subject Identifier 类型列表。有效类型包括 `pairwise` 和 `public`。 |
| token_endpoint_auth_methods_supported(optional) | `('client_secret_post' \| 'client_secret_basic' \| 'client_secret_jwt' \| 'private_key_jwt' \| string)[]` | 此 Token Endpoint 支持的客户端身份验证方法列表。如果省略，默认值为 `['client_secret_basic']` |
| ui_locales_supported(optional) | `string[]` | 用户界面所支持的语言和文字，以 [BCP47](https://openid.net/specs/openid-connect-discovery-1_0.html#RFC5646) 语言标记值的 JSON 数组表示。 |

### `ProviderMetadataEndpoints`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| authorization_endpoint | `string` | OP 的 OAuth 2.0 授权端点的 URL。 |
| device_authorization_endpoint(optional) | `string` | - |
| end_session_endpoint(optional) | `string` | - |
| introspection_endpoint(optional) | `string` | - |
| issuer(optional) | [Issuer](./auth-session.md#issuer) | - |
| registration_endpoint(optional) | `string` | - |
| revocation_endpoint(optional) | `string` | - |
| token_endpoint | `string` | OP 的 OAuth 2.0 令牌端点的 URL。除仅使用隐式流程的情况外，此项为必需。 |
| userinfo_endpoint(optional) | `string` | OP 的 UserInfo 端点的 URL。 |

### `RefreshTokenRequestConfig`

支持平台：Android、iOS、Web。

用于请求 token 刷新或授权码交换的配置。

> **参见：** [Section 6](https://tools.ietf.org/html/rfc6749#section-6)

类型：[TokenRequestConfig](./auth-session.md#tokenrequestconfig)，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| refreshToken(optional) | `string` | 签发给客户端的 refresh token。 |

### `ResponseErrorConfig`

支持平台：Android、iOS、Web。

服务器响应错误。

类型：`Record<string, any>`，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| error | `string` | 错误码 |
| error_description(optional) | `string` | 附加信息 |
| error_uri(optional) | `string` | 关于该错误更多信息的 URI |

### `RevokeTokenRequestConfig`

支持平台：Android、iOS、Web。

用于撤销 token 的配置。

> **参见：** [Section 2.1](https://tools.ietf.org/html/rfc7009#section-2.1)

类型：[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[TokenRequestConfig](./auth-session.md#tokenrequestconfig)\>，并扩展了：

| Property | Type | Description |
| --- | --- | --- |
| token | `string` | 客户端想要撤销的 token。[Section 3.1](https://tools.ietf.org/html/rfc6749#section-3.1) |
| tokenTypeHint(optional) | [TokenTypeHint](./auth-session.md#tokentypehint) | 关于为撤销而提交的 token 类型的提示。[Section 3.2](https://tools.ietf.org/html/rfc6749#section-3.2) |

### `ServerTokenResponseConfig`

支持平台：Android、iOS、Web。

token 响应后由服务器返回的对象。

| Property | Type | Description |
| --- | --- | --- |
| access_token | `string` | - |
| expires_in(optional) | `number` | - |
| id_token(optional) | `string` | - |
| issued_at(optional) | `number` | - |
| refresh_token(optional) | `string` | - |
| scope(optional) | `string` | - |
| token_type(optional) | [TokenType](./auth-session.md#tokentype) | - |

### `TokenRequestConfig`

支持平台：Android、iOS、Web。

用于请求 token 刷新、撤销或授权码交换的配置。

| Property | Type | Description |
| --- | --- | --- |
| clientId | `string` | 一个唯一字符串，表示客户端提供的注册信息。client identifier 不是密钥；它会暴露给资源所有者，不应单独用于客户端身份验证。client identifier 对授权服务器是唯一的。[Section 2.2](https://tools.ietf.org/html/rfc6749#section-2.2) |
| clientSecret(optional) | `string` | 身份验证提供方提供的 client secret。在客户端上没有安全的方式存储它。[Section 2.3.1](https://tools.ietf.org/html/rfc6749#section-2.3.1) |
| extraHeaders(optional) | `Record<string, string>` | 会被添加到请求 HTTP 头中的额外 HTTP 头参数。 |
| extraParams(optional) | `Record<string, string>` | 会被添加到查询字符串的额外查询参数。 |
| scopes(optional) | `string[]` | 请求访问权限的字符串列表。[Section 3.3](https://tools.ietf.org/html/rfc6749#section-3.3) |

### `TokenResponseConfig`

支持平台：Android、iOS、Web。

| Property | Type | Description |
| --- | --- | --- |
| accessToken | `string` | 授权服务器签发的访问令牌。[Section 4.2.2](https://tools.ietf.org/html/rfc6749#section-4.2.2) |
| expiresIn(optional) | `number` | 访问令牌的有效期，以秒为单位。例如，值 `3600` 表示访问令牌将在生成响应之后一小时过期。如果省略，授权服务器应通过其他方式提供过期时间，或说明默认值。[Section 4.2.2](https://tools.ietf.org/html/rfc6749#section-4.2.2) |
| idToken(optional) | `string` | 与已通过身份验证的会话关联的 ID Token 值。[TokenResponse](https://openid.net/specs/openid-connect-core-1_0.html#TokenResponse) |
| issuedAt(optional) | `number` | 客户端收到该令牌的时间，以秒为单位。 |
| refreshToken(optional) | `string` | refresh token，可用于使用同一授权许可获取新的访问令牌。[Section 5.1](https://tools.ietf.org/html/rfc6749#section-5.1) |
| scope(optional) | `string` | 访问令牌的 scope。仅当它与客户端请求的 scope 不同时才需要。[Section 3.3](https://tools.ietf.org/html/rfc6749#section-3.3) |
| state(optional) | `string` | 如果客户端授权请求中存在 "state" 参数，则此项为必需。即从客户端收到的确切值。[Section 4.2.2](https://tools.ietf.org/html/rfc6749#section-4.2.2) |
| tokenType(optional) | [TokenType](./auth-session.md#tokentype) | 签发的令牌类型。该值不区分大小写。[Section 7.1](https://tools.ietf.org/html/rfc6749#section-7.1) |

### `TokenType`

支持平台：Android、iOS、Web。

字面量类型：`string`

访问令牌类型。

> **参见：** [Section 7.1](https://tools.ietf.org/html/rfc6749#section-7.1)

可接受的值：`'bearer'` | `'mac'`

## 枚举

### `CodeChallengeMethod`

支持平台：Android、iOS、Web。

#### `Plain`

`CodeChallengeMethod.Plain = "plain"`

不应使用。如果使用，code verifier 会原样发送到服务器。

#### `S256`

`CodeChallengeMethod.S256 = "S256"`

转换 code verifier 的默认且推荐的方法。

-   把 code verifier 转换为 ASCII。
-   使用加密方法 SHA256 生成该字符串的摘要。
-   把摘要转换为 Base64 并进行 URL 编码。

### `GrantType`

支持平台：Android、iOS、Web。

用于动态客户端注册和授权请求的 Grant type 值。

> **参见：** [Appendix A.10](https://tools.ietf.org/html/rfc6749#appendix-A.10)

#### `AuthorizationCode`

`GrantType.AuthorizationCode = "authorization_code"`

用于用一个授权码换取一个或多个令牌。

[Section 4.1.3](https://tools.ietf.org/html/rfc6749#section-4.1.3)

#### `ClientCredentials`

`GrantType.ClientCredentials = "client_credentials"`

用于客户端凭据流程。

[Section 4.4.2](https://tools.ietf.org/html/rfc6749#section-4.4.2)

#### `Implicit`

`GrantType.Implicit = "implicit"`

用于获取访问令牌。

[Section 4.2](https://tools.ietf.org/html/rfc6749#section-4.2)

#### `RefreshToken`

`GrantType.RefreshToken = "refresh_token"`

用于用一个 refresh token 换取新的令牌。

[Section 6](https://tools.ietf.org/html/rfc6749#section-6)

### `Prompt`

支持平台：Android、iOS、Web。

告知服务器是否应提示用户重新登录或重新授权同意。这可以用于在用户已登录后弹出切换账号的对话框。你应该优先使用它，而不是清除 cookie（在 iOS 上大多无法做到）。

> **参见：** [Section 3.1.2.1](https://openid.net/specs/openid-connect-core-1_0.html#AuthorizationRequest)。

#### `Consent`

`Prompt.Consent = "consent"`

服务器应在向客户端返回信息之前请求用户授权同意。如果无法获得同意，它必须返回错误，通常是 `consent_required`。

#### `Login`

`Prompt.Login = "login"`

服务器应提示用户重新进行身份验证。如果无法对最终用户重新进行身份验证，它必须返回错误，通常是 `login_required`。

#### `None`

`Prompt.None = "none"`

服务器不得显示任何身份验证或授权同意 UI。可用于检查是否存在已有的身份验证或授权同意。如果用户尚未通过身份验证，或客户端未对所请求的 claims 预先配置授权同意，或不满足处理请求的其他条件，则会返回错误。错误码通常是 `login_required`、`interaction_required`，或 [Section 3.1.2.6](https://openid.net/specs/openid-connect-core-1_0.html#AuthError) 中定义的其他错误码。

#### `SelectAccount`

`Prompt.SelectAccount = "select_account"`

服务器应提示用户选择一个账号。可用于切换账号。如果无法获得用户做出的账号选择，它必须返回错误，通常是 `account_selection_required`。

### `ResponseType`

支持平台：Android、iOS、Web。

客户端通过 response type 告知授权服务器所需的授权类型。

> **参见：** [Section 3.1.1](https://tools.ietf.org/html/rfc6749#section-3.1.1)。

#### `Code`

`ResponseType.Code = "code"`

用于按 [Section 4.1.1](https://tools.ietf.org/html/rfc6749#section-4.1.1) 所述请求授权码。

#### `IdToken`

`ResponseType.IdToken = "id_token"`

一种自定义注册类型，用于从 Google OAuth 获取 `id_token`。

#### `Token`

`ResponseType.Token = "token"`

用于按 [Section 4.2.1](https://tools.ietf.org/html/rfc6749#section-4.2.1) 所述请求访问令牌（隐式授权）。

### `TokenTypeHint`

支持平台：Android、iOS、Web。

关于为撤销而提交的 token 类型的提示。如果未包含，服务器应尝试推断 token 类型。

> **参见：** [Section 2.1](https://tools.ietf.org/html/rfc7009#section-2.1)

#### `AccessToken`

`TokenTypeHint.AccessToken = "access_token"`

访问令牌。

[Section 1.4](https://tools.ietf.org/html/rfc6749#section-1.4)

#### `RefreshToken`

`TokenTypeHint.RefreshToken = "refresh_token"`

刷新令牌。

[Section 1.5](https://tools.ietf.org/html/rfc6749#section-1.5)

## 高级用法

### 在 Linking 处理器中过滤掉 AuthSession 事件

你可能出于很多原因需要处理传入应用的链接，例如推送通知或常规的深度链接（你可以在 [Linking](https://docs.expo.dev/linking/overview.md) 中进一步了解）；身份验证重定向只是深度链接的一种，而 `AuthSession` 会为你处理这类特定链接。在你自己的 `Linking.addEventListener` 处理器中，可以通过检查 URL 是否包含 `+expo-auth-session` 字符串来过滤掉由 `AuthSession` 处理的深度链接 —— 如果包含，你就可以忽略它。这样可行是因为 `AuthSession` 会把 `+expo-auth-session` 添加到默认的 `returnUrl`；不过，如果你提供了自己的 `returnUrl`，可能需要考虑添加类似的标识符，以便从其他处理器中过滤掉 `AuthSession` 事件。

### 配合 React Navigation 使用

如果你在 React Navigation 中使用深度链接，仅通过 `Linking.addEventListener` 过滤是不够的，因为深度链接的[处理方式不同](https://reactnavigation.org/docs/configuring-links/#advanced-cases)。要过滤这些事件，请改用另一种方式：在你的 linking 配置中添加自定义的 `getStateFromPath` 函数，然后按上面描述的相同方式按 URL 过滤。
