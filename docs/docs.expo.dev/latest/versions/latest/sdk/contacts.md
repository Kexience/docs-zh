---
source_url: https://docs.expo.dev/versions/latest/sdk/contacts
source_hash: sha256:3b92dacc997f46fe1d28943651fb296ab5060af0ba4f1a8e930c618fa1cbae61
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Contacts

一个提供访问手机系统通讯录能力的库。

Android, iOS, Included in Expo Go

推荐版本：~58.0.12

`expo-contacts` 提供对设备系统通讯录的访问，让你可以获取联系人信息，也可以新增、编辑或删除联系人。在 iOS 上，联系人具有多层分组体系，你也可以通过这套 API 访问。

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

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

如果你在项目中使用 config plugin（[Continuous Native Generation (CNG)](../../../workflow/continuous-native-generation.md)），可以通过 `expo-contacts` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置各种无法在运行时设置、且需要重新构建应用二进制才能生效的属性。如果你的应用**不**使用 CNG，就需要手动配置该库。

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

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `contactsPermission` | `"Allow $(PRODUCT_NAME) to access your contacts"` | 仅适用于：iOS。用于设置 [`NSContactsUsageDescription`](./contacts.md#ios) 权限提示文案的字符串。 |

#### 你是否在现有 React Native 应用中使用该库？

如果你没有使用 Continuous Native Generation（[CNG](../../../workflow/continuous-native-generation.md)）（也就是在手动使用原生 **android** 和 **ios** 工程），那就需要在原生工程中配置以下权限：

-   对于 Android，把 `android.permission.READ_CONTACTS` 和 `android.permission.WRITE_CONTACTS` 权限添加到项目的 **android/app/src/main/AndroidManifest.xml**：
    
    ```xml
    <uses-permission android:name="android.permission.READ_CONTACTS" />
    <uses-permission android:name="android.permission.WRITE_CONTACTS" />
    ```
    
-   对于 iOS，把 `NSContactsUsageDescription` 键添加到项目的 **ios/[app]/Info.plist**：
    
    ```xml
    <key>NSContactsUsageDescription</key>
    <string>Allow $(PRODUCT_NAME) to access your contacts</string>
    ```
    

## 用法

#### 联系人操作

```tsx Contacts manipulations
const contact = await Contact.create({ givenName: 'John', familyName: 'Doe' });
// { givenName: "John", familyName: "Doe"}

await contact.setGivenName('Andrew');
// { givenName: "Andrew", familyName: "Doe"}

await contact.addPhone({ label: 'work', number: '+12345678912' });
// { givenName: "Andrew", familyName: "Doe", phones: [{label: "work", number: "+12345678912"}]}

const phones = await contact.getPhones();
// Changes only the defined fields, leaves the rest unchanged
await contact.patch({ phones: [...phones, { label: 'home', number: '+98765432198' }] });
/*
{
  givenName: "Andrew",
  familyName: "Doe",
  phones: [
    {label: "work", number: "+12345678912"},
    {label: "home", number: "+98765432198"}
  ]
}
*/

// Replaces all fields with the ones defined in the object
await contact.update({ givenName: 'John', familyName: 'Doe' });
// { givenName: "John", familyName: "Doe"}
```

#### 获取联系人

```tsx Retrieving contacts
const contactDetails = await Contact.getAllDetails([ContactField.FULL_NAME, ContactField.PHONES], {
  limit: 20,
  offset: 10,
  sortOrder: ContactsSortOrder.GivenName,
});

// Contact instance can be created from fetched details
const contacts = contactDetails.map(item => new Contact(item.id));

const contactsFromGetAll = await Contact.getAll({
  limit: 20,
  offset: 10,
  sortOrder: ContactsSortOrder.GivenName,
});
```

#### 联系人无限滚动示例

```tsx Contacts infinite scroll example
import { Contact, ContactField, PartialContactDetails } from 'expo-contacts';
import { useEffect, useState } from 'react';
import { FlatList, Text, View } from 'react-native';

const FIELDS = [ContactField.FULL_NAME, ContactField.PHONES] as const;

export default function InfiniteContacts() {
  const [contactDetails, setContactDetails] = useState<PartialContactDetails<typeof FIELDS>[]>([]);

  useEffect(() => {
    loadMore();
  }, []);

  const loadMore = async () => {
    const newBatch = await Contact.getAllDetails(FIELDS, {
      limit: 20,
      offset: contactDetails.length,
    });
    setContactDetails(prev => [...prev, ...newBatch]);
  };

  return (
    <View style={{ flex: 1 }}>
      <FlatList
        data={contactDetails}
        keyExtractor={item => item.id}
        onEndReached={loadMore}
        onEndReachedThreshold={0.5}
        renderItem={({ item }) => (
          <View style={{ padding: 10, borderBottomWidth: 1, borderColor: '#ccc' }}>
            <Text>{item.fullName}</Text>
            <Text>{item.phones[0]?.number ?? 'No phone number'}</Text>
          </View>
        )}
      />
    </View>
  );
}
```

#### 编辑联系人表单示例

```tsx Edit contact form example
import { Contact, ContactField, ContactPatch } from 'expo-contacts';
import { useEffect, useState } from 'react';
import { Alert, Button, ScrollView, Text, TextInput, View } from 'react-native';

export default function ContactForm() {
  const [contact, setContact] = useState<Contact | null>(null);
  const [contactPatch, setContactPatch] = useState<ContactPatch>({});
  const [newPhoneInput, setNewPhoneInput] = useState('');

  useEffect(() => {
    Contact.getAll({ limit: 1 }).then(async ([first]) => {
      if (first) {
        setContact(first);
        setContactPatch(await first.getDetails([ContactField.GIVEN_NAME, ContactField.PHONES]));
      }
    });
  }, []);

  if (!contactPatch && contact) {
    return <Text style={{ marginTop: 50 }}>Loading details...</Text>;
  }

  const handleChangeName = (text: string) =>
    setContactPatch(prev => ({ ...prev, givenName: text }));

  const handleAddPhone = () => {
    if (!newPhoneInput) {
      return;
    }
    setContactPatch(prev => ({
      ...prev,
      phones: [...(prev.phones || []), { label: 'mobile', number: newPhoneInput }],
    }));
    setNewPhoneInput('');
  };

  const handleRemovePhone = (idx: number) =>
    setContactPatch(prev => ({
      ...prev,
      phones: prev.phones?.filter((_, i) => i !== idx),
    }));

  const handlePatch = async () => {
    if (contact) {
      await contact.patch(contactPatch);
    }
    Alert.alert('Contact patched successfully');
  };

  if (!contact) {
    return <Text style={{ marginTop: 50 }}>Loading...</Text>;
  }

  return (
    <ScrollView style={{ padding: 20, paddingTop: 60 }}>
      <Text style={{ fontWeight: 'bold', marginBottom: 10 }}>Edit ID: {contact.id}</Text>

      <Text>Name:</Text>
      <TextInput
        style={{ borderWidth: 1, padding: 5, marginBottom: 10 }}
        value={contactPatch.givenName || ''}
        onChangeText={handleChangeName}
      />

      <Text>Phones:</Text>
      {contactPatch.phones?.map((phone, index) => (
        <View key={index} style={{ flexDirection: 'row', alignItems: 'center', marginBottom: 5 }}>
          <Text style={{ flex: 1 }}>{phone.number}</Text>
          <Button title="Remove" onPress={() => handleRemovePhone(index)} />
        </View>
      ))}

      <View style={{ flexDirection: 'row', marginBottom: 20, marginTop: 10 }}>
        <TextInput
          style={{ borderWidth: 1, flex: 1, padding: 5, marginRight: 5 }}
          value={newPhoneInput}
          onChangeText={setNewPhoneInput}
          placeholder="New phone..."
        />
        <Button title="Add" onPress={handleAddPhone} />
      </View>

      <Button title="PATCH CONTACT" onPress={handlePatch} />
    </ScrollView>
  );
}
```

## API

```jsx
import { Contact } from 'expo-contacts';
```

## 组件

### `ContactAccessButton`

支持的平台：iOS 18.0+。

类型：React.[PureComponent](https://react.dev/reference/react/PureComponent)<[ContactAccessButtonProps](./contacts.md#contactaccessbuttonprops)\>

创建一个联系人访问按钮，用于在“受限访问”授权下快速添加联系人。

更多细节可查看 Apple 关于底层 [`ContactAccessButton`](https://developer.apple.com/documentation/contactsui/contactaccessbutton) SwiftUI 视图的文档。

ContactAccessButtonProps

### `backgroundColor`

支持的平台：iOS 18.0+。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

按钮背景的颜色。所提供的颜色不应是透明的，否则可能无法满足平台对按钮可读性的要求。

### `caption`

支持的平台：iOS 18.0+。

可选 • 字面量类型：`string`

当查询只产生一个结果时，联系人访问按钮会在匹配的联系人姓名下方显示该副标题。取值可以为无（默认）、电子邮件地址或电话号码。

可接受的值：`'default'` | `'email'` | `'phone'`

### `ignoredEmails`

支持的平台：iOS 18.0+。

可选 • 类型：`string[]`

一个电子邮件地址数组。搜索时会忽略那些既匹配查询、又与该数组中任一电子邮件地址相同的联系人。

### `ignoredPhoneNumbers`

支持的平台：iOS 18.0+。

可选 • 类型：`string[]`

一个电话号码数组。搜索时会忽略那些既匹配查询、又与该集合中任一电话号码相同的联系人。

### `query`

支持的平台：iOS 18.0+。

可选 • 类型：`string`

用于匹配尚未暴露给应用的联系人的字符串。你通常从应用里呈现的搜索 UI（例如文本输入框）中获取该值。

### `textColor`

支持的平台：iOS 18.0+。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

按钮标题的颜色。副标题文本会使用该颜色略微变暗的版本。请确保文字与背景之间有良好的对比度，否则可能无法满足平台对按钮可读性的要求。

### `tintColor`

支持的平台：iOS 18.0+。

可选 • 类型：[ColorValue](https://reactnative.dev/docs/colors)

按钮以及匹配结果多于一个时所呈现的模态框的着色颜色。

#### 继承的属性

-   [ViewProps](https://reactnative.dev/docs/view#props)

## 静态方法

### `isAvailable()`

支持的平台：Android、iOS。

返回一个布尔值，表示 `ContactAccessButton` 在该平台上是否可用。仅在 iOS 18.0 及更高版本上为 `true`。

返回：`boolean`

## 类

### `Contact`

支持的平台：Android、iOS。

类型：Class extends [Contact](./contacts.md#contact)

表示设备通讯录中的一个联系人。

-   数据获取：联系人详情可以通过 `getDetails` 方法访问，也可以通过特定的 getter（如 `getEmails` 和 `getPhones`）获取。
    
-   修改：要更新联系人，可以使用 `patch` 或 `update` 进行批量操作，也可以使用 `addEmail`、`deletePhone` 等特定的修改方法。
    

示例

```ts
const contact = await Contact.create({
   givenName: 'John',
   familyName: 'Doe',
   phones: [{ label: 'mobile', number: '+12123456789' }]
});
```

Contact 属性

### `id`

支持的平台：Android、iOS。

类型：`string`

联系人的唯一标识符。

-   在 iOS 上，它是唯一的 UUID 字符串。
-   在 Android 上，它是 `ContactsContract.Contacts` 表中的 `_ID` 列。

Contact 方法

### `addAddress(address)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `address` | [NewAddress](./contacts.md#newaddress) | 要新增的地址对象。 |

  

为联系人新增一个邮寄地址。

返回：`Promise<string>`

一个 promise，解析为新添加地址的 ID。

示例

```ts
await contact.addAddress({ label: 'home', street: '123 Main St', city: 'London' });
```

### `addDate(date)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `date` | [NewDate](./contacts.md#newdate) | 要新增的日期对象。 |

  

为联系人新增一个日期（例如纪念日、生日）。

返回：`Promise<string>`

一个 promise，解析为新添加日期的 ID。

示例

```ts
await contact.addDate({ label: 'anniversary', date: { day: 1, month: 1 } });
```

### `addEmail(email)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `email` | [NewEmail](./contacts.md#newemail) | 要新增的电子邮件对象。 |

  

为联系人新增一个电子邮件地址。

返回：`Promise<string>`

一个 promise，解析为新添加电子邮件的 ID。

示例

```ts
const newEmailId = await contact.addEmail({ label: 'work', address: 'work@example.com' });
```

### `addExtraName(extraName)`

支持的平台：Android。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `extraName` | [NewExtraName](./contacts.md#newextraname) | 要新增的附加姓名字段对象。 |

  

为联系人新增一个附加姓名（例如昵称、娘家姓）。

返回：`Promise<string>`

一个 promise，解析为新添加附加姓名的 ID。

示例

```ts
await contact.addExtraName({ label: 'nickname', name: 'Johnny' });
```

### `addImAddress(imAddress)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `imAddress` | [NewImAddress](./contacts.md#newimaddress) | 要新增的即时通讯地址对象。 |

  

为联系人新增一个即时通讯地址。

返回：`Promise<string>`

一个 promise，解析为新添加即时通讯地址的 ID。

示例

```ts
await contact.addImAddress({ service: 'Skype', username: 'user123' });
```

### `addPhone(phone)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `phone` | [NewPhone](./contacts.md#newphone) | 要新增的电话对象。 |

  

为联系人新增一个电话号码。

返回：`Promise<string>`

一个 promise，解析为新添加电话号码的 ID。

示例

```ts
const newPhoneId = await contact.addPhone({ label: 'home', number: '+12123456789' });
```

### `addRelation(relation)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `relation` | [NewRelation](./contacts.md#newrelation) | 要新增的关系对象。 |

  

为联系人新增一个关系（例如兄弟、姐妹）。

返回：`Promise<string>`

一个 promise，解析为新添加关系的 ID。

示例

```ts
await contact.addRelation({ label: 'brother', name: 'Mark' });
```

### `addSocialProfile(socialProfile)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `socialProfile` | [NewSocialProfile](./contacts.md#newsocialprofile) | 要新增的社交资料对象。 |

  

为联系人新增一个社交资料。

返回：`Promise<string>`

一个 promise，解析为新添加社交资料的 ID。

示例

```ts
await contact.addSocialProfile({ service: 'twitter', username: 'myhandle' });
```

### `addUrlAddress(urlAddress)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `urlAddress` | [NewUrlAddress](./contacts.md#newurladdress) | 要新增的 URL 地址对象。 |

  

为联系人新增一个 URL/网站。

返回：`Promise<string>`

一个 promise，解析为新添加 URL 的 ID。

示例

```ts
await contact.addUrlAddress({ label: 'blog', url: '[https://myblog.com](https://myblog.com)' });
```

### `create(contact)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `contact` | [CreateContactRecord](./contacts.md#createcontactrecord) | 要创建的联系人数据。 |

  

一个静态方法，用于创建新的联系人。

返回：`Promise<Contact>`

一个 promise，解析为新创建的 [`Contact`](./contacts.md#contact) 实例。

示例

```ts
const newContactDetails: CreateContactRecord = {
   givenName: 'Jane',
   familyName: 'Doe',
   phones: [{ label: 'mobile', number: '+12123456789' }]
};
const newContact = await Contact.create(newContactDetails);
```

### `delete()`

支持的平台：Android、iOS。

从设备通讯录中删除该联系人。

返回：`Promise<void>`

一个 promise，在联系人成功删除后解析。

示例

```ts
await contact.delete();
```

### `deleteAddress(address)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `address` | [ExistingAddress](./contacts.md#existingaddress) | 要删除的现有地址对象。 |

  

从联系人中删除特定的邮寄地址。

返回：`Promise<void>`

示例

```ts
await contact.deleteAddress(existingAddress);
```

### `deleteDate(date)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `date` | [ExistingDate](./contacts.md#existingdate) | 要删除的现有日期对象。 |

  

从联系人中删除特定的日期。

返回：`Promise<void>`

示例

```ts
await contact.deleteDate(existingDate);
```

### `deleteEmail(email)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `email` | [ExistingEmail](./contacts.md#existingemail) | 要删除的现有电子邮件对象。 |

  

从联系人中删除特定的电子邮件地址。

返回：`Promise<void>`

示例

```ts
await contact.deleteEmail(existingEmail);
```

### `deleteExtraName(extraName)`

支持的平台：Android。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `extraName` | string \| [ExistingExtraName](./contacts.md#existingextraname) | 现有的附加姓名字段对象或其 ID 字符串。 |

  

从联系人中删除特定的附加姓名。

返回：`Promise<void>`

示例

```ts
await contact.deleteExtraName(existingExtraName);
```

### `deleteImAddress(imAddress)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `imAddress` | [ExistingImAddress](./contacts.md#existingimaddress) | 要删除的现有即时通讯地址对象。 |

  

从联系人中删除特定的即时通讯地址。

返回：`Promise<void>`

示例

```ts
await contact.deleteImAddress(existingImAddress);
```

### `deletePhone(phone)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `phone` | [ExistingPhone](./contacts.md#existingphone) | 要删除的现有电话对象。 |

  

从联系人中删除特定的电话号码。

返回：`Promise<void>`

示例

```ts
await contact.deletePhone(existingPhone);
```

### `deleteRelation(relation)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `relation` | string \| [ExistingRelation](./contacts.md#existingrelation) | 现有的关系对象或其 ID 字符串。 |

  

从联系人中删除特定的关系。

返回：`Promise<void>`

示例

```ts
await contact.deleteRelation(existingRelation);
```

### `deleteSocialProfile(socialProfile)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `socialProfile` | [ExistingSocialProfile](./contacts.md#existingsocialprofile) | 要删除的现有社交资料对象。 |

  

从联系人中删除特定的社交资料。

返回：`Promise<void>`

示例

```ts
await contact.deleteSocialProfile(existingSocialProfile);
```

### `deleteUrlAddress(urlAddress)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `urlAddress` | [ExistingUrlAddress](./contacts.md#existingurladdress) | 要删除的现有 URL 地址对象。 |

  

从联系人中删除特定的 URL 地址。

返回：`Promise<void>`

示例

```ts
await contact.deleteUrlAddress(existingUrlAddress);
```

### `editWithForm(options)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `options`（可选） | [FormOptions](./contacts.md#formoptions) | 仅 iOS 可用的表单配置选项。 |

  

打开该联系人的原生联系人编辑器。

返回：`Promise<boolean>`

一个 promise，如果更改被保存则解析为 `true`，否则解析为 `false`。

### `getAddresses()`

支持的平台：Android、iOS。

获取与该联系人关联的所有邮寄地址。

返回：`Promise<ExistingAddress[]>`

一个 promise，解析为现有地址数组。

示例

```ts
const addresses = await contact.getAddresses();
```

### `getAll(options)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `options`（可选） | [ContactQueryOptions](./contacts.md#contactqueryoptions) | 用于筛选、排序或限制结果的选项。 |

  

一个静态方法，用于从通讯录中获取所有联系人。

返回：`Promise<Contact[]>`

一个 promise，解析为 [`Contact`](./contacts.md#contact) 实例数组。

示例

```ts
const contacts = await Contact.getAll({
  sort: ContactSortOrder.FirstName,
  limit: 10,
  offset: 0,
  name: 'John'
});
```

### `getAllDetails(fields, options)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `fields` | `T` | 要获取的字段列表。 |
| `options`（可选） | [ContactQueryOptions](./contacts.md#contactqueryoptions) | 用于筛选联系人的查询选项。 |

  

一个静态方法，用于获取所有联系人（或其中一部分联系人）的指定字段。这是一个用于批量获取数据的优化方法；它避免创建完整的 [`Contact`](./contacts.md#contact) 实例。

返回：`Promise<PartialContactDetails[]>`

一个 promise，解析为部分联系人详情对象的数组。

示例

```ts
const allDetails = await Contact.getAllDetails(['givenName', 'phones'], {
  limit: 10,
  name: 'John'
});
```

### `getBirthday()`

支持的平台：iOS。

获取联系人的生日。

返回：`Promise<ContactDate | null>`

一个 promise，解析为 ContactDate 对象，未设置时为 `null`。

示例

```ts
const birthday = await contact.getBirthday();
```

### `getCompany()`

支持的平台：Android、iOS。

获取公司名称。

返回：`Promise<string | null>`

一个 promise，解析为公司名称字符串，未设置时为 `null`。

示例

```ts
const company = await contact.getCompany(); // 'Example Inc.'
```

### `getCount()`

支持的平台：Android、iOS。

一个静态方法，用于获取通讯录中联系人的总数。

返回：`Promise<number>`

一个 promise，解析为联系人的数量。

示例

```ts
const contactCount = await Contact.getCount(); // 42
```

### `getDates()`

支持的平台：Android、iOS。

获取与该联系人关联的所有日期。

返回：`Promise<ExistingDate[]>`

一个 promise，解析为现有日期数组。

示例

```ts
const dates = await contact.getDates();
```

### `getDepartment()`

支持的平台：Android、iOS。

获取部门名称。

返回：`Promise<string | null>`

一个 promise，解析为部门名称字符串，未设置时为 `null`。

示例

```ts
const department = await contact.getDepartment(); // 'Sales'
```

### `getDetails(fields)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `fields`（可选） | `T` | 要获取的字段名数组。如果省略，则获取所有可用字段。 |

  

获取该联系人的特定详情。当你只想获取联系人的某些字段时，该方法很有用。

返回：`Promise<PartialContactDetails<T>>`

一个 promise，解析为包含所请求详情对象。

示例

```ts
const details = await contact.getDetails([ContactField.GivenName, ContactField.Phones]);
details.givenName; // 'John'
details.familyName; // undefined
details.phones; // [{ label: 'mobile', number: '+12123456789' }]
```

### `getEmails()`

支持的平台：Android、iOS。

获取与该联系人关联的所有电子邮件地址。

返回：`Promise<ExistingEmail[]>`

一个 promise，解析为现有电子邮件数组。

示例

```ts
const emails = await contact.getEmails();
```

### `getExtraNames()`

支持的平台：Android。

获取与该联系人关联的所有附加姓名。

返回：`Promise<ExistingExtraName[]>`

一个 promise，解析为现有附加姓名数组。

示例

```ts
const extraNames = await contact.getExtraNames();
```

### `getFamilyName()`

支持的平台：Android、iOS。

获取姓氏。

返回：`Promise<string | null>`

一个 promise，解析为姓氏字符串，未设置时为 `null`。

示例

```ts
const familyName = await contact.getFamilyName(); // 'Doe'
```

### `getFullName()`

支持的平台：Android、iOS。

获取联系人的完整姓名。完整姓名的构成形式取决于平台。该字段是只读的，不能直接设置。要修改姓名的各个组成部分，请使用对应的 setter。

返回：`Promise<string>`

一个 promise，解析为完整姓名字符串。

示例

```ts
const fullName = await contact.getFullName(); // 'John Doe'
```

### `getGivenName()`

支持的平台：Android、iOS。

获取名字。

返回：`Promise<string | null>`

一个 promise，解析为名字字符串，未设置时为 `null`。

示例

```ts
const givenName = await contact.getGivenName(); // 'John'
```

### `getImAddresses()`

支持的平台：iOS。

获取与该联系人关联的所有即时通讯地址。

返回：`Promise<ExistingImAddress[]>`

一个 promise，解析为现有即时通讯地址数组。

示例

```ts
const ims = await contact.getImAddresses();
```

### `getImage()`

支持的平台：Android、iOS。

获取联系人全分辨率图片的 URI。

返回：`Promise<string | null>`

一个 promise，解析为图片 URI 字符串，未设置时为 `null`。

示例

```ts
const imageUri = await contact.getImage();
```

### `getIsFavourite()`

支持的平台：Android。

获取该联系人是否被标记为收藏。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示该联系人是否为收藏。

示例

```ts
const isFavourite = await contact.getIsFavourite() // true
```

### `getJobTitle()`

支持的平台：Android、iOS。

获取职位名称。

返回：`Promise<string | null>`

一个 promise，解析为职位名称字符串，未设置时为 `null`。

示例

```ts
const jobTitle = await contact.getJobTitle(); // 'Software Engineer'
```

### `getMaidenName()`

支持的平台：iOS。

获取娘家姓。

返回：`Promise<string | null>`

一个 promise，解析为娘家姓字符串，未设置时为 `null`。

示例

```ts
const maidenName = await contact.getMaidenName();
```

### `getMiddleName()`

支持的平台：Android、iOS。

获取中间名。

返回：`Promise<string | null>`

一个 promise，解析为中间名字符串，未设置时为 `null`。

示例

```ts
const middleName = await contact.getMiddleName(); // 'Marie'
```

### `getNickname()`

支持的平台：iOS。

获取昵称。

返回：`Promise<string | null>`

一个 promise，解析为昵称字符串，未设置时为 `null`。

示例

```ts
const nickname = await contact.getNickname(); // 'Johnny'
```

### `getNonGregorianBirthday()`

支持的平台：iOS。

获取联系人的非公历生日。

返回：`Promise<NonGregorianBirthday | null>`

一个 promise，解析为 NonGregorianBirthday 对象，未设置时为 `null`。

示例

```ts
const nonGregorianBirthday = await contact.getNonGregorianBirthday();
```

### `getNote()`

支持的平台：Android、iOS。

获取与该联系人关联的备注。

> 在 iOS 上，`note` 字段[需要你的应用申请额外的 entitlement](https://developer.apple.com/documentation/bundleresources/entitlements/com_apple_developer_contacts_notes)。Expo Go 应用不包含这些 entitlement，因此要测试该功能，你需要[向 Apple 申请该 entitlement](https://developer.apple.com/contact/request/contact-note-field)，在 **app config** 中把 [`ios.accessesContactNotes`](../config/app.md#accessescontactnotes) 字段设为 `true`，并[创建你的开发构建](https://docs.expo.dev/develop/development-builds/introduction.md#how-would-you-like-to-build-your-development-build)。

返回：`Promise<string | null>`

一个 promise，解析为备注字符串，未设置时为 `null`。

示例

```ts
const note = await contact.getNote(); // 'Met at the conference'
```

### `getPhones()`

支持的平台：Android、iOS。

获取与该联系人关联的所有电话号码。

返回：`Promise<ExistingPhone[]>`

一个 promise，解析为现有电话号码数组。

示例

```ts
const phones = await contact.getPhones();
```

### `getPhoneticCompanyName()`

支持的平台：Android、iOS。

获取公司名称的注音表示。

返回：`Promise<string | null>`

一个 promise，解析为公司名称注音字符串，未设置时为 `null`。

示例

```ts
const phoneticCompanyName = await contact.getPhoneticCompanyName(); // 'Ekzampl Inc.'
```

### `getPhoneticFamilyName()`

支持的平台：Android、iOS。

获取姓氏的注音表示。

返回：`Promise<string | null>`

一个 promise，解析为姓氏注音字符串，未设置时为 `null`。

示例

```ts
const phoneticFamilyName = await contact.getPhoneticFamilyName(); // 'Smyth'
```

### `getPhoneticGivenName()`

支持的平台：Android、iOS。

获取名字的注音表示。

返回：`Promise<string | null>`

一个 promise，解析为名字注音字符串，未设置时为 `null`。

示例

```ts
const phoneticGivenName = await contact.getPhoneticGivenName(); // 'Jon'
```

### `getPhoneticMiddleName()`

支持的平台：Android、iOS。

获取中间名的注音表示。

返回：`Promise<string | null>`

一个 promise，解析为中间名注音字符串，未设置时为 `null`。

示例

```ts
const phoneticMiddleName = await contact.getPhoneticMiddleName(); // 'Maree'
```

### `getPrefix()`

支持的平台：Android、iOS。

获取姓名前缀。

返回：`Promise<string | null>`

一个 promise，解析为前缀字符串，未设置时为 `null`。

示例

```ts
const prefix = await contact.getPrefix(); // 'Dr.'
```

### `getRelations()`

支持的平台：Android、iOS。

获取与该联系人关联的所有关系。

返回：`Promise<ExistingRelation[]>`

一个 promise，解析为现有关系数组。

示例

```ts
const relations = await contact.getRelations();
```

### `getSocialProfiles()`

支持的平台：iOS。

获取与该联系人关联的所有社交资料。

返回：`Promise<ExistingSocialProfile[]>`

一个 promise，解析为现有社交资料数组。

示例

```ts
const profiles = await contact.getSocialProfiles();
```

### `getSuffix()`

支持的平台：Android、iOS。

获取姓名后缀。

返回：`Promise<string | null>`

一个 promise，解析为后缀字符串，未设置时为 `null`。

示例

```ts
const suffix = await contact.getSuffix(); // 'Jr.'
```

### `getThumbnail()`

支持的平台：Android、iOS。

获取联系人缩略图的 URI。该字段是只读的，由全分辨率图片派生而来。

返回：`Promise<string | null>`

一个 promise，解析为缩略图 URI 字符串，未设置时为 `null`。

示例

```ts
const thumbnailUri = await contact.getThumbnail();
```

### `getUrlAddresses()`

支持的平台：Android、iOS。

获取与该联系人关联的所有 URL 地址。

返回：`Promise<ExistingUrlAddress[]>`

一个 promise，解析为现有 URL 地址数组。

示例

```ts
const urls = await contact.getUrlAddresses();
```

### `hasAny()`

支持的平台：Android、iOS。

一个静态方法，用于检查通讯录中是否存在任何联系人。

返回：`Promise<boolean>`

一个 promise，如果至少存在一个联系人则解析为 `true`。

示例

```ts
const hasContacts = await Contact.hasAny(); // true
```

### `patch(contact)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `contact` | [ContactPatch](./contacts.md#contactpatch) | 包含待更新字段的部分联系人记录。 |

  

对联系人应用部分更新。未定义的字段会被忽略。若提供了 `emails` 或 `phones` 之类的列表，则会被整体替换。如果你想覆盖整个联系人，请改用 `update` 方法。

返回：`Promise<void>`

示例

```ts
const details = await contact.getDetails([ContactField.GivenName, ContactField.FamilyName, ContactField.Phones]);
details.givenName = 'Jane'; // updates the given name
details.familyName = null; // clears the family name
details.phones = [
   ...details.phones,  // keeps existing phone numbers
   { label: 'newPhone', number: '+12123456789' } // adds a new phone number
];
await contact.patch(details);
```

### `presentAccessPicker()`

支持的平台：iOS。

一个静态方法，用于呈现一个系统对话框，请求访问特定联系人（iOS 18+）。

返回：`Promise<Contact[]>`

一个 promise，解析为用户已授权访问的 [`Contact`](./contacts.md#contact) 实例数组。

示例

```ts
const contacts = await Contact.presentAccessPicker();
```

### `presentCreateForm(contact, options)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `contact`（可选） | [CreateContactRecord](./contacts.md#createcontactrecord) | 表单的可选预填数据。 |
| `options`（可选） | [CreateFormOptions](./contacts.md#createformoptions) | 仅 iOS 可用的表单配置选项。 |

  

一个静态方法，用于打开原生的“新建联系人”表单。

返回：`Promise<boolean>`

一个 promise，如果联系人被创建则解析为 `true`，否则解析为 `false`。

示例

```ts
const wasCreated = await Contact.presentCreateForm({
  givenName: 'Jane',
  familyName: 'Doe'
});
```

### `presentPicker()`

支持的平台：Android、iOS。

一个静态方法，用于打开原生联系人选择器 UI，让用户选择一个联系人。

返回：`Promise<Contact | null>`

一个 promise，解析为所选的 [`Contact`](./contacts.md#contact) 实例，用户取消时为 `null`。

示例

```ts
const contact = await Contact.presentPicker();
if (contact) {
  // user selected a contact
}
```

### `setBirthday(birthday)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `birthday` | [ContactDate](./contacts.md#contactdate) \| null | 新的 ContactDate 对象，或 `null` 以清除它。 |

  

设置联系人的生日。要在 Android 上设置生日，请使用标签为 'birthday' 的 `addDate` 方法。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setBirthday({ year: '1990', month: '1', day: '1' });
```

### `setCompany(company)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `company` | `string \| null` | 新的公司名称字符串，或 `null` 以清除它。 |

  

设置公司名称。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setCompany('Example Inc.');
```

### `setDepartment(department)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `department` | `string \| null` | 新的部门名称字符串，或 `null` 以清除它。 |

  

设置部门名称。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setDepartment('Sales');
```

### `setFamilyName(familyName)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `familyName` | `string \| null` | 新的姓氏字符串，或 `null` 以清除它。 |

  

设置姓氏。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setFamilyName('Smith');
```

### `setGivenName(givenName)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `givenName` | `string \| null` | 新的名字字符串，或 `null` 以清除它。 |

  

设置名字。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setGivenName('Jane');
```

### `setImage(imageUri)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `imageUri` | `string \| null` | 图片的本地文件 URI，或 `null` 以移除它。 |

  

设置联系人的图片。

> **注意**：如果你有远程 URI，必须先把图片下载到本地文件。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setImage('file:///path/to/new/image.jpg');
```

### `setIsFavourite(isFavourite)`

支持的平台：Android。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `isFavourite` | `boolean` | 一个布尔值，表示是否把该联系人标记为收藏。 |

  

设置联系人的收藏状态。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setIsFavourite(true);
```

### `setJobTitle(jobTitle)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `jobTitle` | `string \| null` | 新的职位名称字符串，或 `null` 以清除它。 |

  

设置职位名称。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setJobTitle('Product Manager');
```

### `setMaidenName(maidenName)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `maidenName` | `string \| null` | 新的娘家姓字符串，或 `null` 以清除它。 |

  

设置娘家姓。要在 Android 上设置娘家姓，请使用标签为 'maidenname' 的 `addExtraName` 方法。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setMaidenName('Johnson');
```

### `setMiddleName(middleName)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `middleName` | `string \| null` | 新的中间名字符串，或 `null` 以清除它。 |

  

设置中间名。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setMiddleName('Lee');
```

### `setNickname(nickname)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `nickname` | `string \| null` | 新的昵称字符串，或 `null` 以清除它。 |

  

设置昵称。要在 Android 上设置昵称，请使用标签为 'nickname' 的 `addExtraName` 方法。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setNickname('Jojo');
```

### `setNonGregorianBirthday(nonGregorianBirthday)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `nonGregorianBirthday` | [NonGregorianBirthday](./contacts.md#nongregorianbirthday) \| null | 新的 NonGregorianBirthday 对象，或 `null` 以清除它。 |

  

设置联系人的非公历生日。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setNonGregorianBirthday({
   year: '2563',
   month: '5',
   day: '15',
   calendar: NonGregorianCalendar.buddhist
});
```

### `setNote(note)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `note` | `string \| null` | 新的备注字符串，或 `null` 以清除它。 |

  

设置联系人的备注。

> 在 iOS 上，`note` 字段[需要你的应用申请额外的 entitlement](https://developer.apple.com/documentation/bundleresources/entitlements/com_apple_developer_contacts_notes)。Expo Go 应用不包含这些 entitlement，因此要测试该功能，你需要[向 Apple 申请该 entitlement](https://developer.apple.com/contact/request/contact-note-field)，在 **app config** 中把 [`ios.accessesContactNotes`](../config/app.md#accessescontactnotes) 字段设为 `true`，并[创建你的开发构建](https://docs.expo.dev/develop/development-builds/introduction.md#how-would-you-like-to-build-your-development-build)。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setNote('Remember to call back');
```

### `setPhoneticCompanyName(phoneticCompanyName)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `phoneticCompanyName` | `string \| null` | 新的公司名称注音字符串，或 `null` 以清除它。 |

  

设置公司名称的注音。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setPhoneticCompanyName('Ekzampl Inc.');
```

### `setPhoneticFamilyName(phoneticFamilyName)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `phoneticFamilyName` | `string \| null` | 新的姓氏注音字符串，或 `null` 以清除它。 |

  

设置姓氏的注音。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setPhoneticFamilyName('Smyth');
```

### `setPhoneticGivenName(phoneticGivenName)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `phoneticGivenName` | `string \| null` | 新的名字注音字符串，或 `null` 以清除它。 |

  

设置名字的注音。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setPhoneticGivenName('Jon');
```

### `setPhoneticMiddleName(phoneticMiddleName)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `phoneticMiddleName` | `string \| null` | 新的中间名注音字符串，或 `null` 以清除它。 |

  

设置中间名的注音。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setPhoneticMiddleName('Maree');
```

### `setPrefix(prefix)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `prefix` | `string \| null` | 新的前缀字符串，或 `null` 以清除它。 |

  

设置姓名前缀。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setPrefix('Ms.');
```

### `setSuffix(suffix)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `suffix` | `string \| null` | 新的后缀字符串，或 `null` 以清除它。 |

  

设置姓名后缀。

返回：`Promise<boolean>`

一个 promise，解析为一个布尔值，表示操作是否成功。

示例

```ts
await contact.setSuffix('Jr.');
```

### `update(contact)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `contact` | [CreateContactRecord](./contacts.md#createcontactrecord) | 联系人的新数据记录。 |

  

用所提供的记录覆盖联系人数据。如果你想应用部分更新，请改用 `patch` 方法。

返回：`Promise<void>`

示例

```ts
const newDetails: CreateContactRecord = {
   givenName: 'Jane',
   familyName: 'Doe',
   phones: [{ label: 'mobile', number: '+12123456789' }]
};
await contact.update(newDetails);
```

### `updateAddress(updatedAddress)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `updatedAddress` | [ExistingAddress](./contacts.md#existingaddress) | 带更新值的地址对象。必须包含有效的 ID。 |

  

更新现有的邮寄地址。

返回：`Promise<void>`

示例

```ts
const addresses = await contact.getAddresses();
const addressToUpdate = addresses[0];
addressToUpdate.city = 'New York';
await contact.updateAddress(addressToUpdate);
```

### `updateDate(updatedDate)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `updatedDate` | [ExistingDate](./contacts.md#existingdate) | 带更新值的日期对象。必须包含有效的 ID。 |

  

更新现有的日期。

返回：`Promise<void>`

示例

```ts
const dates = await contact.getDates();
const dateToUpdate = dates[0];
dateToUpdate.label = 'birthday';
await contact.updateDate(dateToUpdate);
```

### `updateEmail(updatedEmail)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `updatedEmail` | [ExistingEmail](./contacts.md#existingemail) | 带更新值的电子邮件对象。必须包含有效的 ID。 |

  

更新现有的电子邮件地址。

返回：`Promise<void>`

示例

```ts
const emails = await contact.getEmails();
const emailToUpdate = emails[0];
emailToUpdate.address = 'new@example.com';
await contact.updateEmail(emailToUpdate);
```

### `updateExtraName(updatedExtraName)`

支持的平台：Android。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `updatedExtraName` | [ExistingExtraName](./contacts.md#existingextraname) | 带更新值的附加姓名字段对象。必须包含有效的 ID。 |

  

更新现有的附加姓名。

返回：`Promise<void>`

示例

```ts
const names = await contact.getExtraNames();
const nameToUpdate = names[0];
nameToUpdate.name = 'Jojo';
await contact.updateExtraName(nameToUpdate);
```

### `updateImAddress(updatedImAddress)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `updatedImAddress` | [ExistingImAddress](./contacts.md#existingimaddress) | 带更新值的即时通讯地址对象。必须包含有效的 ID。 |

  

更新现有的即时通讯地址。

返回：`Promise<void>`

示例

```ts
const ims = await contact.getImAddresses();
const imToUpdate = ims[0];
imToUpdate.username = 'user456';
await contact.updateImAddress(imToUpdate);
```

### `updatePhone(updatedPhone)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `updatedPhone` | [ExistingPhone](./contacts.md#existingphone) | 带更新值的电话对象。必须包含有效的 ID。 |

  

更新现有的电话号码。

返回：`Promise<void>`

示例

```ts
const phones = await contact.getPhones();
const phoneToUpdate = phones[0];
phoneToUpdate.number = '+19876543210';
await contact.updatePhone(phoneToUpdate);
```

### `updateRelation(updatedRelation)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `updatedRelation` | [ExistingRelation](./contacts.md#existingrelation) | 带更新值的关系对象。必须包含有效的 ID。 |

  

更新现有的关系。

返回：`Promise<void>`

示例

```ts
const relations = await contact.getRelations();
const relationToUpdate = relations[0];
relationToUpdate.name = 'Marcus';
await contact.updateRelation(relationToUpdate);
```

### `updateSocialProfile(updatedSocialProfile)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `updatedSocialProfile` | [ExistingSocialProfile](./contacts.md#existingsocialprofile) | 带更新值的社交资料对象。必须包含有效的 ID。 |

  

更新现有的社交资料。

返回：`Promise<void>`

示例

```ts
const profiles = await contact.getSocialProfiles();
const profileToUpdate = profiles[0];
profileToUpdate.username = 'newhandle';
await contact.updateSocialProfile(profileToUpdate);
```

### `updateUrlAddress(updatedUrlAddress)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `updatedUrlAddress` | [ExistingUrlAddress](./contacts.md#existingurladdress) | 带更新值的 URL 地址对象。必须包含有效的 ID。 |

  

更新现有的 URL 地址。

返回：`Promise<void>`

示例

```ts
const urls = await contact.getUrlAddresses();
const urlToUpdate = urls[0];
urlToUpdate.url = '[https://updated-blog.com](https://updated-blog.com)';
await contact.updateUrlAddress(urlToUpdate);
```

### `Container`

支持的平台：iOS。

类型：Class extends [Container](./contacts.md#container)<this\>

表示联系人的容器。容器（在 UI 语境中常被称为“账户”）是联系人的来源，例如本地设备存储、iCloud、Google 或 Exchange 账户。

Container 属性

### `id`

支持的平台：iOS。

只读 • 类型：`string`

该容器的唯一标识符。

Container 方法

### `getAll()`

支持的平台：iOS。

一个静态方法，用于获取设备上所有可用的联系人容器。

返回：`Promise<Container[]>`

一个 promise，解析为 [`Container`](./contacts.md#container) 实例数组。

示例

```ts
const containers = await Container.getAll();
```

### `getContacts()`

支持的平台：iOS。

获取存储在该容器中的所有联系人。

返回：`Promise<Contact[]>`

一个 promise，解析为该容器内 [`Contact`](./contacts.md#contact) 实例的数组。

示例

```ts
const contacts = await container.getContacts();
```

### `getDefault()`

支持的平台：iOS。

一个静态方法，用于获取默认容器。在未指定具体容器时，新联系人就添加到默认容器中。

返回：`Promise<Container | null>`

一个 promise，解析为默认的 [`Container`](./contacts.md#container) 实例，未找到时为 `null`。

示例

```ts
const defaultContainer = await Container.getDefault();
```

### `getGroups()`

支持的平台：iOS。

获取与该容器关联的所有分组。

返回：`Promise<Group[]>`

一个 promise，解析为该容器内 [`Group`](./contacts.md#group) 实例的数组。

示例

```ts
const groups = await container.getGroups();
```

### `getName()`

支持的平台：iOS。

获取容器的名称。

返回：`Promise<string | null>`

一个 promise，解析为容器名称字符串（例如 "iCloud"、"Gmail"），不可用时为 `null`。

示例

```ts
const name = await container.getName(); // 'iCloud'
```

### `getType()`

支持的平台：iOS。

获取容器的类型。

返回：`Promise<ContainerType | null>`

一个 promise，解析为 [`ContainerType`](./contacts.md#containertype)（例如 'cardDAV'、'exchange'）或 `null`。

示例

```ts
const type = await container.getType(); // 'cardDAV'
```

### `Group`

支持的平台：iOS。

类型：Class extends [Group](./contacts.md#group)<this\>

表示一组联系人（例如 "Family"、"Coworkers"）。分组隶属于某个特定的 Container，并且可以包含多个 Contact。

Group 属性

### `id`

支持的平台：iOS。

只读 • 类型：`string`

该分组的唯一标识符。

Group 方法

### `addContact(contact)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `contact` | [Contact](./contacts.md#contact) | 要添加到该分组的 [`Contact`](./contacts.md#contact) 实例。 |

  

把联系人添加到该分组。

返回：`Promise<void>`

一个 promise，在联系人成功添加后解析。

示例

```ts
await group.addContact(contact);
```

### `create(name, containerId)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `name` | `string` | 新分组的名称。 |
| `containerId`（可选） | `string` | 应在其中创建该分组的容器 ID。如果省略，则使用默认容器。 |

  

一个静态方法，用于创建新的分组。

返回：`Promise<Group>`

一个 promise，解析为新创建的 [`Group`](./contacts.md#group) 实例。

示例

```ts
const newGroup = await Group.create('Gym Buddies');
```

### `delete()`

支持的平台：iOS。

从设备中删除该分组。

> **注意：** 这通常只删除分组定义，而通讯录中的联系人本身会保持完好。

返回：`Promise<void>`

一个 promise，在分组成功删除后解析。

示例

```ts
await group.delete();
```

### `getAll(containerId)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `containerId`（可选） | `string` | 可选的容器 ID，用于按容器筛选分组。如果省略，则返回所有容器中的分组。 |

  

一个静态方法，用于获取所有分组。

返回：`Promise<Group[]>`

一个 promise，解析为 [`Group`](./contacts.md#group) 实例数组。

示例

```ts
const allGroups = await Group.getAll();
```

### `getContacts(options)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `options`（可选） | [ContactQueryOptions](./contacts.md#contactqueryoptions) | 用于筛选、排序或限制结果的选项。 |

  

获取属于该分组的联系人。

返回：`Promise<Contact[]>`

一个 promise，解析为该分组中 [`Contact`](./contacts.md#contact) 实例的数组。

示例

```ts
const groupMembers = await group.getContacts({ sort: 'firstName' });
```

### `getName()`

支持的平台：iOS。

获取该分组的名称。

返回：`Promise<string | null>`

一个 promise，解析为分组名称字符串，未设置时为 `null`。

示例

```ts
const name = await group.getName(); // 'Family'
```

### `removeContact(contact)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `contact` | [Contact](./contacts.md#contact) | 要从该分组中移除的 [`Contact`](./contacts.md#contact) 实例。 |

  

从该分组中移除联系人。

返回：`Promise<void>`

一个 promise，在联系人成功移除后解析。

示例

```ts
await group.removeContact(contact);
```

### `setName(name)`

支持的平台：iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `name` | `string` | 该分组的新名称。 |

  

重命名该分组。

返回：`Promise<void>`

一个 promise，在分组成功重命名后解析。

示例

```ts
await group.setName('Close Friends');
```

## 方法

> **已弃用：** 请使用 `Contact.create()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.addContactAsync(contact, containerId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contact` | [Contact](./contacts.md#contact) |
| `containerId`（可选） | `string` |

  

返回：`Promise<string>`

> **已弃用：** 请使用 `group.addContact()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.addExistingContactToGroupAsync(contactId, groupId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactId` | `string` |
| `groupId` | `string` |

  

返回：`Promise<any>`

> **已弃用：** 请使用 `container.addGroup()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.addExistingGroupToContainerAsync(groupId, containerId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `groupId` | `string` |
| `containerId` | `string` |

  

返回：`Promise<any>`

> **已弃用：** 请使用 `Group.create()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.createGroupAsync(name, containerId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `name`（可选） | `string` |
| `containerId`（可选） | `string` |

  

返回：`Promise<string>`

> **已弃用：** 请使用 `new Contact(id).getDetails()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.getContactByIdAsync(id, fields)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `id` | `string` |
| `fields`（可选） | [FieldType[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#fieldtype) |

  

返回：`Promise<ExistingContact | undefined>`

> **已弃用：** 请使用 `Contact.getAll()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.getContactsAsync(contactQuery)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactQuery`（可选） | [ContactQuery](./contacts.md#contactquery) |

  

返回：`Promise<ContactResponse>`

> **已弃用：** 请使用 `Container.getAll()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.getContainersAsync(containerQuery)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `containerQuery` | [ContainerQuery](./contacts.md#containerquery) |

  

返回：`Promise<Container[]>`

> **已弃用：** 请使用 `Container.getDefault()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.getDefaultContainerIdAsync()`

支持的平台：Android、iOS。

返回：`Promise<string>`

> **已弃用：** 请使用 `Group.getAll()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.getGroupsAsync(groupQuery)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `groupQuery` | [GroupQuery](./contacts.md#groupquery) |

  

返回：`Promise<Group[]>`

> **已弃用：** 请使用 `Contact.getAll()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.getPagedContactsAsync(contactQuery)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactQuery`（可选） | [ContactQuery](./contacts.md#contactquery) |

  

返回：`Promise<ContactResponse>`

### `Contacts.getPermissionsAsync()`

支持的平台：Android、iOS。

检查用户访问联系人数据的权限。

返回：`Promise<ContactsPermissionResponse>`

一个 promise，解析为 [`ContactsPermissionResponse`](./contacts.md#contactspermissionresponse) 对象。

> **已弃用：** 请使用 `Contact.hasAny()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.hasContactsAsync()`

支持的平台：Android、iOS。

返回：`Promise<boolean>`

> **已弃用：** 请从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.isAvailableAsync()`

支持的平台：Android、iOS。

返回：`Promise<boolean>`

> **已弃用：** 请使用 `Contact.presentAccessPicker()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.presentAccessPickerAsync()`

支持的平台：Android、iOS。

返回：`Promise<string[]>`

> **已弃用：** 请使用 `Contact.presentPicker()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.presentContactPickerAsync()`

支持的平台：Android、iOS。

返回：`Promise<ExistingContact | null>`

> **已弃用：** 请使用 `contact.editWithForm()` 或 `Contact.presentCreateForm()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.presentFormAsync(contactId, contact, formOptions)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactId`（可选） | `string \| null` |
| `contact`（可选） | [Contact](./contacts.md#contact) \| null |
| `formOptions`（可选） | [FormOptions](./contacts.md#formoptions) |

  

返回：`Promise<any>`

> **已弃用：** 请使用 `contact.delete()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.removeContactAsync(contactId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactId` | `string` |

  

返回：`Promise<any>`

> **已弃用：** 请使用 `group.removeContact()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.removeContactFromGroupAsync(contactId, groupId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactId` | `string` |
| `groupId` | `string` |

  

返回：`Promise<any>`

> **已弃用：** 请使用 `group.delete()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.removeGroupAsync(groupId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `groupId` | `string` |

  

返回：`Promise<any>`

### `Contacts.requestPermissionsAsync()`

支持的平台：Android、iOS。

请求用户授予访问联系人数据的权限。

返回：`Promise<ContactsPermissionResponse>`

一个 promise，解析为 [`ContactsPermissionResponse`](./contacts.md#contactspermissionresponse) 对象。

> **已弃用：** 请从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.shareContactAsync(contactId, message, shareOptions)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactId` | `string` |
| `message` | `string` |
| `shareOptions`（可选） | [ShareOptions](https://reactnative.dev/docs/share#share) |

  

返回：`Promise<any>`

> **已弃用：** 请使用 `contact.update()` 或 `contact.patch()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.updateContactAsync(contact)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contact` | { id: string } & [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[ExistingContact](./contacts.md#existingcontact)\> |

  

返回：`Promise<string>`

> **已弃用：** 请使用 `group.setName()`，或从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.updateGroupNameAsync(groupName, groupId)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `groupName` | `string` |
| `groupId` | `string` |

  

返回：`Promise<any>`

> **已弃用：** 请从 `expo-contacts/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Contacts.writeContactToFileAsync(contactQuery)`

支持的平台：Android、iOS。

| 参数 | 类型 |
| --- | --- |
| `contactQuery`（可选） | [ContactQuery](./contacts.md#contactquery) |

  

返回：`Promise<string | undefined>`

## 事件订阅

### `Contacts.addContactsChangeListener(listener)`

支持的平台：Android、iOS。

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| `listener` | `() => void` | 联系人发生变化时调用的回调。该回调不接收任何参数。 |

  

添加一个监听器，在联系人被新增、更新或删除时被调用。

**平台差异：**

-   **Android**：使用 `ContentObserver`，通知可能会延迟 5-7 秒。由于它同时观察 `RawContacts` 和 `Contacts`，某些变更可能会触发两次事件。
-   **iOS**：使用 `CNContactStoreDidChangeNotification`，并立即发出更新。

在 Android 上，延迟来自系统联系人提供程序出于性能与电量考虑而批量发送通知。如果你的应用在从原生通讯录应用返回后需要更新的数据，可以考虑在应用回到前台时刷新联系人。

返回：`EventSubscription`

一个订阅对象，带有 `remove` 方法，用于停止监听变化。

示例

```jsx
const subscription = Contacts.addContactChangeListener(() => {
  console.log('Contacts changed - refreshing contact list');
  loadContacts();
});

subscription.remove();
```

### `Contacts.removeAllContactsChangeListeners()`

支持的平台：Android、iOS。

移除通过 `addContactsChangeListener` 注册的所有联系人变化监听器。

返回：`void`

## 类型

### `Address`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| city（可选） | `string` | 城市名称。 |
| country（可选） | `string` | 国家名称 |
| id（可选） | `string` | 唯一 ID。该值由操作系统生成。 |
| isoCountryCode（可选） | `string` | [标准国家代码](https://www.iso.org/iso-3166-country-codes.html)。 |
| label | `string` | 本地化的显示名称。 |
| neighborhood（可选） | `string` | 街区名称。 |
| poBox（可选） | `string` | 邮政信箱。 |
| postalCode（可选） | `string` | 当地邮政编码。 |
| region（可选） | `string` | 地区或州/省名称。 |
| street（可选） | `string` | 街道名称。 |

### `CalendarFormatType`

支持的平台：Android、iOS。

字面量类型：`union`

可接受的值：[CalendarFormats](./contacts.md#calendarformats) | `{CalendarFormats}`

### `ContactDate`

支持的平台：Android、iOS。

联系人日期表示。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| day | `number` | 日期中的“日”部分，格式为 1-31。 |
| month | `number` | 日期中的“月”部分，格式为 1-12。 |
| year（可选） | `number` | 日期中的“年”部分。对于生日类日期，可以省略该字段以表示没有年份的日期。 |

### `ContactDetails`

支持的平台：Android、iOS。

表示现有联系人的完整详情。该对象由 `Contact.getContact` 或类似方法返回。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| addresses | [ExistingAddress[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#existingaddress) | 与该联系人关联的现有邮寄地址列表。 |
| birthday（可选） | [ContactDate](./contacts.md#contactdate) \| null | 支持的平台：iOS。联系人的生日。 |
| company | `string \| null` | 联系人的公司名称。示例：`"Expo"` |
| dates | [ExistingDate[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#existingdate) | 与该联系人关联的现有日期列表。 |
| department | `string \| null` | 联系人的部门。示例：`"Engineering"` |
| emails | [ExistingEmail[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#existingemail) | 与该联系人关联的现有电子邮件列表。 |
| extraNames | [ExistingExtraName[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#existingextraname) | 支持的平台：Android。与该联系人关联的现有附加姓名列表。 |
| familyName | `string \| null` | 联系人的姓氏。示例：`"Smith"` |
| fullName | `string \| null` | 联系人的组合完整姓名。示例：`"Dr. John Andrew Smith Jr."` |
| givenName | `string \| null` | 联系人的名字。示例：`"John"` |
| imAddresses | [ExistingImAddress[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#existingimaddress) | 支持的平台：iOS。与该联系人关联的现有即时通讯地址列表。 |
| image | `string \| null` | 联系人图片的 URI。示例：`"file:///path/to/image.jpg"` |
| isFavourite | `boolean` | 支持的平台：Android。该联系人是否被标记为收藏。 |
| jobTitle（可选） | `string` | 联系人的职位名称。示例：`"Software Engineer"` |
| maidenName（可选） | `string \| null` | 支持的平台：iOS。联系人的娘家姓。示例：`"Johnson"` |
| middleName | `string \| null` | 联系人的中间名。示例：`"Andrew"` |
| nickname（可选） | `string \| null` | 支持的平台：iOS。联系人的昵称。示例：`"Johnny"` |
| nonGregorianBirthday（可选） | [NonGregorianBirthday](./contacts.md#nongregorianbirthday) \| null | 支持的平台：iOS。联系人的非公历生日。 |
| note | `string \| null` | 与该联系人关联的备注。示例：`"Met at the conference."` |
| phones | [ExistingPhone[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#existingphone) | 与该联系人关联的现有电话号码列表。 |
| phoneticCompanyName（可选） | `string` | 联系人的公司名称注音。示例：`"Ekspo"` |
| phoneticFamilyName | `string \| null` | 联系人的姓氏注音。示例：`"Smith"` |
| phoneticGivenName | `string \| null` | 联系人的名字注音。示例：`"Jon"` |
| phoneticMiddleName | `string \| null` | 联系人的中间名注音。示例：`"Andrews"` |
| prefix | `string \| null` | 联系人的姓名前缀（称谓）。示例：`"Dr."` |
| relations | [ExistingRelation[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#existingrelation) | 与该联系人关联的现有关系列表。 |
| socialProfiles | [ExistingSocialProfile[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#existingsocialprofile) | 与该联系人关联的现有社交资料列表。 |
| suffix | `string \| null` | 联系人的姓名后缀。示例：`"Jr."` |
| thumbnail | `string \| null` | 联系人缩略图的 URI。示例：`"file:///path/to/image.jpg"` |
| urlAddresses | [ExistingUrlAddress[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#existingurladdress) | 与该联系人关联的现有 URL 地址列表。 |

### `ContactFieldKey`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| addresses | `'addresses'` | - |
| birthday | `'birthday'` | - |
| company | `'company'` | - |
| dates | `'dates'` | - |
| department | `'department'` | - |
| emails | `'emails'` | - |
| extraNames | `'extraNames'` | - |
| familyName | `'familyName'` | - |
| fullName | `'fullName'` | - |
| givenName | `'givenName'` | - |
| imAddresses | `'imAddresses'` | - |
| image | `'image'` | - |
| isFavourite | `'isFavourite'` | - |
| jobTitle | `'jobTitle'` | - |
| maidenName | `'maidenName'` | - |
| middleName | `'middleName'` | - |
| nickname | `'nickname'` | - |
| nonGregorianBirthday | `'nonGregorianBirthday'` | - |
| note | `'note'` | - |
| phones | `'phones'` | - |
| phoneticCompanyName | `'phoneticCompanyName'` | - |
| phoneticFamilyName | `'phoneticFamilyName'` | - |
| phoneticGivenName | `'phoneticGivenName'` | - |
| phoneticMiddleName | `'phoneticMiddleName'` | - |
| prefix | `'prefix'` | - |
| relations | `'relations'` | - |
| socialProfiles | `'socialProfiles'` | - |
| suffix | `'suffix'` | - |
| thumbnail | `'thumbnail'` | - |
| urlAddresses | `'urlAddresses'` | - |

### `ContactPatch`

支持的平台：Android、iOS。

表示要在联系人上打补丁的一组字段。未定义的字段会被忽略。要移除某个值，请把该字段设为 null。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| addresses（可选） | ([ExistingAddress](./contacts.md#existingaddress) \| [NewAddress](./contacts.md#newaddress))[] | 与该联系人关联的地址。它可以是现有地址与新增地址的混合。现有地址会被更新；新增地址会被添加；未出现的地址会被删除。 |
| birthday（可选） | [ContactDate](./contacts.md#contactdate) \| null | 支持的平台：iOS。联系人的生日。 |
| company（可选） | `string \| null` | 联系人的公司名称。示例：`"Expo"` |
| dates（可选） | ([ExistingDate](./contacts.md#existingdate) \| [NewDate](./contacts.md#newdate))[] | 与该联系人关联的日期。它可以是现有日期与新增日期的混合。现有日期会被更新；新增日期会被添加；未出现的日期会被删除。 |
| department（可选） | `string \| null` | 联系人的部门。示例：`"Engineering"` |
| emails（可选） | ([ExistingEmail](./contacts.md#existingemail) \| [NewEmail](./contacts.md#newemail))[] | 与该联系人关联的电子邮件。它可以是现有电子邮件与新增电子邮件的混合。现有电子邮件会被更新；新增电子邮件会被添加；未出现的电子邮件会被删除。 |
| extraNames（可选） | ([ExistingExtraName](./contacts.md#existingextraname) \| [NewExtraName](./contacts.md#newextraname))[] | 支持的平台：Android。与该联系人关联的附加姓名。它可以是现有附加姓名与新增附加姓名的混合。现有附加姓名会被更新；新增附加姓名会被添加；未出现的 extraNames 会被删除。 |
| familyName（可选） | `string \| null` | 联系人的姓氏。示例：`"Smith"` |
| givenName（可选） | `string \| null` | 联系人的名字。示例：`"John"` |
| imAddresses（可选） | ([ExistingImAddress](./contacts.md#existingimaddress) \| [NewImAddress](./contacts.md#newimaddress))[] | 支持的平台：iOS。与该联系人关联的即时通讯地址。它可以是现有即时通讯地址与新增即时通讯地址的混合。现有即时通讯地址会被更新，新增即时通讯地址会被添加；未出现的 imAddresses 会被删除。 |
| image（可选） | `string \| null` | 联系人图片的 URI。不支持网络 URL。示例：`"file:///path/to/image.jpg"` |
| isFavourite（可选） | `boolean \| null` | 支持的平台：Android。该联系人是否被标记为收藏。示例：`true` |
| jobTitle（可选） | `string \| null` | 联系人的职位名称。示例：`"Software Engineer"` |
| maidenName（可选） | `string \| null` | 支持的平台：iOS。联系人的娘家姓。示例：`"Johnson"` |
| middleName（可选） | `string \| null` | 联系人的中间名。示例：`"Andrew"` |
| nickname（可选） | `string \| null` | 支持的平台：iOS。联系人的昵称。示例：`"Johnny"` |
| nonGregorianBirthday（可选） | [NonGregorianBirthday](./contacts.md#nongregorianbirthday) \| null | 支持的平台：iOS。联系人的非公历生日。 |
| note（可选） | `string \| null` | 与该联系人关联的备注。示例：`"Met at the conference."` |
| phones（可选） | ([ExistingPhone](./contacts.md#existingphone) \| [NewPhone](./contacts.md#newphone))[] | 与该联系人关联的电话号码。它可以是现有电话号码与新增电话号码的混合。现有电话号码会被更新；新增电话号码会被添加；未出现的电话号码会被删除。 |
| phoneticCompanyName（可选） | `string \| null` | 联系人的公司名称注音。示例：`"Ekspo"` |
| phoneticFamilyName（可选） | `string \| null` | 联系人的姓氏注音。示例：`"Smith"` |
| phoneticGivenName（可选） | `string \| null` | 联系人的名字注音。示例：`"Jon"` |
| phoneticMiddleName（可选） | `string \| null` | 联系人的中间名注音。示例：`"Andrews"` |
| prefix（可选） | `string \| null` | 联系人的姓名前缀（称谓）。示例：`"Dr."` |
| relations（可选） | ([ExistingRelation](./contacts.md#existingrelation) \| [NewRelation](./contacts.md#newrelation))[] | 与该联系人关联的关系。它可以是现有关系与新增关系的混合。现有关系会被更新；新增关系会被添加；未出现的关系会被删除。 |
| socialProfiles（可选） | ([ExistingSocialProfile](./contacts.md#existingsocialprofile) \| [NewSocialProfile](./contacts.md#newsocialprofile))[] | 支持的平台：iOS。与该联系人关联的社交资料。它可以是现有社交资料与新增社交资料的混合。现有社交资料会被更新；新增社交资料会被添加；未出现的 socialProfiles 会被删除。 |
| suffix（可选） | `string \| null` | 联系人的姓名后缀。示例：`"Jr."` |
| urlAddresses（可选） | ([ExistingUrlAddress](./contacts.md#existingurladdress) \| [NewUrlAddress](./contacts.md#newurladdress))[] | 与该联系人关联的 URL 地址。它可以是现有 URL 地址与新增 URL 地址的混合。现有 URL 地址会被更新；新增 URL 地址会被添加；未出现的 urlAddresses 会被删除。 |

### `ContactQuery`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| containerId（可选） | `string` | 支持的平台：iOS。获取所有属于 ID 与该值匹配的容器的联系人。 |
| fields（可选） | [FieldType[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#fieldtype) | 如果指定，则返回所定义的字段。如果跳过，则返回所有字段。 |
| groupId（可选） | `string` | 支持的平台：iOS。获取所有属于 ID 与该值匹配的分组的联系人。 |
| id（可选） | `string \| string[]` | 获取 ID 匹配（或 ID 在数组中）的联系人。 |
| name（可选） | `string` | 获取姓名包含所提供字符串的所有联系人（不区分大小写）。 |
| pageOffset（可选） | `number` | 在开始收集联系人之前要跳过的联系人数量。 |
| pageSize（可选） | `number` | 最多返回的联系人数量。如果跳过或设为 `0`，则返回所有联系人。 |
| rawContacts（可选） | `boolean` | 支持的平台：iOS。收集时阻止联系人合并。默认：`false` |
| sort（可选） | [ContactSort](./contacts.md#contactsort) | 收集联系人时使用的排序方式。 |

### `ContactQueryOptions`

支持的平台：Android、iOS。

用于查询多个联系人的选项。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| limit（可选） | `number` | 最多返回的联系人数量。如果未指定，则返回所有匹配的联系人。 |
| name（可选） | `string` | 用于按姓名筛选联系人的字符串。如果指定，则只返回姓名包含该字符串的联系人。 |
| offset（可选） | `number` | 从结果集开头跳过的联系人数量。如果未指定，则从开头开始。 |
| rawContacts（可选） | `boolean` | 支持的平台：iOS。是否在结果中包含原始联系人数据。默认值为 false。 |
| sortOrder（可选） | [ContactsSortOrder](./contacts.md#contactssortorder) | 返回联系人的排序顺序。如果未指定，则使用默认排序顺序。 |

### `ContactResponse`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| data | [ExistingContact[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#existingcontact) | 匹配特定查询的联系人数组。 |
| hasNextPage | `boolean` | 如果除已返回的联系人之外还有更多联系人可获取，则为 `true`。 |
| hasPreviousPage | `boolean` | 如果存在因 `pageOffset` 限制而未被获取的前序联系人，则为 `true`。 |

### `ContactSort`

支持的平台：Android、iOS。

[SortTypes](./contacts.md#sorttypes) 值的字符串联合类型。

### `ContactsPermissionResponse`

支持的平台：Android、iOS。

类型：`PermissionResponse` 扩展自：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| accessPrivileges（可选） | `'all' \| 'limited' \| 'none'` | 表示你的应用可访问全部还是仅部分联系人库。可能的取值：`'all'`（用户授予了你的应用访问整个联系人库的权限）。`'limited'`（用户仅授予了你的应用访问部分选定联系人的权限，仅在 iOS 18+ 上可用）。`'none'` |

### `ContactType`

支持的平台：Android、iOS。

字面量类型：`union`

可接受的值：[ContactTypes](./contacts.md#contacttypes) | `{ContactTypes}`

### `ContainerQuery`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| contactId（可选） | `string` | 查询所有以某联系人为父级的容器。 |
| containerId（可选） | `string \| string[]` | 查询所有 ID 匹配（或 ID 在数组中）的容器。 |
| groupId（可选） | `string` | 查询所有以某分组为父级的容器。 |

### `ContainerType`

支持的平台：Android、iOS。

字面量类型：`union`

可接受的值：[ContainerTypes](./contacts.md#containertypes) | `{ContainerTypes}`

### `CreateContactRecord`

支持的平台：Android、iOS。

表示创建新联系人所需的数据。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| addresses（可选） | [NewAddress[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#newaddress) | 要添加到联系人的新邮寄地址列表。 |
| birthday（可选） | [ContactDate](./contacts.md#contactdate) | 支持的平台：iOS。联系人的生日。 |
| company（可选） | `string` | 联系人的公司名称。示例：`"Expo"` |
| dates（可选） | [NewDate[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#newdate) | 要添加到联系人的新日期列表。 |
| department（可选） | `string` | 联系人的部门。示例：`"Engineering"` |
| emails（可选） | [NewEmail[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#newemail) | 要添加到联系人的新电子邮件列表。 |
| extraNames（可选） | [NewExtraName[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#newextraname) | 支持的平台：Android。要添加到联系人的新附加姓名列表。 |
| familyName（可选） | `string` | 联系人的姓氏。示例：`"Smith"` |
| givenName（可选） | `string` | 联系人的名字。示例：`"John"` |
| imAddresses（可选） | [NewImAddress[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#newimaddress) | 支持的平台：iOS。要添加到联系人的新即时通讯地址列表。 |
| image（可选） | `string` | 联系人图片的 URI。不支持网络 URL。示例：`"file:///path/to/image.jpg"` |
| isFavourite（可选） | `boolean` | 支持的平台：Android。该联系人是否被标记为收藏。示例：`true` |
| jobTitle（可选） | `string` | 联系人的职位名称。示例：`"Software Engineer"` |
| maidenName（可选） | `string` | 支持的平台：iOS。联系人的娘家姓。示例：`"Johnson"` |
| middleName（可选） | `string` | 联系人的中间名。示例：`"Andrew"` |
| nickname（可选） | `string` | 支持的平台：iOS。联系人的昵称。示例：`"Johnny"` |
| nonGregorianBirthday（可选） | [NonGregorianBirthday](./contacts.md#nongregorianbirthday) | 支持的平台：iOS。联系人的非公历生日。 |
| note（可选） | `string` | 与该联系人关联的备注。示例：`"Met at the conference."` |
| phones（可选） | [NewPhone[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#newphone) | 要添加到联系人的新电话号码列表。 |
| phoneticCompanyName（可选） | `string` | 联系人的公司名称注音。示例：`"Ekspo"` |
| phoneticFamilyName（可选） | `string` | 联系人的姓氏注音。示例：`"Smith"` |
| phoneticGivenName（可选） | `string` | 联系人的名字注音。示例：`"Jon"` |
| phoneticMiddleName（可选） | `string` | 联系人的中间名注音。示例：`"Andrews"` |
| prefix（可选） | `string` | 联系人的姓名前缀（称谓）。示例：`"Dr."` |
| relations（可选） | [NewRelation[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#newrelation) | 要添加到联系人的新关系列表。 |
| socialProfiles（可选） | [NewSocialProfile[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#newsocialprofile) | 要添加到联系人的新社交资料列表。 |
| suffix（可选） | `string` | 联系人的姓名后缀。示例：`"Jr."` |
| urlAddresses（可选） | [NewUrlAddress[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#newurladdress) | 要添加到联系人的新 URL 地址列表。 |

### `CreateFormOptions`

支持的平台：iOS。

表示原生新建联系人表单的功能。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| cancelButtonTitle（可选） | `string` | 左侧栏按钮的名称。默认为 `Cancel`。 |
| preventAnimation（可选） | `boolean` | 阻止控制器以动画方式呈现。 |
| showsCancelButton（可选） | `boolean` | 显示或隐藏左侧栏按钮。默认为 `true`。 |

### `Date`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| day | `number` | 日。 |
| format（可选） | [CalendarFormatType](./contacts.md#calendarformattype) | 日期的格式。该值由操作系统提供，请勿手动设置。 |
| id（可选） | `string` | 唯一 ID。该值由操作系统生成。 |
| label（可选） | `string` | 本地化的显示名称。 |
| month | `number` | 月——已按 JavaScript `Date` 从 `0` 开始的规则调整。 |
| year（可选） | `number` | 年。 |

### `Email`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| email（可选） | `string` | 电子邮件地址。 |
| id（可选） | `string` | 唯一 ID。该值由操作系统生成。 |
| isPrimary（可选） | `boolean` | 标记该地址是否为主电子邮件地址。 |
| label | `string` | 本地化的显示名称。 |

### `ExistingAddress`

支持的平台：Android、iOS。

表示与联系人关联的现有邮寄地址。

类型：[NewAddress](./contacts.md#newaddress) 扩展自：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id | `string` | 现有地址的唯一标识符。在 iOS 上它是来自 CNLabeledValue 的标识符，在 Android 上它是 ContactsContract.CommonDataKinds.StructuredPostal 表中的 _ID 列。 |

### `ExistingContact`

支持的平台：Android、iOS。

类型：[Contact](./contacts.md#contact) 扩展自：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id | `string` | 用于查询和索引的不可变标识符。该值在联系人创建时由操作系统生成。 |

### `ExistingDate`

支持的平台：Android、iOS。

表示与联系人关联的现有日期。

类型：[NewDate](./contacts.md#newdate) 扩展自：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id | `string` | 现有日期的唯一标识符。在 iOS 上它是来自 CNLabeledValue 的标识符，在 Android 上它是 ContactsContract.CommonDataKinds.Date 表中的 _ID 列。 |

### `ExistingEmail`

支持的平台：Android、iOS。

表示与联系人关联的现有电子邮件。该对象可通过 `Contact.getEmails` 或 'contact.getDetails' 方法获取。

类型：[NewEmail](./contacts.md#newemail) 扩展自：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id | `string` | 现有电子邮件的唯一标识符。它在添加电子邮件时由系统生成。在 iOS 上它是来自 CNLabeledValue 的标识符，在 Android 上它是 ContactsContract.CommonDataKinds.Email 表中的 _ID 列。 |

### `ExistingExtraName`

支持的平台：Android。

表示与联系人关联的现有附加姓名。该对象可通过 `Contact.getExtraNames` 或 'contact.getDetails' 方法获取。

类型：[NewExtraName](./contacts.md#newextraname) 扩展自：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id | `string` | 现有附加姓名的唯一标识符。该值由系统生成。它是 ContactsContract.CommonDataKinds.Nickname 表中的 _ID 列。 |

### `ExistingImAddress`

支持的平台：iOS。

表示与联系人关联的现有即时通讯地址。

类型：[NewImAddress](./contacts.md#newimaddress) 扩展自：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id | `string` | 现有即时通讯地址的唯一标识符。它是来自 CNLabeledValue 的标识符。 |

### `ExistingPhone`

支持的平台：Android、iOS。

表示与联系人关联的现有电话号码。

类型：[NewPhone](./contacts.md#newphone) 扩展自：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id | `string` | 现有电话的唯一标识符。在 iOS 上它是来自 CNLabeledValue 的标识符，在 Android 上它是 ContactsContract.CommonDataKinds.Phone 表中的 _ID 列。 |

### `ExistingRelation`

支持的平台：Android、iOS。

表示与联系人关联的现有关系。

类型：[NewRelation](./contacts.md#newrelation) 扩展自：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id | `string` | 现有关系的唯一标识符。在 iOS 上它是来自 CNLabeledValue 的标识符，在 Android 上它是 ContactsContract.CommonDataKinds.Relation 表中的 _ID 列。 |

### `ExistingSocialProfile`

支持的平台：Android、iOS。

表示与联系人关联的现有社交资料。

类型：[NewSocialProfile](./contacts.md#newsocialprofile) 扩展自：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id | `string` | 现有社交资料的唯一标识符。它是来自 CNLabeledValue 的标识符。 |

### `ExistingUrlAddress`

支持的平台：Android、iOS。

表示与联系人关联的现有 URL 地址。

类型：[NewUrlAddress](./contacts.md#newurladdress) 扩展自：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id | `string` | 现有 URL 地址的唯一标识符。在 iOS 上它是来自 CNLabeledValue 的标识符，在 Android 上它是 ContactsContract.CommonDataKinds.Website 表中的 _ID 列。 |

### `FieldType`

支持的平台：Android、iOS。

字面量类型：`union`

可接受的值：[Fields](./contacts.md#fields) | `{Fields}`

### `FormOptions`

支持的平台：iOS。

表示原生联系人表单的功能。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| allowsActions（可选） | `boolean` | 允许分享、添加、创建等操作。 |
| allowsEditing（可选） | `boolean` | 允许修改联系人。 |
| alternateName（可选） | `string` | 当联系人没有定义姓名时使用。 |
| cancelButtonTitle（可选） | `string` | 左侧栏按钮的名称。默认为 `Cancel`。 |
| displayedPropertyKeys（可选） | [ContactField[]](https://docs.expo.dev/versions/latest/sdk/contacts.md#contactfield) | 查看联系人时会显示的属性。 |
| groupId（可选） | `string` | 新联系人的父分组。 |
| isNew（可选） | `boolean` | 已弃用：不再有任何效果。请使用 presentCreateForm 打开新建联系人表单。呈现新建联系人控制器。如果设为 `false`，则显示未知控制器。 |
| message（可选） | `string` | 显示在联系人姓名下方的消息。仅在编辑现有联系人时适用。 |
| preventAnimation（可选） | `boolean` | 阻止控制器以动画方式呈现。 |
| shouldShowLinkedContacts（可选） | `boolean` | 显示或隐藏相似联系人。 |
| showsCancelButton（可选） | `boolean` | 显示或隐藏左侧栏按钮。默认为 `true`。 |

### `GroupQuery`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| containerId（可选） | `string` | 查询属于某个容器的所有分组。 |
| groupId（可选） | `string` | 查询 ID 匹配的分组。 |
| groupName（可选） | `string` | 查询名称匹配的所有分组。 |

### `Image`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| base64（可选） | `string` | 以 Base64 字符串表示的图片。 |
| height（可选） | `number` | 支持的平台：iOS。图片高度 |
| uri（可选） | `string` | 本地图片 URI。注意：如果你有远程 URI，请先使用 FileSystem.downloadAsync 下载它。 |
| width（可选） | `number` | 支持的平台：iOS。图片宽度。 |

### `InstantMessageAddress`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id（可选） | `string` | 唯一 ID。该值由操作系统生成。 |
| label | `string` | 本地化的显示名称。 |
| localizedService（可选） | `string` | 本地化的应用名称。 |
| service（可选） | `string` | 即时通讯应用的名称。 |
| username（可选） | `string` | 即时通讯应用中的用户名。 |

### `NewAddress`

支持的平台：Android、iOS。

表示要添加到联系人的新邮寄地址。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| city（可选） | `string` | 可以是市、镇、村庄等。示例：`"San Francisco"` |
| country（可选） | `string` | 国家名称。示例：`"USA"` |
| label（可选） | `string` | 与该地址关联的标签。如果未提供，将使用标签 "other"。示例：`"work", "home"` |
| postcode（可选） | `string` | 邮政编码。示例：`"94105"` |
| region（可选） | `string` | 地区名称。示例：`"California"` |
| state（可选） | `string` | 州、省、郡（爱尔兰）、Land（德国）、département（法国）等。示例：`"CA"` |
| street（可选） | `string` | 可以是街道、大道、公路等。该元素在适用时还包含门牌号与公寓/套房号。示例：`"123 Main St"` |

### `NewDate`

支持的平台：Android、iOS。

表示与联系人关联的日期。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| date（可选） | [ContactDate](./contacts.md#contactdate) | 表示该日期。 |
| label（可选） | `string` | 与该日期关联的标签。如果未提供，将使用标签 "other"。示例：`"anniversary", "birthday"` |

### `NewEmail`

支持的平台：Android、iOS。

表示要添加到联系人的新电子邮件。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| address（可选） | `string` | 表示电子邮件地址。示例：`"user@example.com"` |
| label（可选） | `string` | 与该电子邮件关联的标签。如果未提供，将使用标签 "other"。示例：`"work", "home"` |

### `NewExtraName`

支持的平台：Android。

表示要添加到联系人的新附加姓名。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| label（可选） | `string` | 与该附加姓名关联的标签。如果未提供，将使用标签 "other"。示例：`"maiden", "nickname", "alias"` |
| name（可选） | `string` | 表示该附加姓名。示例：`"Johnny"` |

### `NewImAddress`

支持的平台：iOS。

表示要添加到联系人的新即时通讯地址。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| label（可选） | `string` | 与该即时通讯地址关联的标签。如果未提供，将使用标签 "other"。示例：`"WhatsApp"` |
| service（可选） | `string` | 即时通讯地址服务的名称。示例：`"WhatsApp", "Skype"` |
| username（可选） | `string` | 即时通讯服务地址的用户名。示例：`"user123"` |

### `NewPhone`

支持的平台：Android、iOS。

表示要添加到联系人的新电话号码。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| label（可选） | `string` | 与该电话号码关联的标签。如果未提供，将使用标签 "other"。示例：`"work", "home"` |
| number（可选） | `string` | 表示电话号码。建议电话号码使用 E.164 格式。数据库不强制任何特定格式，因此可以使用任意字符串。示例：`"+12123456789"` |

### `NewRelation`

支持的平台：Android、iOS。

表示要添加到联系人的新关系（兄弟、姐妹等）。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| label（可选） | `string` | 与该关系关联的标签。如果未提供，将使用标签 "other"。示例：`"brother", "sister"` |
| name（可选） | `string` | 亲属的姓名。示例：`"Anna"` |

### `NewSocialProfile`

支持的平台：Android、iOS。

表示要添加到联系人的新社交资料。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| label（可选） | `string` | 与该社交资料关联的标签。 |
| service（可选） | `string` | 服务名称（例如 Twitter、Facebook）。 |
| url（可选） | `string` | 该社交资料的 URL。 |
| userId（可选） | `string` | 该社交资料的用户标识符。 |
| username（可选） | `string` | 该社交资料的用户名。 |

### `NewUrlAddress`

支持的平台：Android、iOS。

表示要添加到联系人的新 URL 地址。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| label（可选） | `string` | 与该 URL 地址关联的标签。如果未提供，将使用标签 "other"。示例：`"homepage", "blog"` |
| url（可选） | `string` | URL 地址。示例：`"https://example.com"` |

### `NonGregorianBirthday`

支持的平台：iOS。

表示非公历生日日期。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| calendar | [NonGregorianCalendar](./contacts.md#nongregoriancalendar) | 该日期所使用的历法体系。 |
| day | `number` | 日期中的“日”部分，格式为 1-31。 |
| month | `number` | 日期中的“月”部分，格式为 1-12。 |
| year（可选） | `number` | 日期中的“年”部分。对于生日类日期，可以省略该字段以表示没有年份的日期。 |

### `PartialContactDetails`

支持的平台：Android、iOS。

类型：扩展自：

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id | `string` | - |

### `PhoneNumber`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| countryCode（可选） | `string` | 国家代码。示例：`us` |
| digits（可选） | `string` | 不带格式的电话号码。示例：`8674305` |
| id（可选） | `string` | 唯一 ID。该值由操作系统生成。 |
| isPrimary（可选） | `boolean` | 标记该号码是否为主电话号码。 |
| label | `string` | 本地化的显示名称。 |
| number（可选） | `string` | 电话号码。 |

### `Relationship`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id（可选） | `string` | 唯一 ID。该值由操作系统生成。 |
| label | `string` | 本地化的显示名称。 |
| name（可选） | `string` | 关联联系人的姓名。 |

### `SocialProfile`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id（可选） | `string` | 唯一 ID。该值由操作系统生成。 |
| label | `string` | 本地化的显示名称。 |
| localizedProfile（可选） | `string` | 本地化的资料名称。 |
| service（可选） | `string` | 社交应用名称。 |
| url（可选） | `string` | 网页 URL。 |
| userId（可选） | `string` | 社交应用中的用户 ID。 |
| username（可选） | `string` | 社交应用中的用户名。 |

### `UrlAddress`

支持的平台：Android、iOS。

| 属性 | 类型 | 说明 |
| --- | --- | --- |
| id（可选） | `string` | 唯一 ID。该值由操作系统生成。 |
| label | `string` | 本地化的显示名称。 |
| url（可选） | `string` | 网页 URL。 |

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

### `ContactField`

支持的平台：Android、iOS。

表示联系人各个字段的枚举。这些字段可用于指定要从联系人中获取哪些详情。

#### `ADDRESSES`

`ContactField.ADDRESSES = "addresses"`

#### `BIRTHDAY`

`ContactField.BIRTHDAY = "birthday"`

#### `COMPANY`

`ContactField.COMPANY = "company"`

#### `DATES`

`ContactField.DATES = "dates"`

#### `DEPARTMENT`

`ContactField.DEPARTMENT = "department"`

#### `EMAILS`

`ContactField.EMAILS = "emails"`

#### `EXTRA_NAMES`

`ContactField.EXTRA_NAMES = "extraNames"`

#### `FAMILY_NAME`

`ContactField.FAMILY_NAME = "familyName"`

#### `FULL_NAME`

`ContactField.FULL_NAME = "fullName"`

#### `GIVEN_NAME`

`ContactField.GIVEN_NAME = "givenName"`

#### `IM_ADDRESSES`

`ContactField.IM_ADDRESSES = "imAddresses"`

#### `IMAGE`

`ContactField.IMAGE = "image"`

#### `IS_FAVOURITE`

`ContactField.IS_FAVOURITE = "isFavourite"`

#### `JOB_TITLE`

`ContactField.JOB_TITLE = "jobTitle"`

#### `MAIDEN_NAME`

`ContactField.MAIDEN_NAME = "maidenName"`

#### `MIDDLE_NAME`

`ContactField.MIDDLE_NAME = "middleName"`

#### `NICKNAME`

`ContactField.NICKNAME = "nickname"`

#### `NON_GREGORIAN_BIRTHDAY`

`ContactField.NON_GREGORIAN_BIRTHDAY = "nonGregorianBirthday"`

#### `NOTE`

`ContactField.NOTE = "note"`

#### `PHONES`

`ContactField.PHONES = "phones"`

#### `PHONETIC_COMPANY_NAME`

`ContactField.PHONETIC_COMPANY_NAME = "phoneticCompanyName"`

#### `PHONETIC_FAMILY_NAME`

`ContactField.PHONETIC_FAMILY_NAME = "phoneticFamilyName"`

#### `PHONETIC_GIVEN_NAME`

`ContactField.PHONETIC_GIVEN_NAME = "phoneticGivenName"`

#### `PHONETIC_MIDDLE_NAME`

`ContactField.PHONETIC_MIDDLE_NAME = "phoneticMiddleName"`

#### `PREFIX`

`ContactField.PREFIX = "prefix"`

#### `RELATIONS`

`ContactField.RELATIONS = "relations"`

#### `SOCIAL_PROFILES`

`ContactField.SOCIAL_PROFILES = "socialProfiles"`

#### `SUFFIX`

`ContactField.SUFFIX = "suffix"`

#### `THUMBNAIL`

`ContactField.THUMBNAIL = "thumbnail"`

#### `URL_ADDRESSES`

`ContactField.URL_ADDRESSES = "urlAddresses"`

### `ContactsSortOrder`

支持的平台：Android、iOS。

表示查询联系人时排序方式选项的枚举。

#### `FamilyName`

`ContactsSortOrder.FamilyName = "familyName"`

#### `GivenName`

`ContactsSortOrder.GivenName = "givenName"`

#### `None`

`ContactsSortOrder.None = "none"`

#### `UserDefault`

`ContactsSortOrder.UserDefault = "userDefault"`

### `ContactTypes`

支持的平台：Android、iOS。

#### `Company`

`ContactTypes.Company = "company"`

联系人是团体或公司。

#### `Person`

`ContactTypes.Person = "person"`

联系人是个人。

### `ContainerTypes`

支持的平台：Android、iOS。

#### `CardDAV`

`ContainerTypes.CardDAV = "cardDAV"`

使用 cardDAV 协议进行共享。

#### `Exchange`

`ContainerTypes.Exchange = "exchange"`

与电子邮件服务器关联。

#### `Local`

`ContainerTypes.Local = "local"`

本地的非 iCloud 容器。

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

### `NonGregorianCalendar`

支持的平台：iOS。

表示非公历历法类型的枚举。

#### `buddhist`

`NonGregorianCalendar.buddhist = "buddhist"`

#### `chinese`

`NonGregorianCalendar.chinese = "chinese"`

#### `coptic`

`NonGregorianCalendar.coptic = "coptic"`

#### `ethiopicAmeteAlem`

`NonGregorianCalendar.ethiopicAmeteAlem = "ethiopicAmeteAlem"`

#### `ethiopicAmeteMihret`

`NonGregorianCalendar.ethiopicAmeteMihret = "ethiopicAmeteMihret"`

#### `hebrew`

`NonGregorianCalendar.hebrew = "hebrew"`

#### `indian`

`NonGregorianCalendar.indian = "indian"`

#### `islamic`

`NonGregorianCalendar.islamic = "islamic"`

#### `islamicCivil`

`NonGregorianCalendar.islamicCivil = "islamicCivil"`

#### `japanese`

`NonGregorianCalendar.japanese = "japanese"`

#### `persian`

`NonGregorianCalendar.persian = "persian"`

#### `republicOfChina`

`NonGregorianCalendar.republicOfChina = "republicOfChina"`

### `PermissionStatus`

支持的平台：Android、iOS。

#### `DENIED`

`PermissionStatus.DENIED = "denied"`

用户已拒绝该权限。

#### `GRANTED`

`PermissionStatus.GRANTED = "granted"`

用户已授予该权限。

#### `UNDETERMINED`

`PermissionStatus.UNDETERMINED = "undetermined"`

用户尚未授予或拒绝该权限。

### `SortTypes`

支持的平台：Android、iOS。

#### `FirstName`

`SortTypes.FirstName = "firstName"`

按名字升序排序。

#### `LastName`

`SortTypes.LastName = "lastName"`

按姓氏升序排序。

#### `None`

`SortTypes.None = "none"`

不应用任何排序。

#### `UserDefault`

支持的平台：Android。

`SortTypes.UserDefault = "userDefault"`

用户默认的排序方式。

## 权限

### Android

该库会自动为你的应用添加 `READ_CONTACTS` 和 `WRITE_CONTACTS` 权限：

| Android 权限 | 说明 |
| --- | --- |
| `READ_CONTACTS` | 允许应用读取用户的联系人数据。 |
| `WRITE_CONTACTS` | 允许应用写入用户的联系人数据。 |

### iOS

该库使用以下用途说明键：

| Info.plist 键 | 说明 |
| --- | --- |
| `NSContactsUsageDescription` | 一条告知用户应用为何请求访问其联系人的消息。 |
