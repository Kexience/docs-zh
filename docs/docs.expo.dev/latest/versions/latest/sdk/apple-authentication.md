---
source_url: https://docs.expo.dev/versions/latest/sdk/apple-authentication
source_hash: sha256:57bd4fe36df1ffcda440515079ef2ab7165d182c4860a510ff613ecf50d2efd4
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo AppleAuthentication

一个为 iOS 提供"通过 Apple 登录"能力的库。

iOS、tvOS，已包含在 Expo Go 中

推荐版本：~58.0.3

`expo-apple-authentication` 为 iOS 提供 Apple 身份验证。目前尚不支持 Android 或 Web。

任何包含第三方身份验证选项的应用都**必须**把 Apple 身份验证作为一个选项提供，以符合 App Store 审核指南。更多信息参见 Apple 网站上关于 Apple 身份验证的 [Sign In with Apple](https://developer.apple.com/sign-in-with-apple/) 文档。

## 安装

```sh
# npm
npx expo install expo-apple-authentication

# yarn
yarn expo install expo-apple-authentication

# pnpm
pnpm expo install expo-apple-authentication

# bun
bun expo install expo-apple-authentication
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装本库，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在 app config 中配置

如果你的项目使用了 config plugin（[连续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），可以通过 `expo-apple-authentication` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置那些无法在运行时设置、需要重新构建应用二进制才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置该库。

### 配置 iOS 项目

要在应用中启用 **Sign In with Apple** 能力，请在项目的 app config 中把 [`ios.usesAppleSignIn`](../config/app.md#usesapplesignin) 属性设为 `true`：

```json app.json
{
  "expo": {
    "ios": {
      "usesAppleSignIn": true
    }
  }
}
```

### 使用 config plugin 的 app.json 示例

在本地运行 [Expo Build](https://docs.expo.dev/build/introduction.md) 时，会使用 [iOS capabilities 签名](https://docs.expo.dev/build-reference/ios-capabilities.md) 在构建前启用所需的能力。

```json app.json
{
  "expo": {
    "plugins": ["expo-apple-authentication"]
  }
}
```

#### 你是在已有的 React Native 应用中使用本库吗？

不使用 [Expo Build](https://docs.expo.dev/build/introduction.md) 的应用，必须为其 bundle identifier [手动配置](https://docs.expo.dev/build-reference/ios-capabilities.md#manual-setup) **Apple Sign In** 能力。

如果你是通过 [Apple Developer Console](https://docs.expo.dev/build-reference/ios-capabilities.md#apple-developer-console) 启用 **Apple Sign In** 能力的，请务必在 **ios/[app]/[app].entitlements** 文件中添加以下 entitlement：

```xml
<key>com.apple.developer.applesignin</key>
<array>
  <string>Default</string>
</array>
```

另外，请在 **ios/[app]/Info.plist** 中把 `CFBundleAllowMixedLocalizations` 设为 `true`，以确保登录按钮使用设备语言环境。

## 用法

```jsx Apple Authentication usage
import * as AppleAuthentication from 'expo-apple-authentication';
import { View, StyleSheet } from 'react-native';

export default function App() {
  return (
    <View style={styles.container}>
      <AppleAuthentication.AppleAuthenticationButton
        buttonType={AppleAuthentication.AppleAuthenticationButtonType.SIGN_IN}
        buttonStyle={AppleAuthentication.AppleAuthenticationButtonStyle.BLACK}
        cornerRadius={5}
        style={styles.button}
        onPress={async () => {
          try {
            const credential = await AppleAuthentication.signInAsync({
              requestedScopes: [
                AppleAuthentication.AppleAuthenticationScope.FULL_NAME,
                AppleAuthentication.AppleAuthenticationScope.EMAIL,
              ],
            });
            // signed in
          } catch (e) {
            if (e.code === 'ERR_REQUEST_CANCELED') {
              // handle that the user canceled the sign-in flow
            } else {
              // handle other errors
            }
          }
        }}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  button: {
    width: 200,
    height: 44,
  },
});
```

## 开发与测试

你可以在 iOS 上的 Expo Go 中测试本库，而无需遵循上述任何说明。但如果你使用 Expo Build，则需要添加 config plugin 才能使用本库。当你登录 Expo Go 时，收到的标识符和值很可能与独立应用（standalone app）中收到的不相同。

你可以在 iOS 模拟器上对本库做有限的测试。但并非所有方法的行为都与真机上一致，因此强烈建议在开发过程中尽可能在真机上测试。

## 验证来自 Apple 的响应

Apple 的响应中包含一个签名的 JWT，其中含有用户信息。为确保响应确实来自 Apple，你可以用 Apple 的公钥对签名做密码学验证，公钥发布在 [https://appleid.apple.com/auth/keys](https://appleid.apple.com/auth/keys)。这一过程与 Expo 无关。

## API

```js
import * as AppleAuthentication from 'expo-apple-authentication';
```

## 组件

### `AppleAuthenticationButton`

支持的平台：iOS、tvOS。

类型：React.Element<[AppleAuthenticationButtonProps](./apple-authentication.md#appleauthenticationbuttonprops)\>

该组件使用原生的 [`ASAuthorizationAppleIDButton`](https://developer.apple.com/documentation/authenticationservices/asauthorizationappleidbutton) 显示 Apple 专有的"通过 Apple 登录" / "继续使用 Apple" 按钮。Apple 的[人机界面指南](https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple)允许使用自定义按钮，前提是它们遵循 Apple 的品牌规范（获准的标题、官方 logo 素材、获准的颜色、比例和最小尺寸）。使用该组件是满足这些要求最简便的方式，因为系统按钮自动获得 Apple 认可、已本地化且具备无障碍支持。

只有当 [`AppleAuthentication.isAvailableAsync()`](./apple-authentication.md#appleauthenticationisavailableasync) 解析为 `true` 时，你才应尝试渲染该组件。不可用时该组件不会渲染任何内容，并且你会在开发模式下（`__DEV__ === true`）收到一条警告。

该组件的属性继承自 `View`；不过你不应尝试通过 `style` 属性设置 `backgroundColor` 或 `borderRadius`。这样做不会生效，而且违反 App Store 指南。你应改用 `buttonStyle` 属性选择一种预定义的颜色样式，用 `cornerRadius` 属性改变按钮的圆角半径。

请务必通过 style 属性设置高度和宽度，否则按钮不会显示在屏幕上。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/authenticationservices/asauthorizationappleidbutton)了解更多细节。

AppleAuthenticationButtonProps

### `buttonStyle`

支持的平台：iOS、tvOS。

类型：[AppleAuthenticationButtonStyle](./apple-authentication.md#appleauthenticationbuttonstyle)

用于显示按钮的 Apple 定义的颜色方案。

### `buttonType`

支持的平台：iOS、tvOS。

类型：[AppleAuthenticationButtonType](./apple-authentication.md#appleauthenticationbuttontype)

要显示的按钮文字类型（"通过 Apple 登录" 与 "继续使用 Apple"）。

### `cornerRadius`

支持的平台：iOS、tvOS。

可选 • 类型：`number`

渲染按钮时使用的圆角半径。其作用类似于其他 View 中的 `style.borderRadius`。

### `onPress`

支持的平台：iOS、tvOS。

类型：`() => void`

用户按下按钮时调用的方法。你应在此处调用 [`AppleAuthentication.signInAsync`](./apple-authentication.md#appleauthenticationisavailableasync)。

### `style`

支持的平台：iOS、tvOS。

可选 • 类型：StyleProp<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[ViewStyle](https://reactnative.dev/docs/view-style-props), 'backgroundColor' | 'borderRadius'\>\>

应用于按钮的自定义样式。不应包含 `backgroundColor` 或 `borderRadius` 属性。

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

## 方法

### `AppleAuthentication.formatFullName(fullName, formatStyle)`

支持的平台：iOS、tvOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `fullName` | [AppleAuthenticationFullName](./apple-authentication.md#appleauthenticationfullname) | 包含各分词部分的全名对象 |
| `formatStyle`（可选） | [AppleAuthenticationFullNameFormatStyle](./apple-authentication.md#appleauthenticationfullnameformatstyle) | 姓名格式化时使用的样式 |

  

根据表示用户全名各分词部分的对象，创建符合语言环境的姓名表示字符串

返回：`string`

符合语言环境的姓名表示字符串

### `AppleAuthentication.getCredentialStateAsync(user)`

支持的平台：iOS、tvOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `user` | `string` | 要查询凭证状态的用户的唯一标识符。它应来自 [`AppleAuthenticationCredential`](./apple-authentication.md#appleauthenticationcredentialstate) 对象的 user 字段。 |

  

查询用户凭证的当前状态，以判断它是否仍然有效或已被撤销。

> **注意：** 该方法必须在真机上测试。在 iOS 模拟器上它总是抛出错误。

返回：`Promise<AppleAuthenticationCredentialState>`

一个 promise，它根据凭证状态以 [`AppleAuthenticationCredentialState`](./apple-authentication.md#appleauthenticationcredentialstate) 值兑现。

### `AppleAuthentication.isAvailableAsync()`

支持的平台：iOS、tvOS。

判断当前设备的操作系统是否支持 Apple 身份验证。

返回：`Promise<boolean>`

一个 promise，如果系统支持 Apple 身份验证则以 `true` 兑现，否则以 `false` 兑现。

### `AppleAuthentication.refreshAsync(options)`

支持的平台：iOS、tvOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `options` | [AppleAuthenticationRefreshOptions](./apple-authentication.md#appleauthenticationrefreshoptions) | 一个 [`AppleAuthenticationRefreshOptions`](./apple-authentication.md#appleauthenticationrefreshoptions) 对象 |

  

一个刷新已登录用户凭证的操作。调用该方法会在真正刷新用户凭证之前显示登录弹窗。

返回：`Promise<AppleAuthenticationCredential>`

一个 promise，在身份验证成功后以 [`AppleAuthenticationCredential`](./apple-authentication.md#appleauthenticationcredential) 对象兑现，如果用户取消刷新操作则以 `ERR_REQUEST_CANCELED` 拒绝。

### `AppleAuthentication.signInAsync(options)`

支持的平台：iOS、tvOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `options`（可选） | [AppleAuthenticationSignInOptions](./apple-authentication.md#appleauthenticationsigninoptions) | 一个可选的 [`AppleAuthenticationSignInOptions`](./apple-authentication.md#appleauthenticationsigninoptions) 对象 |

  

向操作系统发送请求以启动 Apple 身份验证流程，该流程会在你的应用之上向用户弹出一个模态框，让其登录。

你可以在该方法中请求访问用户的全名和电子邮件地址，从而为已登录用户个性化你的 UI。不过用户可以在运行时拒绝其中任意一项或两项访问。

此外，你只会在用户首次登录你的应用时收到 Apple 身份验证凭证，因此必须将其存储起来供后续使用。最好把这一信息存储在服务端，或使用 [`expo-secure-store`](./securestore.md)，以便数据在多次安装应用之间持久保留。你可以使用 [`AppleAuthenticationCredential.user`](./apple-authentication.md#appleauthenticationcredential) 来标识用户，因为对于同一开发者发布的应用，该值保持不变。

返回：`Promise<AppleAuthenticationCredential>`

一个 promise，在身份验证成功后以 [`AppleAuthenticationCredential`](./apple-authentication.md#appleauthenticationcredential) 对象兑现，如果用户取消登录操作则以 `ERR_REQUEST_CANCELED` 拒绝。

### `AppleAuthentication.signOutAsync(options)`

支持的平台：iOS、tvOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `options` | [AppleAuthenticationSignOutOptions](./apple-authentication.md#appleauthenticationsignoutoptions) | 一个 [`AppleAuthenticationSignOutOptions`](./apple-authentication.md#appleauthenticationsignoutoptions) 对象 |

  

一个结束已认证会话的操作。调用该方法会在真正退出用户登录之前显示登录弹窗。

不建议使用该方法退出用户登录，因为它的行为与直觉相悖。建议不要使用该方法，而是直接清除通过使用 [`signInAsync`](./apple-authentication.md#appleauthenticationsigninasyncoptions) 或 [`refreshAsync`](./apple-authentication.md#appleauthenticationrefreshasyncoptions) 方法收集到的所有用户数据。

返回：`Promise<AppleAuthenticationCredential>`

一个 promise，在身份验证成功后以 [`AppleAuthenticationCredential`](./apple-authentication.md#appleauthenticationcredential) 对象兑现，如果用户取消退出操作则以 `ERR_REQUEST_CANCELED` 拒绝。

## 事件订阅

### `AppleAuthentication.addRevokeListener(listener)`

支持的平台：iOS、tvOS。

| 参数 | 类型 |
| --- | --- |
| `listener` | `() => void` |

  

返回：`EventSubscription`

## 接口

### `Subscription`

支持的平台：iOS、tvOS。

一个订阅对象，便于从 emitter 上移除事件监听器。

Subscription Methods

### `remove()`

支持的平台：iOS、tvOS。

移除为该订阅创建的事件监听器。调用该函数后，监听器将不再从 emitter 接收任何事件。

返回：`void`

## 类型

### `AppleAuthenticationCredential`

支持的平台：iOS、tvOS。

从 [`AppleAuthentication.signInAsync()`](./apple-authentication.md#appleauthenticationsigninasyncoptions)、[`AppleAuthentication.refreshAsync()`](./apple-authentication.md#appleauthenticationrefreshasyncoptions) 或 [`AppleAuthentication.signOutAsync()`](./apple-authentication.md#appleauthenticationsignoutasyncoptions) 成功调用后返回的对象类型，包含所有相关的用户与凭证信息。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/authenticationservices/asauthorizationappleidcredential)了解更多细节。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| authorizationCode | `string \| null` | 一个短时效的会话令牌，应用在与自己的服务端交互时用它作为授权证明。与 `user` 不同，它是临时的，每次会话都会变化。 |
| email | `string \| null` | 用户的电子邮件地址。如果你没有请求 `EMAIL` scope，该值可能不存在。如果这不是用户首次登录你的应用，该值也可能为 null。如果用户选择不提供电子邮件地址，该字段将改为包含一个 Apple 域名下的混淆电子邮件地址。 |
| fullName | [AppleAuthenticationFullName](./apple-authentication.md#appleauthenticationfullname) \| null | 用户的姓名。如果你没有请求 `FULL_NAME` scope、用户拒绝了访问，或这不是用户首次登录你的应用，该值可能为 `null`，也可能包含 `null` 值。 |
| identityToken | `string \| null` | 一个 JSON Web Token（JWT），用于安全地把用户信息传达给你的应用。 |
| realUserStatus | [AppleAuthenticationUserDetectionStatus](./apple-authentication.md#appleauthenticationuserdetectionstatus) | 一个值，表示系统看来该用户是否为真人。 |
| state | `string \| null` | 你的应用在生成该凭证的请求中作为 `state` 提供的任意字符串。用于验证响应确实来自你所发出的请求。可用来避免重放攻击。如果你在发起登录请求时没有提供 `state`，该字段将为 `null`。 |
| user | `string` | 与已认证用户关联的标识符。你可以用它来在之后检查该用户是否仍处于已认证状态。该值稳定，可在同一开发团队发布的应用之间共享。同一用户在其他开发者发布的应用中会有不同的标识符。 |

### `AppleAuthenticationFullName`

支持的平台：iOS、tvOS。

一个表示用户全名各分词部分的对象。其中任意或全部字段都可能为 `null`。只有当用户允许你的应用访问相应字段时，该字段才非 null。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| familyName | `string \| null` | - |
| givenName | `string \| null` | - |
| middleName | `string \| null` | - |
| namePrefix | `string \| null` | - |
| nameSuffix | `string \| null` | - |
| nickname | `string \| null` | - |

### `AppleAuthenticationFullNameFormatStyle`

支持的平台：iOS、tvOS。

字面量类型：`string`

一个用于指定姓名格式化样式的值。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/foundation/personnamecomponentsformatter)了解更多细节。

可接受的值为：`'default'` | `'short'` | `'medium'` | `'long'` | `'abbreviated'`

### `AppleAuthenticationRefreshOptions`

支持的平台：iOS、tvOS。

调用 [`AppleAuthentication.refreshAsync()`](./apple-authentication.md#appleauthenticationrefreshasyncoptions) 时可以提供的选项。你必须包含要刷新凭证的用户的 ID 字符串。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/authenticationservices/asauthorizationopenidrequest)了解更多细节。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| requestedScopes(optional) | [AppleAuthenticationScope[]](https://docs.expo.dev/versions/latest/sdk/apple-authentication.md#appleauthenticationscope) | 你的应用请求访问的用户信息 scope 数组。注意，用户可以在登录时选择拒绝对任一 scope 的访问。对你请求的任何 scope，你仍然需要处理 `null` 值。此外注意，所请求的 scope 只会在每个用户首次登录你的应用时提供给你；在后续请求中它们将为 `null`。默认为 `[]`（无 scope）。 |
| state(optional) | `string` | 一个任意字符串，在身份验证成功后会原样返回到相应的凭证中。可用于验证响应确实来自你所发出的请求，并避免重放攻击。关于该属性的更多信息见 OAuth 2.0 协议 [RFC6749](https://tools.ietf.org/html/rfc6749#section-10.12)。 |
| user | `string` | - |

### `AppleAuthenticationSignInOptions`

支持的平台：iOS、tvOS。

调用 [`AppleAuthentication.signInAsync()`](./apple-authentication.md#appleauthenticationsigninasyncoptions) 时可以提供的选项。这些选项都不是必需的。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/authenticationservices/asauthorizationopenidrequest)了解更多细节。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| nonce(optional) | `string` | 一个任意字符串，用于防止重放攻击。更多信息见 [OpenID Connect 规范](https://openid.net/specs/openid-connect-core-1_0.html#CodeFlowSteps)。 |
| requestedScopes(optional) | [AppleAuthenticationScope[]](https://docs.expo.dev/versions/latest/sdk/apple-authentication.md#appleauthenticationscope) | 你的应用请求访问的用户信息 scope 数组。注意，用户可以在登录时选择拒绝对任一 scope 的访问。对你请求的任何 scope，你仍然需要处理 `null` 值。此外注意，所请求的 scope 只会在每个用户首次登录你的应用时提供给你；在后续请求中它们将为 `null`。默认为 `[]`（无 scope）。 |
| state(optional) | `string` | 一个任意字符串，在身份验证成功后会原样返回到相应的凭证中。可用于验证响应确实来自你所发出的请求，并避免重放攻击。关于该属性的更多信息见 OAuth 2.0 协议 [RFC6749](https://tools.ietf.org/html/rfc6749#section-10.12)。 |

### `AppleAuthenticationSignOutOptions`

支持的平台：iOS、tvOS。

调用 [`AppleAuthentication.signOutAsync()`](./apple-authentication.md#appleauthenticationsignoutasyncoptions) 时可以提供的选项。你必须包含要退出登录的用户的 ID 字符串。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/authenticationservices/asauthorizationopenidrequest)了解更多细节。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| state(optional) | `string` | 一个任意字符串，在身份验证成功后会原样返回到相应的凭证中。可用于验证响应确实来自你所发出的请求，并避免重放攻击。关于该属性的更多信息见 OAuth 2.0 协议 [RFC6749](https://tools.ietf.org/html/rfc6749#section-10.12)。 |
| user | `string` | - |

## 枚举

### `AppleAuthenticationButtonStyle`

支持的平台：iOS、tvOS。

一个枚举，其值控制渲染 [`AppleAuthenticationButton`](./apple-authentication.md#appleauthenticationbutton) 时使用哪种预定义的颜色方案。

#### `WHITE`

`AppleAuthenticationButtonStyle.WHITE = 0`

白色按钮，黑色文字。

#### `WHITE_OUTLINE`

`AppleAuthenticationButtonStyle.WHITE_OUTLINE = 1`

白色按钮，带黑色边框和黑色文字。

#### `BLACK`

`AppleAuthenticationButtonStyle.BLACK = 2`

黑色按钮，白色文字。

### `AppleAuthenticationButtonType`

支持的平台：iOS、tvOS。

一个枚举，其值控制渲染 [`AppleAuthenticationButton`](./apple-authentication.md#appleauthenticationbutton) 时使用哪种预定义文字。

#### `SIGN_IN`

`AppleAuthenticationButtonType.SIGN_IN = 0`

"通过 Apple 登录"

#### `CONTINUE`

`AppleAuthenticationButtonType.CONTINUE = 1`

"继续使用 Apple"

#### `SIGN_UP`

支持的平台：iOS 13.2+。

`AppleAuthenticationButtonType.SIGN_UP = 2`

"通过 Apple 注册"

### `AppleAuthenticationCredentialState`

支持的平台：iOS、tvOS。

一个枚举，其值指定用 [`AppleAuthentication.getCredentialStateAsync()`](./apple-authentication.md#appleauthenticationgetcredentialstateasyncuser) 检查时凭证的状态。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/authenticationservices/asauthorizationappleidprovidercredentialstate)了解更多细节。

#### `REVOKED`

`AppleAuthenticationCredentialState.REVOKED = 0`

#### `AUTHORIZED`

`AppleAuthenticationCredentialState.AUTHORIZED = 1`

#### `NOT_FOUND`

`AppleAuthenticationCredentialState.NOT_FOUND = 2`

#### `TRANSFERRED`

`AppleAuthenticationCredentialState.TRANSFERRED = 3`

### `AppleAuthenticationOperation`

支持的平台：iOS、tvOS。

#### `IMPLICIT`

`AppleAuthenticationOperation.IMPLICIT = 0`

一个取决于具体凭证提供方类型的操作。

#### `LOGIN`

`AppleAuthenticationOperation.LOGIN = 1`

#### `REFRESH`

`AppleAuthenticationOperation.REFRESH = 2`

#### `LOGOUT`

`AppleAuthenticationOperation.LOGOUT = 3`

### `AppleAuthenticationScope`

支持的平台：iOS、tvOS。

一个枚举，其值指定调用 [`AppleAuthentication.signInAsync()`](./apple-authentication.md#appleauthenticationsigninasyncoptions) 时可以请求的 scope。

> 注意，你所请求的 scope 有可能不会全部被授予。对你请求的任何字段，你仍然需要处理 null 值。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/authenticationservices/asauthorizationscope)了解更多细节。

#### `FULL_NAME`

`AppleAuthenticationScope.FULL_NAME = 0`

#### `EMAIL`

`AppleAuthenticationScope.EMAIL = 1`

### `AppleAuthenticationUserDetectionStatus`

支持的平台：iOS、tvOS。

一个枚举，其值指定系统对当前用户有多大可能为真人的最佳猜测。

> **参见：** [Apple 文档](https://developer.apple.com/documentation/authenticationservices/asuserdetectionstatus)了解更多细节。

#### `UNSUPPORTED`

`AppleAuthenticationUserDetectionStatus.UNSUPPORTED = 0`

系统不支持该判定，且没有相关数据。

#### `UNKNOWN`

`AppleAuthenticationUserDetectionStatus.UNKNOWN = 1`

系统尚未判定该用户是否可能为真人。

#### `LIKELY_REAL`

`AppleAuthenticationUserDetectionStatus.LIKELY_REAL = 2`

该用户看来是真人。

## 错误码

大多数错误码与官方的 [Apple Authorization 错误](https://developer.apple.com/documentation/authenticationservices/asauthorizationerror/code)一致。

| 错误码 | 说明 |
| --- | --- |
| ERR_INVALID_OPERATION | 执行了无效的授权操作。 |
| ERR_INVALID_RESPONSE | 授权请求收到了无效的响应。 |
| ERR_INVALID_SCOPE | 传入了无效的 [`AppleAuthenticationScope`](./apple-authentication.md#appleauthenticationscope)。 |
| ERR_REQUEST_CANCELED | 用户取消了授权尝试。 |
| ERR_REQUEST_FAILED | 授权尝试失败。更多信息见错误消息。 |
| ERR_REQUEST_NOT_HANDLED | 授权请求未被正确处理。 |
| ERR_REQUEST_NOT_INTERACTIVE | 该授权请求不是交互式的。 |
| ERR_REQUEST_UNKNOWN | 授权尝试因未知原因失败。 |
