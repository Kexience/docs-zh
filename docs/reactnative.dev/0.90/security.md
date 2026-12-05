---
source_url: https://reactnative.dev/docs/security
source_hash: sha256:595b81751f49e596337a2d9c270ddbf5601809d730bd091556a969baa7d71e2c
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 安全

在构建应用时，安全常常被忽视。确实，要构建完全无法攻破的软件是不可能的 —— 我们至今也没发明出完全无法攻破的锁（毕竟银行金库仍然会被撬开）。然而，成为恶意攻击受害者或暴露安全漏洞的概率，与你在保护应用免受这类事件上所愿投入的努力成反比。普通挂锁虽然可以被撬开，但比起一个柜子挂钩，它仍然难对付得多！

![ ](https://reactnative.dev/docs/assets/d_security_chart.svg)

在本指南中，你将了解存储敏感信息、身份验证、网络安全方面的最佳实践，以及一些有助于保护应用安全的工具。这不是一份起飞前检查清单 —— 而是一份选项清单，每一项都能进一步保护你的应用和用户。

## 存储敏感信息

绝不要把敏感的 API 密钥存储在应用代码中。代码中包含的任何内容都可能被检查应用 bundle 的人以纯文本形式访问。像 [react-native-dotenv](https://github.com/goatandsheep/react-native-dotenv) 和 [react-native-config](https://github.com/luggit/react-native-config/) 这样的工具非常适合添加 API 端点这类与运行环境相关的变量，但它们不应与服务器端的环境变量混淆，后者往往包含机密和 API 密钥。

如果你确实需要 API 密钥或机密来从应用访问某些资源，最安全的处理方式是在应用和资源之间构建一个编排层。这可以是一个无服务函数（例如使用 AWS Lambda 或 Google Cloud Functions），由它带上所需的 API 密钥或机密来转发请求。服务器端代码中的机密不会像应用代码中的机密那样被 API 消费方访问到。

**对于持久化的用户数据，要根据其敏感程度选择合适的存储类型。** 随着应用被使用，你常常会发现在设备上保存数据是必要的，无论是为了支持离线使用应用、减少网络请求，还是在会话之间保存用户的访问令牌，让他们不必每次使用应用都重新认证。

:::info
**持久化与非持久化** —— 持久化数据会被写入设备磁盘，这使得你的应用在多次启动之间都能读取这些数据，而无需再发一次网络请求去获取，也不必让用户重新输入。但这也可能让这些数据更容易被攻击者访问。非持久化数据从不写入磁盘 —— 因此没有数据可供访问！
:::

### Async Storage

[Async Storage](https://github.com/react-native-async-storage/async-storage) 是一个由社区维护的 React Native 模块，提供异步的、未加密的键值存储。Async Storage 不在应用之间共享：每个应用都有自己的沙盒环境，无法访问其他应用的数据。

| **应**在以下情况使用 async storage        | **不要**把 async storage 用于 |
| ----------------------------------------- | ----------------------------- |
| 跨应用运行持久化非敏感数据                | 令牌存储                      |
| 持久化 Redux state                        | 机密                          |
| 持久化 GraphQL state                      |                               |
| 存储应用级全局变量                        |                               |

#### 开发者笔记

#### Web

:::note
Async Storage 是 Web 上 Local Storage 在 React Native 中的对应物
:::

### 安全存储

React Native 不自带任何存储敏感数据的方式。不过，Android 和 iOS 平台已有现成的解决方案。

#### iOS - Keychain Services

[Keychain Services](https://developer.apple.com/documentation/security/keychain_services) 让你能为用户安全地存储一小块一小块的敏感信息。它非常适合存放证书、令牌、密码以及其他任何不该放进 Async Storage 的敏感信息。

#### Android - 加密的 Shared Preferences

[Shared Preferences](https://developer.android.com/reference/android/content/SharedPreferences) 是 Android 上对应于持久化键值数据存储的方案。**Shared Preferences 中的数据默认不加密**，但 [Encrypted Shared Preferences](https://developer.android.com/topic/security/data) 为 Android 包装了 Shared Preferences 类，并自动加密键和值。

#### Android - Keystore

[Android Keystore](https://developer.android.com/training/articles/keystore) 系统让你把加密密钥存放在容器中，从而更难以从设备中提取出来。

要使用 iOS Keychain services 或 Android 加密的 Shared Preferences，你可以自己写一个桥，也可以自行承担风险使用一个为你包装它们并提供统一 API 的库。可以考虑这些库：

- [expo-secure-store](https://docs.expo.dev/versions/latest/sdk/securestore/)
- [react-native-keychain](https://github.com/oblador/react-native-keychain)

:::warning[注意]
**当心无意中存储或暴露敏感信息。** 这可能意外发生，例如把敏感的表单数据保存在 redux state 中，并把整棵 state 树持久化到 Async Storage。或者把用户令牌和个人信息发送给 Sentry、Crashlytics 这类应用监控服务。
:::

## 身份验证与深度链接

![ ](https://reactnative.dev/docs/assets/d_security_deep-linking.svg)

移动应用有一个 Web 上不存在的独特漏洞：**深度链接**。深度链接是一种从外部来源把数据直接发送给原生应用的方式。深度链接看起来像 `app://`，其中 `app` 是你的应用 scheme，而 // 之后的任何内容都可以在内部用于处理该请求。

例如，如果你在构建一个电商应用，可以用 `app://products/1` 深度链接到你的应用，并打开 id 为 1 的商品的详情页。你可以把它们看作类似 Web 上的 URL，但有一个关键区别：

深度链接并不安全，你绝不应该在其中发送任何敏感信息。

深度链接不安全的原因在于，没有集中注册 URL scheme 的方法。作为应用开发者，你几乎可以使用任何你选择的 URL scheme：在 iOS 上[在 Xcode 中配置它](https://developer.apple.com/documentation/uikit/inter-process_communication/allowing_apps_and_websites_to_link_to_your_content/defining_a_custom_url_scheme_for_your_app)，或在 Android 上[添加一个 intent](https://developer.android.com/training/app-links/deep-linking)。

没有什么能阻止恶意应用也注册同一个 scheme 来劫持你的深度链接，从而获取你链接中包含的数据。发送 `app://products/1` 这样的内容并无危害，但发送令牌就是安全问题。

当操作系统在打开链接时有两个或更多应用可选，Android 会向用户显示[消歧对话框](https://developer.android.com/training/basics/intents/sending#disambiguation-dialog)，请他们选择用哪个应用打开该链接。然而在 iOS 上，操作系统会替你做选择，用户完全不会察觉。Apple 在后续的 iOS 版本（iOS 11）中采取了措施来解决这个问题，实行先到先得原则，不过该漏洞仍可能以其他方式被利用，你可以在[这里](https://thehackernews.com/2019/07/ios-custom-url-scheme.html)了解更多。使用[通用链接](https://developer.apple.com/ios/universal-links/)可以在 iOS 上安全地链接到应用内的内容。

### OAuth2 与重定向

OAuth2 身份验证协议如今极其流行，被誉为最完整、最安全的协议。OpenID Connect 协议同样基于它。在 OAuth2 中，用户被要求通过第三方进行身份验证。成功完成后，该第三方会带着一个验证码重定向回发起请求的应用，该验证码可以换取 JWT —— 即 [JSON Web Token](https://jwt.io/introduction/)。JWT 是一种在 Web 上各方之间安全传输信息的开放标准。

在 Web 上，这个重定向步骤是安全的，因为 Web 上的 URL 保证是唯一的。这对应用并不成立，因为如前所述，没有集中注册 URL scheme 的方法！为了解决这一安全问题，必须通过 PKCE 增加一项额外校验。

[PKCE](https://oauth.net/2/pkce/) 读作 "Pixy"，代表 Proof of Key Code Exchange，是 OAuth 2 规范的一个扩展。它增加了一层额外的安全性，用于验证身份验证请求和令牌交换请求来自同一个客户端。PKCE 使用 [SHA 256](https://www.movable-type.co.uk/scripts/sha256.html) 加密哈希算法。SHA 256 会为任意大小的文本或文件生成唯一的"签名"，但它是：

- 无论输入文件多大，长度始终相同
- 保证对相同输入始终产生相同结果
- 单向的（也就是说，你无法反推出原始输入）

现在你有两个值：

- **code_verifier** —— 由客户端生成的一大串随机字符串
- **code_challenge** —— code_verifier 的 SHA 256

在最初的 `/authorize` 请求中，客户端还会发送它在内存中保存的 `code_verifier` 对应的 `code_challenge`。在授权请求正确返回后，客户端还会发送用于生成 `code_challenge` 的 `code_verifier`。随后 IDP 会计算 `code_challenge`，检查它是否与最初 `/authorize` 请求中所设置的一致，只有在值匹配时才发送访问令牌。

这保证了只有触发初始授权流程的那个应用才能成功把验证码换成 JWT。因此即使恶意应用获取了验证码，它本身也无法使用。要看实际效果，请查看[这个示例](https://aaronparecki.com/oauth-2-simplified/#mobile-apps)。

原生 OAuth 可以考虑使用 [react-native-app-auth](https://github.com/FormidableLabs/react-native-app-auth)。React-native-app-auth 是一个与 OAuth2 提供方通信的 SDK。它包装了原生的 [AppAuth-iOS](https://github.com/openid/AppAuth-iOS) 和 [AppAuth-Android](https://github.com/openid/AppAuth-Android) 库，并且可以支持 PKCE。

:::note
`react-native-app-auth` 只有在你的身份提供方（IDP）支持 PKCE 时才能支持 PKCE。
:::

![OAuth2 with PKCE](https://reactnative.dev/docs/assets/diagram_pkce.svg)

## 网络安全

你的 API 应始终使用 [SSL 加密](https://www.ssl.com/faqs/faq-what-is-ssl/)。SSL 加密可防止所请求的数据在离开服务器之后、到达客户端之前被以明文读取。你知道某个端点是安全的，因为它以 `https://` 开头而不是 `http://`。

### SSL 固定（SSL Pinning）

使用 https 端点仍可能让你的数据面临被截获的风险。使用 https 时，只有当服务器能提供由客户端预装的受信任证书颁发机构签名的有效证书，客户端才会信任它。攻击者可以利用这一点：往用户设备上安装一个恶意的根 CA 证书，这样客户端就会信任所有由该攻击者签名的证书。因此，仅依赖证书仍可能让你面临[中间人攻击](https://en.wikipedia.org/wiki/Man-in-the-middle_attack)。

**SSL 固定**是一种可在客户端使用的技术，用于避免这种攻击。它的原理是在开发期间把一份受信任证书列表嵌入（或固定）到客户端中，这样只有用其中某个受信任证书签名的请求才会被接受，任何自签名证书都不会被接受。

:::warning[注意]
使用 SSL 固定时，你应当留意证书过期问题。证书每 1-2 年就会过期，一旦过期，就需要在应用和服务器上同时更新。服务器上的证书一更新，任何内嵌了旧证书的应用都会停止工作。
:::

## 小结

处理安全问题没有万无一失的方法，但只要用心投入、勤勉尽责，就能显著降低应用中发生安全漏洞的可能性。请在安全上的投入与应用中所存数据的敏感程度、用户数量，以及黑客获取用户账户后能造成的损害相匹配。并且记住：访问从未被请求过的信息，要难得多。
