---
source_url: https://reactnative.dev/docs/pushnotificationios
source_hash: sha256:ff980af97fc8e1f2003e7dbec75e5335b51629e1a80c8d684d539b1b18a16bda
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 🗑️ PushNotificationIOS

:::warning[已弃用]
请改用[社区包](https://reactnative.directory/?search=notification)之一。
:::

  ### 仅适用于含原生代码的项目
  以下部分仅适用于暴露了原生代码的项目。如果你使用 Expo 托管工作流，请参阅 Expo 文档中关于 [Notifications](https://docs.expo.dev/versions/latest/sdk/notifications/) 的指南，以了解合适的替代方案。

处理应用的通知，包括调度和权限。

## 快速开始

要启用推送通知，请[在 Apple 侧配置通知](https://developer.apple.com/documentation/usernotifications/setting_up_a_remote_notification_server)并配置你的服务端系统。

然后，在你的项目中[启用远程通知](https://developer.apple.com/documentation/usernotifications/setting_up_a_remote_notification_server/pushing_background_updates_to_your_app#2980038)。这会自动启用所需的设置。

推送通知的注册与投递回调属于 `UIApplicationDelegate`，所以即使 React Native 是从 `SceneDelegate` 启动的，也要在 `AppDelegate` 中实现它们。

### 启用对 `register` 事件的支持

在你的 `AppDelegate.m` 中添加：

```objectivec
#import <React/RCTPushNotificationManager.h>
```

然后实现以下内容以处理远程通知注册事件：

```objectivec
- (void)application:(UIApplication *)application didRegisterForRemoteNotificationsWithDeviceToken:(NSData *)deviceToken
{
 // This will trigger 'register' events on PushNotificationIOS
 [RCTPushNotificationManager didRegisterForRemoteNotificationsWithDeviceToken:deviceToken];
}
- (void)application:(UIApplication *)application didFailToRegisterForRemoteNotificationsWithError:(NSError *)error
{
 // This will trigger 'registrationError' events on PushNotificationIOS
 [RCTPushNotificationManager didFailToRegisterForRemoteNotificationsWithError:error];
}
```

### 处理通知

你需要在 `AppDelegate` 中实现 `UNUserNotificationCenterDelegate`：

```objectivec
#import <UserNotifications/UserNotifications.h>

@interface YourAppDelegate () <UNUserNotificationCenterDelegate>
@end
```

在应用启动时设置 delegate：

```objectivec
- (BOOL)application:(UIApplication *)application didFinishLaunchingWithOptions:(NSDictionary *)launchOptions
{
  ...
  UNUserNotificationCenter *center = [UNUserNotificationCenter currentNotificationCenter];
  center.delegate = self;

  return YES;
}
```

#### 前台通知

实现 `userNotificationCenter:willPresentNotification:withCompletionHandler:` 来处理应用处于前台时到达的通知。使用 completionHandler 决定是否向用户显示该通知，并相应地通知 `RCTPushNotificationManager`：

```objectivec
// Called when a notification is delivered to a foreground app.
- (void)userNotificationCenter:(UNUserNotificationCenter *)center
       willPresentNotification:(UNNotification *)notification
         withCompletionHandler:(void (^)(UNNotificationPresentationOptions options))completionHandler
{
  // This will trigger 'notification' and 'localNotification' events on PushNotificationIOS
  [RCTPushNotificationManager didReceiveNotification:notification];
  // Decide if and how the notification will be shown to the user
  completionHandler(UNNotificationPresentationOptionNone);
}
```

#### 后台通知

实现 `userNotificationCenter:didReceiveNotificationResponse:withCompletionHandler:` 来处理通知被点按的情况，这通常是在用户点按后台通知以打开应用时被调用。不过，如果你已设置在前台显示通知（`userNotificationCenter:willPresentNotification:withCompletionHandler:`），那么前台通知被点按时也会调用该方法。在这种情况下，你应该只在这些回调中的一个里通知 `RCTPushNotificationManager`。

如果被点按的通知导致了应用启动，请调用 `setInitialNotification:`。如果该通知此前没有被 `userNotificationCenter:willPresentNotification:withCompletionHandler:` 处理过，还要调用 `didReceiveNotification:`：

```objectivec
- (void)  userNotificationCenter:(UNUserNotificationCenter *)center
  didReceiveNotificationResponse:(UNNotificationResponse *)response
           withCompletionHandler:(void (^)(void))completionHandler
{
  // This condition passes if the notification was tapped to launch the app
  if ([response.actionIdentifier isEqualToString:UNNotificationDefaultActionIdentifier]) {
    // Allow the notification to be retrieved on the JS side using getInitialNotification()
    [RCTPushNotificationManager setInitialNotification:response.notification];
  }
  // This will trigger 'notification' and 'localNotification' events on PushNotificationIOS
  [RCTPushNotificationManager didReceiveNotification:response.notification];
  completionHandler();
}
```

# 参考

## 方法

### `presentLocalNotification()`

```tsx
static presentLocalNotification(details: PresentLocalNotificationDetails);
```

调度一个立即呈现的本地通知。

**参数：**

| 名称    | 类型   | 是否必填 | 描述       |
| ------- | ------ | -------- | ---------- |
| details | object | Yes      | 见下文。   |

`details` 是一个包含以下内容的对象：

- `alertTitle` : 作为通知警告标题显示的文本。
- `alertBody` : 通知警告中显示的消息。
- `userInfo` : 一个包含额外通知数据的对象（可选）。
- `category` : 该通知的类别，可操作通知需要此项（可选）。例如带有“回复”或“点赞”等额外操作的通知。
- `applicationIconBadgeNumber` 作为应用图标徽标显示的数字。该属性的默认值为 0，表示不显示徽标（可选）。
- `isSilent` : 如果为 true，通知将无声显示（可选）。
- `soundName` : 通知触发时播放的声音（可选）。
- `alertAction` : 已弃用。它曾用于 iOS 传统的 UILocalNotification。

### `scheduleLocalNotification()`

```tsx
static scheduleLocalNotification(details: ScheduleLocalNotificationDetails);
```

调度一个将来呈现的本地通知。

**参数：**

| 名称    | 类型   | 是否必填 | 描述       |
| ------- | ------ | -------- | ---------- |
| details | object | Yes      | 见下文。   |

`details` 是一个包含以下内容的对象：

- `alertTitle` : 作为通知警告标题显示的文本。
- `alertBody` : 通知警告中显示的消息。
- `fireDate` : 通知将在何时触发。使用 `fireDate` 或 `fireIntervalSeconds` 调度通知，`fireDate` 优先。
- `fireIntervalSeconds` : 从现在起多少秒后显示该通知。
- `userInfo` : 一个包含额外通知数据的对象（可选）。
- `category` : 该通知的类别，可操作通知需要此项（可选）。例如带有“回复”或“点赞”等额外操作的通知。
- `applicationIconBadgeNumber` 作为应用图标徽标显示的数字。该属性的默认值为 0，表示不显示徽标（可选）。
- `isSilent` : 如果为 true，通知将无声显示（可选）。
- `soundName` : 通知触发时播放的声音（可选）。
- `alertAction` : 已弃用。它曾用于 iOS 传统的 UILocalNotification。
- `repeatInterval` : 已弃用。请改用 `fireDate` 或 `fireIntervalSeconds`。

### `cancelAllLocalNotifications()`

```tsx
static cancelAllLocalNotifications();
```

取消所有已调度的本地通知。

### `removeAllDeliveredNotifications()`

```tsx
static removeAllDeliveredNotifications();
```

从通知中心移除所有已投递的通知。

### `getDeliveredNotifications()`

```tsx
static getDeliveredNotifications(callback: (notifications: Object[]) => void);
```

提供当前显示在通知中心中的应用通知列表。

**参数：**

| 名称     | 类型     | 是否必填 | 描述                                     |
| -------- | -------- | -------- | ---------------------------------------- |
| callback | function | Yes      | 接收已投递通知数组的函数。               |

已投递的通知是一个包含以下内容的对象：

- `identifier` : 该通知的标识符。
- `title` : 该通知的标题。
- `body` : 该通知的正文。
- `category` : 该通知的类别（可选）。
- `userInfo` : 一个包含额外通知数据的对象（可选）。
- `thread-id` : 该通知的线程标识符（如果有）。

### `removeDeliveredNotifications()`

```tsx
static removeDeliveredNotifications(identifiers: string[]);
```

从通知中心移除指定的通知。

**参数：**

| 名称        | 类型  | 是否必填 | 描述                       |
| ----------- | ----- | -------- | -------------------------- |
| identifiers | array | Yes      | 通知标识符的数组。         |

### `setApplicationIconBadgeNumber()`

```tsx
static setApplicationIconBadgeNumber(num: number);
```

设置主屏幕上应用图标的徽标数字。

**参数：**

| 名称   | 类型   | 是否必填 | 描述                   |
| ------ | ------ | -------- | ---------------------- |
| number | number | Yes      | 应用图标的徽标数字。   |

### `getApplicationIconBadgeNumber()`

```tsx
static getApplicationIconBadgeNumber(callback: (num: number) => void);
```

获取主屏幕上应用图标当前的徽标数字。

**参数：**

| 名称     | 类型     | 是否必填 | 描述                                   |
| -------- | -------- | -------- | -------------------------------------- |
| callback | function | Yes      | 用于处理当前徽标数字的函数。           |

### `cancelLocalNotifications()`

```tsx
static cancelLocalNotifications(userInfo: Object);
```

取消任何与所提供的 `userInfo` 中各字段匹配的已调度本地通知。

**参数：**

| 名称     | 类型   | 是否必填 | 描述 |
| -------- | ------ | -------- | ---- |
| userInfo | object | No       |      |

### `getScheduledLocalNotifications()`

```tsx
static getScheduledLocalNotifications(
  callback: (notifications: ScheduleLocalNotificationDetails[]) => void,
);
```

获取当前已调度的本地通知列表。

**参数：**

| 名称     | 类型     | 是否必填 | 描述                                                       |
| -------- | -------- | -------- | ---------------------------------------------------------- |
| callback | function | Yes      | 处理描述本地通知的对象数组的函数。                         |

### `addEventListener()`

```tsx
static addEventListener(
  type: PushNotificationEventName,
  handler:
    | ((notification: PushNotification) => void)
    | ((deviceToken: string) => void)
    | ((error: {message: string; code: number; details: any}) => void),
);
```

为通知事件附加监听器，包括本地通知、远程通知和通知注册结果。

**参数：**

| 名称    | 类型     | 是否必填 | 描述                       |
| ------- | -------- | -------- | -------------------------- |
| type    | string   | Yes      | 要监听的事件类型。见下文。 |
| handler | function | Yes      | 监听器。                   |

有效的事件类型包括：

- `notification` : 收到远程通知时触发。处理器会以一个 `PushNotificationIOS` 实例被调用。它会处理在前台到达的通知，或用户从后台点按以打开应用的通知。
- `localNotification` : 收到本地通知时触发。处理器会以一个 `PushNotificationIOS` 实例被调用。它会处理在前台到达的通知，或用户从后台点按以打开应用的通知。
- `register`: 用户成功注册远程通知时触发。处理器会以一个表示 deviceToken 的十六进制字符串被调用。
- `registrationError`: 用户注册远程通知失败时触发。通常由 APNS 问题导致，或设备是模拟器。处理器会以 `{message: string, code: number, details: any}` 被调用。

### `removeEventListener()`

```tsx
static removeEventListener(
  type: PushNotificationEventName,
);
```

移除事件监听器。请在 `componentWillUnmount` 中执行，以防止内存泄漏。

**参数：**

| 名称 | 类型   | 是否必填 | 描述                                        |
| ---- | ------ | -------- | ------------------------------------------- |
| type | string | Yes      | 事件类型。选项见 `addEventListener()`。     |

### `requestPermissions()`

```tsx
static requestPermissions(permissions?: PushNotificationPermissions[]);
```

向 iOS 请求通知权限，以对话框形式提示用户。默认情况下，这会请求所有通知权限，但你也可以选择性地指定要请求哪些权限。支持以下权限：

- `alert`
- `badge`
- `sound`

如果向该方法提供了一个 map，则只会请求值为真值的权限。

该方法返回一个 promise，它会在用户接受或拒绝请求时解决，或者在权限此前已被拒绝时解决。该 promise 会解决为请求完成后权限的状态。

**参数：**

| 名称        | 类型  | 是否必填 | 描述                   |
| ----------- | ----- | -------- | ---------------------- |
| permissions | array | No       | alert、badge 或 sound  |

### `abandonPermissions()`

```tsx
static abandonPermissions();
```

取消注册通过 Apple 推送通知服务收到的所有远程通知。

你只应在少数情况下调用该方法，例如当应用的新版本不再支持所有类型的远程通知时。用户可以通过“设置”应用临时阻止应用接收远程通知。通过该方法取消注册的应用始终可以重新注册。

### `checkPermissions()`

```tsx
static checkPermissions(
  callback: (permissions: PushNotificationPermissions) => void,
);
```

检查当前启用了哪些推送权限。

**参数：**

| 名称     | 类型     | 是否必填 | 描述       |
| -------- | -------- | -------- | ---------- |
| callback | function | Yes      | 见下文。   |

`callback` 会以一个 `permissions` 对象被调用：

- `alert: boolean`
- `badge: boolean`
- `sound: boolean`

### `getInitialNotification()`

```tsx
static getInitialNotification(): Promise<PushNotification | null>;
```

该方法返回一个 promise。如果应用是由推送通知启动的，该 promise 会解决为被点按通知的 `PushNotificationIOS` 类型对象。否则，它会解决为 `null`。

### `getAuthorizationStatus()`

```tsx
static getAuthorizationStatus(): Promise<number>;
```

该方法返回一个 promise，它会解决为当前的通知授权状态。可能的值见 [UNAuthorizationStatus](https://developer.apple.com/documentation/usernotifications/unauthorizationstatus?language=objc)。

### `finish()`

```tsx
finish(result: string);
```

该方法适用于通过 [`application:didReceiveRemoteNotification:fetchCompletionHandler:`](https://developer.apple.com/documentation/uikit/uiapplicationdelegate/1623013-application?language=objc) 收到的远程通知。不过，它已被 `UNUserNotificationCenterDelegate` 取代；如果同时实现了 `application:didReceiveRemoteNotification:fetchCompletionHandler:` 和 `UNUserNotificationCenterDelegate` 中更新的处理器，它就不会再被调用。

如果出于某种原因你仍然依赖 `application:didReceiveRemoteNotification:fetchCompletionHandler:`，你需要在 iOS 侧设置事件处理：

```objectivec
- (void)           application:(UIApplication *)application
  didReceiveRemoteNotification:(NSDictionary *)userInfo
        fetchCompletionHandler:(void (^)(UIBackgroundFetchResult result))handler
{
  [RCTPushNotificationManager didReceiveRemoteNotification:userInfo fetchCompletionHandler:handler];
}
```

在 JS 侧处理完通知后，调用 `finish()` 来执行原生完成处理器。调用该 block 时，传入最能描述你操作结果的 fetch 结果值。可能的值列表见 `PushNotificationIOS.FetchResult`。

如果你使用 `application:didReceiveRemoteNotification:fetchCompletionHandler:`，你*必须*调用该处理器，并且应尽快调用。更多细节见[官方文档](https://developer.apple.com/documentation/uikit/uiapplicationdelegate/1623013-application?language=objc)。

### `getMessage()`

```tsx
getMessage(): string | Object;
```

`getAlert` 的别名，用于获取通知的主消息字符串。

### `getSound()`

```tsx
getSound(): string;
```

从 `aps` 对象中获取声音字符串。对于本地通知，它会是 `null`。

### `getCategory()`

```tsx
getCategory(): string;
```

从 `aps` 对象中获取类别字符串。

### `getAlert()`

```tsx
getAlert(): string | Object;
```

从 `aps` 对象中获取通知的主消息。另见别名：`getMessage()`。

### `getContentAvailable()`

```tsx
getContentAvailable(): number;
```

从 `aps` 对象中获取 content-available 数字。

### `getBadgeCount()`

```tsx
getBadgeCount(): number;
```

从 `aps` 对象中获取徽标计数数字。

### `getData()`

```tsx
getData(): Object;
```

获取通知上的数据对象。

### `getThreadID()`

```tsx
getThreadID();
```

获取通知上的线程 ID。
