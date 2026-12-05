---
source_url: https://docs.expo.dev/versions/latest/sdk/mail-composer
source_hash: sha256:ce6770a195baa27faba6988400048045bf21a2bbe6a3ea2afe733ab5986eda71
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo MailComposer

一个提供使用系统特定 UI 撰写和发送电子邮件功能的库。

Android、iOS（仅真机）、Web，已包含在 Expo Go 中

推荐版本：~58.0.4

`expo-mail-composer` 让你可以借助操作系统 UI 快速轻松地撰写和发送电子邮件。此模块不能用在 iOS 模拟器上，因为模拟器无法登录邮件账户。

## 安装

```sh
# npm
npx expo install expo-mail-composer

# yarn
yarn expo install expo-mail-composer

# pnpm
pnpm expo install expo-mail-composer

# bun
bun expo install expo-mail-composer
```

如果你要在[现有 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## API

```js
import * as MailComposer from 'expo-mail-composer';
```

## 方法

### `MailComposer.composeAsync(options)`

支持的平台：Android、iOS、Web。

| 参数 | 类型 |
| --- | --- |
| `options` | [MailComposerOptions](./mail-composer.md#mailcomposeroptions) |

  

在 iOS 上打开邮件模态框，在 Android 上打开邮件应用 intent，并用所提供的数据填写各字段。在 iOS 上你需要已登录“邮件”应用。

返回：`Promise<MailComposerResult>`

一个 Promise，解析为一个含 `status` 字段的对象，该字段表示邮件是被发送、保存还是取消。Android 不提供此信息，因此状态始终按“已发送”设置。

### `MailComposer.getClients()`

支持的平台：Android、iOS、Web。

获取设备上已安装的可用电子邮件客户端列表。这可用于向用户提供通过其偏好的邮件客户端发送邮件的选项，或打开某个邮件客户端让用户访问其邮箱——例如打开你的应用发送的确认邮件。

返回：`MailClient[]`

可用邮件客户端的数组。

### `MailComposer.isAvailableAsync()`

支持的平台：Android、iOS、Web。

判断此应用中是否可以使用 `MailComposer` API。

返回：`Promise<boolean>`

一个 Promise，如果可以使用该 API 则解析为 `true`，否则为 `false`。

-   当设备有用于发送邮件的默认邮件设置时返回 `true`。
-   在 iOS 上，如果 MDM 配置文件被设置为阻止外发邮件，可能返回 `false`。这种情况你也许应改用 Linking API。
-   在浏览器中始终返回 `true`。

## 类型

### `MailClient`

支持的平台：Android、iOS、Web。

表示设备上可用的邮件客户端。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| label | `string` | 邮件客户端的显示名称。 |
| packageName(optional) | `string` | 支持的平台：Android。邮件客户端应用的包名。你可以把此包名与 [`expo-intent-launcher`](./intent-launcher.md) 中的 [`getApplicationIconAsync`](./intent-launcher.md#intentlaunchergetapplicationiconasyncpackagename) 或 [`openApplication`](./intent-launcher.md#intentlauncheropenapplicationpackagename) 函数配合使用，以获取应用图标或直接打开该邮件客户端。 |
| url(optional) | `string` | 支持的平台：iOS。邮件客户端的 URL scheme。你可以把此 URL 与 [`expo-linking`](./linking.md) 中的 [`openURL`](./linking.md#linkingopenurlurl) 函数配合使用来打开该邮件客户端。 |

### `MailComposerOptions`

支持的平台：Android、iOS、Web。

定义要填写到邮件中的数据的映射。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| attachments(optional) | `string[]` | 要附加的应用内部文件 URI 数组。 |
| bccRecipients(optional) | `string[]` | 密送收件人的电子邮件地址数组。 |
| body(optional) | `string` | 电子邮件正文。 |
| ccRecipients(optional) | `string[]` | 抄送收件人的电子邮件地址数组。 |
| isHtml(optional) | `boolean` | 正文是否包含 HTML 标签，以便正确格式化。在 Android 上不能完美工作。 |
| recipients(optional) | `string[]` | 收件人的电子邮件地址数组。 |
| subject(optional) | `string` | 电子邮件主题。 |

### `MailComposerResult`

支持的平台：Android、iOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| status | [MailComposerStatus](./mail-composer.md#mailcomposerstatus) | - |

## 枚举

### `MailComposerStatus`

支持的平台：Android、iOS、Web。

#### `CANCELLED`

`MailComposerStatus.CANCELLED = "cancelled"`

#### `SAVED`

`MailComposerStatus.SAVED = "saved"`

#### `SENT`

`MailComposerStatus.SENT = "sent"`

#### `UNDETERMINED`

`MailComposerStatus.UNDETERMINED = "undetermined"`
