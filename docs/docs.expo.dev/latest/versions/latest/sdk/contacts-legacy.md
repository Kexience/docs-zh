---
source_url: https://docs.expo.dev/versions/latest/sdk/contacts-legacy
source_hash: sha256:087898222b3f9d98d0f1d04bfbf64de0f20bd112f92be075fda5681f97f3b2f6
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Contacts（legacy）

一个用于访问手机系统联系人的库。

Android、iOS，已包含在 Expo Go 中

推荐版本：~58.0.12

> Contacts API 的 `legacy` 版本包含在 `expo-contacts` 库中。它可以与从根导出的基于类的 `expo-contacts` API 一起使用。要使用 legacy API，请从 `expo-contacts/legacy` 导入。

`expo-contacts` 提供对设备系统联系人的访问，让你既能获取联系人信息，也能添加、编辑或删除联系人。

在 iOS 上，联系人有分层分组系统，你也可以通过该 API 访问。

## 安装

```sh
# npm
npx expo install expo-contacts

# yarn
yarn expo install expo-contacts

# pnpm
pnpm expo install expo-contacts

# bun
bun expo install expo-contacts
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装本库，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在 app config 中配置

如果你的项目使用了 config plugin（[连续原生生成（CNG）](../../../workflow/continuous-native-generation.md)），可以通过 `expo-contacts` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置那些无法在运行时设置、需要重新构建应用二进制才能生效的属性。如果你的应用**不**使用 CNG，则需要手动配置该库。

### 使用 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-contacts",
        {
          "contactsPermission": "Allow $(PRODUCT_NAME) to access your contacts."
        }
      ]
    ]
  }
}
```

### 可配置的属性

| 名称 | 默认值 | 说明 |
| --- | --- | --- |
| `contactsPermission` | `"Allow $(PRODUCT_NAME) to access your contacts"` | 仅适用于：iOS 。一个用于设置 [`NSContactsUsageDescription`](./contacts-legacy.md#ios) 权限提示文案的字符串。 |

#### 你是在已有的 React Native 应用中使用本库吗？

如果你没有使用连续原生生成（[CNG](../../../workflow/continuous-native-generation.md)）（即你在手动使用原生 **android** 和 **ios** 工程），那么需要在原生工程中配置以下权限：

-   Android：在工程的 **android/app/src/main/AndroidManifest.xml** 中添加 `android.permission.READ_CONTACTS` 和 `android.permission.WRITE_CONTACTS` 权限：
    
    ```xml
    <uses-permission android:name="android.permission.READ_CONTACTS" />
    <uses-permission android:name="android.permission.WRITE_CONTACTS" />
    ```
    
-   iOS：在工程的 **ios/[app]/Info.plist** 中添加 `NSContactsUsageDescription` 键：
    
    ```xml
    <key>NSContactsUsageDescription</key>
    <string>Allow $(PRODUCT_NAME) to access your contacts</string>
    ```
    

## 用法

```jsx Basic Contacts usage
import { useEffect } from 'react';
import { StyleSheet, View, Text } from 'react-native';
import * as Contacts from 'expo-contacts/legacy';

export default function App() {
  useEffect(() => {
    (async () => {
      const { status } = await Contacts.requestPermissionsAsync();
      if (status === 'granted') {
        const { data } = await Contacts.getContactsAsync({
          fields: [Contacts.Fields.Emails],
        });

        if (data.length > 0) {
          const contact = data[0];
          console.log(contact);
        }
      }
    })();
  }, []);

  return (
    <View style={styles.container}>
      <Text>Contacts Module Example</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
    alignItems: 'center',
    justifyContent: 'center',
  },
});
```

## API

```js
import * as Contacts from 'expo-contacts/legacy';
```

## 组件

### `ContactAccessButton`

支持的平台：iOS 18.0+。

类型：React.[PureComponent](https://react.dev/reference/react/PureComponent)<[ContactAccessButtonProps](./contacts-legacy.md#contactaccessbuttonprops)\>

创建一个联系人访问按钮，用于在受限访问授权下快速添加联系人。

更多细节可阅读 Apple 关于底层 [`ContactAccessButton`](https://developer.apple.com/documentation/contactsui/contactaccessbutton) SwiftUI 视图的文档。

ContactAccessButtonProps

### `backgroundColor`

支持的平台：iOS 18.0+。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

按钮背景的颜色。所提供的颜色不应为透明，否则可能无法满足平台对按钮可读性的要求。

### `caption`

支持的平台：iOS 18.0+。

可选 • 字面量类型：`string`

当查询只产生一个结果时，联系人访问按钮会在匹配的联系人姓名下方显示说明文字。它可以是无（默认）、电子邮件地址或电话号码。

可接受的值为：`'default'` | `'email'` | `'phone'`

### `ignoredEmails`

支持的平台：iOS 18.0+。

可选 • 类型：`string[]`

一个电子邮件地址数组。搜索会忽略那些既匹配查询、又匹配该数组中任一电子邮件地址的联系人。

### `ignoredPhoneNumbers`

支持的平台：iOS 18.0+。

可选 • 类型：`string[]`

一个电话号码数组。搜索会忽略那些既匹配查询、又匹配该集合中任一电话号码的联系人。

### `query`

支持的平台：iOS 18.0+。

可选 • 类型：`string`

用于匹配尚未暴露给应用的联系人的字符串。你通常从应用呈现的搜索 UI（例如文本输入框）中获取该值。

### `textColor`

支持的平台：iOS 18.0+。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

按钮标题的颜色。说明文字会使用该颜色略微变暗的版本。请确保文字与背景之间有良好的对比度，否则可能无法满足平台对按钮可读性的要求。

### `tintColor`

支持的平台：iOS 18.0+。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

按钮的着色，以及匹配结果多于一个时所呈现的模态框的着色。

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

## 静态方法

### `isAvailable()`

支持的平台：Android、iOS。

返回一个布尔值，表示 `ContactAccessButton` 在该平台上是否可用。仅在 iOS 18.0 及更高版本上为 `true`。

返回：`boolean`

## 常量

### `Contacts (legacy).onContactsChangeEventName`

支持的平台：Android、iOS。

类型：`'onContactsChange'`

## 方法

### `Contacts (legacy).addContactAsync(contact, containerId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contact` | [Contact](./contacts-legacy.md#contact) |
| `containerId`（可选） | `string` |

  

返回：`Promise<string>`

### `Contacts (legacy).addExistingContactToGroupAsync(contactId, groupId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactId` | `string` |
| `groupId` | `string` |

  

返回：`Promise<any>`

### `Contacts (legacy).addExistingGroupToContainerAsync(groupId, containerId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `groupId` | `string` |
| `containerId` | `string` |

  

返回：`Promise<any>`

### `Contacts (legacy).createGroupAsync(name, containerId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `name`（可选） | `string` |
| `containerId`（可选） | `string` |

  

返回：`Promise<string>`

### `Contacts (legacy).getContactByIdAsync(id, fields)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `id` | `string` |
| `fields`（可选） | [FieldType[]](https://docs.expo.dev/versions/latest/sdk/contacts-legacy.md#fieldtype) |

  

返回：`Promise<ExistingContact | undefined>`

### `Contacts (legacy).getContactsAsync(contactQuery)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactQuery`（可选） | [ContactQuery](./contacts-legacy.md#contactquery) |

  

返回：`Promise<ContactResponse>`

### `Contacts (legacy).getContainersAsync(containerQuery)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `containerQuery` | [ContainerQuery](./contacts-legacy.md#containerquery) |

  

返回：`Promise<Container[]>`

### `Contacts (legacy).getDefaultContainerIdAsync()`

支持的平台：Android、iOS。

返回：`Promise<string>`

### `Contacts (legacy).getGroupsAsync(groupQuery)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `groupQuery` | [GroupQuery](./contacts-legacy.md#groupquery) |

  

返回：`Promise<Group[]>`

### `Contacts (legacy).getPagedContactsAsync(contactQuery)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactQuery`（可选） | [ContactQuery](./contacts-legacy.md#contactquery) |

  

返回：`Promise<ContactResponse>`

### `Contacts (legacy).getPermissionsAsync()`

支持的平台：Android、iOS。

返回：`Promise<ContactsPermissionResponse>`

### `Contacts (legacy).hasContactsAsync()`

支持的平台：Android、iOS。

返回：`Promise<boolean>`

### `Contacts (legacy).isAvailableAsync()`

支持的平台：Android、iOS。

返回：`Promise<boolean>`

### `Contacts (legacy).presentAccessPickerAsync()`

支持的平台：Android、iOS。

返回：`Promise<string[]>`

### `Contacts (legacy).presentContactPickerAsync()`

支持的平台：Android、iOS。

返回：`Promise<ExistingContact | null>`

### `Contacts (legacy).presentFormAsync(contactId, contact, formOptions)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactId`（可选） | `string \| null` |
| `contact`（可选） | [Contact](./contacts-legacy.md#contact) \| null |
| `formOptions`（可选） | [FormOptions](./contacts-legacy.md#formoptions) |

  

返回：`Promise<any>`

### `Contacts (legacy).removeContactAsync(contactId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactId` | `string` |

  

返回：`Promise<any>`

### `Contacts (legacy).removeContactFromGroupAsync(contactId, groupId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactId` | `string` |
| `groupId` | `string` |

  

返回：`Promise<any>`

### `Contacts (legacy).removeGroupAsync(groupId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `groupId` | `string` |

  

返回：`Promise<any>`

### `Contacts (legacy).requestPermissionsAsync()`

支持的平台：Android、iOS。

返回：`Promise<ContactsPermissionResponse>`

### `Contacts (legacy).shareContactAsync(contactId, message, shareOptions)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactId` | `string` |
| `message` | `string` |
| `shareOptions`（可选） | [ShareOptions](https://reactnative.dev/docs/share#share) |

  

返回：`Promise<any>`

### `Contacts (legacy).updateContactAsync(contact)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contact` | { id: string } & [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[ExistingContact](./contacts-legacy.md#existingcontact)\> |

  

返回：`Promise<string>`

### `Contacts (legacy).updateGroupNameAsync(groupName, groupId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `groupName` | `string` |
| `groupId` | `string` |

  

返回：`Promise<any>`

### `Contacts (legacy).writeContactToFileAsync(contactQuery)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactQuery`（可选） | [ContactQuery](./contacts-legacy.md#contactquery) |

  

返回：`Promise<string | undefined>`

## 事件订阅

### `Contacts (legacy).addContactsChangeListener(listener)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `listener` | `() => void` |

  

返回：`EventSubscription`

## 类型

### `Address`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| city(optional) | `string` | 城市名称。 |
| country(optional) | `string` | 国家名称 |
| id(optional) | `string` | 唯一 ID。该值由操作系统生成。 |
| isoCountryCode(optional) | `string` | [标准国家代码](https://www.iso.org/iso-3166-country-codes.html)。 |
| label | `string` | 本地化显示名称。 |
| neighborhood(optional) | `string` | 街区名称。 |
| poBox(optional) | `string` | 邮政信箱。 |
| postalCode(optional) | `string` | 本地邮政编码。 |
| region(optional) | `string` | 地区或州名称。 |
| street(optional) | `string` | 街道名称。 |

### `CalendarFormatType`

支持的平台：Android、iOS。

字面量类型：`union`

可接受的值为：[CalendarFormats](./contacts-legacy.md#calendarformats) | `{CalendarFormats}`

### `Contact`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| addresses(optional) | [Address[]](https://docs.expo.dev/versions/latest/sdk/contacts-legacy.md#address) | 位置。 |
| birthday(optional) | [Date](./contacts-legacy.md#date) | 公历格式的生日信息。 |
| company(optional) | `string` | 该实体所属的组织。 |
| contactType | [ContactType](./contacts-legacy.md#contacttype) | 表示一个人或一家公司。 |
| dates(optional) | [Date[]](https://docs.expo.dev/versions/latest/sdk/contacts-legacy.md#date) | 其他相关用户日期的带标签列表，公历格式。 |
| department(optional) | `string` | 工作部门。 |
| emails(optional) | [Email[]](https://docs.expo.dev/versions/latest/sdk/contacts-legacy.md#email) | 电子邮件地址。 |
| firstName(optional) | `string` | 名。 |
| image(optional) | [Image](./contacts-legacy.md#image) | 缩略图。在 iOS 上尺寸设为 320×320px，在 Android 上可能不同。 |
| imageAvailable(optional) | `boolean` | 用于高效地获取图片。 |
| instantMessageAddresses(optional) | [InstantMessageAddress[]](https://docs.expo.dev/versions/latest/sdk/contacts-legacy.md#instantmessageaddress) | 即时通讯联系方式。 |
| isFavorite(optional) | `boolean` | 支持的平台：Android。该联系人是否被加星标。 |
| jobTitle(optional) | `string` | 职位描述。 |
| lastName(optional) | `string` | 姓。 |
| maidenName(optional) | `string` | 娘家姓。 |
| middleName(optional) | `string` | 中间名 |
| name | `string` | 格式正确的全名。 |
| namePrefix(optional) | `string` | Dr.、Mr.、Mrs. 等。 |
| nameSuffix(optional) | `string` | Jr.、Sr. 等。 |
| nickname(optional) | `string` | 本名的别名。 |
| nonGregorianBirthday(optional) | [Date](./contacts-legacy.md#date) | 支持的平台：iOS。不符合公历格式的生日，依据[日历 `format`](./contacts-legacy.md#date) 设置来解释。 |
| note(optional) | `string` | 附加信息。note 字段需要你的应用申请额外的 entitlement。Expo Go 应用不包含这些 entitlement，因此要测试该功能，你需要向 Apple 申请该 entitlement，在 app config 中把 ios.accessesContactNotes 字段设为 true，并创建你的开发构建。 |
| phoneNumbers(optional) | [PhoneNumber[]](https://docs.expo.dev/versions/latest/sdk/contacts-legacy.md#phonenumber) | 电话号码。 |
| phoneticFirstName(optional) | `string` | 名的读音。 |
| phoneticLastName(optional) | `string` | 姓的读音。 |
| phoneticMiddleName(optional) | `string` | 中间名的读音。 |
| rawImage(optional) | [Image](./contacts-legacy.md#image) | 未裁剪的原始图片，通常较大。 |
| relationships(optional) | [Relationship[]](https://docs.expo.dev/versions/latest/sdk/contacts-legacy.md#relationship) | 其他相关用户联系人的名称。 |
| socialProfiles(optional) | [SocialProfile[]](https://docs.expo.dev/versions/latest/sdk/contacts-legacy.md#socialprofile) | 支持的平台：iOS。社交网络。 |
| urlAddresses(optional) | [UrlAddress[]](https://docs.expo.dev/versions/latest/sdk/contacts-legacy.md#urladdress) | 关联的 Web URL。 |

### `ContactQuery`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| containerId(optional) | `string` | 支持的平台：iOS。获取所有属于与该 ID 匹配的容器的联系人。 |
| fields(optional) | [FieldType[]](https://docs.expo.dev/versions/latest/sdk/contacts-legacy.md#fieldtype) | 如果指定，则返回所定义的字段。如果跳过，则返回所有字段。 |
| groupId(optional) | `string` | 支持的平台：iOS。获取所有属于与该 ID 匹配的分组的联系人。 |
| id(optional) | `string \| string[]` | 获取 ID 匹配的联系人，或 ID 数组中任一 ID 匹配的联系人。 |
| name(optional) | `string` | 获取名称中包含所提供字符串的所有联系人（不区分大小写）。 |
| pageOffset(optional) | `number` | 在收集联系人之前跳过的联系人数。 |
| pageSize(optional) | `number` | 要返回的联系人最大数量。如果跳过或设为 `0`，则返回所有联系人。 |
| rawContacts(optional) | `boolean` | 支持的平台：iOS。收集时阻止联系人被合并。默认值：`false` |
| sort(optional) | [ContactSort](./contacts-legacy.md#contactsort) | 收集联系人时使用的排序方法。 |

### `ContactResponse`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| data | [ExistingContact[]](https://docs.expo.dev/versions/latest/sdk/contacts-legacy.md#existingcontact) | 匹配特定查询的联系人数组。 |
| hasNextPage | `boolean` | 如果除了已返回的联系人之外还有更多联系人可获取，该值为 `true`。 |
| hasPreviousPage | `boolean` | 如果有因 `pageOffset` 限制而未被获取的更早联系人，该值为 `true`。 |

### `ContactSort`

支持的平台：Android、iOS。

[SortTypes](./contacts-legacy.md#sorttypes) 值的字符串联合类型。

### `ContactsPermissionResponse`

支持的平台：Android、iOS。

类型：`PermissionResponse`，并扩展了：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| accessPrivileges(optional) | `'all' \| 'limited' \| 'none'` | 表示你的应用是有权访问整个通讯录，还是只能访问其中一部分。可能的值为：如果用户授予你的应用访问整个通讯录的权限，则为 `'all'`。如果用户只授予你的应用访问所选联系人的权限（仅在 iOS 18+ 上可用），则为 `'limited'`。`'none'` |

### `ContactType`

支持的平台：Android、iOS。

字面量类型：`union`

可接受的值为：[ContactTypes](./contacts-legacy.md#contacttypes) | `{ContactTypes}`

### `Container`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id | `string` | - |
| name | `string` | - |
| type | `ContainerType` | - |

### `ContainerQuery`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| contactId(optional) | `string` | 查询作为某联系人父级的所有容器。 |
| containerId(optional) | `string \| string[]` | 查询 ID 匹配或 ID 数组中任一 ID 匹配的所有容器。 |
| groupId(optional) | `string` | 查询作为某分组父级的所有容器。 |

### `ContainerType`

支持的平台：Android、iOS。

字面量类型：`union`

可接受的值为：[ContainerTypes](./contacts-legacy.md#containertypes) | `{ContainerTypes}`

### `Date`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| day | `number` | 日。 |
| format(optional) | [CalendarFormatType](./contacts-legacy.md#calendarformattype) | 日期的格式。该值由操作系统提供，请勿手动设置。 |
| id(optional) | `string` | 唯一 ID。该值由操作系统生成。 |
| label(optional) | `string` | 本地化显示名称。 |
| month | `number` | 月——已针对从 `0` 开始的 JavaScript `Date` 做过调整。 |
| year(optional) | `number` | 年。 |

### `Email`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| email(optional) | `string` | 电子邮件地址。 |
| id(optional) | `string` | 唯一 ID。该值由操作系统生成。 |
| isPrimary(optional) | `boolean` | 表示它是否为首选电子邮件地址的标志。 |
| label | `string` | 本地化显示名称。 |

### `ExistingContact`

支持的平台：Android、iOS。

类型：[Contact](./contacts-legacy.md#contact)，并扩展了：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id | `string` | 用于查询和索引的不可变标识符。该值在联系人创建时由操作系统生成。 |

### `FieldType`

支持的平台：Android、iOS。

字面量类型：`union`

可接受的值为：[Fields](./contacts-legacy.md#fields) | `{Fields}`

### `FormOptions`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| allowsActions(optional) | `boolean` | 分享、添加、创建等操作。 |
| allowsEditing(optional) | `boolean` | 是否允许修改联系人。 |
| alternateName(optional) | `string` | 当联系人没有定义名称时使用。 |
| cancelButtonTitle(optional) | `string` | 左侧栏按钮的名称。仅在编辑已有联系人时适用。 |
| displayedPropertyKeys(optional) | [FieldType[]](https://docs.expo.dev/versions/latest/sdk/contacts-legacy.md#fieldtype) | 查看联系人时将显示的属性。 |
| groupId(optional) | `string` | 新联系人的父分组。 |
| isNew(optional) | `boolean` | 呈现新建联系人控制器。如果设为 `false`，则显示未知控制器。 |
| message(optional) | `string` | 显示在联系人姓名下方的消息。仅在编辑已有联系人时适用。 |
| preventAnimation(optional) | `boolean` | 阻止控制器以动画方式进入。 |
| shouldShowLinkedContacts(optional) | `boolean` | 显示或隐藏相似联系人。 |

### `Group`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id(optional) | `string` | 分组的可编辑名称。 |
| name(optional) | `string` | 代表该分组的不可变 ID。 |

### `GroupQuery`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| containerId(optional) | `string` | 查询属于某个容器的所有分组。 |
| groupId(optional) | `string` | 查询 ID 匹配的分组。 |
| groupName(optional) | `string` | 查询名称匹配的所有分组。 |

### `Image`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| base64(optional) | `string` | 以 Base64 字符串表示的图片。 |
| height(optional) | `number` | 支持的平台：iOS。图片高度 |
| uri(optional) | `string` | 本地图片 URI。注意：如果你有远程 URI，请先用 FileSystem.downloadAsync 下载。 |
| width(optional) | `number` | 支持的平台：iOS。图片宽度。 |

### `InstantMessageAddress`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id(optional) | `string` | 唯一 ID。该值由操作系统生成。 |
| label | `string` | 本地化显示名称。 |
| localizedService(optional) | `string` | 应用的本地化名称。 |
| service(optional) | `string` | 即时通讯应用的名称。 |
| username(optional) | `string` | 即时通讯应用中的用户名。 |

### `PermissionExpiration`

支持的平台：Android、iOS。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值为：`'never'` | `number`

### `PermissionResponse`

支持的平台：Android、iOS。

由权限获取与请求函数返回的对象。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| canAskAgain | `boolean` | 表示是否可以再次向用户请求该特定权限。如果不可以，应引导用户前往"设置"应用来启用或禁用该权限。 |
| expires | `PermissionExpiration` | 决定权限何时过期。 |
| granted | `boolean` | 一个便利的布尔值，表示权限是否已授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 决定权限的状态。 |

### `PhoneNumber`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| countryCode(optional) | `string` | 国家代码。示例：`us` |
| digits(optional) | `string` | 不带格式的电话号码。示例：`8674305` |
| id(optional) | `string` | 唯一 ID。该值由操作系统生成。 |
| isPrimary(optional) | `boolean` | 表示它是否为首选电话号码的标志。 |
| label | `string` | 本地化显示名称。 |
| number(optional) | `string` | 电话号码。 |

### `Relationship`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id(optional) | `string` | 唯一 ID。该值由操作系统生成。 |
| label | `string` | 本地化显示名称。 |
| name(optional) | `string` | 相关联系人的名称。 |

### `SocialProfile`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id(optional) | `string` | 唯一 ID。该值由操作系统生成。 |
| label | `string` | 本地化显示名称。 |
| localizedProfile(optional) | `string` | 本地化的个人资料名称。 |
| service(optional) | `string` | 社交应用的名称。 |
| url(optional) | `string` | Web URL。 |
| userId(optional) | `string` | 社交应用中的用户 ID。 |
| username(optional) | `string` | 社交应用中的用户名。 |

### `UrlAddress`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id(optional) | `string` | 唯一 ID。该值由操作系统生成。 |
| label | `string` | 本地化显示名称。 |
| url(optional) | `string` | Web URL。 |

## 枚举

### `CalendarFormats`

支持的平台：Android、iOS。

#### `Buddhist`

支持的平台：iOS。

`CalendarFormats.Buddhist = "buddhist"`

#### `Chinese`

支持的平台：iOS。

`CalendarFormats.Chinese = "chinese"`

#### `Coptic`

支持的平台：iOS。

`CalendarFormats.Coptic = "coptic"`

#### `EthiopicAmeteAlem`

支持的平台：iOS。

`CalendarFormats.EthiopicAmeteAlem = "ethiopicAmeteAlem"`

#### `EthiopicAmeteMihret`

支持的平台：iOS。

`CalendarFormats.EthiopicAmeteMihret = "ethiopicAmeteMihret"`

#### `Gregorian`

`CalendarFormats.Gregorian = "gregorian"`

#### `Hebrew`

支持的平台：iOS。

`CalendarFormats.Hebrew = "hebrew"`

#### `Indian`

支持的平台：iOS。

`CalendarFormats.Indian = "indian"`

#### `Islamic`

支持的平台：iOS。

`CalendarFormats.Islamic = "islamic"`

#### `IslamicCivil`

支持的平台：iOS。

`CalendarFormats.IslamicCivil = "islamicCivil"`

#### `IslamicTabular`

支持的平台：iOS。

`CalendarFormats.IslamicTabular = "islamicTabular"`

#### `IslamicUmmAlQura`

支持的平台：iOS。

`CalendarFormats.IslamicUmmAlQura = "islamicUmmAlQura"`

#### `ISO8601`

支持的平台：iOS。

`CalendarFormats.ISO8601 = "iso8601"`

#### `Japanese`

支持的平台：iOS。

`CalendarFormats.Japanese = "japanese"`

#### `Persian`

支持的平台：iOS。

`CalendarFormats.Persian = "persian"`

#### `RepublicOfChina`

支持的平台：iOS。

`CalendarFormats.RepublicOfChina = "republicOfChina"`

### `ContactTypes`

支持的平台：Android、iOS。

#### `Company`

`ContactTypes.Company = "company"`

联系人是团体或公司。

#### `Person`

`ContactTypes.Person = "person"`

联系人是真人。

### `ContainerTypes`

支持的平台：Android、iOS。

#### `CardDAV`

`ContainerTypes.CardDAV = "cardDAV"`

使用 cardDAV 协议进行共享。

#### `Exchange`

`ContainerTypes.Exchange = "exchange"`

与电子邮件服务器相关联。

#### `Local`

`ContainerTypes.Local = "local"`

本地非 iCloud 容器。

#### `Unassigned`

`ContainerTypes.Unassigned = "unassigned"`

未知容器。

### `Fields`

支持的平台：Android、iOS。

#### `Addresses`

`Fields.Addresses = "addresses"`

#### `Birthday`

`Fields.Birthday = "birthday"`

#### `Company`

`Fields.Company = "company"`

#### `ContactType`

`Fields.ContactType = "contactType"`

#### `Dates`

`Fields.Dates = "dates"`

#### `Department`

`Fields.Department = "department"`

#### `Emails`

`Fields.Emails = "emails"`

#### `ExtraNames`

`Fields.ExtraNames = "extraNames"`

#### `FirstName`

`Fields.FirstName = "firstName"`

#### `ID`

`Fields.ID = "id"`

#### `Image`

`Fields.Image = "image"`

#### `ImageAvailable`

`Fields.ImageAvailable = "imageAvailable"`

#### `InstantMessageAddresses`

`Fields.InstantMessageAddresses = "instantMessageAddresses"`

#### `IsFavorite`

支持的平台：Android。

`Fields.IsFavorite = "isFavorite"`

#### `JobTitle`

`Fields.JobTitle = "jobTitle"`

#### `LastName`

`Fields.LastName = "lastName"`

#### `MaidenName`

`Fields.MaidenName = "maidenName"`

#### `MiddleName`

`Fields.MiddleName = "middleName"`

#### `Name`

`Fields.Name = "name"`

#### `NamePrefix`

`Fields.NamePrefix = "namePrefix"`

#### `NameSuffix`

`Fields.NameSuffix = "nameSuffix"`

#### `Nickname`

`Fields.Nickname = "nickname"`

#### `NonGregorianBirthday`

支持的平台：iOS。

`Fields.NonGregorianBirthday = "nonGregorianBirthday"`

#### `Note`

`Fields.Note = "note"`

#### `PhoneNumbers`

`Fields.PhoneNumbers = "phoneNumbers"`

#### `PhoneticFirstName`

`Fields.PhoneticFirstName = "phoneticFirstName"`

#### `PhoneticLastName`

`Fields.PhoneticLastName = "phoneticLastName"`

#### `PhoneticMiddleName`

`Fields.PhoneticMiddleName = "phoneticMiddleName"`

#### `RawImage`

`Fields.RawImage = "rawImage"`

#### `Relationships`

`Fields.Relationships = "relationships"`

#### `SocialProfiles`

支持的平台：iOS。

`Fields.SocialProfiles = "socialProfiles"`

#### `UrlAddresses`

`Fields.UrlAddresses = "urlAddresses"`

### `PermissionStatus`

支持的平台：Android、iOS。

#### `DENIED`

`PermissionStatus.DENIED = "denied"`

用户拒绝了该权限。

#### `GRANTED`

`PermissionStatus.GRANTED = "granted"`

用户授予了该权限。

#### `UNDETERMINED`

`PermissionStatus.UNDETERMINED = "undetermined"`

用户尚未授予或拒绝该权限。

### `SortTypes`

支持的平台：Android、iOS。

#### `FirstName`

`SortTypes.FirstName = "firstName"`

按名的升序排序。

#### `LastName`

`SortTypes.LastName = "lastName"`

按姓的升序排序。

#### `None`

`SortTypes.None = "none"`

不应用任何排序。

#### `UserDefault`

支持的平台：Android。

`SortTypes.UserDefault = "userDefault"`

用户默认的排序方式。

## 权限

### Android

该库会自动向你的应用添加 `READ_CONTACTS` 和 `WRITE_CONTACTS` 权限：

| Android 权限 | 说明 |
| --- | --- |
| `READ_CONTACTS` | 允许应用读取用户的联系人数据。 |
| `WRITE_CONTACTS` | 允许应用写入用户的联系人数据。 |

### iOS

该库使用以下用途说明键：

| Info.plist 键 | 说明 |
| --- | --- |
| `NSContactsUsageDescription` | 一条消息，告诉用户应用为何要请求访问用户的联系人。 |
