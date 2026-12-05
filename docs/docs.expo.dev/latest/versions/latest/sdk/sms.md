---
source_url: https://docs.expo.dev/versions/latest/sdk/sms
source_hash: sha256:33c42a11779f85734db24a0c9b3e21ddcbdf249a203a0a7579a7592a2170bf92
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo SMS

一个提供对系统发送短信的 UI/应用访问的库。

Android、iOS，包含在 Expo Go 中

推荐版本：~58.0.3

`expo-sms` 提供对系统发送短信的 UI/应用的访问。

## 安装

```sh
# npm
npx expo install expo-sms

# yarn
yarn expo install expo-sms

# pnpm
pnpm expo install expo-sms

# bun
bun expo install expo-sms
```

如果要在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保项目中已[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## API

```js
import * as SMS from 'expo-sms';
```

## 方法

### `SMS.isAvailableAsync()`

支持的平台：Android、iOS。

判断短信功能是否可用。在 iOS 模拟器以及浏览器中始终返回 `false`。

返回：`Promise<boolean>`

返回一个 Promise，其兑现值为 `boolean`，表示该设备上短信功能是否可用。

示例

```ts
const isAvailable = await SMS.isAvailableAsync();
if (isAvailable) {
  // do your SMS stuff here
} else {
  // misfortune... there's no SMS available on this device
}
```

### `SMS.sendSMSAsync(addresses, message, options)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `addresses` | `string \| string[]` | 以字符串形式传入的地址（电话号码）数组，或单个地址。这些地址会作为已准备好消息的收件人出现。 |
| `message` | `string` | 要发送的消息。 |
| `options`（可选） | [SMSOptions](./sms.md#smsoptions) | 一个 `SMSOptions` 对象，定义额外的短信配置选项。 |

  

打开默认的发送短信 UI/应用，并预填地址和消息。

返回：`Promise<SMSResponse>`

返回一个 Promise，当用户调用短信操作时兑现，并带有相应结果：

-   如果用户取消了短信发送过程：`{ result: 'cancelled' }`。
-   如果用户已发送/已安排发送消息：`{ result: 'sent' }`。
-   如果无法确定短信消息的状态：`{ result: 'unknown' }`。

Android 不提供短信消息状态的信息，因此在 Android 设备上该 Promise 总是以 `{ result: 'unknown' }` 兑现。

> 注意：该模块收集的唯一反馈是是否有消息被发送出去。这意味着我们不会检查消息的实际内容，也不会检查收件人列表。

示例

```ts
const { result } = await SMS.sendSMSAsync(
  ['0123456789', '9876543210'],
  'My sample HelloWorld message',
  {
    attachments: {
      uri: 'path/myfile.png',
      mimeType: 'image/png',
      filename: 'myfile.png',
    },
  }
);
```

## 类型

### `SMSAttachment`

支持的平台：Android、iOS。

一个用于描述随短信消息一起发送的附件的对象。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| filename | `string` | 附件的文件名。 |
| mimeType | `string` | 附件的 mime 类型，例如 `image/png`。 |
| uri | `string` | 附件的内容 URI。该 URI 必须是 content URI，以便 Expo 之外的其他应用也能访问。参见 [FileSystem.getContentUriAsync](./filesystem.md#filesystemgetcontenturiasyncfileuri)）。 |

### `SMSOptions`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| attachments（可选） | [SMSAttachment](./sms.md#smsattachment) \| [SMSAttachment[]](https://docs.expo.dev/versions/latest/sdk/sms.md#smsattachment) | - |

### `SMSResponse`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| result | `'unknown' \| 'sent' \| 'cancelled'` | 用户所调用的短信操作的状态。 |
