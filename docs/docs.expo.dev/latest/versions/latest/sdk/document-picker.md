---
source_url: https://docs.expo.dev/versions/latest/sdk/document-picker
source_hash: sha256:1f38f3f3c5b86dcc50452b5959efb7089dfc61ad64a4c605e0a3e8f5306e4211
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo DocumentPicker

一个提供系统 UI 访问能力的库，可从用户设备上可用的来源中选择文档。

Android、iOS、Web，已包含在 Expo Go 中

推荐版本：~58.0.5

`expo-document-picker` 提供对系统 UI 的访问，可从用户设备上可用的来源中选择文档。

## 安装

```sh
# npm
npx expo install expo-document-picker

# yarn
yarn expo install expo-document-picker

# pnpm
pnpm expo install expo-document-picker

# bun
bun expo install expo-document-picker
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保先在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

如果你的项目使用了 config plugin（[连续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），可以通过 `expo-document-picker` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该 plugin 允许你配置各种无法在运行时设置、且需要构建新的应用二进制才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置该库。

### 带 config plugin 的 app.json 示例

如果你想启用 [iCloud 存储功能](https://developer.apple.com/documentation/bundleresources/entitlements/com_apple_developer_icloud-services)，请按[配置属性](../config/app.md#usesicloudstorage)中的说明，在[应用配置](../../../workflow/configuration.md)文件中把 `expo.ios.usesIcloudStorage` 键设为 `true`。

在本地运行 [Expo Build](https://docs.expo.dev/build/introduction.md) 时会使用 [iOS capabilities 签名](https://docs.expo.dev/build-reference/ios-capabilities.md)，在构建前启用所需的 capabilities。

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-document-picker",
        {
          "iCloudContainerEnvironment": "Production"
        }
      ]
    ]
  }
}
```

### 可配置属性

| 名称 | 默认值 | 说明 |
| --- | --- | --- |
| `iCloudContainerEnvironment` | `undefined` | 仅适用于：iOS。设置用于 AdHoc iOS 构建的 iOS `com.apple.developer.icloud-container-environment` entitlement。可能的值：`Development`、`Production`。参见 [eas-cli issue #693 on internal distribution builds](https://github.com/expo/eas-cli/issues/693)。 |
| `kvStoreIdentifier` | `undefined` | 仅适用于：iOS。覆盖默认的 iOS `com.apple.developer.ubiquity-kvstore-identifier` entitlement，该 entitlement 使用你的 Apple Team ID 与 bundle identifier。如果你的应用在启用 iCloud 存储后被转移到另一个 Apple Team，可能需要设置此项。 |

#### 你是在已有的 React Native 应用中使用该库吗？

不使用 [Expo Build](https://docs.expo.dev/build/introduction.md) 但想要 [iCloud 存储功能](https://developer.apple.com/documentation/bundleresources/entitlements/com_apple_developer_icloud-services)的应用，必须为其 bundle identifier [手动配置](https://docs.expo.dev/build-reference/ios-capabilities.md#manual-setup) [**支持 CloudKit 的 iCloud 服务**](https://developer.apple.com/documentation/bundleresources/entitlements/com_apple_developer_icloud-container-environment)。

如果你通过 [Apple Developer Console](https://docs.expo.dev/build-reference/ios-capabilities.md#apple-developer-console) 启用了 **iCloud** capability，请务必在 `ios/[app]/[app].entitlements` 文件中添加以下 entitlements（其中 `dev.expo.my-app` 是你的 bundle identifier）：

```xml
<key>com.apple.developer.icloud-container-identifiers</key>
<array>
    <string>iCloud.dev.expo.my-app</string>
</array>
<key>com.apple.developer.icloud-services</key>
<array>
    <string>CloudDocuments</string>
</array>
<key>com.apple.developer.ubiquity-container-identifiers</key>
<array>
    <string>iCloud.dev.expo.my-app</string>
</array>
<key>com.apple.developer.ubiquity-kvstore-identifier</key>
<string>$(TeamIdentifierPrefix)dev.expo.my-app</string>
```

Apple Developer Console 还要求创建一个 **iCloud Container**。注册新容器时，系统会要求你为容器提供描述和标识符。描述下可以填入任意名称。在标识符下，添加 `iCloud.<your_bundle_identifier>`（与 `com.apple.developer.icloud-container-identifiers` 和 `com.apple.developer.ubiquity-container-identifiers` entitlement 使用的值相同）。

## 与 `expo-file-system` 一起使用

在把 `expo-document-picker` 与 [`expo-file-system`](./filesystem.md) 一起使用时，文件系统并不总能在 `expo-document-picker` 选中文件后立即读取该文件。

要让 `expo-file-system` 能在文件被选中后立即读取它，你需要确保 [`copyToCacheDirectory`](./document-picker.md#documentpickeroptions) 选项被设为 `true`。

## API

```js
import * as DocumentPicker from 'expo-document-picker';
```

## 组件

### `getDocumentAsync`

支持的平台：Android、iOS、Web。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[DocumentPickerOptions](./document-picker.md#documentpickeroptions)\>

显示用于选择文档的系统 UI。默认情况下，选中的文件会被复制到[应用的内部缓存目录](./filesystem.md#cache)。

> **Web 注意事项：** 系统 UI 只能在用户激活（例如按下 `Button`）之后显示。因此，例如在 `componentDidMount` 中调用 `getDocumentAsync` 将**不会**按预期工作。由于平台限制以及浏览器之间的差异，浏览器中不会返回 `cancel` 事件。

## 类型

### `DocumentPickerAsset`

支持的平台：Android、iOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| base64(optional) | `string` | 支持的平台：Web。文件的 Base64 字符串。 |
| file(optional) | [File](./filesystem.md#file) | 支持的平台：Web。与 web File API 保持一致的 `File` 对象。 |
| lastModified | `number` | 文档最后修改的时间戳。[Web API specs](https://developer.mozilla.org/en-US/docs/Web/API/File/lastModified) lastModified 以自 Unix 纪元（1970 年 1 月 1 日零点）起的毫秒数给出文件的最后修改日期。没有已知最后修改日期的文件会返回当前日期。 |
| mimeType(optional) | `string` | 文档的 MIME 类型。 |
| name | `string` | 文档的原始名称。 |
| size(optional) | `number` | 文档大小，单位为字节。 |
| uri | `string` | 指向本地文档文件的 URI。 |

### `DocumentPickerCanceledResult`

支持的平台：Android、iOS、Web。

表示已取消的选择结果的类型。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| assets | `null` | 请求被取消时始终为 `null`。 |
| canceled | `true` | 请求被取消时始终为 `true`。 |
| output(optional) | `null` | 支持的平台：Web。请求被取消时始终为 `null`。 |

### `DocumentPickerOptions`

支持的平台：Android、iOS、Web。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| base64(optional) | `boolean` | 支持的平台：Web。如果为 `true`，资源 url 是来自文件的 base64；如果为 `false`，资源 url 就是文件 url 参数。默认：`true` |
| copyToCacheDirectory(optional) | `boolean` | 支持的平台：Android、iOS。如果为 `true`，选中的文件会被复制到 [`FileSystem.CacheDirectory`](./filesystem.md#cache)，这样其他 Expo API 可以立即读取该文件。这可能会影响大文件的性能，因此如果你预计用户会选择特别大的文件、而应用又不需要立即读取访问，应考虑将其设为 `false`。默认：`true` |
| multiple(optional) | `boolean` | 允许从系统 UI 中选择多个文件。默认：`false` |
| type(optional) | `string \| string[]` | 可供选择的文档的 [MIME 类型](https://en.wikipedia.org/wiki/Media_type)。它也支持像 `'image/*'` 这样的通配符来选择任意图片。要允许任何类型的文档，可以使用 `'*/*'`。默认：`'*/*'` |

### `DocumentPickerResult`

支持的平台：Android、iOS、Web。

字面量类型：`union`

表示成功与已取消的文档选择结果的类型。

可接受的值为：[DocumentPickerSuccessResult](./document-picker.md#documentpickersuccessresult) | [DocumentPickerCanceledResult](./document-picker.md#documentpickercanceledresult)

### `DocumentPickerSuccessResult`

支持的平台：Android、iOS、Web。

表示成功的选择结果的类型。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| assets | [DocumentPickerAsset[]](https://docs.expo.dev/versions/latest/sdk/document-picker.md#documentpickerasset) | 选中的资源数组。 |
| canceled | `false` | 如果返回了资源数据，这应始终为 `false`。 |
| output(optional) | [FileList](https://developer.mozilla.org/en-US/docs/Web/API/FileList) | 支持的平台：Web。与 web File API 保持一致的 `FileList` 对象。 |
