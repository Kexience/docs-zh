---
source_url: https://docs.expo.dev/versions/latest/sdk/calendar-legacy
source_hash: sha256:430d3bf942367719a87e010576cddf94499fa8ee9043b553a3f74350e8fa7915
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Calendar (legacy)

一个提供与设备系统日历、事件、提醒事项及相关记录交互的 API 的库。

Android、iOS，包含在 Expo Go 中

推荐版本：~58.0.8

> Calendar API 的 `legacy` 版本包含在 `expo-calendar` 库中。它可以与从根导出的基于类的 `expo-calendar` API 同时使用。要使用 legacy API，请从 `expo-calendar/legacy` 导入它。

`expo-calendar` 提供与设备系统日历、事件、提醒事项及相关记录交互的 API。

此外，它还提供启动[系统自带日历 UI](./calendar-legacy.md#launching-system-provided-calendar-dialogs) 的方法，让用户可以查看或编辑事件。在 Android 上，这些方法通过 Intent 启动系统日历应用。在 iOS 上，它们会以模态形式呈现 [`EKEventViewController`](https://developer.apple.com/documentation/eventkitui/ekeventviewcontroller) 或 [`EKEventEditViewController`](https://developer.apple.com/documentation/eventkitui/ekeventeditviewcontroller)。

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
| `calendarPermission` | `"Allow $(PRODUCT_NAME) to access your calendar"` | 仅适用于：iOS。用于设置 [`NSCalendarsUsageDescription`](./calendar-legacy.md#ios) 权限提示文案的字符串。 |
| `remindersPermission` | `"Allow $(PRODUCT_NAME) to access your reminders"` | 仅适用于：iOS。用于设置 [`NSRemindersUsageDescription`](./calendar-legacy.md#ios) 权限提示文案的字符串。 |

#### 你是否在现有 React Native 应用中使用该库？

如果你没有使用 Continuous Native Generation（[CNG](../../../workflow/continuous-native-generation.md)）（也就是在手动使用原生 **android** 和 **ios** 工程），那就需要在原生工程中配置以下权限：

-   对于 Android，把 `android.permission.READ_CALENDAR` 和 `android.permission.WRITE_CALENDAR` 权限添加到项目的 **android/app/src/main/AndroidManifest.xml**：
    
    ```xml
    <uses-permission android:name="android.permission.READ_CALENDAR" />
    <uses-permission android:name="android.permission.WRITE_CALENDAR" />
    ```
    
-   对于 iOS，把 `NSCalendarsUsageDescription` 和 `NSRemindersUsageDescription` 添加到项目的 **ios/[app]/Info.plist**：
    
    ```xml
    <key>NSCalendarsUsageDescription</key>
    <string>Allow $(PRODUCT_NAME) to access your calendar</string>
    <key>NSRemindersUsageDescription</key>
    <string>Allow $(PRODUCT_NAME) to access your reminders</string>
    ```
    

## 用法

```jsx Basic Calendar usage
import { useEffect } from 'react';
import { StyleSheet, View, Text, Button, Platform } from 'react-native';
import * as Calendar from 'expo-calendar/legacy';

export default function App() {
  useEffect(() => {
    (async () => {
      const { status } = await Calendar.requestCalendarPermissionsAsync();
      if (status === 'granted') {
        const calendars = await Calendar.getCalendarsAsync(Calendar.EntityTypes.EVENT);
        console.log('Here are all your calendars:');
        console.log({ calendars });
      }
    })();
  }, []);

  return (
    <View style={styles.container}>
      <Text>Calendar Module Example</Text>
      <Button title="Create a new calendar" onPress={createCalendar} />
    </View>
  );
}

async function getDefaultCalendarSource() {
  const defaultCalendar = await Calendar.getDefaultCalendarAsync();
  return defaultCalendar.source;
}

async function createCalendar() {
  const defaultCalendarSource =
    Platform.OS === 'ios'
      ? await getDefaultCalendarSource()
      : { isLocalAccount: true, name: 'Expo Calendar' };
  const newCalendarID = await Calendar.createCalendarAsync({
    title: 'Expo Calendar',
    color: 'blue',
    entityType: Calendar.EntityTypes.EVENT,
    sourceId: defaultCalendarSource.id,
    source: defaultCalendarSource,
    name: 'internalCalendarName',
    ownerAccount: 'personal',
    accessLevel: Calendar.CalendarAccessLevel.OWNER,
  });
  console.log(`Your new calendar ID is: ${newCalendarID}`);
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
import * as Calendar from 'expo-calendar/legacy';
```

## 启动系统自带的日历对话框

### `createEventInCalendarAsync(eventData, presentationOptions)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `eventData`(optional) | [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Event](./calendar-legacy.md#event)\>, 'id'\> | 要创建的事件的详细信息映射。默认：`{}` |
| `presentationOptions`(optional) | [PresentationOptions](./calendar-legacy.md#presentationoptions) | 影响日历 UI 呈现方式的配置。 |

  

启动由操作系统提供的日历 UI 来创建新事件。

返回：`Promise<DialogEventResult>`

一个 Promise，resolve 后给出对话框结果的相关信息。

### `editEventInCalendarAsync(params, presentationOptions)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `params` | [CalendarDialogParams](./calendar-legacy.md#calendardialogparams) |
| `presentationOptions`(optional) | [PresentationOptions](./calendar-legacy.md#presentationoptions) |

  

启动由操作系统提供的日历 UI 来编辑或删除事件。在 Android 上，这与 `openEventInCalendarAsync` 相同。

返回：`Promise<DialogEventResult>`

一个 Promise，resolve 后给出对话框结果的相关信息。

### `openEventInCalendar(id)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | `string` | 要打开的事件的 ID。 |

  

发送一个 intent，在系统日历应用中打开指定的事件。

返回：`void`

### `openEventInCalendarAsync(params, presentationOptions)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `params` | [CalendarDialogParams](./calendar-legacy.md#calendardialogparams) |
| `presentationOptions`(optional) | [OpenEventPresentationOptions](./calendar-legacy.md#openeventpresentationoptions) |

  

启动由操作系统提供的日历 UI 来预览事件。

返回：`Promise<OpenEventDialogResult>`

一个 Promise，resolve 后给出对话框结果的相关信息。

## Hooks

### `useCalendarPermissions(options)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<object>` |

  

检查或请求访问日历的权限。它会同时使用 `getCalendarPermissionsAsync` 和 `requestCalendarPermissionsAsync` 来处理权限。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```ts
const [status, requestPermission] = Calendar.useCalendarPermissions();
```

### `useRemindersPermissions(options)`

支持的平台：Android、iOS。

| Parameter | Type |
| --- | --- |
| `options`(optional) | `PermissionHookOptions<object>` |

  

检查或请求访问提醒事项的权限。它会同时使用 `getRemindersPermissionsAsync` 和 `requestRemindersPermissionsAsync` 来处理权限。

返回：`[PermissionResponse | null, RequestPermissionMethod<PermissionResponse>, GetPermissionMethod<PermissionResponse>]`

示例

```ts
const [status, requestPermission] = Calendar.useRemindersPermissions();
```

## 方法

### `Calendar (legacy).createAttendeeAsync(eventId, details)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `eventId` | `string` | 要将此参会者添加到的活动 ID。 |
| `details`(optional) | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Attendee](./calendar-legacy.md#attendee)\> | 要创建的参会者的详细信息映射。默认：`{}` |

  

创建一个新的参会者记录，并将其添加到指定的事件中。注意，如果 `eventId` 指定的是重复事件，则该参会者会被添加到该事件的每一个实例。

返回：`Promise<string>`

表示新建参会者记录 ID 的字符串。

### `Calendar (legacy).createCalendarAsync(details)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `details`(optional) | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<Calendar\> | 要创建的日历的详细信息映射。默认：`{}` |

  

在设备上创建一个新日历，之后可以向其中添加事件，并在系统日历应用中显示。

返回：`Promise<string>`

表示新建日历 ID 的字符串。

### `Calendar (legacy).createEventAsync(calendarId, eventData)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `calendarId` | `string` | 要在其中创建此事件的日历 ID。 |
| `eventData`(optional) | [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Event](./calendar-legacy.md#event)\>, 'id' \| 'organizer'\> | 要创建的事件的详细信息映射。默认：`{}` |

  

在指定的日历上创建一个新事件。

返回：`Promise<string>`

一个 Promise，fulfil 后得到一个表示新建事件 ID 的字符串。

### `Calendar (legacy).createReminderAsync(calendarId, reminder)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `calendarId` | `string \| null` | 要在其中创建此提醒事项的日历 ID（或 `null`，表示将日历添加到系统指定的提醒事项默认日历）。 |
| `reminder`(optional) | [Reminder](./calendar-legacy.md#reminder) | 要创建的提醒事项的详细信息映射。默认：`{}` |

  

在指定的日历上创建一个新提醒事项。

返回：`Promise<string>`

一个 Promise，fulfil 后得到一个表示新建提醒事项 ID 的字符串。

### `Calendar (legacy).deleteAttendeeAsync(id)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | `string` | 要删除的参会者的 ID。 |

  

从设备上删除一个已有的参会者记录。**请谨慎使用。**

返回：`Promise<void>`

### `Calendar (legacy).deleteCalendarAsync(id)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | `string` | 要删除的日历的 ID。 |

  

从设备上删除一个已有的日历及其所有关联的事件、提醒事项和参会者。**请谨慎使用。**

返回：`Promise<void>`

### `Calendar (legacy).deleteEventAsync(id, recurringEventOptions)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | `string` | 要删除的事件的 ID。 |
| `recurringEventOptions`(optional) | [RecurringEventOptions](./calendar-legacy.md#recurringeventoptions) | 重复事件的选项映射。默认：`{}` |

  

从设备上删除一个已有的事件。请谨慎使用。

返回：`Promise<void>`

### `Calendar (legacy).deleteReminderAsync(id)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | `string` | 要删除的提醒事项的 ID。 |

  

从设备上删除一个已有的提醒事项。**请谨慎使用。**

返回：`Promise<void>`

### `Calendar (legacy).getAttendeesForEventAsync(id, recurringEventOptions)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | `string` | 要获取其参会者的事件 ID。 |
| `recurringEventOptions`(optional) | [RecurringEventOptions](./calendar-legacy.md#recurringeventoptions) | 重复事件的选项映射。默认：`{}` |

  

获取给定事件（或重复事件的某个实例）的所有参会者。

返回：`Promise<Attendee[]>`

一个 Promise，fulfil 后得到与指定事件关联的 [`Attendee`](./calendar-legacy.md#attendee) 数组。

### `Calendar (legacy).getCalendarPermissionsAsync()`

支持的平台：Android、iOS。

检查用户访问其日历的权限。

返回：`Promise<PermissionResponse>`

一个 resolve 为 [`PermissionResponse`](./calendar-legacy.md#permissionresponse) 类型对象的 Promise。

### `Calendar (legacy).getCalendarsAsync(entityType)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `entityType`(optional) | `string` | **仅 iOS。** 不是必填项，但如果指定了，会把返回的日历筛选为特定实体类型。可能的值为 `Calendar.EntityTypes.EVENT`（用于日历应用中显示的日历）和 `Calendar.EntityTypes.REMINDER`（用于提醒事项应用）。注意：如果不指定，你将需要 CALENDAR 和 REMINDERS 两个权限。 |

  

获取一个日历对象数组，其中包含设备上各个日历的详细信息。

返回：`Promise<Calendar[]>`

与所提供的实体类型（如果提供）匹配的[日历对象](./calendar-legacy.md#calendar)数组。

### `Calendar (legacy).getDefaultCalendarAsync()`

支持的平台：iOS。

获取默认日历对象的一个实例。

返回：`Promise<Calendar>`

一个 resolve 为用户默认日历 [Calendar](./calendar-legacy.md#calendar) 对象的 Promise。

### `Calendar (legacy).getEventAsync(id, recurringEventOptions)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | `string` | 要返回的事件的 ID。 |
| `recurringEventOptions`(optional) | [RecurringEventOptions](./calendar-legacy.md#recurringeventoptions) | 重复事件的选项映射。默认：`{}` |

  

返回按 ID 选取的特定事件。如果需要重复事件的某个特定实例，还必须提供该实例的开始日期，因为重复事件的实例在 iOS 和 Android 上都没有各自唯一且稳定的 ID。

返回：`Promise<Event>`

一个 Promise，fulfil 后得到与所提供条件匹配的 [`Event`](./calendar-legacy.md#event) 对象（如果存在）。

### `Calendar (legacy).getEventsAsync(calendarIds, startDate, endDate)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `calendarIds` | `string[]` | 要在其中搜索事件的日历 ID 数组。 |
| `startDate` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 搜索事件的时间段起点。 |
| `endDate` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 搜索事件的时间段终点。 |

  

返回给定日历集合在指定时间段内的所有事件。筛选行为在各平台上略有差异——在 iOS 上，只要与 `[startDate, endDate]` 区间有任何重叠的事件都会被返回；而在 Android 上，只有开始时间不早于 `startDate` 且结束时间不晚于 `endDate` 的事件才会被返回。

返回：`Promise<Event[]>`

一个 Promise，fulfil 后得到与搜索条件匹配的 [`Event`](./calendar-legacy.md#event) 对象数组。

### `Calendar (legacy).getReminderAsync(id)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | `string` | 要返回的提醒事项的 ID。 |

  

返回按 ID 选取的特定提醒事项。

返回：`Promise<Reminder>`

一个 Promise，fulfil 后得到与所提供 ID 匹配的 [`Reminder`](./calendar-legacy.md#reminder)（如果存在）。

### `Calendar (legacy).getRemindersAsync(calendarIds, status, startDate, endDate)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `calendarIds` | `(string \| null)[]` | 要在其中搜索提醒事项的日历 ID 数组。 |
| `status` | [ReminderStatus](./calendar-legacy.md#reminderstatus) \| null | `Calendar.ReminderStatus.COMPLETED` 或 `Calendar.ReminderStatus.INCOMPLETE` 之一。 |
| `startDate` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) \| null | 搜索提醒事项的时间段起点。如果定义了 `status`，则此参数必填。 |
| `endDate` | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) \| null | 搜索提醒事项的时间段终点。如果定义了 `status`，则此参数必填。 |

  

返回与所提供条件匹配的提醒事项列表。如果定义了 `startDate` 和 `endDate`，则返回所有与 [startDate, endDate] 区间有重叠的提醒事项——即所有在 `startDate` 之后结束、或在 `endDate` 之前开始的提醒事项。

返回：`Promise<Reminder[]>`

一个 Promise，fulfil 后得到与搜索条件匹配的 [`Reminder`](./calendar-legacy.md#reminder) 对象数组。

### `Calendar (legacy).getRemindersPermissionsAsync()`

支持的平台：iOS。

检查用户访问其提醒事项的权限。

返回：`Promise<PermissionResponse>`

一个 resolve 为 [`PermissionResponse`](./calendar-legacy.md#permissionresponse) 类型对象的 Promise。

### `Calendar (legacy).getSourceAsync(id)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | `string` | 要返回的源的 ID。 |

  

返回按 ID 选取的特定源。

返回：`Promise<Source>`

一个 Promise，fulfil 后得到与所提供 ID 匹配的 [`Source`](./calendar-legacy.md#source) 对象（如果存在）。

### `Calendar (legacy).getSourcesAsync()`

支持的平台：iOS。

返回：`Promise<Source[]>`

一个 Promise，fulfil 后得到设备上所有日历源的 [`Source`](./calendar-legacy.md#source) 对象数组。

### `Calendar (legacy).isAvailableAsync()`

支持的平台：Android、iOS。

返回 Calendar API 在当前设备上是否启用。这不会检查应用权限。

返回：`Promise<boolean>`

异步的 `boolean`，表示 Calendar API 在当前设备上是否可用。目前，它仅在 iOS 和 Android 上 resolve 为 `true`。

### `Calendar (legacy).requestCalendarPermissionsAsync()`

支持的平台：Android、iOS。

请求用户授予访问其日历的权限。

返回：`Promise<PermissionResponse>`

一个 resolve 为 [`PermissionResponse`](./calendar-legacy.md#permissionresponse) 类型对象的 Promise。

### `Calendar (legacy).requestPermissionsAsync()`

支持的平台：Android、iOS。

返回：`Promise<PermissionResponse>`

### `Calendar (legacy).requestRemindersPermissionsAsync()`

支持的平台：iOS。

请求用户授予访问其提醒事项的权限。

返回：`Promise<PermissionResponse>`

一个 resolve 为 [`PermissionResponse`](./calendar-legacy.md#permissionresponse) 类型对象的 Promise。

### `Calendar (legacy).updateAttendeeAsync(id, details)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | `string` | 要更新的参会者记录的 ID。 |
| `details`(optional) | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Attendee](./calendar-legacy.md#attendee)\> | 要更新的属性映射。默认：`{}` |

  

更新一个已有的参会者记录。要移除某个属性，请在 `details` 中把它显式设置为 `null`。

返回：`Promise<string>`

### `Calendar (legacy).updateCalendarAsync(id, details)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | `string` | 要更新的日历的 ID。 |
| `details`(optional) | [Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<Calendar\> | 要更新的属性映射。默认：`{}` |

  

更新设备上已有日历的所提供详细信息。要移除某个属性，请在 `details` 中把它显式设置为 `null`。

返回：`Promise<string>`

### `Calendar (legacy).updateEventAsync(id, details, recurringEventOptions)`

支持的平台：Android、iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | `string` | 要更新的事件的 ID。 |
| `details`(optional) | [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[Event](./calendar-legacy.md#event)\>, 'id'\> | 要更新的属性映射。默认：`{}` |
| `recurringEventOptions`(optional) | [RecurringEventOptions](./calendar-legacy.md#recurringeventoptions) | 重复事件的选项映射。默认：`{}` |

  

更新设备上已有日历的所提供详细信息。要移除某个属性，请在 `details` 中把它显式设置为 `null`。

返回：`Promise<string>`

### `Calendar (legacy).updateReminderAsync(id, details)`

支持的平台：iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | `string` | 要更新的提醒事项的 ID。 |
| `details`(optional) | [Reminder](./calendar-legacy.md#reminder) | 要更新的属性映射。默认：`{}` |

  

更新设备上已有提醒事项的所提供详细信息。要移除某个属性，请在 `details` 中把它显式设置为 `null`。

返回：`Promise<string>`

## 类型

### `Alarm`

支持的平台：Android、iOS。

一种让操作系统自动提醒用户某个日历项的方法。

| Property | Type | Description |
| --- | --- | --- |
| absoluteDate(optional) | `string` | 支持平台：iOS。表示闹钟应触发的绝对时间的 Date 对象或字符串。如果与 `relativeOffset` 或 `structuredLocation` 一起指定，则会覆盖它们。 |
| method(optional) | [AlarmMethod](./calendar-legacy.md#alarmmethod) | 支持平台：Android。该闹钟提醒用户所使用的方式。在 iOS 上这始终是通知。 |
| relativeOffset(optional) | `number` | 从日历项的 `startDate` 起算，闹钟应触发的分钟数。使用负值可让闹钟在 `startDate` 之前触发。 |
| structuredLocation(optional) | [AlarmLocation](./calendar-legacy.md#alarmlocation) | - |

### `AlarmLocation`

支持的平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| coords(optional) | `{ latitude: number, longitude: number }` | - |
| proximity(optional) | `string` | - |
| radius(optional) | `number` | - |
| title(optional) | `string` | 支持平台：iOS。 |

### `Attendee`

支持的平台：Android、iOS。

通过受邀或承担某种其他角色而与事件相关联的人或实体。

| Property | Type | Description |
| --- | --- | --- |
| email(optional) | `string` | 支持平台：Android。参会者的电子邮件地址。 |
| id(optional) | `string` | 支持平台：Android。在设备上代表该参会者的内部 ID。 |
| isCurrentUser(optional) | `boolean` | 支持平台：iOS。指示该参会者是否为当前操作系统用户。 |
| name | `string` | 参会者的显示名称。 |
| role | [AttendeeRole](./calendar-legacy.md#attendeerole) | 参会者在事件中的角色。 |
| status | [AttendeeStatus](./calendar-legacy.md#attendeestatus) | 参会者相对于该事件的状态。 |
| type | [AttendeeType](./calendar-legacy.md#attendeetype) | 参会者的类型。 |
| url(optional) | `string` | 支持平台：iOS。参会者的 URL。 |

### `Calendar`

支持的平台：Android、iOS。

一个日历记录，事件（在 iOS 上还包括提醒事项）可以存储于其中。此处的设置应用于整个日历，以及其事件在系统日历应用中的显示方式。

| Property | Type | Description |
| --- | --- | --- |
| accessLevel(optional) | [CalendarAccessLevel](./calendar-legacy.md#calendaraccesslevel) | 支持平台：Android。用户对该日历的访问级别。 |
| allowedAttendeeTypes(optional) | [AttendeeType[]](https://docs.expo.dev/versions/latest/sdk/calendar-legacy.md#attendeetype) | 支持平台：Android。该日历支持的参会者类型。 |
| allowedAvailabilities | [Availability[]](https://docs.expo.dev/versions/latest/sdk/calendar-legacy.md#availability) | 该日历支持的可用性类型。 |
| allowedReminders(optional) | [AlarmMethod[]](https://docs.expo.dev/versions/latest/sdk/calendar-legacy.md#alarmmethod) | 支持平台：Android。该日历支持的闹钟方式。 |
| allowsModifications | `boolean` | 布尔值，决定该日历是否可被修改。 |
| color | `string` | 用于显示该日历事件的颜色。 |
| entityType(optional) | [EntityTypes](./calendar-legacy.md#entitytypes) | 支持平台：iOS。该日历用于系统“日历”应用还是“提醒事项”应用。 |
| id | `string` | 在设备上代表该日历的内部 ID。 |
| isPrimary(optional) | `boolean` | 支持平台：Android。布尔值，指示该日历是否为设备的主日历。 |
| isSynced(optional) | `boolean` | 支持平台：Android。指示该日历是否已同步、其事件是否存储在设备上。如果该值未设为 `true`，可能出现意外行为。 |
| isVisible(optional) | `boolean` | 支持平台：Android。指示系统是否在该日历上显示事件。 |
| name(optional) | `string \| null` | 支持平台：Android。日历的内部系统名称。 |
| ownerAccount(optional) | `string` | 支持平台：Android。拥有该日历的账户名称。 |
| source | [Source](./calendar-legacy.md#source) | 表示该日历所用源的对象。 |
| sourceId(optional) | `string` | 支持平台：iOS。该日历所用源的 ID。可能与任何其他本地存储日历的源相同。 |
| timeZone(optional) | `string` | 支持平台：Android。该日历的时区。 |
| title | `string` | 日历的可见名称。 |
| type(optional) | [CalendarType](./calendar-legacy.md#calendartype) | 支持平台：iOS。该对象表示的日历类型。 |

### `CalendarDialogParams`

支持的平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| id | `string` | 要在日历 UI 中呈现的事件的 ID。 |
| instanceStartDate(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 支持平台：iOS。如果要找重复事件的某个单一实例，该 Date 对象表示所需实例的开始时间。如果未提供此项，且 **id** 表示的是重复事件，则默认返回该事件的第一个实例。 |

### `DaysOfTheWeek`

支持的平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| dayOfTheWeek | [DayOfTheWeek](./calendar-legacy.md#dayoftheweek) | 周日到周六——`DayOfTheWeek` 枚举。 |
| weekNumber(optional) | `number` | `-53` 到 `53`（`0` 忽略此字段，负值表示从范围末尾起算）。 |

### `DialogEventResult`

支持的平台：Android、iOS。

呈现用于创建或编辑事件的日历对话框的结果。

| Property | Type | Description |
| --- | --- | --- |
| action | [Extract](https://www.typescriptlang.org/docs/handbook/utility-types.html#extracttype-union)<[CalendarDialogResultActions](./calendar-legacy.md#calendardialogresultactions), 'done' \| 'saved' \| 'canceled' \| 'deleted'\> | 用户对对话框的响应方式。在 Android 上这始终是 `done`（Android 不提供足够信息来判断用户的操作——用户可能取消了对话框、保存或删除了事件）。在 iOS 上可以是 `saved`、`canceled` 或 `deleted`。 |
| id | `string \| null` | 被创建或编辑的事件的 ID。在 Android 上这始终是 `null`。在 iOS 上，当权限已授予且用户确认创建或编辑事件时，它是字符串。否则为 `null`。 |

### `Event`

支持的平台：Android、iOS。

一个事件记录，或重复事件的单个实例。在 iOS 上用于日历应用。

| Property | Type | Description |
| --- | --- | --- |
| accessLevel(optional) | [EventAccessLevel](./calendar-legacy.md#eventaccesslevel) | 支持平台：Android。用户对该事件的访问级别。 |
| alarms | [Alarm[]](https://docs.expo.dev/versions/latest/sdk/calendar-legacy.md#alarm) | 控制自动提醒用户的 Alarm 对象数组。 |
| allDay | `boolean` | 该事件是否在日历中显示为全天事件 |
| availability | [Availability](./calendar-legacy.md#availability) | 该事件的可用性设置。 |
| calendarId | `string` | 包含该事件的日历的 ID。 |
| creationDate(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 支持平台：iOS。事件记录的创建日期。 |
| endDate | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 表示事件结束时间的 Date 对象或字符串。 |
| endTimeZone(optional) | `string` | 支持平台：Android。事件结束时间的时区。 |
| guestsCanInviteOthers(optional) | `boolean` | 支持平台：Android。受邀宾客是否可以邀请其他宾客。 |
| guestsCanModify(optional) | `boolean` | 支持平台：Android。受邀宾客是否可以修改事件的详细信息。 |
| guestsCanSeeGuests(optional) | `boolean` | 支持平台：Android。受邀宾客是否可以看到其他宾客。 |
| id | `string` | 在设备上代表该事件的内部 ID。 |
| instanceId(optional) | `string` | 支持平台：Android。对于重复事件的实例，表示该实例的易变 ID。不保证始终指向同一个实例。 |
| isDetached(optional) | `boolean` | 支持平台：iOS。布尔值，指示该事件是否为重复事件的分离（已修改）实例。 |
| lastModifiedDate(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 支持平台：iOS。事件记录最后被修改的日期。 |
| location | `string \| null` | 事件的地点字段。 |
| notes | `string` | 随事件保存的描述或备注。 |
| organizer(optional) | [Organizer](./calendar-legacy.md#organizer) | 支持平台：iOS。事件的组织者。该属性仅在由服务（即 Google Calendar 或 iCloud）管理的日历所关联的事件上可用。组织者是只读的，无法设置。 |
| organizerEmail(optional) | `string` | 支持平台：Android。事件组织者的电子邮件地址。 |
| originalId(optional) | `string` | 支持平台：Android。对于重复事件的分离（已修改）实例，表示原始重复事件的 ID。 |
| originalStartDate(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 支持平台：iOS。对于重复事件，表示该事件第一个（原始）实例的开始日期。 |
| recurrenceRule | [RecurrenceRule](./calendar-legacy.md#recurrencerule) \| null | 表示重复或周期性事件的规则的对象。一次性事件设为 `null`。 |
| startDate | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 表示事件开始时间的 Date 对象或字符串。 |
| status | [EventStatus](./calendar-legacy.md#eventstatus) | 事件的状态。 |
| timeZone | `string` | 事件所在时区。 |
| title | `string` | 事件的可见名称。 |
| url(optional) | `string` | 支持平台：iOS。事件的 URL。 |

### `OpenEventDialogResult`

支持的平台：Android、iOS。

呈现用于打开（查看）事件的日历对话框的结果。

| Property | Type | Description |
| --- | --- | --- |
| action | [Extract](https://www.typescriptlang.org/docs/handbook/utility-types.html#extracttype-union)<[CalendarDialogResultActions](./calendar-legacy.md#calendardialogresultactions), 'done' \| 'canceled' \| 'deleted' \| 'responded'\> | 指示用户对对话框的响应方式。在 Android 上 `action` 始终是 `done`。在 iOS 上可以是 `done`、`canceled`、`deleted` 或 `responded`。 |

### `OpenEventPresentationOptions`

支持的平台：Android、iOS。

类型：[PresentationOptions](./calendar-legacy.md#presentationoptions) 扩展：

| Property | Type | Description |
| --- | --- | --- |
| allowsCalendarPreview(optional) | `boolean` | 支持平台：iOS。决定事件是否可以在日历日视图预览中显示。该属性仅适用于邀请。默认：`false` |
| allowsEditing(optional) | `boolean` | 支持平台：iOS。是否允许用户编辑所预览的事件。该属性仅适用于用户创建的日历中的事件。注意，如果用户编辑了事件，返回的 action 是用户最后执行的那个动作。例如，当用户预览事件、确认了一些修改并最终关闭对话框时，事件已被编辑，但返回的是 `canceled`。默认：`false` |

### `Organizer`

支持的平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| isCurrentUser | `boolean` | - |
| name(optional) | `string` | - |
| role | `string` | - |
| status | `string` | - |
| type | `string` | - |
| url(optional) | `string` | - |

### `PermissionExpiration`

支持的平台：Android、iOS。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值为：`'never'` | `number`

### `PermissionHookOptions`

支持的平台：Android、iOS。

字面量类型：`union`

可接受的值为：`PermissionHookBehavior` | `Options`

### `PermissionResponse`

支持的平台：Android、iOS。

由权限读取和请求函数获得的对象。

| Property | Type | Description |
| --- | --- | --- |
| canAskAgain | `boolean` | 指示是否可以再次向用户请求特定权限。如果不能，应将用户引导至“设置”应用以启用或禁用该权限。 |
| expires | `PermissionExpiration` | 决定权限何时过期。 |
| granted | `boolean` | 一个便捷布尔值，指示权限是否已授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 决定权限的状态。 |

### `PresentationOptions`

支持的平台：Android、iOS。

| Property | Type | Description |
| --- | --- | --- |
| startNewActivityTask(optional) | `boolean` | 支持平台：Android。是否以新 [task](https://developer.android.com/reference/android/content/Intent#FLAG_ACTIVITY_NEW_TASK) 启动 Activity。如果为 `true`，Promise 会在打开日历 Activity 后立即以 `'done'` action resolve。默认：`true` |

### `RecurrenceRule`

支持的平台：Android、iOS。

事件或提醒事项的重复规则，允许同一个日历项多次重复。该类型基于 [iOS 接口](https://developer.apple.com/documentation/eventkit/ekrecurrencerule/1507320-initrecurrencewithfrequency)，而该接口又基于 [iCal RFC](https://tools.ietf.org/html/rfc5545#section-3.8.5.3)，因此你可以参考这些资料以进一步了解这个可能较为复杂的接口。

并非所有组合都有意义。例如，当频率为 `DAILY` 时，设置 `daysOfTheMonth` 就没有意义。

| Property | Type | Description |
| --- | --- | --- |
| daysOfTheMonth(optional) | `number[]` | 支持平台：iOS。该事件在月中哪几天发生。`-31` 到 `31`（不包含 `0`）。负值表示从范围末尾起算。该字段仅对 `Calendar.Frequency.Monthly` 有效。 |
| daysOfTheWeek(optional) | [DaysOfTheWeek[]](https://docs.expo.dev/versions/latest/sdk/calendar-legacy.md#daysoftheweek) | 支持平台：iOS。事件应在周几重复。一个由 [`DaysOfTheWeek`](./calendar-legacy.md#daysoftheweek) 对象组成的数组。 |
| daysOfTheYear(optional) | `number[]` | 支持平台：iOS。该事件在年中哪几天发生。`-366` 到 `366`（不包含 `0`）。负值表示从范围末尾起算。该字段仅对 `Calendar.Frequency.Yearly` 有效。 |
| endDate(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 日历项应停止重复的日期；如果同时指定了 `occurrence`，则覆盖它。 |
| frequency | [Frequency](./calendar-legacy.md#frequency) | 日历项重复的频率。 |
| interval(optional) | `number` | 日历项重复的间隔。例如，`frequency: DAILY` 搭配 `interval: 2` 会得到一个每隔一天重复的事件。默认：`1` |
| monthsOfTheYear(optional) | [MonthOfTheYear[]](https://docs.expo.dev/versions/latest/sdk/calendar-legacy.md#monthoftheyear) | 支持平台：iOS。该事件在哪些月份发生。该字段仅对 `Calendar.Frequency.Yearly` 有效。 |
| occurrence(optional) | `number` | 日历项在停止前应重复的次数。 |
| setPositions(optional) | `number[]` | 支持平台：iOS。一个数字数组，用于筛选要包含哪些重复实例。例如，对于每周一重复的事件，在此传入 2 会让它每隔一个周一重复。`-366` 到 `366`（不包含 `0`）。负值表示从范围末尾起算。该字段仅对 `Calendar.Frequency.Yearly` 有效。 |
| weeksOfTheYear(optional) | `number[]` | 支持平台：iOS。该事件在年中哪几周发生。`-53` 到 `53`（不包含 `0`）。负值表示从范围末尾起算。该字段仅对 `Calendar.Frequency.Yearly` 有效。 |

### `RecurringEventOptions`

支持的平台：iOS。

用于指定重复事件某个特定实例的选项。该类型用于各种操作重复事件的方法，例如更新或删除单个实例，或删除一组未来的实例。

| Property | Type | Description |
| --- | --- | --- |
| futureEvents(optional) | `boolean` | 是否也应更新重复系列中的未来事件。如果为 `true`，会把给定更改应用于由 `instanceStartDate` 指定的重复实例以及系列中所有未来事件。如果为 `false`，则只把给定更改应用于由 `instanceStartDate` 指定的实例。 |
| instanceStartDate(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 如果要找重复事件的某个单一实例，该 Date 对象表示所需实例的开始时间。如果未提供此项，且 **id** 表示的是重复事件，则默认返回该事件的第一个实例。 |

### `Reminder`

支持的平台：iOS。

一条提醒事项记录，用于 iOS 提醒事项应用。在 Android 上没有直接对应物。

| Property | Type | Description |
| --- | --- | --- |
| alarms(optional) | [Alarm[]](https://docs.expo.dev/versions/latest/sdk/calendar-legacy.md#alarm) | 控制自动提醒用户该任务的 Alarm 对象数组。 |
| allDay(optional) | `boolean` | 支持平台：iOS。指示该提醒事项的到期日是否指定了时间。 |
| calendarId(optional) | `string` | 包含该提醒事项的日历的 ID。 |
| completed(optional) | `boolean` | 指示该任务是否已完成。 |
| completionDate(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 如果 `completed` 为 `true`，该 Date 对象或字符串表示完成日期。将此属性设置为非 null 的 `Date` 会自动把提醒事项的 `completed` 值置为 `true`。 |
| creationDate(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 提醒事项记录的创建日期。 |
| dueDate(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 表示该提醒事项任务到期时间的 Date 对象或字符串。 |
| id(optional) | `string` | 在设备上代表该提醒事项的内部 ID。 |
| lastModifiedDate(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 提醒事项记录最后被修改的日期。 |
| location(optional) | `string` | 提醒事项的地点字段 |
| notes(optional) | `string` | 随提醒事项保存的描述或备注。 |
| recurrenceRule(optional) | [RecurrenceRule](./calendar-legacy.md#recurrencerule) \| null | 表示重复或周期性提醒事项的规则的对象。一次性任务为 `null`。 |
| startDate(optional) | string \| [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | 表示提醒事项任务开始日期的 Date 对象或字符串。 |
| timeZone(optional) | `string` | 提醒事项所在时区。 |
| title(optional) | `string` | 提醒事项的可见名称。 |
| url(optional) | `string` | 提醒事项的 URL。 |

### `Source`

支持的平台：Android、iOS。

拥有某个特定日历的源账户。Expo 应用通常不需要与 `Source` 对象交互。

| Property | Type | Description |
| --- | --- | --- |
| id(optional) | `string` | 支持平台：iOS。在设备上代表该源的内部 ID。 |
| isLocalAccount(optional) | `boolean` | 支持平台：Android。该源是否为本地手机账户。如果 `type` 为 `undefined`，则必须为 `true`。 |
| name | `string` | 拥有该日历并用于把日历同步到设备的账户名称。 |
| type | string \| [SourceType](./calendar-legacy.md#sourcetype) | 拥有该日历并用于把它同步到设备的账户类型。如果 `isLocalAccount` 为假值，则必须定义此项，并且必须与设备上的某个账户及 `name` 匹配，否则系统会删除该日历。在 iOS 上，是 [`SourceType`](./calendar-legacy.md#sourcetype) 之一。 |

## 枚举

### `AlarmMethod`

支持的平台：Android.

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

支持的平台：Android.

`AttendeeRole.ATTENDEE = "attendee"`

#### `CHAIR`

支持的平台：iOS.

`AttendeeRole.CHAIR = "chair"`

#### `NONE`

支持的平台：Android.

`AttendeeRole.NONE = "none"`

#### `NON_PARTICIPANT`

支持的平台：iOS.

`AttendeeRole.NON_PARTICIPANT = "nonParticipant"`

#### `OPTIONAL`

支持的平台：iOS.

`AttendeeRole.OPTIONAL = "optional"`

#### `ORGANIZER`

支持的平台：Android.

`AttendeeRole.ORGANIZER = "organizer"`

#### `PERFORMER`

支持的平台：Android.

`AttendeeRole.PERFORMER = "performer"`

#### `REQUIRED`

支持的平台：iOS.

`AttendeeRole.REQUIRED = "required"`

#### `SPEAKER`

支持的平台：Android.

`AttendeeRole.SPEAKER = "speaker"`

#### `UNKNOWN`

支持的平台：iOS.

`AttendeeRole.UNKNOWN = "unknown"`

### `AttendeeStatus`

支持的平台：Android、iOS。

#### `ACCEPTED`

`AttendeeStatus.ACCEPTED = "accepted"`

#### `COMPLETED`

支持的平台：iOS.

`AttendeeStatus.COMPLETED = "completed"`

#### `DECLINED`

`AttendeeStatus.DECLINED = "declined"`

#### `DELEGATED`

支持的平台：iOS.

`AttendeeStatus.DELEGATED = "delegated"`

#### `IN_PROCESS`

支持的平台：iOS.

`AttendeeStatus.IN_PROCESS = "inProcess"`

#### `INVITED`

支持的平台：Android.

`AttendeeStatus.INVITED = "invited"`

#### `NONE`

支持的平台：Android.

`AttendeeStatus.NONE = "none"`

#### `PENDING`

支持的平台：iOS.

`AttendeeStatus.PENDING = "pending"`

#### `TENTATIVE`

`AttendeeStatus.TENTATIVE = "tentative"`

#### `UNKNOWN`

支持的平台：iOS.

`AttendeeStatus.UNKNOWN = "unknown"`

### `AttendeeType`

支持的平台：Android、iOS。

#### `GROUP`

支持的平台：iOS.

`AttendeeType.GROUP = "group"`

#### `NONE`

支持的平台：Android.

`AttendeeType.NONE = "none"`

#### `OPTIONAL`

支持的平台：Android.

`AttendeeType.OPTIONAL = "optional"`

#### `PERSON`

支持的平台：iOS.

`AttendeeType.PERSON = "person"`

#### `REQUIRED`

支持的平台：Android.

`AttendeeType.REQUIRED = "required"`

#### `RESOURCE`

`AttendeeType.RESOURCE = "resource"`

#### `ROOM`

支持的平台：iOS.

`AttendeeType.ROOM = "room"`

#### `UNKNOWN`

支持的平台：iOS.

`AttendeeType.UNKNOWN = "unknown"`

### `Availability`

支持的平台：Android、iOS。

#### `BUSY`

`Availability.BUSY = "busy"`

#### `FREE`

`Availability.FREE = "free"`

#### `NOT_SUPPORTED`

支持的平台：iOS.

`Availability.NOT_SUPPORTED = "notSupported"`

#### `TENTATIVE`

`Availability.TENTATIVE = "tentative"`

#### `UNAVAILABLE`

支持的平台：iOS.

`Availability.UNAVAILABLE = "unavailable"`

### `CalendarAccessLevel`

支持的平台：Android.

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

包含用户对日历 UI 对话框所有可能响应的枚举。取决于所呈现的对话框，只有其中一个子集的值适用。

#### `canceled`

支持的平台：iOS.

`CalendarDialogResultActions.canceled = "canceled"`

用户取消或关闭了对话框。

#### `deleted`

支持的平台：iOS.

`CalendarDialogResultActions.deleted = "deleted"`

用户删除了事件。

#### `done`

`CalendarDialogResultActions.done = "done"`

在 Android 上这是唯一可能的结果，因为操作系统不提供足够信息来判断用户的操作——用户可能取消了对话框、修改了事件，或者删除了它。

在 iOS 上，这表示用户只是关闭了对话框。

#### `responded`

支持的平台：iOS.

`CalendarDialogResultActions.responded = "responded"`

用户回复并保存了一个待处理的事件邀请。

#### `saved`

支持的平台：iOS.

`CalendarDialogResultActions.saved = "saved"`

用户保存了新事件或修改了已有事件。

### `CalendarType`

支持的平台：iOS.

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

支持的平台：iOS.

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

支持的平台：iOS.

#### `EVENT`

`EntityTypes.EVENT = "event"`

#### `REMINDER`

`EntityTypes.REMINDER = "reminder"`

### `EventAccessLevel`

支持的平台：Android.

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

支持的平台：iOS.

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

### `ReminderStatus`

支持的平台：iOS.

#### `COMPLETED`

`ReminderStatus.COMPLETED = "completed"`

#### `INCOMPLETE`

`ReminderStatus.INCOMPLETE = "incomplete"`

### `SourceType`

支持的平台：iOS.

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

如果你只打算使用[系统自带的日历 UI](./calendar-legacy.md#launching-system-provided-calendar-dialogs)，则不需要请求任何权限。

否则，必须在 **app.json** 中的 [`expo.android.permissions`](../config/app.md#permissions) 数组里添加以下权限。

| Android permission | Description |
| --- | --- |
| `READ_CALENDAR` | 允许应用读取用户的日历数据。 |
| `WRITE_CALENDAR` | 允许应用写入用户的日历数据。 |

### iOS

如果你只打算通过 [`createEventInCalendarAsync`](./calendar-legacy.md#createeventincalendarasynceventdata-presentationoptions) 使用系统自带的日历 UI 创建事件，则不需要请求权限。

该库使用以下用途说明键：

| Info.plist key | Description |
| --- | --- |
| `NSCalendarsUsageDescription` | 一条告诉用户应用为何请求访问其日历数据的说明消息。 |
| `NSRemindersUsageDescription` | 一条告诉用户应用为何请求访问其提醒事项的说明消息。 |
