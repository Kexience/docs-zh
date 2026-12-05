---
source_url: https://docs.expo.dev/versions/latest/sdk/calendar
source_hash: sha256:70d12b60a2c63e3128e6ba101eda37dab5582aabdb8fe7648a3b30cc1ddce53a
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Calendar

一个提供与设备系统日历、事件、提醒事项及相关记录交互的 API 的库。

Android（仅设备）, iOS（仅设备）

推荐版本：~58.0.8

> 为了更快地交付更新，`expo-calendar` 目前在 Expo Go 和 Snack 中不受支持。如需使用，请创建[开发构建](https://docs.expo.dev/develop/development-builds/introduction.md#how-would-you-like-to-build-your-development-build)。

`expo-calendar` 提供与设备系统日历、事件、提醒事项及相关记录交互的 API。

此外，它还提供启动系统自带日历 UI 的方法，让用户可以查看或编辑事件。在 iOS 上，它们会以模态形式呈现 [`EKEventViewController`](https://developer.apple.com/documentation/eventkitui/ekeventviewcontroller) 或 [`EKEventEditViewController`](https://developer.apple.com/documentation/eventkitui/ekeventeditviewcontroller)。

## 安装

```sh
# npm
npx expo install expo-calendar

# yarn
yarn expo install expo-calendar

# pnpm
pnpm expo install expo-calendar

# bun
bun expo install expo-calendar
```

如果你要在[现有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装它，请确保已在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

## 在应用配置中配置

如果你在项目中使用 config plugin（[Continuous Native Generation (CNG)](../../../workflow/continuous-native-generation.md)），可以通过 `expo-calendar` 内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md) 来配置它。该插件允许你配置各种无法在运行时设置、且需要重新构建应用二进制才能生效的属性。如果你的应用**不**使用 CNG，就需要手动配置该库。

### 使用 config plugin 的 app.json 示例

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-calendar",
        {
          "calendarPermission": "The app needs to access your calendar."
        }
      ]
    ]
  }
}
```

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `calendarPermission` | `"Allow $(PRODUCT_NAME) to access your calendar"` | 仅适用于：iOS。用于设置 [`NSCalendarsUsageDescription`](./calendar.md#ios) 权限提示文案的字符串。 |
| `remindersPermission` | `"Allow $(PRODUCT_NAME) to access your reminders"` | 仅适用于：iOS。用于设置 [`NSRemindersUsageDescription`](./calendar.md#ios) 权限提示文案的字符串。 |
| `writeOnlyCalendarPermission` | `"Allow $(PRODUCT_NAME) to add events to your calendars"` | 仅适用于：iOS。用于设置 [`NSCalendarsWriteOnlyAccessUsageDescription`](./calendar.md#ios) 权限提示文案的字符串，在请求只写日历访问权限（iOS 17+）时显示。仅在 `writeOnlyAccess` 为 `true` 时使用。 |
| `writeOnlyAccess` | `false` | 仅适用于：iOS。当为 `true` 时，请求只写日历访问权限（iOS 17+）。会设置 `NSCalendarsWriteOnlyAccessUsageDescription` 并省略 `NSCalendarsFullAccessUsageDescription`。 |

要本地化 iOS 的日历或提醒事项权限提示文案，请在每个[本地化文件](https://docs.expo.dev/guides/localization.md#translating-app-metadata)的 `ios` 对象中添加对应的用途说明键。`calendarPermission` 属性会同时设置 `NSCalendarsUsageDescription` 和 `NSCalendarsFullAccessUsageDescription`，`remindersPermission` 会同时设置 `NSRemindersUsageDescription` 和 `NSRemindersFullAccessUsageDescription`。Expo 会在 prebuild 期间把本地化后的值写入 **InfoPlist.strings**。

#### 你是否在现有 React Native 应用中使用该库？

如果你没有使用 Continuous Native Generation（[CNG](../../../workflow/continuous-native-generation.md)）（也就是在手动使用原生 **ios** 工程），那就需要在原生工程中配置以下权限：

-   对于 iOS，把 `NSCalendarsUsageDescription`、`NSCalendarsFullAccessUsageDescription` 和 `NSRemindersUsageDescription` 添加到项目的 **ios/[app]/Info.plist**：
    
    ```xml
    <key>NSCalendarsUsageDescription</key>
    <string>Allow $(PRODUCT_NAME) to access your calendar</string>
    <key>NSCalendarsFullAccessUsageDescription</key>
    <string>Allow $(PRODUCT_NAME) to access your calendar</string>
    <key>NSRemindersUsageDescription</key>
    <string>Allow $(PRODUCT_NAME) to access your reminders</string>
    ```
    
    当在 iOS 17+ 上请求只写日历访问权限时，改为添加 `NSCalendarsWriteOnlyAccessUsageDescription`，而不是 `NSCalendarsFullAccessUsageDescription`：
    
    ```xml
    <key>NSCalendarsWriteOnlyAccessUsageDescription</key>
    <string>Allow $(PRODUCT_NAME) to add events to your calendars</string>
    ```
    

## 用法

```jsx
import * as Calendar from 'expo-calendar';
import { useEffect } from 'react';
import { StyleSheet, View, Text, Button } from 'react-native';

const BasicUsage = () => {
  useEffect(() => {
    (async () => {
      const { status } = await Calendar.requestCalendarPermissions();
      if (status === 'granted') {
        const calendars = Calendar.getCalendars(Calendar.EntityTypes.EVENT);
        console.log('Here are all your calendars:');
        console.log(JSON.stringify(calendars));
      }
    })();
  }, []);

  return (
    <View style={styles.container}>
      <Text>Calendar Module Example</Text>
      <Button title="Create a new calendar" onPress={createCalendar} />
    </View>
  );
};

async function createCalendar() {
  const newCalendar = await Calendar.createCalendar({
    title: 'Expo Calendar',
    color: 'blue',
    entityType: Calendar.EntityTypes.EVENT,
  });
  console.log(`Your new calendar: ${JSON.stringify(newCalendar)}`);
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
    alignItems: 'center',
    justifyContent: 'space-around',
  },
});
```

## API

```js
import * as Calendar from 'expo-calendar';
```

除非另有说明，所有日期均以 ISO 8601 格式返回。

## Hooks

### `useCalendarPermissions(options)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<{ writeOnly: boolean }>` |

  

检查或请求访问用户日历的权限。它会同时使用 `getCalendarPermissions` 和 `requestCalendarPermissions` 来处理权限。在 iOS 上，`writeOnly` 请求的是创建日历事件而不读取现有日历或事件的权限。它不会授予创建、更新或删除日历的权限。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```ts
const [status, requestPermission] = Calendar.useCalendarPermissions();
```

### `useRemindersPermissions(options)`

支持的平台：iOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<object>` |

  

检查或请求访问用户提醒事项的权限。它会同时使用 `getRemindersPermissions` 和 `requestRemindersPermissions` 来处理权限。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```ts
const [status, requestPermission] = Calendar.useRemindersPermissions();
```

## 类

### `ExpoCalendar`

支持的平台：Android、iOS。

类型：Class extends [ExpoCalendar](./calendar.md#expocalendar)

表示一个日历对象，可通过 Expo Calendar Next API 访问和修改。

该类提供了与设备上某个具体日历交互的属性和方法，例如获取其事件、更新其详细信息以及访问其元数据。

ExpoCalendar 属性

### `accessLevel`

支持的平台：Android。

可选 • 类型：[CalendarAccessLevel](./calendar.md#calendaraccesslevel)

用户对该日历的访问级别。

### `allowedAttendeeTypes`

支持的平台：Android。

可选 • 类型：[AttendeeType[]](https://docs.expo.dev/versions/latest/sdk/calendar.md#attendeetype)

该日历支持的参会者类型。

### `allowedAvailabilities`

支持的平台：Android、iOS。

类型：[Availability[]](https://docs.expo.dev/versions/latest/sdk/calendar.md#availability)

该日历支持的可用性类型。

### `allowedReminders`

支持的平台：Android。

可选 • 类型：[AlarmMethod[]](https://docs.expo.dev/versions/latest/sdk/calendar.md#alarmmethod)

该日历支持的闹钟方式。

### `allowsModifications`

支持的平台：Android、iOS。

类型：`boolean`

布尔值，决定该日历是否可被修改。

### `color`

支持的平台：Android、iOS。

可选 • 类型：`string`

用于显示该日历事件的颜色。

### `entityType`

支持的平台：iOS。

可选 • 类型：[EntityTypes](./calendar.md#entitytypes)

该日历用于系统“日历”应用还是“提醒事项”应用。

### `id`

支持的平台：Android、iOS。

类型：`string`

在设备上代表该日历的内部 ID。

### `isPrimary`

支持的平台：Android。

可选 • 类型：`boolean`

布尔值，指示该日历是否为设备的主日历。

### `isSynced`

支持的平台：Android。

可选 • 类型：`boolean`

指示该日历是否已同步、其事件是否存储在设备上。如果该值未设为 `true`，可能出现意外行为。

### `isVisible`

支持的平台：Android。

可选 • 类型：`boolean`

指示系统是否显示该日历上的事件。

### `name`

支持的平台：Android。

可选 • 字面量类型：`union`

日历的系统内部名称。

可接受的值：`string` | `null`

### `ownerAccount`

支持的平台：Android。

可选 • 类型：`string`

拥有该日历的账户名称。

### `source`

支持的平台：Android、iOS。

类型：[Source](./calendar.md#source)

表示该日历所用来源的对象。

### `sourceId`

支持的平台：iOS。

可选 • 类型：`string`

该日历所用来源的 ID。通常与任何其他本地存储日历的来源相同。

### `timeZone`

支持的平台：Android。

可选 • 类型：`string`

该日历的时区。

### `title`

支持的平台：Android、iOS。

类型：`string`

日历的可见名称。

### `type`

支持的平台：iOS。

可选 • 类型：[CalendarType](./calendar.md#calendartype)

该对象表示的日历类型。

ExpoCalendar 方法

### `addEventWithForm(options)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | [AddEventWithFormOptions](./calendar.md#addeventwithformoptions) |

  

呈现系统提供的对话框，在该日历中创建新事件，并预填所提供的数据。至少需要只写日历权限。

返回：`Promise<DialogEventResult>`

### `createEvent(details)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `details` | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[Event](./calendar.md#event), 'creationDate' \| 'lastModifiedDate' \| 'originalStartDate' \| 'isDetached' \| 'status' \| 'organizer'\>\> |

  

在该日历中创建新事件。

返回：`Promise<ExpoCalendarEvent>`

所创建事件的实例。

### `createReminder(details)`

支持的平台：iOS。

| Parameter | Type |
| --- | --- |
| `details` | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Reminder](./calendar.md#reminder)\> |

  

在该日历中创建新提醒事项。

返回：`Promise<ExpoCalendarReminder>`

所创建提醒事项的实例。

### `delete()`

支持的平台：Android、iOS。

删除该日历。

返回：`Promise<void>`

### `get(calendarId)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `calendarId` | `string` | 要获取的日历的 ID。 |

  

按 ID 获取日历。如果指定 ID 的日历不存在，会抛出错误。

> **iOS 17+：** 在只写日历访问权限下，只能解析虚拟日历的 ID —— 访问真实日历需要完整的日历访问权限。

返回：`Promise<ExpoCalendar>`

表示该日历的 [`ExpoCalendar`](./calendar.md#expocalendar) 对象。

### `listEvents(startDate, endDate)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `startDate` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) |
| `endDate` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) |

  

返回给定日期范围内的日历事件列表。

返回：`Promise<ExpoCalendarEvent[]>`

### `listReminders(startDate, endDate, status)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `startDate`(optional) | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) \| null | 搜索提醒事项的时间段起点；若为 `null`，则返回 `endDate` 之前所有已完成的提醒事项。默认值：`null` |
| `endDate`(optional) | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) \| null | 搜索提醒事项的时间段终点；若为 `null`，则返回 `startDate` 之后所有已完成的提醒事项。默认值：`null` |
| `status`(optional) | [ReminderStatus](./calendar.md#reminderstatus) \| null | 取值为 `Calendar.ReminderStatus.COMPLETED` 或 `Calendar.ReminderStatus.INCOMPLETE` 之一。如果未指定，则会同时返回已完成和未完成的提醒事项。默认值：`null` |

  

返回符合所给条件的提醒事项列表。如果定义了 `startDate` 和 `endDate`，则返回所有与 `[startDate, endDate]` 区间有重叠的提醒事项，即在 `startDate` 之后结束或在 `endDate` 之前开始的全部提醒事项。

返回：`Promise<ExpoCalendarReminder[]>`

一个由符合搜索条件的 [`ExpoCalendarReminder`](./calendar.md#expocalendarreminder) 对象组成的数组。

### `update(details)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `details` | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[ModifiableCalendarProperties](./calendar.md#modifiablecalendarproperties)\> | 要更新的属性映射。 |

  

更新设备上已有日历的所给详细信息。要移除某个属性，请在 `details` 中把它显式设为 `null`。

返回：`Promise<void>`

### `ExpoCalendarAttendee`

支持的平台：Android、iOS。

类型：Class extends [ExpoCalendarAttendee](./calendar.md#expocalendarattendee)

表示一个日历参会者对象。

ExpoCalendarAttendee 属性

### `email`

支持的平台：Android。

类型：`string`

参会者的电子邮件地址。

### `id`

支持的平台：Android。

可选 • 类型：`string`

在设备上代表该参会者的内部 ID。

### `isCurrentUser`

支持的平台：iOS。

可选 • 类型：`boolean`

指示该参会者是否为当前操作系统用户。

### `name`

支持的平台：Android、iOS。

类型：`string`

参会者的显示名称。

### `role`

支持的平台：Android、iOS。

类型：[AttendeeRole](./calendar.md#attendeerole)

参会者在该事件中的角色。

### `status`

支持的平台：Android、iOS。

类型：[AttendeeStatus](./calendar.md#attendeestatus)

参会者相对于该事件的状态。

### `type`

支持的平台：Android、iOS。

类型：[AttendeeType](./calendar.md#attendeetype)

参会者的类型。

### `url`

支持的平台：iOS。

可选 • 类型：`string`

参会者的 URL。

ExpoCalendarAttendee 方法

### `delete()`

支持的平台：Android。

删除该参会者。

返回：`Promise<void>`

### `update(details)`

支持的平台：Android。

| Parameter | Type |
| --- | --- |
| `details` | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<ModifiableAttendeeProperties\> |

  

更新该参会者。

返回：`Promise<void>`

### `ExpoCalendarEvent`

支持的平台：Android、iOS。

类型：Class extends [ExpoCalendarEvent](./calendar.md#expocalendarevent)

表示一个日历事件对象，可通过 Expo Calendar Next API 访问和修改。

ExpoCalendarEvent 属性

### `accessLevel`

支持的平台：Android。

可选 • 类型：[EventAccessLevel](./calendar.md#eventaccesslevel)

用户对该事件的访问级别。

### `alarms`

支持的平台：Android、iOS。

类型：[Alarm[]](https://docs.expo.dev/versions/latest/sdk/calendar.md#alarm)

一组 Alarm 对象，用于控制向用户发送的自动提醒。

### `allDay`

支持的平台：Android、iOS。

类型：`boolean`

该事件是否在日历中显示为全天事件

### `availability`

支持的平台：Android、iOS。

类型：[Availability](./calendar.md#availability)

该事件的可用性设置。

### `calendarId`

支持的平台：Android、iOS。

类型：`string`

包含该事件的日历的 ID。

### `creationDate`

支持的平台：iOS。

可选 • 字面量类型：`union`

事件记录创建的时间。

可接受的值：`string` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)

### `endDate`

支持的平台：Android、iOS。

字面量类型：`union`

表示事件结束时间的 Date 对象或字符串。

可接受的值：`string` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)

### `endTimeZone`

支持的平台：Android。

可选 • 类型：`string`

事件结束日期所用的时区。

### `guestsCanInviteOthers`

支持的平台：Android。

可选 • 类型：`boolean`

受邀来宾是否可以邀请其他来宾。

### `guestsCanModify`

支持的平台：Android。

可选 • 类型：`boolean`

受邀来宾是否可以修改事件的详细信息。

### `guestsCanSeeGuests`

支持的平台：Android。

可选 • 类型：`boolean`

受邀来宾是否可以看到其他来宾。

### `id`

支持的平台：Android、iOS。

类型：`string`

在设备上代表该事件的内部 ID。

### `instanceId`

支持的平台：Android。

可选 • 类型：`string`

对于重复事件的各个实例，表示该实例的易变 ID。并不保证始终指向同一个实例。

### `isDetached`

支持的平台：iOS。

可选 • 类型：`boolean`

布尔值，指示该事件是否为重复事件中被分离（修改）出来的实例。

### `lastModifiedDate`

支持的平台：iOS。

可选 • 字面量类型：`union`

事件记录最后一次修改的时间。

可接受的值：`string` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)

### `location`

支持的平台：Android、iOS。

字面量类型：`union`

事件的地点字段。

可接受的值：`string` | `null`

### `notes`

支持的平台：Android、iOS。

类型：`string`

随事件保存的描述或备注。

### `organizer`

支持的平台：iOS。

可选 • 类型：[Organizer](./calendar.md#organizer)

事件的组织者。该属性仅对关联了由 Google Calendar 或 iCloud 等服务管理的日历的事件可用。组织者是只读的，无法设置。

### `organizerEmail`

支持的平台：Android。

可选 • 类型：`string`

事件组织者的电子邮件地址。

### `originalId`

支持的平台：Android。

可选 • 类型：`string`

对于重复事件中被分离（修改）的实例，返回原始重复事件的 ID。

### `originalStartDate`

支持的平台：iOS。

可选 • 字面量类型：`union`

对于重复事件，该事件第一个（原始）实例的开始日期。

可接受的值：`string` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)

### `recurrenceRule`

支持的平台：Android、iOS。

字面量类型：`union`

表示重复事件规则的对象。一次性事件设为 `null`。它基于 `endDate` 或 `occurrence`。

可接受的值：[RecurrenceRule](./calendar.md#recurrencerule) | `null`

### `startDate`

支持的平台：Android、iOS。

字面量类型：`union`

表示事件开始时间的 Date 对象或字符串。

可接受的值：`string` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)

### `status`

支持的平台：Android、iOS。

类型：[EventStatus](./calendar.md#eventstatus)

事件的状态。

### `timeZone`

支持的平台：Android、iOS。

类型：`string`

事件所安排的时区。设为 `null` 时，事件安排为设备的时区。

### `title`

支持的平台：Android、iOS。

类型：`string`

事件的可见名称。

### `url`

支持的平台：iOS。

可选 • 类型：`string`

事件的 URL。

ExpoCalendarEvent 方法

### `createAttendee(attendee)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `attendee` | [Attendee](./calendar.md#attendee) |

  

创建一个参会者并将其添加到该事件。

返回：`Promise<ExpoCalendarAttendee>`

### `delete()`

支持的平台：Android、iOS。

删除该事件。

返回：`Promise<void>`

### `editInCalendar(params)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `params`(optional) | `CalendarDialogParamsNext` |

  

启动操作系统提供的日历 UI，用于编辑或删除事件。

返回：`Promise<DialogEventResult>`

一个 Promise，解析为对话框结果的相关信息。

### `get(eventId)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `eventId` | `string` | 要获取的事件的 ID。 |

  

按 ID 获取事件。如果指定 ID 的事件不存在，会抛出错误。

返回：`Promise<ExpoCalendarEvent>`

表示该事件的 [`ExpoCalendarEvent`](./calendar.md#expocalendarevent) 对象。

### `getAttendees()`

支持的平台：Android、iOS。

获取给定事件（或重复事件的某个实例）的所有参会者。

返回：`Promise<ExpoCalendarAttendee[]>`

与指定事件关联的 [`Attendee`](./calendar.md#attendee) 数组。

### `getOccurrenceSync(recurringEventOptions)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `recurringEventOptions`(optional) | [RecurringEventOptions](./calendar.md#recurringeventoptions) | 重复事件的选项映射。默认值：`{}` |

  

返回给定事件（或重复事件的某个实例）的事件实例。

返回：`ExpoCalendarEvent`

一个事件实例。

### `openInCalendar(params)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `params`(optional) | `CalendarDialogOpenParamsNext` |

  

启动操作系统提供的日历 UI，用于预览事件。

返回：`Promise<OpenEventDialogResult>`

一个 Promise，解析为对话框结果的相关信息。

### `update(details)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `details` | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[ModifiableEventProperties](./calendar.md#modifiableeventproperties)\> | 要更新的属性映射。 |

  

更新设备上已有日历的所给详细信息。要移除某个属性，请在 `details` 中把它显式设为 `null`。

返回：`Promise<void>`

### `ExpoCalendarReminder`

支持的平台：iOS。

类型：Class extends [ExpoCalendarReminder](./calendar.md#expocalendarreminder)

表示一个日历提醒事项对象，可通过 Expo Calendar Next API 访问和修改。

ExpoCalendarReminder 属性

### `alarms`

支持的平台：iOS。

可选 • 类型：[Alarm[]](https://docs.expo.dev/versions/latest/sdk/calendar.md#alarm)

一组 Alarm 对象，用于控制就该任务向用户发送的自动闹钟。

### `allDay`

支持的平台：iOS。

可选 • 类型：`boolean`

该提醒事项是否为全天提醒。

### `calendarId`

支持的平台：iOS。

可选 • 类型：`string`

包含该提醒事项的日历的 ID。

### `completed`

支持的平台：iOS。

可选 • 类型：`boolean`

指示该任务是否已完成。

### `completionDate`

支持的平台：iOS。

可选 • 字面量类型：`union`

若 `completed` 为 `true`，表示完成日期的 Date 对象或字符串。把该属性设为非空 `Date` 会自动把提醒事项的 `completed` 值设为 `true`。

可接受的值：`string` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)

### `creationDate`

支持的平台：iOS。

可选 • 字面量类型：`union`

提醒事项记录创建的时间。

可接受的值：`string` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)

### `dueDate`

支持的平台：iOS。

可选 • 字面量类型：`union`

表示提醒事项任务到期时间的 Date 对象或字符串。

可接受的值：`string` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)

### `id`

支持的平台：iOS。

可选 • 类型：`string`

在设备上代表该提醒事项的内部 ID。

### `lastModifiedDate`

支持的平台：iOS。

可选 • 字面量类型：`union`

提醒事项记录最后一次修改的时间。

可接受的值：`string` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)

### `location`

支持的平台：iOS。

可选 • 类型：`string`

提醒事项的地点字段

### `notes`

支持的平台：iOS。

可选 • 类型：`string`

随提醒事项保存的描述或备注。

### `recurrenceRule`

支持的平台：iOS。

可选 • 字面量类型：`union`

表示重复提醒事项规则的对象。一次性任务为 `null`。

可接受的值：[RecurrenceRule](./calendar.md#recurrencerule) | `null`

### `startDate`

支持的平台：iOS。

可选 • 字面量类型：`union`

表示提醒事项任务开始日期的 Date 对象或字符串。

可接受的值：`string` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)

### `timeZone`

支持的平台：iOS。

可选 • 类型：`string`

提醒事项所安排的时区。

### `title`

支持的平台：iOS。

可选 • 类型：`string`

提醒事项的可见名称。

### `url`

支持的平台：iOS。

可选 • 类型：`string`

提醒事项的 URL。

ExpoCalendarReminder 方法

### `delete()`

支持的平台：iOS。

删除该提醒事项。

返回：`Promise<void>`

### `get(reminderId)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `reminderId` | `string` | 要获取的提醒事项的 ID。 |

  

按 ID 获取提醒事项。如果指定 ID 的提醒事项不存在，会抛出错误。

返回：`Promise<ExpoCalendarReminder>`

表示该提醒事项的 [`ExpoCalendarReminder`](./calendar.md#expocalendarreminder) 对象。

### `update(details)`

支持的平台：iOS。

| Parameter | Type |
| --- | --- |
| `details` | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[ModifiableReminderProperties](./calendar.md#modifiablereminderproperties)\> |

  

返回：`Promise<void>`

## 方法

> **已废弃：** 请改用 `event.createAttendee()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.createAttendeeAsync(eventId, details)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `eventId` | `string` |
| `details` | [Attendee](./calendar.md#attendee) |

  

返回：`Promise<string>`

### `Calendar.createCalendar(details)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `details`(optional) | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<Calendar\> | 要创建的日历的详细信息映射。默认值：`{}` |

  

在设备上创建新日历，之后可以向其中添加事件，并显示在系统的日历应用中。

返回：`Promise<ExpoCalendar>`

表示新创建日历的 [`ExpoCalendar`](./calendar.md#expocalendar) 对象。

> **已废弃：** 请改用 `createCalendar()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.createCalendarAsync(details)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `details`(optional) | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<Calendar\> |

  

返回：`Promise<string>`

> **已废弃：** 请改用 `calendar.createEvent()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.createEventAsync(calendarId, details)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `calendarId` | `string` |
| `details`(optional) | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Event](./calendar.md#event)\> |

  

返回：`Promise<string>`

> **已废弃：** 请改用 `calendar.addEventWithForm()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.createEventInCalendarAsync(eventData, presentationOptions)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `eventData`(optional) | [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Event](./calendar.md#event)\>, 'id'\> |
| `presentationOptions`(optional) | [PresentationOptions](./calendar.md#presentationoptions) |

  

返回：`Promise<DialogEventResult>`

> **已废弃：** 请改用 `calendar.createReminder()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.createReminderAsync(calendarId, details)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `calendarId` | `string` |
| `details`(optional) | [Reminder](./calendar.md#reminder) |

  

返回：`Promise<string>`

> **已废弃：** 请改用 `attendee.delete()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.deleteAttendeeAsync(id)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `id` | `string` |

  

返回：`Promise<void>`

> **已废弃：** 请改用 `calendar.delete()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.deleteCalendarAsync(id)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `id` | `string` |

  

返回：`Promise<void>`

> **已废弃：** 请改用 `event.delete()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.deleteEventAsync(id, recurringEventOptions)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `id` | `string` |
| `recurringEventOptions`(optional) | [RecurringEventOptions](./calendar.md#recurringeventoptions) |

  

返回：`Promise<void>`

> **已废弃：** 请改用 `reminder.delete()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.deleteReminderAsync(id)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `id` | `string` |

  

返回：`Promise<void>`

> **已废弃：** 请改用 `event.editInCalendar()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.editEventInCalendarAsync(params, presentationOptions)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `params` | [CalendarDialogParams](./calendar.md#calendardialogparams) |
| `presentationOptions`(optional) | [PresentationOptions](./calendar.md#presentationoptions) |

  

返回：`Promise<DialogEventResult>`

> **已废弃：** 请改用 `event.getAttendees()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.getAttendeesForEventAsync(id)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `id` | `string` |

  

返回：`Promise<Attendee[]>`

### `Calendar.getCalendarPermissions(writeOnly)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `writeOnly`(optional) | `boolean` | 在 iOS 上，是否检查只写访问权限，该权限允许创建日历事件而不读取现有日历或事件。它不会授予创建、更新或删除日历的权限。 |

  

检查用户访问其日历的权限。

返回：`Promise<PermissionResponse>`

> **已废弃：** 请改用 `getCalendarPermissions()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.getCalendarPermissionsAsync()`

支持的平台：Android、iOS。

返回：`Promise<PermissionResponse>`

### `Calendar.getCalendars(entityType)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `entityType`(optional) | [EntityTypes](./calendar.md#entitytypes) | **仅 iOS。** 非必填，但若指定，会把返回的日历过滤为特定的[实体类型](./calendar.md#entitytypes)。注意：如果未指定，则同时需要日历权限（只写权限即可）和提醒事项权限。 |

  

获取一个 [`ExpoCalendar`](./calendar.md#expocalendar) 共享对象数组，其中包含应用可用的日历的详细信息。

> **iOS 17+：** 在只写日历访问权限下，请求 `EntityTypes.EVENT` 会返回单个虚拟日历，它可用于创建事件，但不会暴露用户的真实日历。

返回：`Promise<ExpoCalendar[]>`

一个由符合所给实体类型（如果提供）的 [`ExpoCalendar`](./calendar.md#expocalendar) 共享对象组成的数组。

> **已废弃：** 请改用 `getCalendars()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.getCalendarsAsync(entityType)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `entityType`(optional) | `string` |

  

返回：`Promise<Calendar[]>`

> **已废弃：** 请改用 `getDefaultCalendarSync()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.getDefaultCalendarAsync()`

支持的平台：Android、iOS。

返回：`Promise<Calendar>`

### `Calendar.getDefaultCalendarSync()`

支持的平台：iOS。

获取默认日历对象的实例。

> **iOS 17+：** 在只写日历访问权限下，它会返回 EventKit 的虚拟日历，该日历可用于创建事件，但不会暴露已有的日历数据。

> **Android：** 该函数在 Android 上不可用。Android 不提供由系统统一管理的默认日历。请使用 `getCalendars()` 为你的应用选择合适的可写日历；`isPrimary` 可用于识别各账户的主日历。

返回：`ExpoCalendar`

一个表示用户默认日历的 [`ExpoCalendar`](./calendar.md#expocalendar) 对象。

> **已废弃：** 请改用 `ExpoCalendarEvent.get()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.getEventAsync(id, recurringEventOptions)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `id` | `string` |
| `recurringEventOptions`(optional) | [RecurringEventOptions](./calendar.md#recurringeventoptions) |

  

返回：`Promise<Event>`

> **已废弃：** 请改用 `listEvents()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.getEventsAsync(calendarIds, startDate, endDate)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `calendarIds` | `string[]` |
| `startDate` | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) |
| `endDate` | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) |

  

返回：`Promise<Event[]>`

> **已废弃：** 请改用 `ExpoCalendarReminder.get()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.getReminderAsync(id)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `id` | `string` |

  

返回：`Promise<Reminder>`

> **已废弃：** 请改用 `calendar.listReminders()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.getRemindersAsync(calendarIds, status, startDate, endDate)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `calendarIds` | `string[]` |
| `status` | [ReminderStatus](./calendar.md#reminderstatus) |
| `startDate`(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) |
| `endDate`(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) |

  

返回：`Promise<Reminder[]>`

### `Calendar.getRemindersPermissions()`

支持的平台：iOS。

检查用户访问其提醒事项的权限。

返回：`Promise<PermissionResponse>`

一个解析为 [`PermissionResponse`](./calendar.md#permissionresponse) 类型对象的 Promise。

> **已废弃：** 请改用 `getRemindersPermissions()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.getRemindersPermissionsAsync()`

支持的平台：Android、iOS。

返回：`Promise<PermissionResponse>`

> **已废弃：** 请从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.getSourceAsync(id)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `id` | `string` |

  

返回：`Promise<Source>`

> **已废弃：** 请改用 `getSourcesSync()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.getSourcesAsync()`

支持的平台：Android、iOS。

返回：`Promise<Source[]>`

### `Calendar.getSourcesSync()`

支持的平台：iOS。

获取一个 Source 对象数组，其中包含设备上存储的各个来源的详细信息。

> **Android：** 该函数在 Android 上不可用。Android 不提供一流的日历来源 API。如果你需要类似账户的来源信息，请调用 `getCalendars()` 并查看每个日历的 `source` 字段。

返回：`Source[]`

一个由找到的来源组成的 Source 对象数组。

> **已废弃：** 请从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.isAvailableAsync()`

支持的平台：Android、iOS。

返回：`Promise<boolean>`

### `Calendar.listEvents(calendars, startDate, endDate)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `calendars` | (string \| [ExpoCalendar](./calendar.md#expocalendar))[] | 用于搜索事件的日历 ID 数组（`string[]`）或 [`ExpoCalendar`](./calendar.md#expocalendar) 对象数组。 |
| `startDate` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 搜索事件的时间范围起始日期。 |
| `endDate` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 搜索事件的时间范围结束日期。 |

  

列出设备日历中的事件。它可用于在多个日历中搜索事件。

> **注意：** 如果你想在单个日历中搜索事件，可以改用 [`ExpoCalendar.listEvents`](./calendar.md#listeventsstartdate-enddate)。

返回：`Promise<ExpoCalendarEvent[]>`

一个由找到的事件组成的 [`ExpoCalendarEvent`](./calendar.md#expocalendarevent) 对象数组。

> **已废弃：** 请改用 `event.openInCalendar()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.openEventInCalendar(id)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `id` | `string` |

  

返回：`void`

> **已废弃：** 请改用 `event.openInCalendar()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.openEventInCalendarAsync(params, presentationOptions)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `params` | [CalendarDialogParams](./calendar.md#calendardialogparams) |
| `presentationOptions`(optional) | [OpenEventPresentationOptions](./calendar.md#openeventpresentationoptions) |

  

返回：`Promise<OpenEventDialogResult>`

### `Calendar.presentPicker()`

支持的平台：iOS。

呈现系统的日历选择器，并返回所选的日历。

返回：`Promise<ExpoCalendar | null>`

一个 [`ExpoCalendar`](./calendar.md#expocalendar) 对象，当选择器被取消时为 `null`。

### `Calendar.requestCalendarPermissions(writeOnly)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `writeOnly`(optional) | `boolean` | 在 iOS 上，是否请求只写访问权限，该权限允许创建日历事件而不读取现有日历或事件。它不会授予创建、更新或删除日历的权限。 |

  

请求用户授予访问其日历的权限。

返回：`Promise<PermissionResponse>`

> **已废弃：** 请改用 `requestCalendarPermissions()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.requestCalendarPermissionsAsync()`

支持的平台：Android、iOS。

返回：`Promise<PermissionResponse>`

> **已废弃：** 请改用 `requestCalendarPermissions()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.requestPermissionsAsync()`

支持的平台：Android、iOS。

返回：`Promise<PermissionResponse>`

### `Calendar.requestRemindersPermissions()`

支持的平台：iOS。

请求用户授予访问其提醒事项的权限。

返回：`Promise<PermissionResponse>`

一个解析为 [`PermissionResponse`](./calendar.md#permissionresponse) 类型对象的 Promise。

> **已废弃：** 请改用 `requestRemindersPermissions()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.requestRemindersPermissionsAsync()`

支持的平台：Android、iOS。

返回：`Promise<PermissionResponse>`

> **已废弃：** 请改用 `attendee.update()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.updateAttendeeAsync(id, details)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `id` | `string` |
| `details`(optional) | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Attendee](./calendar.md#attendee)\> |

  

返回：`Promise<string>`

> **已废弃：** 请改用 `calendar.update()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.updateCalendarAsync(id, details)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `id` | `string` |
| `details`(optional) | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<Calendar\> |

  

返回：`Promise<string>`

> **已废弃：** 请改用 `event.update()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.updateEventAsync(id, details, recurringEventOptions)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `id` | `string` |
| `details`(optional) | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Event](./calendar.md#event)\> |
| `recurringEventOptions`(optional) | [RecurringEventOptions](./calendar.md#recurringeventoptions) |

  

返回：`Promise<string>`

> **已废弃：** 请改用 `reminder.update()`，或从 `expo-calendar/legacy` 导入该方法。该方法在运行时会抛出异常。

### `Calendar.updateReminderAsync(id, details)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `id` | `string` |
| `details`(optional) | [Reminder](./calendar.md#reminder) |

  

返回：`Promise<string>`

## 类型

### `AddEventWithFormOptions`

支持的平台：Android、iOS。

类型：[PresentationOptions](./calendar.md#presentationoptions) 扩展自：

| Property | Type | Description |
| --- | --- | --- |
| alarms(optional) | [Alarm[]](https://docs.expo.dev/versions/latest/sdk/calendar.md#alarm) | 支持的平台：iOS。 |
| allDay(optional) | `boolean` | - |
| endDate(optional) | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) \| string | - |
| location(optional) | `string` | - |
| notes(optional) | `string` | - |
| recurrenceRule(optional) | [RecurrenceRule](./calendar.md#recurrencerule) | - |
| startDate(optional) | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) \| string | - |
| title(optional) | `string` | - |
| url(optional) | `string` | 支持的平台：iOS。 |

### `Alarm`

支持的平台：Android、iOS。

一种让操作系统自动就某个日历项目提醒用户的方式。

| Property | Type | Description |
| --- | --- | --- |
| absoluteDate(optional) | `string` | 支持的平台：iOS。表示闹钟应触发的绝对时间的 Date 对象或字符串。如果与 `relativeOffset` 或 `structuredLocation` 一同指定，会覆盖它们。 |
| method(optional) | [AlarmMethod](./calendar.md#alarmmethod) | 支持的平台：Android。该闹钟应使用的向用户发出提醒的方式。在 iOS 上始终是通知。 |
| relativeOffset(optional) | `number` | 闹钟距日历项目 `startDate` 的分钟数。使用负值可让闹钟在 `startDate` 之前触发。 |
| structuredLocation(optional) | [AlarmLocation](./calendar.md#alarmlocation) | - |

### `AlarmLocation`

支持的平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| coords(optional) | `{ latitude: number, longitude: number }` | - |
| proximity(optional) | `string` | - |
| radius(optional) | `number` | - |
| title(optional) | `string` | 支持的平台：iOS。 |

### `CalendarDialogParams`

支持的平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| id | `string` | 要在日历 UI 中呈现的事件的 ID。 |
| instanceStartDate(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 支持的平台：iOS。如果要查找重复事件的单个实例，表示所需实例开始时间的 Date 对象。如果未提供该项且 **id** 表示的是重复事件，默认会返回该事件的第一个实例。 |

### `DaysOfTheWeek`

支持的平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| dayOfTheWeek | [DayOfTheWeek](./calendar.md#dayoftheweek) | 星期日到星期六 —— `DayOfTheWeek` 枚举。 |
| weekNumber(optional) | `number` | `-53` 到 `53`（`0` 会忽略该字段，负值表示从范围末尾开始计数的值）。 |

### `DialogEventResult`

支持的平台：Android、iOS。

为创建或编辑事件而呈现日历对话框的结果。

| Property | Type | Description |
| --- | --- | --- |
| action | [Extract](https://www.typescriptlang.org/docs/handbook/utility-types.html#extracttype-union)<[CalendarDialogResultActions](./calendar.md#calendardialogresultactions), 'done' \| 'saved' \| 'canceled' \| 'deleted'\> | 用户对对话框的响应方式。在 Android 上始终是 `done`（Android 没有提供足够信息来判断用户的操作 —— 用户可能取消了对话框，也可能保存或删除了事件）。在 iOS 上可以是 `saved`、`canceled` 或 `deleted`。 |
| id | `string \| null` | 所创建或编辑的事件的 ID。在 Android 上始终是 `null`。在 iOS 上，当已授予权限且用户确认创建或编辑事件时是字符串，否则是 `null`。 |

### `ModifiableCalendarProperties`

支持的平台：Android、iOS。

类型：[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[ExpoCalendar](./calendar.md#expocalendar), 'color' | 'title'\>

### `ModifiableEventProperties`

支持的平台：Android、iOS。

类型：[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[ExpoCalendarEvent](./calendar.md#expocalendarevent), 'title' | 'location' | 'timeZone' | 'url' | 'notes' | 'alarms' | 'recurrenceRule' | 'availability' | 'startDate' | 'endDate' | 'allDay'\>

### `ModifiableReminderProperties`

支持的平台：Android、iOS。

类型：[Pick](https://www.typescriptlang.org/docs/handbook/utility-types.html#picktype-keys)<[ExpoCalendarReminder](./calendar.md#expocalendarreminder), 'title' | 'location' | 'timeZone' | 'url' | 'notes' | 'alarms' | 'recurrenceRule' | 'startDate' | 'dueDate' | 'completed' | 'completionDate'\>

### `OpenEventDialogResult`

支持的平台：Android、iOS。

为打开（查看）事件而呈现日历对话框的结果。

| Property | Type | Description |
| --- | --- | --- |
| action | [Extract](https://www.typescriptlang.org/docs/handbook/utility-types.html#extracttype-union)<[CalendarDialogResultActions](./calendar.md#calendardialogresultactions), 'done' \| 'canceled' \| 'deleted' \| 'responded'\> | 指示用户对对话框的响应方式。在 Android 上，`action` 始终是 `done`。在 iOS 上可以是 `done`、`canceled`、`deleted` 或 `responded`。 |

### `OpenEventPresentationOptions`

支持的平台：Android、iOS。

类型：[PresentationOptions](./calendar.md#presentationoptions) 扩展自：

| Property | Type | Description |
| --- | --- | --- |
| allowsCalendarPreview(optional) | `boolean` | 支持的平台：iOS。决定事件是否可以在日历的按日视图预览中显示。该属性仅适用于邀请。默认值：`false` |
| allowsEditing(optional) | `boolean` | 支持的平台：iOS。是否允许用户编辑所预览的事件。该属性仅适用于用户自己创建的日历中的事件。注意，如果用户编辑了该事件，返回的 action 是用户最后一次执行的操作。例如，用户预览事件、确认一些修改，最后关闭对话框时，事件已被编辑，但返回的是 `canceled`。默认值：`false` |

### `PermissionExpiration`

支持的平台：Android、iOS。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值：`'never'` | `number`

### `PermissionHookOptions`

支持的平台：Android、iOS。

字面量类型：`union`

可接受的值：`PermissionHookBehavior` | `Options`

### `PermissionResponse`

支持的平台：Android、iOS。

通过权限获取和请求函数得到的对象。

| Property | Type | Description |
| --- | --- | --- |
| canAskAgain | `boolean` | 指示是否还能再次向用户请求该特定权限。如果不能，应引导用户前往“设置”应用来启用或禁用该权限。 |
| expires | `PermissionExpiration` | 决定权限过期的时间。 |
| granted | `boolean` | 一个表示权限是否已授予的便捷布尔值。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 决定权限的状态。 |

### `PresentationOptions`

支持的平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| startNewActivityTask(optional) | `boolean` | 支持的平台：Android。是否以新的 [task](https://developer.android.com/reference/android/content/Intent#FLAG_ACTIVITY_NEW_TASK) 启动该 Activity。如果为 `true`，打开日历 Activity 后 Promise 会立即以 `'done'` action 解析。默认值：`true` |

### `RecurrenceRule`

支持的平台：Android、iOS。

事件或提醒事项的重复规则，可让同一个日历项目重复出现多次。该类型基于 [iOS 的接口](https://developer.apple.com/documentation/eventkit/ekrecurrencerule/1507320-initwithrecurrence)，而后者又基于 [iCal RFC](https://tools.ietf.org/html/rfc5545#section-3.8.5.3)，因此你可以参考这两者来进一步了解这个可能比较复杂的接口。

并不是所有组合都有意义。例如当 frequency 为 `DAILY` 时，设置 `daysOfTheMonth` 就没有意义。

| Property | Type | Description |
| --- | --- | --- |
| daysOfTheMonth(optional) | `number[]` | 支持的平台：iOS。该事件在每月的哪几天发生。`-31` 到 `31`（不含 `0`）。负值表示从范围末尾开始计数的值。该字段仅对 `Calendar.Frequency.Monthly` 有效。 |
| daysOfTheWeek(optional) | [DaysOfTheWeek[]](https://docs.expo.dev/versions/latest/sdk/calendar.md#daysoftheweek) | 支持的平台：iOS。该事件应在每周的哪几天重复。一个 [`DaysOfTheWeek`](./calendar.md#daysoftheweek) 对象数组。 |
| daysOfTheYear(optional) | `number[]` | 支持的平台：iOS。该事件在每年的哪几天发生。`-366` 到 `366`（不含 `0`）。负值表示从范围末尾开始计数的值。该字段仅对 `Calendar.Frequency.Yearly` 有效。 |
| endDate(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 日历项目应停止重复的日期；如果同时指定了 `occurrence`，会覆盖它。 |
| frequency | [Frequency](./calendar.md#frequency) | 日历项目应重复的频率。 |
| interval(optional) | `number` | 日历项目重复的间隔。例如 `interval: 2` 配合 `frequency: DAILY` 会得到每隔一天重复的事件。默认值：`1` |
| monthsOfTheYear(optional) | [MonthOfTheYear[]](https://docs.expo.dev/versions/latest/sdk/calendar.md#monthoftheyear) | 支持的平台：iOS。该事件在每年的哪几个月发生。该字段仅对 `Calendar.Frequency.Yearly` 有效。 |
| occurrence(optional) | `number` | 日历项目在停止前应重复的次数。 |
| setPositions(optional) | `number[]` | 支持的平台：iOS。一个数字数组，用于筛选要包含的重复项。例如对于每个星期一重复的事件，在这里传入 2 会让它每隔一个星期一重复。`-366` 到 `366`（不含 `0`）。负值表示从范围末尾开始计数的值。该字段仅对 `Calendar.Frequency.Yearly` 有效。 |
| weeksOfTheYear(optional) | `number[]` | 支持的平台：iOS。该事件在每年的第几周发生。`-53` 到 `53`（不含 `0`）。负值表示从范围末尾开始计数的值。该字段仅对 `Calendar.Frequency.Yearly` 有效。 |

### `RecurringEventOptions`

支持的平台：iOS。

用于指定重复事件中某个特定实例的选项。该类型用于各种操作重复事件的方法，例如更新或删除单个发生实例或一组将来的发生实例。

| Property | Type | Description |
| --- | --- | --- |
| futureEvents(optional) | `boolean` | 是否也应更新重复系列中将来的事件。如果为 `true`，会把所给更改应用于 `instanceStartDate` 指定的重复实例以及该系列中所有将来的事件。如果为 `false`，则只把所给更改应用于 `instanceStartDate` 指定的实例。 |
| instanceStartDate(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 如果要查找重复事件的单个实例，表示所需实例开始时间的 Date 对象。如果未提供该项且 **id** 表示的是重复事件，默认会返回该事件的第一个实例。 |

### `Source`

支持的平台：Android、iOS。

拥有某个特定日历的来源账户。Expo 应用通常不需要与 `Source` 对象交互。

| Property | Type | Description |
| --- | --- | --- |
| id(optional) | `string` | 支持的平台：iOS。在设备上代表该来源的内部 ID。 |
| isLocalAccount(optional) | `boolean` | 支持的平台：Android。该来源是否为本地手机账户。如果 `type` 为 `undefined`，则必须为 `true`。 |
| name | `string` | 拥有该日历、并用于把该日历同步到设备的账户名称。 |
| type | string \| [SourceType](./calendar.md#sourcetype) | 拥有该日历、并用于把它同步到设备的账户类型。如果 `isLocalAccount` 为假值，则必须定义该字段，且必须与设备上某个账户的 `name` 匹配，否则操作系统会删除该日历。在 iOS 上，取值为 [`SourceType`](./calendar.md#sourcetype) 之一。 |

## 枚举

### `AlarmMethod`

支持的平台：Android。

#### `ALARM`

`AlarmMethod.ALARM = "alarm"`

#### `ALERT`

`AlarmMethod.ALERT = "alert"`

#### `DEFAULT`

`AlarmMethod.DEFAULT = "default"`

#### `EMAIL`

`AlarmMethod.EMAIL = "email"`

#### `SMS`

`AlarmMethod.SMS = "sms"`

### `AttendeeRole`

支持的平台：Android、iOS。

#### `ATTENDEE`

支持的平台：Android。

`AttendeeRole.ATTENDEE = "attendee"`

#### `CHAIR`

支持的平台：iOS。

`AttendeeRole.CHAIR = "chair"`

#### `NONE`

支持的平台：Android。

`AttendeeRole.NONE = "none"`

#### `NON_PARTICIPANT`

支持的平台：iOS。

`AttendeeRole.NON_PARTICIPANT = "nonParticipant"`

#### `OPTIONAL`

支持的平台：iOS。

`AttendeeRole.OPTIONAL = "optional"`

#### `ORGANIZER`

支持的平台：Android。

`AttendeeRole.ORGANIZER = "organizer"`

#### `PERFORMER`

支持的平台：Android。

`AttendeeRole.PERFORMER = "performer"`

#### `REQUIRED`

支持的平台：iOS。

`AttendeeRole.REQUIRED = "required"`

#### `SPEAKER`

支持的平台：Android。

`AttendeeRole.SPEAKER = "speaker"`

#### `UNKNOWN`

支持的平台：iOS。

`AttendeeRole.UNKNOWN = "unknown"`

### `AttendeeStatus`

支持的平台：Android、iOS。

#### `ACCEPTED`

`AttendeeStatus.ACCEPTED = "accepted"`

#### `COMPLETED`

支持的平台：iOS。

`AttendeeStatus.COMPLETED = "completed"`

#### `DECLINED`

`AttendeeStatus.DECLINED = "declined"`

#### `DELEGATED`

支持的平台：iOS。

`AttendeeStatus.DELEGATED = "delegated"`

#### `IN_PROCESS`

支持的平台：iOS。

`AttendeeStatus.IN_PROCESS = "inProcess"`

#### `INVITED`

支持的平台：Android。

`AttendeeStatus.INVITED = "invited"`

#### `NONE`

支持的平台：Android。

`AttendeeStatus.NONE = "none"`

#### `PENDING`

支持的平台：iOS。

`AttendeeStatus.PENDING = "pending"`

#### `TENTATIVE`

`AttendeeStatus.TENTATIVE = "tentative"`

#### `UNKNOWN`

支持的平台：iOS。

`AttendeeStatus.UNKNOWN = "unknown"`

### `AttendeeType`

支持的平台：Android、iOS。

#### `GROUP`

支持的平台：iOS。

`AttendeeType.GROUP = "group"`

#### `NONE`

支持的平台：Android。

`AttendeeType.NONE = "none"`

#### `OPTIONAL`

支持的平台：Android。

`AttendeeType.OPTIONAL = "optional"`

#### `PERSON`

支持的平台：iOS。

`AttendeeType.PERSON = "person"`

#### `REQUIRED`

支持的平台：Android。

`AttendeeType.REQUIRED = "required"`

#### `RESOURCE`

`AttendeeType.RESOURCE = "resource"`

#### `ROOM`

支持的平台：iOS。

`AttendeeType.ROOM = "room"`

#### `UNKNOWN`

支持的平台：iOS。

`AttendeeType.UNKNOWN = "unknown"`

### `Availability`

支持的平台：Android、iOS。

#### `BUSY`

`Availability.BUSY = "busy"`

#### `FREE`

`Availability.FREE = "free"`

#### `NOT_SUPPORTED`

支持的平台：iOS。

`Availability.NOT_SUPPORTED = "notSupported"`

#### `TENTATIVE`

`Availability.TENTATIVE = "tentative"`

#### `UNAVAILABLE`

支持的平台：iOS。

`Availability.UNAVAILABLE = "unavailable"`

### `CalendarAccessLevel`

支持的平台：Android。

#### `CONTRIBUTOR`

`CalendarAccessLevel.CONTRIBUTOR = "contributor"`

#### `EDITOR`

`CalendarAccessLevel.EDITOR = "editor"`

#### `FREEBUSY`

`CalendarAccessLevel.FREEBUSY = "freebusy"`

#### `NONE`

`CalendarAccessLevel.NONE = "none"`

#### `OVERRIDE`

`CalendarAccessLevel.OVERRIDE = "override"`

#### `OWNER`

`CalendarAccessLevel.OWNER = "owner"`

#### `READ`

`CalendarAccessLevel.READ = "read"`

#### `RESPOND`

`CalendarAccessLevel.RESPOND = "respond"`

#### `ROOT`

`CalendarAccessLevel.ROOT = "root"`

### `CalendarDialogResultActions`

支持的平台：Android、iOS。

枚举，包含用户对日历 UI 对话框所有可能的响应。取决于所呈现的对话框，只有其中一部分值适用。

#### `canceled`

支持的平台：iOS。

`CalendarDialogResultActions.canceled = "canceled"`

用户取消或关闭了对话框。

#### `deleted`

支持的平台：iOS。

`CalendarDialogResultActions.deleted = "deleted"`

用户删除了该事件。

#### `done`

`CalendarDialogResultActions.done = "done"`

在 Android 上这是唯一可能的结果，因为操作系统没有提供足够信息来判断用户的操作 —— 用户可能取消了对话框，也可能修改或删除了事件。

在 iOS 上，这表示用户只是关闭了对话框。

#### `responded`

支持的平台：iOS。

`CalendarDialogResultActions.responded = "responded"`

用户对某个待处理的事件邀请做出了回应并保存。

#### `saved`

支持的平台：iOS。

`CalendarDialogResultActions.saved = "saved"`

用户保存了新事件或修改了已有的一个。

### `CalendarType`

支持的平台：iOS。

#### `BIRTHDAYS`

`CalendarType.BIRTHDAYS = "birthdays"`

#### `CALDAV`

`CalendarType.CALDAV = "caldav"`

#### `EXCHANGE`

`CalendarType.EXCHANGE = "exchange"`

#### `LOCAL`

`CalendarType.LOCAL = "local"`

#### `SUBSCRIBED`

`CalendarType.SUBSCRIBED = "subscribed"`

#### `UNKNOWN`

`CalendarType.UNKNOWN = "unknown"`

### `DayOfTheWeek`

支持的平台：iOS。

#### `Sunday`

`DayOfTheWeek.Sunday = 1`

#### `Monday`

`DayOfTheWeek.Monday = 2`

#### `Tuesday`

`DayOfTheWeek.Tuesday = 3`

#### `Wednesday`

`DayOfTheWeek.Wednesday = 4`

#### `Thursday`

`DayOfTheWeek.Thursday = 5`

#### `Friday`

`DayOfTheWeek.Friday = 6`

#### `Saturday`

`DayOfTheWeek.Saturday = 7`

### `EntityTypes`

支持的平台：iOS。

#### `EVENT`

`EntityTypes.EVENT = "event"`

#### `REMINDER`

`EntityTypes.REMINDER = "reminder"`

### `EventAccessLevel`

支持的平台：Android。

#### `CONFIDENTIAL`

`EventAccessLevel.CONFIDENTIAL = "confidential"`

#### `DEFAULT`

`EventAccessLevel.DEFAULT = "default"`

#### `PRIVATE`

`EventAccessLevel.PRIVATE = "private"`

#### `PUBLIC`

`EventAccessLevel.PUBLIC = "public"`

### `EventStatus`

支持的平台：Android、iOS。

#### `CANCELED`

`EventStatus.CANCELED = "canceled"`

#### `CONFIRMED`

`EventStatus.CONFIRMED = "confirmed"`

#### `NONE`

`EventStatus.NONE = "none"`

#### `TENTATIVE`

`EventStatus.TENTATIVE = "tentative"`

### `Frequency`

支持的平台：Android、iOS。

#### `DAILY`

`Frequency.DAILY = "daily"`

#### `MONTHLY`

`Frequency.MONTHLY = "monthly"`

#### `WEEKLY`

`Frequency.WEEKLY = "weekly"`

#### `YEARLY`

`Frequency.YEARLY = "yearly"`

### `MonthOfTheYear`

支持的平台：iOS。

#### `January`

`MonthOfTheYear.January = 1`

#### `February`

`MonthOfTheYear.February = 2`

#### `March`

`MonthOfTheYear.March = 3`

#### `April`

`MonthOfTheYear.April = 4`

#### `May`

`MonthOfTheYear.May = 5`

#### `June`

`MonthOfTheYear.June = 6`

#### `July`

`MonthOfTheYear.July = 7`

#### `August`

`MonthOfTheYear.August = 8`

#### `September`

`MonthOfTheYear.September = 9`

#### `October`

`MonthOfTheYear.October = 10`

#### `November`

`MonthOfTheYear.November = 11`

#### `December`

`MonthOfTheYear.December = 12`

### `ReminderStatus`

支持的平台：iOS。

#### `COMPLETED`

`ReminderStatus.COMPLETED = "completed"`

#### `INCOMPLETE`

`ReminderStatus.INCOMPLETE = "incomplete"`

### `SourceType`

支持的平台：iOS。

#### `BIRTHDAYS`

`SourceType.BIRTHDAYS = "birthdays"`

#### `CALDAV`

`SourceType.CALDAV = "caldav"`

#### `EXCHANGE`

`SourceType.EXCHANGE = "exchange"`

#### `LOCAL`

`SourceType.LOCAL = "local"`

#### `MOBILEME`

`SourceType.MOBILEME = "mobileme"`

#### `SUBSCRIBED`

`SourceType.SUBSCRIBED = "subscribed"`

## 权限

### Android

如果你只打算使用系统提供的日历 UI，就不需要请求任何权限。

否则，你必须在 **app.json** 的 [`expo.android.permissions`](../config/app.md#permissions) 数组中添加以下权限。

| Android permission | Description |
| --- | --- |
| `READ_CALENDAR` | 允许应用读取用户的日历数据。 |
| `WRITE_CALENDAR` | 允许应用写入用户的日历数据。 |

### iOS

如果只想添加事件而不读取已有的日历数据，请在 [config plugin](./calendar.md#configuration-in-app-config) 中启用 `writeOnlyAccess` 选项，并通过向 [`requestCalendarPermissions`](./calendar.md#calendarrequestcalendarpermissionswriteonly) 传入 `true` 来请求只写访问权限。这对 [`ExpoCalendar.createEvent`](./calendar.md#createeventdetails) 之类的方法已经足够。读取日历数据的方法，例如 [`getCalendars`](./calendar.md#calendargetcalendarsentitytype)、[`listEvents`](./calendar.md#calendarlisteventscalendars-startdate-enddate) 或 [`presentPicker`](./calendar.md#calendarpresentpicker)，需要完整的日历访问权限。

该库使用以下用途说明键：

| Info.plist key | Description |
| --- | --- |
| `NSCalendarsUsageDescription` | 向用户说明应用为什么请求访问其日历数据的提示文案。 |
| `NSCalendarsFullAccessUsageDescription` | 向用户说明应用为什么请求完全访问其日历数据的提示文案。 |
| `NSCalendarsWriteOnlyAccessUsageDescription` | 向用户说明应用为什么请求只写访问其日历数据的提示文案。 |
| `NSRemindersUsageDescription` | 向用户说明应用为什么请求访问其提醒事项的提示文案。 |
