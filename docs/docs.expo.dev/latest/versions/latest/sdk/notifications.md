---
source_url: https://docs.expo.dev/versions/latest/sdk/notifications
source_hash: sha256:bea169ba54889dc2fa4ce6c238674d60e6069b6a114ec9f2db20c405e73c2ed5
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Notifications

一个提供 API 来获取推送通知令牌，并用于展示、安排、接收和响应通知的库。

Android, iOS

推荐版本：~58.1.11

`expo-notifications` 提供了一套 API，用于获取推送通知令牌，以及展示、安排、接收和响应通知。

[通知指南](https://docs.expo.dev/push-notifications/overview.md) —— 不要错过我们关于如何设置、发送和处理推送通知的指南。

> 从 SDK 53 起，`expo-notifications` 提供的推送通知（远程通知）功能在 Android 的 Expo Go 中不可用。要使用推送通知，需要[开发版构建](https://docs.expo.dev/develop/development-builds/introduction.md)。本地通知（应用内通知）在 Expo Go 中仍然可用。

## 功能

-   为指定日期或从现在起的某个时间安排一次性通知
-   安排按某个时间间隔重复的通知（或在 iOS 上按日历日期匹配）
-   获取并设置应用图标角标数字
-   获取原生设备推送令牌，以便通过 FCM（Android）和 APNs（iOS）发送推送通知
-   获取 Expo 推送令牌，以便通过 [Expo Push Service](https://docs.expo.dev/push-notifications/sending-notifications.md) 发送推送通知
-   在前台和后台监听传入的通知
-   监听用户与通知的交互
-   在应用处于前台时处理通知
-   以命令方式从通知中心/通知栏关闭通知
-   创建、更新和删除 [Android 通知渠道](https://developer.android.com/develop/ui/views/notifications/channels)
-   为 Android 上的通知设置自定义图标和颜色

## 安装

```sh
# npm
npx expo install expo-notifications

# yarn
yarn expo install expo-notifications

# pnpm
pnpm expo install expo-notifications

# bun
bun expo install expo-notifications
```

如果你是在[已有的 React Native 应用](https://docs.expo.dev/bare/overview.md)中安装，请确保在项目中[安装 `expo`](https://docs.expo.dev/bare/installing-expo-modules.md)。

  

然后继续阅读[配置](./notifications.md#configuration)，以设置 [config plugin](./notifications.md#app-config) 并获取推送通知所需的[凭证](./notifications.md#credentials)。

### 已知问题

在**Android 开发版构建**中通过推送通知启动应用时，大约 70% 的情况下启动屏可能无法正确显示。图标和淡入动画可能不会按预期出现。

-   图标可能缺失
-   淡入动画可能不播放
-   可能只有背景色短暂闪烁

此问题只影响调试版构建，在发布版构建中不会出现。作为变通方案，可在发布模式下测试由通知触发的启动（`npx expo run:android --variant release`），以获得准确的行为。

## 用法

查看下面的示例 Snack 来了解通知的实际效果。推送通知可在实体设备、带有 Google Play 服务的 Android 模拟器，以及运行 Xcode 14 或更高版本（macOS 13+、iOS 16+）的 iOS 模拟器上工作。

```tsx Push Notifications
import { useState, useEffect } from 'react';
import { Text, View, Button, Platform } from 'react-native';
import * as Notifications from 'expo-notifications';
import Constants from 'expo-constants';

Notifications.setNotificationHandler({
  handleNotification: async () => ({
    shouldPlaySound: false,
    shouldSetBadge: false,
    shouldShowBanner: true,
    shouldShowList: true,
  }),
});

export default function App() {
  const [expoPushToken, setExpoPushToken] = useState('');
  const [channels, setChannels] = useState<Notifications.NotificationChannel[]>([]);
  const [notification, setNotification] = useState<Notifications.Notification | undefined>(
    undefined
  );

  useEffect(() => {
    registerForPushNotificationsAsync().then(token => token && setExpoPushToken(token));

    if (Platform.OS === 'android') {
      Notifications.getNotificationChannelsAsync().then(value => setChannels(value ?? []));
    }
    const notificationListener = Notifications.addNotificationReceivedListener(notification => {
      setNotification(notification);
    });

    const responseListener = Notifications.addNotificationResponseReceivedListener(response => {
      console.log(response);
    });

    return () => {
      notificationListener.remove();
      responseListener.remove();
    };
  }, []);

  return (
    <View
      style={{
        flex: 1,
        alignItems: 'center',
        justifyContent: 'space-around',
      }}>
      <Text>Your expo push token: {expoPushToken}</Text>
      <Text>{`Channels: ${JSON.stringify(
        channels.map(c => c.id),
        null,
        2
      )}`}</Text>
      <View style={{ alignItems: 'center', justifyContent: 'center' }}>
        <Text>Title: {notification && notification.request.content.title} </Text>
        <Text>Body: {notification && notification.request.content.body}</Text>
        <Text>Data: {notification && JSON.stringify(notification.request.content.data)}</Text>
      </View>
      <Button
        title="Press to schedule a notification"
        onPress={async () => {
          await schedulePushNotification();
        }}
      />
    </View>
  );
}

async function schedulePushNotification() {
  await Notifications.scheduleNotificationAsync({
    content: {
      title: "You've got mail! 📬",
      body: 'Here is the notification body',
      data: { data: 'goes here', test: { test1: 'more data' } },
    },
    trigger: {
      type: Notifications.SchedulableTriggerInputTypes.TIME_INTERVAL,
      seconds: 2,
    },
  });
}

async function registerForPushNotificationsAsync() {
  let token;

  if (Platform.OS === 'android') {
    await Notifications.setNotificationChannelAsync('myNotificationChannel', {
      name: 'A channel is needed for the permissions prompt to appear',
      importance: Notifications.AndroidImportance.MAX,
      vibrationPattern: [0, 250, 250, 250],
      lightColor: '#FF231F7C',
    });
  }

  const { status: existingStatus } = await Notifications.getPermissionsAsync();
  let finalStatus = existingStatus;
  if (existingStatus !== 'granted') {
    const { status } = await Notifications.requestPermissionsAsync();
    finalStatus = status;
  }
  if (finalStatus !== 'granted') {
    alert('Failed to get push token for push notification!');
    return;
  }
  // Learn more about projectId:
  // https://docs.expo.dev/push-notifications/push-notifications-setup/#configure-projectid
  // Expo Services projectId is used here.
  try {
    const projectId =
      Constants?.expoConfig?.extra?.eas?.projectId ?? Constants?.easConfig?.projectId;
    if (!projectId) {
      throw new Error('Project ID not found');
    }
    token = (
      await Notifications.getExpoPushTokenAsync({
        projectId,
      })
    ).data;
    console.log(token);
  } catch (e) {
    token = `${e}`;
  }

  return token;
}
```

### 向用户展示本地（应用内）通知

```ts
import * as Notifications from 'expo-notifications';

Notifications.scheduleNotificationAsync({
  content: {
    title: 'Look at that notification',
    body: "I'm so proud of myself!",
  },
  trigger: null,
});
```

### 结合导航处理推送通知

如果你希望在收到推送通知时深度链接到应用中的特定页面，可以配置 Expo 的任一导航系统来实现。

#### Expo Router

你可以使用 Expo Router 的[内置深度链接](../../../router/basics/core-concepts.md#2-all-pages-have-a-url)来处理来自推送通知的传入 URL。只需配置根布局来监听传入的通知事件和初始通知事件。

```tsx app/_layout.tsx
import { useEffect } from 'react';
import * as Notifications from 'expo-notifications';
import { Slot, router } from 'expo-router';

function useNotificationObserver() {
  useEffect(() => {
    function redirect(notification: Notifications.Notification) {
      const url = notification.request.content.data?.url;
      if (typeof url === 'string') {
        router.push(url);
        Notifications.clearLastNotificationResponse();
      }
    }

    const response = Notifications.getLastNotificationResponse();
    if (response?.notification) {
      redirect(response.notification);
    }

    const subscription = Notifications.addNotificationResponseReceivedListener(response => {
      redirect(response.notification);
    });

    return () => {
      subscription.remove();
    };
  }, []);
}

export default function Layout() {
  useNotificationObserver();

  return <Slot />;
}
```

#### React Navigation

可以配置 React Navigation 的手动[链接配置](https://reactnavigation.org/docs/navigation-container#linking)来处理来自推送通知的传入重定向：

```tsx App.tsx
import React from 'react';
import { Linking } from 'react-native';
import * as Notifications from 'expo-notifications';
import { NavigationContainer } from '@react-navigation/native';

export default function App() {
  return (
    <NavigationContainer
      linking={{
        config: {
          // Configuration for linking
        },
        async getInitialURL() {
          // First, you may want to do the default deep link handling
          // Check if app was opened from a deep link
          const url = await Linking.getInitialURL();

          if (url != null) {
            return url;
          }

          // Handle URL from expo push notifications
          const response = Notifications.getLastNotificationResponse();
          const notificationUrl = response?.notification.request.content.data?.url;
          if (typeof notificationUrl === 'string') {
            return notificationUrl;
          }
        },
        subscribe(listener) {
          const onReceiveURL = ({ url }: { url: string }) => listener(url);

          // Listen to incoming links from deep linking
          const eventListenerSubscription = Linking.addEventListener('url', onReceiveURL);

          // Listen to expo push notifications
          const subscription = Notifications.addNotificationResponseReceivedListener(response => {
            const url = response.notification.request.content.data?.url;

            // Any custom logic to see whether the URL needs to be handled
            //...

            if (typeof url === 'string') {
              // Let React Navigation handle the URL
              listener(url);
            }

            // Clear the stored response so the next getInitialURL call does not redirect to the same URL again
            Notifications.clearLastNotificationResponse();
          });

          return () => {
            // Clean up the event listeners
            eventListenerSubscription.remove();
            subscription.remove();
          };
        },
      }}>
      {/* Your app content */}
    </NavigationContainer>
  );
}
```

更多细节请参阅 [React Navigation 文档](https://reactnavigation.org/docs/deep-linking/#third-party-integrations)。

## 配置

### 凭证

请遵循[设置指南](https://docs.expo.dev/push-notifications/push-notifications-setup.md#get-credentials-for-development-builds)。

### 应用配置

要配置 `expo-notifications`，请在用于 [Expo Build](https://docs.expo.dev/build/introduction.md) 的应用配置（**app.json** 或 **app.config.js**）中使用内置的 [config plugin](https://docs.expo.dev/config-plugins/introduction.md)，或者配合 `npx expo run:[android|ios]` 使用。该插件允许你配置以下属性，这些属性无法在运行时设置，需要重新构建应用二进制才能生效：

### 可配置属性

| Name | Default | Description |
| --- | --- | --- |
| `icon` | - | 仅适用于：Android。图片的本地路径，用作推送通知的图标。96x96 带透明度的全白 png。 |
| `largeIcon` | - | 仅适用于：Android。图片的本地路径，用作通知的大图标。图片会被调整为 64x64 dp 并显示在通知文本旁边。如果通知自带图片，则使用该图片。 |
| `color` | `#ffffff` | 仅适用于：Android。推送通知图片在通知栏中显示时的着色颜色。 |
| `defaultChannel` | - | 仅适用于：Android。FCMv1 通知的默认渠道。 |
| `sounds` | - | 声音文件的本地路径数组（推荐 .wav），可用作自定义通知声音。当专注模式不允许或处于静音模式时，不会播放声音。 |
| `enableRemoteNotifications` | `true` | 仅适用于：iOS。是否启用远程通知。如果设置为 `false`，插件不会添加 APNs 权限（entitlement），这对仅使用本地通知的应用很有用。此时远程通知无法工作。 |
| `enableBackgroundRemoteNotifications` | `false` | 仅适用于：iOS。是否启用后台远程通知，如 [Apple 文档](https://developer.apple.com/documentation/usernotifications/pushing-background-updates-to-your-app)所述。这会把 `Info.plist` 中的 `UIBackgroundModes` 键更新为包含 `remote-notification`。 |

以下是在应用配置文件中使用 config plugin 的示例：

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-notifications",
        {
          "icon": "./local/assets/notification_icon.png",
          "largeIcon": "./local/assets/notification_large_icon.png",
          "color": "#ffffff",
          "defaultChannel": "default",
          "sounds": [
            "./local/assets/notification_sound.wav",
            "./local/assets/notification_sound_other.wav"
          ],
          "enableRemoteNotifications": true,
          "enableBackgroundRemoteNotifications": false
        }
      ]
    ]
  }
}
```

> 当 `enableRemoteNotifications` 设置为 `true`（默认值）时，iOS APNs 权限（entitlement）被设为 'development'。Xcode 会在发布版构建生成的归档中自动将其改为 'production'。参见[这个关于 APNs entitlement 的 Stack Overflow 回答](https://stackoverflow.com/a/42293632/4047926)。当 `enableRemoteNotifications` 为 `false` 时，插件不会添加 APNs 权限。

#### 你是在已有的 React Native 应用中使用这个库吗？

了解如何在 [`expo-notifications` 仓库的安装说明](https://github.com/expo/expo/tree/main/packages/expo-notifications#installation-in-bare-react-native-projects)中配置原生项目。

## 权限

### Android

-   在 Android 上，此模块需要订阅设备启动的权限。它用于在设备（重新）启动时设置已安排的通知。`RECEIVE_BOOT_COMPLETED` 权限会通过该库的 **AndroidManifest.xml** 自动添加。
    
-   从 Android 12（API 级别 31）开始，要安排一个在精确时间触发的通知，需要在 **AndroidManifest.xml** 中添加 `<uses-permission android:name="android.permission.SCHEDULE_EXACT_ALARM"/>`。进一步了解[精确闹钟权限](https://developer.android.com/about/versions/12/behavior-changes-12#exact-alarm-permission)。Android 14（API 级别 34）及更高版本默认会拒绝新安装应用的该权限。请使用 [`getExactAlarmPermissionsAsync`](./notifications.md#getexactalarmpermissionsasync) 和 [`requestExactAlarmPermissionsAsync`](./notifications.md#requestexactalarmpermissionsasync) 检查并请求该权限。`delivery: 'alarmClock'` 触发器选项同样需要精确闹钟权限。在 Android 13（API 级别 33）及更高版本上，闹钟、计时器和日历类应用可以改为声明 `<uses-permission android:name="android.permission.USE_EXACT_ALARM"/>`。系统会在无需用户提示的情况下授予该权限。[Google Play 的精确闹钟政策](https://support.google.com/googleplay/android-developer/answer/13161072)将 `USE_EXACT_ALARM` 限制在上述应用类别中。
    
-   在 Android 13 上，应用用户必须通过操作系统自动触发的权限提示选择接收通知。在至少创建一个通知渠道之前，该提示不会出现。必须先调用 `setNotificationChannelAsync`，再调用 `getDevicePushTokenAsync` 或 `getExpoPushTokenAsync` 获取推送令牌。你可以在[官方文档](https://developer.android.com/develop/ui/views/notifications/notification-permission#new-apps)中进一步了解 Android 13 新的通知权限行为。
    

| Android permission | Description |
| --- | --- |
| `RECEIVE_BOOT_COMPLETED` | 允许应用接收系统启动完成后广播的 Intent.ACTION_BOOT_COMPLETED。允许应用接收系统启动完成后广播的 Intent.ACTION_BOOT_COMPLETED。如果你不请求此权限，届时你将收不到该广播。虽然持有此权限不会带来安全隐患，但它可能对用户体验产生负面影响：增加系统启动所需的时间，并允许应用在用户不知情的情况下自行运行。因此，你必须明确声明对此功能的使用，以便让用户知晓。 |
| `SCHEDULE_EXACT_ALARM` | 允许应用使用精确闹钟 API。 |
| `USE_EXACT_ALARM` | 允许应用像使用 SCHEDULE_EXACT_ALARM 一样使用精确闹钟，但无需向用户请求此权限。允许应用像使用 SCHEDULE_EXACT_ALARM 一样使用精确闹钟，但无需向用户请求此权限。 |

### iOS

无需使用说明，参见[与通知相关的权限](./notifications.md#fetch-information-about-notifications-related-permissions)。

### 解读 iOS 权限响应

在 iOS 上，发送通知的权限比 Android 上更细粒度。这就是为什么你应当依赖 `NotificationPermissionsStatus` 的 `ios.status` 字段，而不是根级的 `status` 字段。

该值是以下之一，可通过 `Notifications.IosAuthorizationStatus` 访问：

-   `NOT_DETERMINED`：用户尚未就是否允许应用安排通知做出选择
-   `DENIED`：应用未被授权安排或接收通知
-   `AUTHORIZED`：应用被授权安排或接收通知
-   `PROVISIONAL`：应用被临时授权发布非打断性用户通知
-   `EPHEMERAL`：应用被授权在有限时间内安排或接收通知

## 通知事件监听器

通知事件包括传入的通知、用户对通知的交互操作（可以是点击通知，或通过[通知类别](./notifications.md#manage-notification-categories-interactive-notifications)与之交互），以及通知可能被丢弃的少见情况。

[推送通知行为](https://docs.expo.dev/push-notifications/what-you-need-to-know.md#push-notification-behaviors)一节中介绍并记录了几个监听器。

## 无头（后台）通知

参见[你需要了解的内容](https://docs.expo.dev/push-notifications/what-you-need-to-know.md)指南中关于无头后台通知的[定义](https://docs.expo.dev/push-notifications/what-you-need-to-know.md#headless-background-notifications)。

要在应用处于后台或未运行时处理通知，你需要执行以下操作：

-   将 `expo-task-manager` 包添加到项目中。
-   [配置后台通知](./notifications.md#background-notification-configuration)。
-   在应用代码中设置一个[后台任务](./notifications.md#registertaskasynctaskname)，在收到通知时运行。

然后发送一条满足以下条件的推送通知：

-   只包含 `data` 键（没有 `title`、`body`）
-   对 iOS 设置 `contentAvailable: true` —— 参见 [Expo 推送通知服务载荷格式](https://docs.expo.dev/push-notifications/sending-notifications.md#message-request-format)

### 后台通知配置 

要在 iOS 上使用无头（后台）推送通知，应用 **Info.plist** 文件的 `UIBackgroundModes` 数组中需要包含 `remote-notification` 值。

**如果你使用 [CNG](../../../workflow/continuous-native-generation.md)**，请将 config plugin 的 [`enableBackgroundRemoteNotifications` 属性](./notifications.md#configurable-properties)设置为 true，prebuild 会自动应用正确的配置。

#### 在 iOS 上手动配置 UIBackgroundModes

如果你不使用 Continuous Native Generation（[CNG](../../../workflow/continuous-native-generation.md)），或者你使用的是原生 iOS 项目，那么你需要在 **Expo.plist** 文件中添加以下内容：

```xml ios/project-name/Supporting/Expo.plist
<key>UIBackgroundModes</key>
<array>
  <string>remote-notification</string>
</array>
```

## 附加信息

### 设置自定义通知声音

要为应用添加自定义推送通知声音，请把 `expo-notifications` 插件添加到 **app.json** 文件中，然后在 `sounds` 键下提供可用作自定义通知声音的声音文件本地路径数组。这些本地路径是相对于你的项目的。

```json app.json
{
  "expo": {
    "plugins": [
      [
        "expo-notifications",
        {
          "sounds": ["local/path/to/mySoundFile.wav"]
        }
      ]
    ]
  }
}
```

构建应用之后，这些文件数组即可在 [`NotificationContentInput`](./notifications.md#notificationcontentinput) 和 [`NotificationChannelInput`](./notifications.md#notificationchannelinput) 中使用。你只需提供基础文件名。以下是使用上述配置的示例：

```ts
await Notifications.setNotificationChannelAsync('new_emails', {
  name: 'E-mail notifications',
  importance: Notifications.AndroidImportance.HIGH,
  sound: 'mySoundFile.wav', // Provide ONLY the base filename
});

await Notifications.scheduleNotificationAsync({
  content: {
    title: "You've got mail! 📬",
    sound: 'mySoundFile.wav', // Provide ONLY the base filename
  },
  trigger: {
    type: Notifications.SchedulableTriggerInputTypes.TIME_INTERVAL,
    seconds: 2,
    channelId: 'new_emails',
  },
});
```

如果你愿意，也可以手动把通知文件添加到 Android 和 iOS 项目中：

#### 在 Android 上手动添加通知声音

在 Android 8.0+ 上，为通知播放自定义声音不仅仅是在 `NotificationContentInput` 上设置 `sound` 属性。你还需要用合适的 `sound` 配置 `NotificationChannel`，并在发送/安排通知时使用该渠道。

要让下面的示例生效，你需要把 **email_sound.wav** 文件放在 **android/app/src/main/res/raw/** 中。

```ts
// Prepare the notification channel
await Notifications.setNotificationChannelAsync('new_emails', {
  name: 'E-mail notifications',
  importance: Notifications.AndroidImportance.HIGH,
  sound: 'email_sound.wav', // <- for Android 8.0+, see channelId property below
});

// Eg. schedule the notification
await Notifications.scheduleNotificationAsync({
  content: {
    title: "You've got mail! 📬",
    body: 'Open the notification to read them all',
    sound: 'email_sound.wav', // <- for Android below 8.0
  },
  trigger: {
    type: Notifications.SchedulableTriggerInputTypes.TIME_INTERVAL,
    seconds: 2,
    channelId: 'new_emails', // <- for Android 8.0+, see definition above
  },
});
```

#### 在 iOS 上手动添加通知声音

在 iOS 上，只需把声音文件放入你的 Xcode 项目（见下方截图），然后在 `NotificationContentInput` 中指定该声音文件，如下所示：

```ts
await Notifications.scheduleNotificationAsync({
  content: {
    title: "You've got mail! 📬",
    body: 'Open the notification to read them all',
    sound: 'notification.wav',
  },
  trigger: {
    // ...
  },
});
```

图片：Xcode 项目组织器中应用资源内的 notification.wav 文件

### 推送通知载荷规范

参见[消息请求格式](https://docs.expo.dev/push-notifications/sending-notifications.md#message-request-format)。

### 管理交互式通知的通知类别

通知类别允许你创建交互式推送通知，使用户可以通过按钮或文本回复直接响应传入的通知。类别定义了一组用户可以执行的操作，然后在 [`NotificationContent`](./notifications.md#notificationcontent) 中指定 `categoryIdentifier`，即可把这些操作应用到通知上。

图片：Android 和 iOS 上通知类别的示意图

在 iOS 上，通知类别还允许你进一步自定义通知。对于每个类别，你可以设置用户可执行的交互操作，并配置诸如当用户禁用应用的通知预览时显示的占位文本等内容。

## 平台特定指南

### 处理通知渠道 

从 Android 8.0（API 级别 26）开始，所有通知都必须分配到某个渠道。对于每个渠道，你可以设置应用于该渠道中所有通知的视觉和听觉行为。随后，用户可以更改这些设置，并决定你的应用中哪些通知渠道应当具有打扰性或者完全可见，正如 [Android 开发者文档](https://developer.android.com/training/notify-user/channels)所述。

如果你未指定通知渠道，`expo-notifications` 会为你创建一个名为 **Miscellaneous** 的备用渠道。我们建议你始终为应用确保设置名称具有描述性的合适渠道，并始终向这些渠道发送通知。

> 对于不支持此功能的平台（8.0（26）版本以下的 Android 和 iOS），调用这些方法不会产生任何效果（no-op）。

### 自定义通知图标和颜色 

你可以配合 [Expo Prebuild](../../../workflow/continuous-native-generation.md)，使用 [`expo-notifications` config plugin](./notifications.md#configurable-properties) 在项目中配置通知的 `icon` 和 `color` 键。这些是构建时设置，因此你需要使用 `eas build -p android` 或 `npx expo run:android` 重新编译原生 Android 应用才能看到更改。

对于通知图标，请务必遵循 [Google 的设计准则](https://m2.material.io/design/iconography/product-icons.html#design-principles)（图标必须是带透明背景的全白图案），否则它可能无法按预期显示。

你也可以在 [`NotificationContentInput`](./notifications.md#notificationcontentinput) 的 `color` 属性下直接为**单个通知**设置自定义通知颜色。

## API

```js
import * as Notifications from 'expo-notifications';
```

## 获取推送通知令牌

### `addPushTokenListener(listener)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | [PushTokenListener](./notifications.md#pushtokenlistenertoken) | 一个接受推送令牌作为参数的函数，每当推送令牌发生变化时都会被调用。 |

  

在少数情况下，推送令牌可能会在应用运行期间被推送通知服务更换。当令牌被轮换时，旧令牌会失效，向它发送通知将会失败。推送令牌监听器可以让你通过立即向后端注册新令牌来妥善处理这种情况。

返回值：`EventSubscription`

一个 [`EventSubscription`](./notifications.md#eventsubscription) 对象表示对所提供监听器的订阅。

示例

```jsx
import React from 'react';
import * as Notifications from 'expo-notifications';

import { registerDevicePushTokenAsync } from '../api';

export default function App() {
  React.useEffect(() => {
    const subscription = Notifications.addPushTokenListener(registerDevicePushTokenAsync);
    return () => subscription.remove();
  }, []);

  return (
    // Your app content
  );
}
```

### `getDevicePushTokenAsync()`

支持的平台：Android, iOS。

返回一个原生 FCM、APNs 令牌，或一个可与其它推送通知服务配合使用的 [`PushSubscription` 数据](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription)。

返回值：`Promise<DevicePushToken>`

### `getExpoPushTokenAsync(options)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `options`(optional) | [ExpoPushTokenOptions](./notifications.md#expopushtokenoptions) | 允许你传入推送通知配置的对象。默认值：`{}` |

  

返回一个 Expo 令牌，可用于通过 Expo 的推送通知服务向设备发送推送通知。

此方法会向 Expo 的服务器发起请求。在请求本身失败的情况下（例如设备离线、网络超时或其它 HTTPS 请求失败），该请求可能被拒绝。要为你的用户提供离线支持，你应该对此方法使用 `try/catch`，并实现重试逻辑，以便在设备恢复在线后再次尝试获取推送令牌。

如果[应用配置](../../../workflow/configuration.md)中没有项目 ID，且未设置 `options.projectId`，此方法会以 `ERR_NOTIFICATIONS_NO_EXPERIENCE_ID` 错误拒绝。参见 [`ExpoPushTokenOptions`](./notifications.md#expopushtokenoptions)。

> 为了让 Expo 的后端能够向你的应用发送通知，你需要向它提供推送通知密钥。更多信息请参阅推送通知设置中的[凭证](https://docs.expo.dev/push-notifications/push-notifications-setup.md#get-credentials-for-development-builds)。

返回值：`Promise<ExpoPushToken>`

返回一个 `Promise`，其解析结果是一个表示所获取推送令牌的对象。

示例

```ts
import * as Notifications from 'expo-notifications';

export async function registerForPushNotificationsAsync(userId: string) {
  const expoPushToken = await Notifications.getExpoPushTokenAsync({
   projectId: 'your-project-id',
  });

  await fetch('https://example.com/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      userId,
      expoPushToken,
    }),
  });
}
```

## 监听通知事件

### `addNotificationReceivedListener(listener)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | (event: [Notification](./notifications.md#notification)) => void | 一个接受通知（[`Notification`](./notifications.md#notification)）作为参数的函数。 |

  

由该方法注册的监听器会在应用运行期间收到通知时被调用。

返回值：`EventSubscription`

一个 [`EventSubscription`](./notifications.md#eventsubscription) 对象表示对所提供监听器的订阅。

示例

```jsx
import React from 'react';
import * as Notifications from 'expo-notifications';

export default function App() {
  React.useEffect(() => {
    const subscription = Notifications.addNotificationReceivedListener(notification => {
      console.log(notification);
    });
    return () => subscription.remove();
  }, []);

  return (
    // Your app content
  );
}
```

### `addNotificationResponseReceivedListener(listener)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | (event: [NotificationResponse](./notifications.md#notificationresponse)) => void | 一个接受通知响应（[`NotificationResponse`](./notifications.md#notificationresponse)）作为参数的函数。 |

  

由该方法注册的监听器会在用户与通知交互（例如点击它）时被调用。

返回值：`EventSubscription`

一个 [`EventSubscription`](./notifications.md#eventsubscription) 对象表示对所提供监听器的订阅。

示例

```jsx
import React from 'react';
import { Linking } from 'react-native';
import * as Notifications from 'expo-notifications';

export default function Container() {
  React.useEffect(() => {
    const subscription = Notifications.addNotificationResponseReceivedListener(response => {
      const url = response.notification.request.content.data.url;
      Linking.openURL(url);
    });
    return () => subscription.remove();
  }, []);

  return (
    // Your app content
  );
}
```

### `addNotificationsDroppedListener(listener)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `listener` | `() => void` | 一个回调函数。 |

  

由该方法注册的监听器会在服务器丢弃了部分通知时被调用。仅适用于我们在 Android 上用作通知服务的 Firebase Cloud Messaging。它对应于 `onDeletedMessages()` 回调。更多信息可在 [Firebase 文档](https://firebase.google.com/docs/cloud-messaging/android/receive#override-ondeletedmessages)中找到。

返回值：`EventSubscription`

一个 [`EventSubscription`](./notifications.md#eventsubscription) 对象表示对所提供监听器的订阅。

### `useLastNotificationResponse()`

支持的平台：Android, iOS。

一个 React hook，返回最近一次收到的通知响应（通知响应指用户与通知的交互，例如点击它）。

要清除最后一条通知响应，请使用 [`clearLastNotificationResponseAsync()`](./notifications.md#notificationsclearlastnotificationresponseasync)。

> 如果你不想使用 hook，可以改用 `Notifications.getLastNotificationResponseAsync()`。

返回值：`MaybeNotificationResponse`

该 hook 可能返回以下三种类型/值之一：

-   `undefined` —— 在我们确定该返回什么之前，
-   `null` —— 如果尚未收到任何通知响应，
-   一个 [`NotificationResponse`](./notifications.md#notificationresponse) 对象 —— 如果收到了通知响应。

示例

通过打开一个可以放入通知 `data` 中的 URL 来响应通知点击（打开 URL 是你的责任，不属于 `expo-notifications` API 的一部分）：

```jsx
import * as Notifications from 'expo-notifications';
import { Linking } from 'react-native';

export default function App() {
  const lastNotificationResponse = Notifications.useLastNotificationResponse();
  React.useEffect(() => {
    if (
      lastNotificationResponse &&
      lastNotificationResponse.notification.request.content.data.url &&
      lastNotificationResponse.actionIdentifier === Notifications.DEFAULT_ACTION_IDENTIFIER
    ) {
      Linking.openURL(lastNotificationResponse.notification.request.content.data.url);
    }
  }, [lastNotificationResponse]);
  return (
    // Your app content
  );
}
```

## 在应用运行时展示传入的通知

### `setNotificationHandler(handler)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `handler` | [NotificationHandler](./notifications.md#notificationhandler) \| null | 单个参数，应为 `null` 或一个 [`NotificationHandler`](./notifications.md#notificationhandler) 对象。传入 `null` 会移除处理器，于是 `expo-notifications` 不再决定是否显示传入的通知。在 Android 上，此时应用处于前台时通知不会被显示。在 iOS 上，该决定会交给其它库可能设置的 `UNUserNotificationCenterDelegate`，如果没有设置，则通知不会被显示。 |

  

当应用运行时收到通知，使用此函数可以设置一个回调来决定是否向用户显示该通知。

当收到通知时，会以传入的通知作为参数调用 `handleNotification`。该函数应在 3 秒内返回一个行为对象，否则通知将被展示。如果通知被成功处理，会以通知的标识符调用 `handleSuccess`，否则（或超时）会调用 `handleError`。

在应用设置处理器之前，以及所设置的处理器未能及时响应时，通知会以横幅、通知列表、声音以及通知自带的角标形式显示。

返回值：`void`

示例

```jsx
import * as Notifications from 'expo-notifications';

Notifications.setNotificationHandler({
  handleNotification: async () => ({
    shouldShowBanner: true,
    shouldShowList: true,
    shouldPlaySound: false,
    shouldSetBadge: false,
  }),
});
```

## 在收到传入通知时运行 JavaScript

### `registerTaskAsync(taskName)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 你作为 `taskName` 参数传给 `TaskManager.defineTask` 的字符串。 |

  

调用 `registerTaskAsync` 可设置一个回调（任务），在应用处于前台、后台或已终止时收到通知后运行。仅在 Android 上，当应用处于后台或已终止时，该任务还会在用户点击通知操作时运行。当应用已终止时，只有[无头后台通知](https://docs.expo.dev/push-notifications/what-you-need-to-know.md#headless-background-notifications)会触发任务执行。不过，操作系统在某些情况下可能决定不把通知投递给你的应用（例如设备在 Android 上处于 Doze 模式，或你发送了太多通知 —— Apple 建议不要[“每小时发送超过两三条”](https://developer.apple.com/documentation/usernotifications/pushing-background-updates-to-your-app#overview)）。

在底层，此函数通过 `expo-task-manager` 运行。你**必须**先用 [`TaskManager.defineTask`](./task-manager.md#taskmanagerdefinetasktaskname-taskexecutor) 定义任务，并用 `registerTaskAsync` 注册它。

请确保在应用的 JS 模块作用域中定义并注册该任务，且该模块被应用尽早引用（例如在 `index.ts` 文件中）——参见这个[示例](https://github.com/expo/expo/blob/main/apps/notification-tester/index.ts#L2)。`expo-task-manager` 会在后台加载应用的 JS bundle 并执行该任务，以及因引用任何 JS 模块而可能产生的副作用。

用 `TaskManager.defineTask` 定义的回调函数会收到一个包含以下字段的对象：

-   `data`：由 FCM（Android）或 APNs（iOS）投递的远程载荷。详情参见 [`NotificationTaskPayload`](./notifications.md#notificationtaskpayload)。
-   `executionInfo`：与任务相关的附加信息的 JSON 对象，包括 `taskName`。
-   `error`：在推送通知任务中，此字段应始终为 undefined。

在回调函数中，你可以返回一个 [`BackgroundNotificationResult`](./notifications.md#backgroundnotificationtaskresult) 值，以指示 iOS 上后台获取操作的结果。

请注意，console.log 语句可能不适合用于调试后台任务，因为取决于平台和应用状态，输出可能不可见。

返回值：`Promise<null>`

示例

```ts
import * as TaskManager from 'expo-task-manager';
import * as Notifications from 'expo-notifications';

const BACKGROUND_NOTIFICATION_TASK = 'BACKGROUND-NOTIFICATION-TASK';

TaskManager.defineTask<Notifications.NotificationTaskPayload>(BACKGROUND_NOTIFICATION_TASK, ({ data, executionInfo, error }) => {
  console.log('Received a notification task payload!');
  const isNotificationResponse = 'actionIdentifier' in data;
  if (isNotificationResponse) {
    // Do something with the notification response from user
  } else {
    // Do something with the data from notification that was received
  }
  return BackgroundNotificationResult.NoData
});

Notifications.registerTaskAsync(BACKGROUND_NOTIFICATION_TASK);
```

### `unregisterTaskAsync(taskName)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `taskName` | `string` | 你作为 `taskName` 参数传给 `registerTaskAsync` 的字符串。 |

  

用于注销通过 `registerTaskAsync` 方法注册的任务。

返回值：`Promise<null>`

## 获取与通知相关权限的信息

### `getExactAlarmPermissionsAsync()`

支持的平台：Android。

检查应用是否可以安排精确闹钟。没有面向用户的效果。在没有该权限的情况下，已安排的通知会在近似时间到达，且 `delivery: 'alarmClock'` 会回退到 `'bestEffort'`。

Android 14（API 级别 34）及更高版本默认会拒绝新安装应用的该权限。在 Android 12（API 级别 31）以下，它始终被授予；在 Android 13（API 级别 33）及更高版本上，对于声明了 `android.permission.USE_EXACT_ALARM` 的应用也始终被授予。

返回值：`Promise<PermissionResponse>`

权限响应。如果权限被拒绝且应用未声明 `android.permission.SCHEDULE_EXACT_ALARM`，则 `canAskAgain` 为 `false`。在 iOS 和 web 上，响应始终为已授予。

### `getPermissionsAsync()`

支持的平台：Android, iOS。

调用此函数会检查当前与通知相关的权限设置。它可用于验证应用当前是否被允许显示提醒、播放声音等。调用它没有面向用户的效果。

返回值：`Promise<NotificationPermissionsStatus>`

它返回一个 `Promise`，解析为一个表示权限设置的对象（[`NotificationPermissionsStatus`](./notifications.md#notificationpermissionsstatus)）。在 iOS 上，请确保[正确解读权限响应](./notifications.md#interpret-the-ios-permissions-response)。

示例

```ts
import * as Notifications from 'expo-notifications';

export async function allowsNotificationsAsync() {
  const settings = await Notifications.getPermissionsAsync();
  return (
    settings.granted || settings.ios?.status === Notifications.IosAuthorizationStatus.PROVISIONAL
  );
}
```

### `requestExactAlarmPermissionsAsync()`

支持的平台：Android。

打开系统设置界面，用户可在其中允许精确闹钟，并在用户返回应用时解析。如果权限已授予则立即解析，包括在 Android 12（API 级别 31）以下。如果应用未声明 `android.permission.SCHEDULE_EXACT_ALARM` 则拒绝。请通过应用配置中的 [`android.permissions`](../config/app.md#permissions) 属性声明它。

> **注意：** 如果用户在设置界面中撤销了该权限，Android 会重启应用，且该 `Promise` 永远不会解析。请在下次启动时调用 [`getExactAlarmPermissionsAsync`](./notifications.md#getexactalarmpermissionsasync)。

返回值：`Promise<PermissionResponse>`

权限响应。在 iOS 和 web 上，响应始终为已授予。

### `requestPermissionsAsync(permissions)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `permissions`(optional) | [NotificationPermissionsRequest](./notifications.md#notificationpermissionsrequest) | 表示请求范围配置的对象。 |

  

根据请求提示用户授予通知权限。**请求默认会要求用户允许显示提醒、设置角标数量并播放声音**。

返回值：`Promise<NotificationPermissionsStatus>`

它返回一个 Promise，解析为一个表示权限设置的对象（[`NotificationPermissionsStatus`](./notifications.md#notificationpermissionsstatus)）。在 iOS 上，请确保[正确解读权限响应](./notifications.md#interpret-the-ios-permissions-response)。

示例

```ts
import * as Notifications from 'expo-notifications';

export function requestPermissionsAsync() {
  return Notifications.requestPermissionsAsync({
    ios: {
      allowAlert: true,
      allowBadge: true,
      allowSound: true,
    },
  });
}
```

## 管理应用图标角标

### `getBadgeCountAsync()`

支持的平台：Android, iOS。

获取当前设置为设备主屏幕上应用图标角标的数字。值为 `0` 表示不显示角标。

> **注意：** 并非所有 Android 启动器都支持应用角标。如果启动器不支持图标角标，该方法将始终解析为 `0`。

返回值：`Promise<number>`

返回一个 Promise，解析为一个表示应用图标当前角标的数字。

### `setBadgeCountAsync(badgeCount, options)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `badgeCount` | `number` | 应显示在角标上的数字。值为 `0` 会清除角标。 |
| `options`(optional) | `SetBadgeCountOptions` | 用于配置所应用行为的选项对象。 |

  

将应用图标的角标设置为指定数字。将其设置为 `0` 会清除角标。在 iOS 上，此方法要求你已通过 [`requestPermissionsAsync`](./notifications.md#requestpermissionsasyncpermissions) 请求用户授予 `allowBadge` 权限，否则它会自动返回 `false`。

> **注意：** 并非所有 Android 启动器都支持应用角标。如果启动器不支持图标角标，该方法将解析为 `false`。

返回值：`Promise<boolean>`

它返回一个 Promise，解析为一个布尔值，表示设置角标是否成功。

## 安排通知

### `cancelAllScheduledNotificationsAsync()`

支持的平台：Android, iOS。

取消所有已安排的通知。

返回值：`Promise<void>`

一个 Promise，在所有已安排的通知被成功取消后解析，或者在没有已安排的通知时解析。

### `cancelScheduledNotificationAsync(identifier)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `identifier` | `string` | 通知被安排时 `scheduleNotificationAsync` 方法所解析得到的通知标识符。 |

  

取消单个已安排的通知。给定 ID 的已安排通知将不会触发。

返回值：`Promise<void>`

一个 Promise，在已安排的通知被成功取消后解析，或者对给定标识符没有已安排的通知时解析。

示例

```ts
import * as Notifications from 'expo-notifications';

async function scheduleAndCancel() {
  const identifier = await Notifications.scheduleNotificationAsync({
    content: {
      title: 'Hey!',
    },
    trigger: { seconds: 60, repeats: true },
  });
  await Notifications.cancelScheduledNotificationAsync(identifier);
}
```

### `getAllScheduledNotificationsAsync()`

支持的平台：Android, iOS。

获取所有已安排通知的信息。

返回值：`Promise<NotificationRequest[]>`

返回一个 Promise，解析为一个由符合 [`Notification`](./notifications.md#notification) 接口的对象组成的数组。

### `getNextTriggerDateAsync(trigger)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `trigger` | [SchedulableNotificationTriggerInput](./notifications.md#schedulablenotificationtriggerinput) | 你想查询下一次触发日期的可安排通知触发器（类型为 [`SchedulableNotificationTriggerInput`](./notifications.md#schedulablenotificationtriggerinput)）。 |

  

允许你查询给定的通知触发器输入下一次将在何时触发。

返回值：`Promise<number | null>`

如果返回值为 `null`，该通知将不会被触发。否则，返回值是通知将被触发的 Unix 时间戳（毫秒）。

示例

```ts
import * as Notifications from 'expo-notifications';

async function logNextTriggerDate() {
  try {
    const nextTriggerDate = await Notifications.getNextTriggerDateAsync({
      hour: 9,
      minute: 0,
    });
    console.log(nextTriggerDate === null ? 'No next trigger date' : new Date(nextTriggerDate));
  } catch (e) {
    console.warn(`Couldn't have calculated next trigger date: ${e}`);
  }
}
```

### `scheduleNotificationAsync(request)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `request` | [NotificationRequestInput](./notifications.md#notificationrequestinput) | 描述要触发的通知的对象。 |

  

安排一个在未来触发的通知。

> **注意：** 这并不意味着通知在触发时就会被展示。要让通知被展示，你必须用 [`setNotificationHandler`](./notifications.md#setnotificationhandlerhandler) 设置一个会返回合适通知行为的通知处理器。更多信息参见下面的示例。

返回值：`Promise<string>`

返回一个 Promise，解析为一个字符串，即通知标识符，你之后可以用它来取消通知或识别传入的通知。

示例

#### 安排一个从现在起一分钟后触发一次的通知

```ts
import * as Notifications from 'expo-notifications';

Notifications.scheduleNotificationAsync({
  content: {
    title: "Time's up!",
    body: 'Change sides!',
  },
  trigger: {
    type: Notifications.SchedulableTriggerInputTypes.TIME_INTERVAL,
    seconds: 60,
  },
});
```

#### 安排一个每 20 分钟重复触发的通知

```ts
import * as Notifications from 'expo-notifications';

Notifications.scheduleNotificationAsync({
  content: {
    title: 'Remember to drink water!',
  },
  trigger: {
    type: Notifications.SchedulableTriggerInputTypes.TIME_INTERVAL,
    seconds: 60 * 20,
    repeats: true,
  },
});
```

#### 安排一个在下一小时开始时触发一次的通知

```ts
import * as Notifications from 'expo-notifications';

const date = new Date(Date.now() + 60 * 60 * 1000);
date.setMinutes(0);
date.setSeconds(0);

Notifications.scheduleNotificationAsync({
  content: {
    title: 'Happy new hour!',
  },
  trigger: {
    type: Notifications.SchedulableTriggerInputTypes.DATE,
    date
  },
});
```

## 关闭通知

### `dismissAllNotificationsAsync()`

支持的平台：Android, iOS。

移除所有显示在通知栏（通知中心）中的应用通知。

返回值：`Promise<void>`

一个 Promise，在关闭通知的请求被成功派发到通知管理器后解析。

### `dismissNotificationAsync(notificationIdentifier)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `notificationIdentifier` | `string` | 通知标识符，可通过 `setNotificationHandler` 方法或在用 `addNotificationReceivedListener` 添加的监听器中获取。 |

  

移除显示在通知栏（通知中心）中的通知。

返回值：`Promise<void>`

一个 Promise，在关闭该通知的请求被成功派发到通知管理器后解析。

### `getPresentedNotificationsAsync()`

支持的平台：Android, iOS。

获取所有当前位于通知栏（通知中心）中的通知的信息。

> 此方法在 6.0（API 级别 23）以下的 Android 上不受支持 —— 在这些设备上它会解析为空数组。

返回值：`Promise<Notification[]>`

一个 Promise，解析为当前位于通知栏（通知中心）中的通知列表（[`Notification`](./notifications.md#notification)）。

## 管理通知渠道（Android 专用）

### `deleteNotificationChannelAsync(channelId)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `channelId` | `string` | 渠道标识符。 |

  

移除该通知渠道。

返回值：`Promise<void>`

一个 Promise，在渠道被移除后解析（或对给定标识符不存在渠道时解析）。

### `deleteNotificationChannelGroupAsync(groupId)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `groupId` | `string` | 渠道组标识符。 |

  

移除该通知渠道组以及属于它的所有通知渠道。

返回值：`Promise<void>`

一个 Promise，在渠道组被移除后解析（或对给定标识符不存在渠道组时解析）。

### `getNotificationChannelAsync(channelId)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `channelId` | `string` | 渠道的标识符。 |

  

获取单个通知渠道的信息。

返回值：`Promise<NotificationChannel | null>`

一个 Promise，解析为渠道对象（类型为 [`NotificationChannel`](./notifications.md#notificationchannel)），或者如果该标识符没有找到任何渠道，则解析为 `null`。在不支持通知渠道的平台上，它始终解析为 `null`。

### `getNotificationChannelGroupAsync(groupId)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `groupId` | `string` | 渠道组的标识符。 |

  

获取单个通知渠道组的信息。

返回值：`Promise<NotificationChannelGroup | null>`

一个 Promise，解析为渠道组对象（类型为 [`NotificationChannelGroup`](./notifications.md#notificationchannelgroup)），或者如果该标识符没有找到任何渠道组，则解析为 `null`。在不支持通知渠道的平台上，它始终解析为 `null`。

### `getNotificationChannelGroupsAsync()`

支持的平台：Android。

获取所有已知通知渠道组的信息。

返回值：`Promise<NotificationChannelGroup[]>`

一个 Promise，解析为一个渠道组数组。在不支持通知渠道组的平台上，它始终解析为空数组。

### `getNotificationChannelsAsync()`

支持的平台：Android。

获取所有已知通知渠道的信息。

返回值：`Promise<NotificationChannel[]>`

一个 Promise，解析为一个渠道数组。在不支持通知渠道的平台上，它始终解析为空数组。

### `setNotificationChannelAsync(channelId, channel)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `channelId` | `string` | 渠道标识符。 |
| `channel` | [NotificationChannelInput](./notifications.md#notificationchannelinput) | 表示渠道配置的对象。 |

  

将渠道配置分配给指定名称的渠道（必要时创建它）。此方法让你可以把给定的通知渠道分配到某个通知渠道组。

> **注意：** 渠道创建之后，你只能修改它的名称和描述。此限制由 Android 操作系统施加。

> **注意：** 要让某些设置在所有 Android 版本上生效，可能需要同时在单个通知及其对应的通知渠道上重复该配置。

例如，要让通知在 **8.0 以下**的 Android 版本上播放自定义声音，必须在通知上设置自定义通知声音（通过 [`NotificationContentInput`](./notifications.md#notificationcontentinput)）；而要自定义声音在 **8.0 以上**的 Android 版本上播放，相关通知渠道必须配置自定义声音（通过 [`NotificationChannelInput`](./notifications.md#notificationchannelinput)）。更多信息参见[在 Android 上设置自定义通知声音](./notifications.md#set-custom-notification-sounds)。

返回值：`Promise<NotificationChannel | null>`

一个 Promise，解析为描述被修改渠道的对象（类型为 [`NotificationChannel`](./notifications.md#notificationchannel)），或者如果平台不支持通知渠道，则解析为 `null`。

### `setNotificationChannelGroupAsync(groupId, group)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `groupId` | `string` | 渠道组的标识符。 |
| `group` | [NotificationChannelGroupInput](./notifications.md#notificationchannelgroupinput) | 表示渠道组配置的对象。 |

  

将渠道组配置分配给指定名称的渠道组（必要时创建它）。

返回值：`Promise<NotificationChannelGroup | null>`

一个 `Promise`，解析为描述被修改渠道组的对象（类型为 [`NotificationChannelGroup`](./notifications.md#notificationchannelgroup)），或者如果平台不支持通知渠道，则解析为 `null`。

## 管理通知类别（交互式通知）

### `deleteNotificationCategoryAsync(identifier)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `identifier` | `string` | 创建类别时初始提供给 `setNotificationCategoryAsync` 的标识符。 |

  

删除与所提供标识符关联的类别。

返回值：`Promise<boolean>`

一个 Promise，如果类别被成功删除则解析为 `true`，否则解析为 `false`。此方法返回 `false` 的一个例子是你尝试删除一个不存在的类别。

### `getNotificationCategoriesAsync()`

支持的平台：Android, iOS。

获取所有已知通知类别的信息。

返回值：`Promise<NotificationCategory[]>`

一个 Promise，解析为一个由 `NotificationCategory` 组成的数组。在不支持通知渠道的平台上，它始终解析为空数组。

### `setNotificationCategoryAsync(identifier, actions, options)`

支持的平台：Android, iOS。

| Parameter | Type | Description |
| --- | --- | --- |
| `identifier` | `string` | 作为此类别 ID 关联的字符串。你将在 [`NotificationContent`](./notifications.md#notificationcontent) 中把它作为 `categoryIdentifier` 传入，以将通知与此类别关联。不要在类别标识符中使用 : 或 - 字符。如果使用了，类别可能无法按预期工作。 |
| `actions` | [NotificationAction[]](https://docs.expo.dev/versions/latest/sdk/notifications.md#notificationaction) | 一个由 [`NotificationAction`](./notifications.md#notificationaction) 组成的数组，用于描述与此类别关联的操作。 |
| `options`(optional) | [NotificationCategoryOptions](./notifications.md#notificationcategoryoptions) | 一个可选的、用于此类别的附加配置选项对象。 |

  

设置新的通知类别。

返回值：`Promise<NotificationCategory>`

一个 Promise，解析为你刚刚创建的类别。

## 常量

### `Notifications.DEFAULT_ACTION_IDENTIFIER`

支持的平台：Android, iOS。

类型：`'expo.modules.notifications.actions.DEFAULT'`

## 方法

### `Notifications.clearLastNotificationResponse()`

支持的平台：Android, iOS。

清除最近一次收到的通知响应。可用于应用根据通知响应选择路由，而在响应已被处理之后又不希望继续选择该路由的情况。

如果某个组件正在使用 [`useLastNotificationResponse`](./notifications.md#uselastnotificationresponse) hook，此调用还会清除该 hook 返回的值。

返回值：`void`

> **已废弃：** 请改用 `clearLastNotificationResponse`。

### `Notifications.clearLastNotificationResponseAsync()`

支持的平台：Android, iOS。

清除最近一次收到的通知响应。可用于应用根据通知响应选择路由，而在响应已被处理之后又不希望继续选择该路由的情况。

如果某个组件正在使用 [`useLastNotificationResponse`](./notifications.md#uselastnotificationresponse) hook，此调用还会清除该 hook 返回的值。

返回值：`Promise<void>`

一个 promise，在原生调用成功时解析。

### `Notifications.getLastNotificationResponse()`

支持的平台：Android, iOS。

获取最近一次收到的通知响应（通知响应指用户与通知的交互，例如点击它）。

-   `null` —— 如果尚未收到任何通知响应
-   一个 [`NotificationResponse`](./notifications.md#notificationresponse) 对象 —— 如果收到了通知响应

返回值：`NotificationResponse | null`

> **已废弃：** 请改用 `getLastNotificationResponse`。

### `Notifications.getLastNotificationResponseAsync()`

支持的平台：Android, iOS。

获取最近一次收到的通知响应（通知响应指用户与通知的交互，例如点击它）。

-   `null` —— 如果尚未收到任何通知响应
-   一个 [`NotificationResponse`](./notifications.md#notificationresponse) 对象 —— 如果收到了通知响应

返回值：`Promise<NotificationResponse | null>`

### `Notifications.subscribeToTopicAsync(topic)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `topic` | `string` | 要订阅的主题名称。 |

  

让设备订阅某个推送通知主题。这使设备能够接收发送到该主题的通知。

返回值：`Promise<null>`

一个 Promise，在设备订阅该主题后解析为 `null`。

### `Notifications.unregisterForNotificationsAsync()`

支持的平台：Android, iOS。

返回值：`Promise<void>`

### `Notifications.unsubscribeFromTopicAsync(topic)`

支持的平台：Android。

| Parameter | Type | Description |
| --- | --- | --- |
| `topic` | `string` | 要取消订阅的主题名称。 |

  

让设备取消订阅某个推送通知主题。设备将不再接收发送到该主题的通知。

返回值：`Promise<null>`

一个 Promise，在设备取消订阅该主题后解析为 `null`。

## 接口

### `AudioAttributes`

支持的平台：Android。

| Property | Type | Description |
| --- | --- | --- |
| contentType | [AndroidAudioContentType](./notifications.md#androidaudiocontenttype) | - |
| flags | `{ enforceAudibility: boolean, requestHardwareAudioVideoSynchronization: boolean }` | - |
| usage | [AndroidAudioUsage](./notifications.md#androidaudiousage) | - |

### `BeaconRegion`

支持的平台：iOS。

继承：[Region](./notifications.md#region)

用于检测 iBeacon 设备存在的区域。基于 Core Location 的 [`CLBeaconRegion`](https://developer.apple.com/documentation/corelocation/clbeaconregion) 类。

| Property | Type | Description |
| --- | --- | --- |
| beaconIdentityConstraint(optional) | `{ major: number \| null, minor: number \| null, uuid: string }` | 定义信标区域的信标身份约束。 |
| major | `number \| null` | 定义信标区域的信标身份约束中的 major 值。 |
| minor | `number \| null` | 定义信标区域的信标身份约束中的 minor 值。 |
| notifyEntryStateOnDisplay | `boolean` | 一个布尔值，指示当设备显示屏亮起时 Core Location 是否发送信标通知。 |
| type | `'beacon'` | - |
| uuid(optional) | `string` | 定义信标区域的信标身份约束中的 UUID 值。 |

### `CalendarNotificationTrigger`

支持的平台：iOS。

与 [`UNCalendarNotificationTrigger`](https://developer.apple.com/documentation/usernotifications/uncalendarnotificationtrigger?language=objc) 相关的触发器。

| Property | Type | Description |
| --- | --- | --- |
| dateComponents | `{ calendar: string, day: number, era: number, hour: number, isLeapMonth: boolean, isRepeatedDay: boolean, minute: number, month: number, nanosecond: number, quarter: number, second: number, timeZone: string, weekday: number, weekdayOrdinal: number, weekOfMonth: number, weekOfYear: number, year: number, yearForWeekOfYear: number }` | - |
| repeats | `boolean` | - |
| type | `'calendar'` | - |

### `CircularRegion`

支持的平台：iOS。

继承：[Region](./notifications.md#region)

一个圆形地理区域，由中心点和半径指定。基于 Core Location 的 [`CLCircularRegion`](https://developer.apple.com/documentation/corelocation/clcircularregion) 类。

| Property | Type | Description |
| --- | --- | --- |
| center | `{ latitude: number, longitude: number }` | 该地理区域的中心点。 |
| radius | `number` | 定义该地理区域外边界的半径（以米为单位）。 |
| type | `'circular'` | - |

### `DailyNotificationTrigger`

支持的平台：Android。

与每日通知相关的触发器。

> 在 iOS 上，相同的功能将通过 `CalendarNotificationTrigger` 实现。

| Property | Type | Description |
| --- | --- | --- |
| delivery(optional) | [NotificationDelivery](./notifications.md#notificationdelivery) | - |
| hour | `number` | - |
| minute | `number` | - |
| type | `'daily'` | - |

### `EventSubscription`

支持的平台：Android, iOS。

一个订阅对象，可方便地从事件发射器中移除事件监听器。

EventSubscription 方法

### `remove()`

支持的平台：Android, iOS。

移除已为其创建订阅的事件监听器。调用此函数后，该监听器将不再从事件发射器接收任何事件。

返回值：`void`

### `ExpoPushToken`

支持的平台：Android, iOS。

一个在 `data` 字段中包含 Expo 推送令牌的对象。使用 `data` 中的值通过 Expo 通知服务发送通知。

| Property | Type | Description |
| --- | --- | --- |
| data | `string` | 所获取的推送令牌。 |
| type | `'expo'` | 始终设置为 `"expo"`。 |

### `ExpoPushTokenOptions`

支持的平台：Android, iOS。

| Property | Type | Description |
| --- | --- | --- |
| applicationId(optional) | `string` | 该令牌应归属的应用 ID。默认为 `expo-application` 暴露的 [`Application.applicationId`](./application.md#applicationapplicationid)。 |
| baseUrl(optional) | `string` | 端点 URL 覆盖。 |
| development(optional) | `boolean` | 支持的平台：iOS。在 iOS 上有两个推送通知服务：“sandbox”和“production”。这定义了推送令牌是否应与沙盒平台通知服务配合使用。默认为 `expo-application` 暴露的 [`Application.getIosPushNotificationServiceEnvironmentAsync()`](./application.md#applicationgetiospushnotificationserviceenvironmentasync) 或 `false`。大多数情况下你不需要自定义它。如果你不想安装 `expo-application` 但仍想使用沙盒 APNs，可能需要自定义它。 |
| deviceId(optional) | `string` | - |
| devicePushToken(optional) | [DevicePushToken](./notifications.md#devicepushtoken) | 用于在后端注册的设备推送令牌。默认为通过 [`getDevicePushTokenAsync()`](./notifications.md#getdevicepushtokenasync) 获取的令牌。 |
| projectId(optional) | `string` | 该令牌应归属的项目 ID。默认为 `expo-constants` 暴露的 [`Constants.easConfig.projectId`](./constants.md#easconfig)，然后是 `Constants.expoConfig.extra.eas.projectId`。如果两个值都未设置，[`getExpoPushTokenAsync()`](./notifications.md#getexpopushtokenasyncoptions) 会以 `ERR_NOTIFICATIONS_NO_EXPERIENCE_ID` 错误拒绝。这种情况下，此选项为必填。使用 Expo Build 时，该值会自动设置。不过**建议**手动设置它。配置好 Expo Build 后，你可以在 **app.json** 的 `extra.eas.projectId` 下找到该值。你可以把它复制粘贴到代码中。 |
| type(optional) | `string` | 请求体覆盖。 |
| url(optional) | `string` | 请求 URL 覆盖。 |

### `FirebaseRemoteMessage`

支持的平台：Android, iOS。

导致通知被投递到应用的一条 Firebase `RemoteMessage`。

| Property | Type | Description |
| --- | --- | --- |
| collapseKey | `string \| null` | - |
| data | `Record<string, string>` | - |
| from | `string \| null` | - |
| messageId | `string \| null` | - |
| messageType | `string \| null` | - |
| notification | [FirebaseRemoteMessageNotification](./notifications.md#firebaseremotemessagenotification) \| null | - |
| originalPriority | `number` | - |
| priority | `number` | - |
| sentTime | `number` | - |
| to | `string \| null` | - |
| ttl | `number` | - |

### `FirebaseRemoteMessageNotification`

支持的平台：Android, iOS。

| Property | Type | Description |
| --- | --- | --- |
| body | `string \| null` | - |
| bodyLocalizationArgs | `string[] \| null` | - |
| bodyLocalizationKey | `string \| null` | - |
| channelId | `string \| null` | - |
| clickAction | `string \| null` | - |
| color | `string \| null` | - |
| eventTime | `number \| null` | - |
| icon | `string \| null` | - |
| imageUrl | `string \| null` | - |
| lightSettings | `number[] \| null` | - |
| link | `string \| null` | - |
| localOnly | `boolean` | - |
| notificationCount | `number \| null` | - |
| notificationPriority | `number \| null` | - |
| sound | `string \| null` | - |
| sticky | `boolean` | - |
| tag | `string \| null` | - |
| ticker | `string \| null` | - |
| title | `string \| null` | - |
| titleLocalizationArgs | `string[] \| null` | - |
| titleLocalizationKey | `string \| null` | - |
| usesDefaultLightSettings | `boolean` | - |
| usesDefaultSound | `boolean` | - |
| usesDefaultVibrateSettings | `boolean` | - |
| vibrateTimings | `number[] \| null` | - |
| visibility | `number \| null` | - |

### `IosNotificationPermissionsRequest`

支持的平台：iOS。

iOS 平台上可用的权限请求配置。参见 Apple 关于 [`UNAuthorizationOptions`](https://developer.apple.com/documentation/usernotifications/unauthorizationoptions) 的文档以了解更多。

| Property | Type | Description |
| --- | --- | --- |
| allowAlert(optional) | `boolean` | 显示提醒的能力。 |
| allowBadge(optional) | `boolean` | 更新应用角标的能力。 |
| allowCriticalAlerts(optional) | `boolean` | 为临界提醒播放声音的能力。 |
| allowDisplayInCarPlay(optional) | `boolean` | 在 CarPlay 环境中显示通知的能力。 |
| allowProvisional(optional) | `boolean` | 临时向通知中心发布非打断性通知的能力。 |
| allowSound(optional) | `boolean` | 播放声音的能力。 |
| provideAppNotificationSettings(optional) | `boolean` | 一个选项，指示系统应显示一个用于应用内通知设置的按钮。 |

### `LocationNotificationTrigger`

支持的平台：iOS。

与 [`UNLocationNotificationTrigger`](https://developer.apple.com/documentation/usernotifications/unlocationnotificationtrigger?language=objc) 相关的触发器。

| Property | Type | Description |
| --- | --- | --- |
| region | [CircularRegion](./notifications.md#circularregion) \| [BeaconRegion](./notifications.md#beaconregion) | - |
| repeats | `boolean` | - |
| type | `'location'` | - |

### `MonthlyNotificationTrigger`

支持的平台：Android。

与每月通知相关的触发器。

> 在 iOS 上，相同的功能将通过 `CalendarNotificationTrigger` 实现。

| Property | Type | Description |
| --- | --- | --- |
| day | `number` | - |
| delivery(optional) | [NotificationDelivery](./notifications.md#notificationdelivery) | - |
| hour | `number` | - |
| minute | `number` | - |
| type | `'monthly'` | - |

### `NativeDevicePushToken`

支持的平台：Android, iOS。

| Property | Type | Description |
| --- | --- | --- |
| data | `string` | - |
| type | `'ios' \| 'android'` | - |

### `Notification`

支持的平台：Android, iOS。

一个表示在某个时间点由某个请求（[`NotificationRequest`](./notifications.md#notificationrequest)）触发的单条通知的对象。

| Property | Type | Description |
| --- | --- | --- |
| date | `number` | - |
| request | [NotificationRequest](./notifications.md#notificationrequest) | - |

### `NotificationAction`

支持的平台：Android, iOS。

| Property | Type | Description |
| --- | --- | --- |
| buttonTitle | `string` | 触发此操作的按钮标题。 |
| identifier | `string` | 标识此操作的唯一字符串。如果用户执行此操作（例如在系统的通知 UI 中选择此按钮），你的应用将通过 [`NotificationResponseReceivedListener`](./notifications.md#addnotificationresponsereceivedlistenerlistener) 收到该 `actionIdentifier`。 |
| options(optional) | `{ isAuthenticationRequired: boolean, isDestructive: boolean, opensAppToForeground: boolean }` | 表示附加配置选项的对象。 |
| textInput(optional) | `{ placeholder: string, submitButtonTitle: string }` | 如果提供该对象，将产生一个提示用户输入文本回复的按钮。 |

### `NotificationBehavior`

支持的平台：Android, iOS。

一个表示应应用于传入通知的行为的对象。在 Android 上，它会影响通知是否显示、是否播放声音以及优先级。在 iOS 上，它直接映射到 [`UNNotificationPresentationOptions`](https://developer.apple.com/documentation/usernotifications/unnotificationpresentationoptions)。

> 在 Android 上，设置 `shouldPlaySound: false` 会导致下拉通知提醒**不**显示，无论优先级如何。此设置还会覆盖你可能已配置的任何渠道专属声音。

| Property | Type | Description |
| --- | --- | --- |
| priority(optional) | [AndroidNotificationPriority](./notifications.md#androidnotificationpriority) | - |
| shouldPlaySound | `boolean` | - |
| shouldSetBadge | `boolean` | 支持的平台：iOS。 |
| shouldShowAlert(optional) | `boolean` | 已废弃：请改为指定 shouldShowBanner 和 / 或 shouldShowList。 |
| shouldShowBanner | `boolean` | - |
| shouldShowList | `boolean` | - |

### `NotificationCategory`

支持的平台：Android, iOS。

定义一组通知操作及其行为。类别允许你创建随通知一起显示的自定义操作按钮，使用户能够响应通知。

类别必须先通过 [`setNotificationCategoryAsync`](./notifications.md#setnotificationcategoryasyncidentifier-actions-options) 注册才能使用。在安排通知时，请在 [`NotificationContentInput.categoryIdentifier`](./notifications.md#notificationcontentinput) 字段中通过类别的 `identifier` 引用它。

| Property | Type | Description |
| --- | --- | --- |
| actions | [NotificationAction[]](https://docs.expo.dev/versions/latest/sdk/notifications.md#notificationaction) | - |
| identifier | `string` | - |
| options(optional) | [NotificationCategoryOptions](./notifications.md#notificationcategoryoptions) | - |

### `NotificationChannel`

支持的平台：Android。

一个表示通知渠道的对象。

| Property | Type | Description |
| --- | --- | --- |
| audioAttributes | [AudioAttributes](./notifications.md#audioattributes) | - |
| bypassDnd | `boolean` | - |
| description | `string \| null` | - |
| enableLights | `boolean` | - |
| enableVibrate | `boolean` | - |
| groupId(optional) | `string \| null` | - |
| id | `string` | - |
| importance | [AndroidImportance](./notifications.md#androidimportance) | - |
| lightColor | `string` | - |
| lockscreenVisibility | [AndroidNotificationVisibility](./notifications.md#androidnotificationvisibility) | - |
| name | `string \| null` | - |
| showBadge | `boolean` | - |
| sound | `'default' \| 'custom' \| null` | - |
| vibrationPattern | `number[] \| null` | - |

### `NotificationChannelGroup`

支持的平台：Android。

一个表示通知渠道组的对象。

| Property | Type | Description |
| --- | --- | --- |
| channels | [NotificationChannel[]](https://docs.expo.dev/versions/latest/sdk/notifications.md#notificationchannel) | - |
| description(optional) | `string \| null` | - |
| id | `string` | - |
| isBlocked(optional) | `boolean` | - |
| name | `string \| null` | - |

### `NotificationChannelGroupInput`

支持的平台：Android。

一个表示要设置的通知渠道组的对象。

| Property | Type | Description |
| --- | --- | --- |
| description(optional) | `string \| null` | - |
| name | `string \| null` | - |

### `NotificationChannelGroupManager`

支持的平台：Android, iOS。

继承：`ProxyNativeModule`

| Property | Type | Description |
| --- | --- | --- |
| deleteNotificationChannelGroupAsync(optional) | (groupId: string) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\> | - |
| getNotificationChannelGroupAsync(optional) | (groupId: string) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[NotificationChannelGroup](./notifications.md#notificationchannelgroup) \| null\> | - |
| getNotificationChannelGroupsAsync(optional) | () => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[NotificationChannelGroup[]](https://docs.expo.dev/versions/latest/sdk/notifications.md#notificationchannelgroup)\> | - |
| setNotificationChannelGroupAsync(optional) | (groupId: string, group: [NotificationChannelGroupInput](./notifications.md#notificationchannelgroupinput)) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[NotificationChannelGroup](./notifications.md#notificationchannelgroup) \| null\> | - |

### `NotificationChannelManager`

支持的平台：Android, iOS。

继承：`ProxyNativeModule`

| Property | Type | Description |
| --- | --- | --- |
| deleteNotificationChannelAsync(optional) | (channelId: string) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<void\> | - |
| getNotificationChannelAsync(optional) | (channelId: string) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[NotificationChannel](./notifications.md#notificationchannel) \| null\> | - |
| getNotificationChannelsAsync(optional) | () => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[NotificationChannel[]](https://docs.expo.dev/versions/latest/sdk/notifications.md#notificationchannel) \| null\> | - |
| setNotificationChannelAsync(optional) | (channelId: string, channelConfiguration: [NotificationChannelInput](./notifications.md#notificationchannelinput)) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[NotificationChannel](./notifications.md#notificationchannel) \| null\> | - |

### `NotificationHandler`

支持的平台：Android, iOS。

| Property | Type | Description |
| --- | --- | --- |
| handleError(optional) | (notificationId: string, error: [NotificationHandlingError](./notifications.md#notificationhandlingerror)) => void | 每当为传入通知调用 `handleNotification()` 失败时被调用的函数。 |
| handleNotification | (notification: [Notification](./notifications.md#notification)) => [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)<[NotificationBehavior](./notifications.md#notificationbehavior)\> | 一个接受传入通知的函数，返回一个 `Promise`，解析为适用于该通知的行为（[`NotificationBehavior`](./notifications.md#notificationbehavior)） |
| handleSuccess(optional) | `(notificationId: string) => void` | 每当传入的通知被成功处理时被调用的函数。 |

### `NotificationPermissionsRequest`

支持的平台：Android, iOS。

一个表示权限请求范围配置的接口。每个选项对应不同的原生平台授权选项。

| Property | Type | Description |
| --- | --- | --- |
| android(optional) | `object` | 在 Android 上，所有可用权限默认都会被授予，如果用户拒绝了某项权限，应用无法提示用户更改。 |
| ios(optional) | [IosNotificationPermissionsRequest](./notifications.md#iosnotificationpermissionsrequest) | iOS 平台上可用的权限请求配置。 |

### `NotificationPermissionsStatus`

支持的平台：Android, iOS。

继承：`PermissionResponse`

一个通过权限获取和请求函数得到的对象。

| Property | Type | Description |
| --- | --- | --- |
| android(optional) | `{ importance: number, interruptionFilter: number }` | - |
| ios(optional) | { alertStyle: [IosAlertStyle](./notifications.md#iosalertstyle), allowsAlert: boolean \| null, allowsAnnouncements: boolean \| null, allowsBadge: boolean \| null, allowsCriticalAlerts: boolean \| null, allowsDisplayInCarPlay: boolean \| null, allowsDisplayInNotificationCenter: boolean \| null, allowsDisplayOnLockScreen: boolean \| null, allowsPreviews: [IosAllowsPreviews](./notifications.md#iosallowspreviews) \| null, allowsSound: boolean \| null, providesAppNotificationSettings: boolean \| null, status: [IosAuthorizationStatus](./notifications.md#iosauthorizationstatus) } | - |

### `NotificationRequest`

支持的平台：Android, iOS。

一个表示展示通知的请求的对象。它包含内容（content）—— 如何呈现，以及触发器（trigger）—— 什么触发该通知。许多通知（[`Notification`](./notifications.md#notification)）可能由同一个请求触发（例如重复通知）。

| Property | Type | Description |
| --- | --- | --- |
| content | [NotificationContent](./notifications.md#notificationcontent) | - |
| identifier | `string` | - |
| trigger | [NotificationTrigger](./notifications.md#notificationtrigger) | - |

### `NotificationRequestInput`

支持的平台：Android, iOS。

一个表示可传给 `scheduleNotificationAsync` 的通知请求的对象。

| Property | Type | Description |
| --- | --- | --- |
| content | [NotificationContentInput](./notifications.md#notificationcontentinput) | - |
| identifier(optional) | `string` | - |
| trigger | [NotificationTriggerInput](./notifications.md#notificationtriggerinput) | - |

### `NotificationResponse`

支持的平台：Android, iOS。

一个表示用户与通知交互的对象。

> **注意：** 如果用户点击了通知，`actionIdentifier` 将等于 [`Notifications.DEFAULT_ACTION_IDENTIFIER`](./notifications.md#notificationsdefault_action_identifier)。

| Property | Type | Description |
| --- | --- | --- |
| actionIdentifier | `string` | - |
| notification | [Notification](./notifications.md#notification) | - |
| userText(optional) | `string` | - |

### `Region`

支持的平台：iOS。

用于确定系统何时发送通知的区域。

| Property | Type | Description |
| --- | --- | --- |
| identifier | `string` | 区域对象的标识符。 |
| notifyOnEntry | `boolean` | 指示进入该区域时是否生成通知。 |
| notifyOnExit | `boolean` | 指示离开该区域时是否生成通知。 |
| type | `string` | - |

### `TimeIntervalNotificationTrigger`

支持的平台：Android, iOS。

与已流逝时间间隔相关的触发器。可以重复（参见 `repeats` 字段）。

| Property | Type | Description |
| --- | --- | --- |
| repeats | `boolean` | - |
| seconds | `number` | - |
| type | `'timeInterval'` | - |

### `UnknownNotificationTrigger`

支持的平台：Android, iOS。

表示一个 `expo-notifications` 未知的、且它不知道如何为 JS 序列化的通知触发器。

| Property | Type | Description |
| --- | --- | --- |
| type | `'unknown'` | - |

### `WeeklyNotificationTrigger`

支持的平台：Android。

与每周通知相关的触发器。

> 在 iOS 上，相同的功能将通过 `CalendarNotificationTrigger` 实现。

| Property | Type | Description |
| --- | --- | --- |
| delivery(optional) | [NotificationDelivery](./notifications.md#notificationdelivery) | - |
| hour | `number` | - |
| minute | `number` | - |
| type | `'weekly'` | - |
| weekday | `number` | - |

### `YearlyNotificationTrigger`

支持的平台：Android。

与每年通知相关的触发器。

> 在 iOS 上，相同的功能将通过 `CalendarNotificationTrigger` 实现。

| Property | Type | Description |
| --- | --- | --- |
| day | `number` | - |
| delivery(optional) | [NotificationDelivery](./notifications.md#notificationdelivery) | - |
| hour | `number` | - |
| minute | `number` | - |
| month | `number` | - |
| type | `'yearly'` | - |

## 类型

### `AudioAttributesInput`

支持的平台：Android。

类型：[Partial](https://www.typescriptlang.org/docs/handbook/utility-types.html#partialtype)<[AudioAttributes](./notifications.md#audioattributes)\>

### `CalendarTriggerInput`

支持的平台：iOS。

此触发器输入会使通知在日期各部分与指定值匹配时投递一次或多次（由 `repeats` 的值控制）。对应于原生 [`UNCalendarNotificationTrigger`](https://developer.apple.com/documentation/usernotifications/uncalendarnotificationtrigger?language=objc)。

| Property | Type | Description |
| --- | --- | --- |
| channelId(optional) | `string` | - |
| day(optional) | `number` | - |
| hour(optional) | `number` | - |
| minute(optional) | `number` | - |
| month(optional) | `number` | - |
| repeats(optional) | `boolean` | - |
| second(optional) | `number` | - |
| seconds(optional) | `number` | - |
| timezone(optional) | `string` | - |
| type | `SchedulableTriggerInputTypes.CALENDAR` | - |
| weekday(optional) | `number` | - |
| weekdayOrdinal(optional) | `number` | - |
| weekOfMonth(optional) | `number` | - |
| weekOfYear(optional) | `number` | - |
| year(optional) | `number` | - |

### `ChannelAwareTriggerInput`

支持的平台：Android, iOS。

一个会使通知立即投递的触发器。

| Property | Type | Description |
| --- | --- | --- |
| channelId | `string` | - |

### `DailyTriggerInput`

支持的平台：Android, iOS。

此触发器输入会使通知在 `hour` 和 `minute` 日期各部分与指定值匹配时每天投递一次。

| Property | Type | Description |
| --- | --- | --- |
| channelId(optional) | `string` | - |
| delivery(optional) | [NotificationDelivery](./notifications.md#notificationdelivery) | 默认值：`'bestEffort'` |
| hour | `number` | - |
| minute | `number` | - |
| type | `SchedulableTriggerInputTypes.DAILY` | - |

### `DateTriggerInput`

支持的平台：Android, iOS。

此触发器输入会使通知在 `date` 属性的指定值上投递一次。对于此触发器类型，`repeats` 的值将被忽略。

| Property | Type | Description |
| --- | --- | --- |
| channelId(optional) | `string` | - |
| date | [Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) \| number | - |
| delivery(optional) | [NotificationDelivery](./notifications.md#notificationdelivery) | 默认值：`'bestEffort'` |
| type | `SchedulableTriggerInputTypes.DATE` | - |

### `DevicePushToken`

支持的平台：Android, iOS。

字面量类型：`union`

简单来说，就是一个 `type: Platform.OS` 且 `data: any` 的对象。`data` 的类型取决于环境 —— 在原生设备上它是一个字符串，你可以用它通过 Firebase Cloud Messaging（Android）或 APNs（iOS）发送通知。

可接受的值为：[ExplicitlySupportedDevicePushToken](./notifications.md#explicitlysupporteddevicepushtoken) | [ImplicitlySupportedDevicePushToken](./notifications.md#implicitlysupporteddevicepushtoken)

### `ExplicitlySupportedDevicePushToken`

支持的平台：Android, iOS。

类型：[NativeDevicePushToken](./notifications.md#nativedevicepushtoken)

### `ImplicitlySupportedDevicePushToken`

支持的平台：Android, iOS。

| Property | Type | Description |
| --- | --- | --- |
| data | `any` | 原生平台的推送令牌，以字符串形式表示。 |
| type | [Exclude](https://www.typescriptlang.org/docs/handbook/utility-types.html#excludeuniontype-excludedmembers)<Platform.OS, ExplicitlySupportedDevicePushToken[type]\> | `android` 或 `ios`。 |

### `InterruptionLevel`

支持的平台：iOS。

字面量类型：`string`

通知的重要程度和所需的投递时机。可能的值：

-   'passive' —— 系统将通知添加到通知列表，但不点亮屏幕也不播放声音
-   'active' —— 系统立即展示通知、点亮屏幕，并可以播放声音
-   'timeSensitive' —— 系统立即展示通知、点亮屏幕、可以播放声音，并能突破系统通知控制
-   'critical —— 系统立即展示通知、点亮屏幕，并绕过静音开关播放声音

可接受的值为：`'passive'` | `'active'` | `'timeSensitive'` | `'critical'`

### `MonthlyTriggerInput`

支持的平台：Android, iOS。

此触发器输入会使通知在 `day`、`hour` 和 `minute` 日期各部分与指定值匹配时每月投递一次。

> **注意：** 所有属性都按 JavaScript `Date` 对象的取值范围指定（即一月表示为 0）。

| Property | Type | Description |
| --- | --- | --- |
| channelId(optional) | `string` | - |
| day | `number` | - |
| delivery(optional) | [NotificationDelivery](./notifications.md#notificationdelivery) | 默认值：`'bestEffort'` |
| hour | `number` | - |
| minute | `number` | - |
| type | `SchedulableTriggerInputTypes.MONTHLY` | - |

### `NativeNotificationPermissionsRequest`

支持的平台：Android, iOS。

字面量类型：`union`

可接受的值为：[IosNotificationPermissionsRequest](./notifications.md#iosnotificationpermissionsrequest) | `object`

### `NotificationCategoryOptions`

支持的平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| allowAnnouncement(optional) | `boolean` | 已废弃：该选项会被 iOS 忽略。此选项将在未来版本中移除。指示当用户使用 AirPods 时是否允许 Siri 自动朗读通知。默认值：`false` |
| allowInCarPlay(optional) | `boolean` | 指示是否允许 CarPlay 显示此类型的通知。**应用必须通过 CarPlay 审核才能使用此功能。**。默认值：`false` |
| categorySummaryFormat(optional) | `string` | 系统对该类别的通知进行分组时使用的摘要描述格式字符串。 |
| customDismissAction(optional) | `boolean` | 指示是否在通知被关闭时发送用于处理的操作（用户必须显式关闭通知界面 —— 忽略通知或向上滑掉通知横幅不会触发此操作）。默认值：`false` |
| intentIdentifiers(optional) | `string[]` | [Intent Class Identifiers](https://developer.apple.com/documentation/sirikit/intent_class_identifiers) 数组。当通知被投递时，intent 标识符的存在会让系统知道该通知可能与处理通过 Siri 发起的请求有关。默认值：`[]` |
| previewPlaceholder(optional) | `string` | 通知预览文本的可自定义占位符。当用户禁用了该应用的通知预览时显示。默认为本地化的 iOS 系统默认占位符（`Notification`）。 |
| showSubtitle(optional) | `boolean` | 指示是否显示通知的副标题，即使用户已禁用该应用的通知预览。默认值：`false` |
| showTitle(optional) | `boolean` | 指示是否显示通知的标题，即使用户已禁用该应用的通知预览。默认值：`false` |

### `NotificationChannelInput`

支持的平台：Android。

类型：RequiredBy<[Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<[NotificationChannel](./notifications.md#notificationchannel), 'id' | 'audioAttributes' | 'sound'\> & { audioAttributes: [AudioAttributesInput](./notifications.md#audioattributesinput), sound: string | null }, 'name' | 'importance'\>

一个表示要设置的通知渠道的对象。

### `NotificationContent`

支持的平台：Android, iOS。

一个在读取通知时（即“输出”侧，系统展示它时）表示通知内容的对象。关于输入类型，参见 [`NotificationContentInput`](./notifications.md#notificationcontentinput)。

类型：[NotificationContentIos](./notifications.md#notificationcontentios) | [NotificationContentAndroid](./notifications.md#notificationcontentandroid) 扩展了：

| Property | Type | Description |
| --- | --- | --- |
| body | `string \| null` | 通知正文 —— 通知的主要内容。 |
| categoryIdentifier | `string \| null` | 通知类别的标识符。 |
| data(optional) | `Record<string, unknown>` | 与通知关联的数据，不显示 |
| sound | `'default' \| 'defaultCritical' \| 'custom' \| 'defaultRingtone' \| null` | - |
| subtitle | `string \| null` | 在 Android 上：`subText` —— 显示效果取决于设备。在 iOS 上：`subtitle` —— 显示在标题与其余内容之间的粗体文本。 |
| title | `string \| null` | 通知标题 —— 显示在其余内容之上的粗体文本。 |

### `NotificationContentAndroid`

支持的平台：Android。

关于特定字段的更多信息，参见 [Android 开发者文档](https://developer.android.com/reference/android/app/Notification#fields)。

| Property | Type | Description |
| --- | --- | --- |
| badge(optional) | `number` | 与此通知关联的应用角标数字。 |
| color(optional) | `string` | 展示此通知时由标准 Style 模板应用的强调色（采用 `#AARRGGBB` 或 `#RRGGBB` 格式）。 |
| priority(optional) | [AndroidNotificationPriority](./notifications.md#androidnotificationpriority) | 此通知的相对优先级。优先级指示此通知应消耗多少用户宝贵的注意力。低优先级通知在某些情况下可能对用户隐藏，而用户可能会因较高优先级的通知被打断。系统在展示通知时会自行决定如何解读此优先级。 |
| threadIdentifier | `string \| null` | 用于将相关通知归为一组的标识符。 |
| vibrationPattern(optional) | `number[]` | 振动模式。 |

### `NotificationContentAttachmentIos`

支持的平台：iOS。

| Property | Type | Description |
| --- | --- | --- |
| hideThumbnail(optional) | `boolean` | - |
| identifier | `string \| null` | - |
| thumbnailClipArea(optional) | `{ height: number, width: number, x: number, y: number }` | - |
| thumbnailTime(optional) | `number` | - |
| type | `string \| null` | - |
| typeHint(optional) | `string` | - |
| url | `string \| null` | - |

### `NotificationContentInput`

支持的平台：Android, iOS。

一个表示通知内容的对象，你将它作为 `NotificationRequestInput` 的一部分传入。

| Property | Type | Description |
| --- | --- | --- |
| attachments(optional) | [NotificationContentAttachmentIos[]](https://docs.expo.dev/versions/latest/sdk/notifications.md#notificationcontentattachmentios) | 支持的平台：iOS。随通知主要内容一起显示的视觉和音频附件。 |
| autoDismiss(optional) | `boolean` | 支持的平台：Android。如果设置为 `false`，通知在被点击时不会自动关闭。当未提供该值或值无效时，将使用 `true`，通知仍会自动关闭。直接对应于 Android 的 `setAutoCancel` 行为。更多细节参见 [Android 开发者文档](https://developer.android.com/reference/android/app/Notification.Builder#setAutoCancel\(boolean\))。 |
| badge(optional) | `number` | 与此通知关联的应用角标数字。 |
| body(optional) | `string \| null` | 通知的主要内容。 |
| categoryIdentifier(optional) | `string` | 支持的平台：iOS。通知类别的标识符。 |
| color(optional) | `string` | 支持的平台：Android。展示此通知时由标准 Style 模板应用的强调色（采用 `#AARRGGBB` 或 `#RRGGBB` 格式）。 |
| data(optional) | `Record<string, unknown>` | 与通知关联的数据，不显示。 |
| interruptionLevel(optional) | [InterruptionLevel](./notifications.md#interruptionlevel) | 支持的平台：iOS。通知的重要程度和所需的投递时机。可能的值：'passive' —— 系统将通知添加到通知列表，但不点亮屏幕也不播放声音。'active' —— 系统立即展示通知、点亮屏幕，并可以播放声音。'timeSensitive' —— 系统立即展示通知、点亮屏幕、可以播放声音，并能突破系统通知控制。'critical —— 系统立即展示通知、点亮屏幕，并绕过静音开关播放声音 |
| launchImageName(optional) | `string` | 因该通知而启动应用时使用的图片或 storyboard 名称。 |
| priority(optional) | `string` | 支持的平台：Android。此通知的相对优先级。优先级指示此通知应消耗多少用户宝贵的注意力。低优先级通知在某些情况下可能对用户隐藏，而用户可能会因较高优先级的通知被打断。系统在展示通知时会自行决定如何解读此优先级。 |
| sound(optional) | `boolean \| 'default' \| 'defaultCritical' \| 'defaultRingtone' \| string & undefined` | 通知声音。使用 `false` 表示静音通知。在 Android 8 及更高版本上，请通过[通知渠道](./notifications.md#setnotificationchannelasyncchannelid-channel)控制声音。`defaultCritical` 和 `defaultRingtone` 仅适用于 iOS，其中 `defaultCritical` 需要临界提醒权限。在 iOS 上，你也可以提供包含扩展名的自定义声音文件名。该文件需要添加到应用配置中 `expo-notifications` config plugin 的 `sounds` 数组中。 |
| sticky(optional) | `boolean` | 支持的平台：Android。如果设置为 `true`，通知无法通过滑动关闭。如果未提供或值无效，此设置默认为 `false`。直接对应于 Android 的 `isOngoing` 行为。用 Firebase 的术语来说，通知的这一属性称为 `sticky`。更多细节参见 [Android 开发者文档](https://developer.android.com/reference/android/app/Notification.Builder#setOngoing\(boolean\)) 和 [Firebase 文档](https://firebase.google.com/docs/reference/fcm/rest/v1/projects.messages#AndroidNotification.FIELDS.sticky)。 |
| subtitle(optional) | `string \| null` | 在 Android 上：`subText` —— 显示效果取决于设备。在 iOS 上：`subtitle` —— 显示在标题与其余内容之间的粗体文本。 |
| threadIdentifier(optional) | `string` | 用于将相关通知归为一组的标识符。在 Android 上：通知的分组键，可启用通知堆叠。在 iOS 上：`threadIdentifier`，用于在通知中心中对通知分组。 |
| title(optional) | `string \| null` | 通知标题 —— 显示在其余内容之上的粗体文本。 |
| vibrate(optional) | `number[]` | 支持的平台：Android。振动模式。 |

### `NotificationContentIos`

支持的平台：iOS。

关于特定字段的更多信息，参见 [Apple 文档](https://developer.apple.com/documentation/usernotifications/unnotificationcontent?language=objc)。

| Property | Type | Description |
| --- | --- | --- |
| attachments | [NotificationContentAttachmentIos[]](https://docs.expo.dev/versions/latest/sdk/notifications.md#notificationcontentattachmentios) | 随通知主要内容一起显示的视觉和音频附件。 |
| badge | `number \| null` | 应用图标显示的数字。 |
| interruptionLevel(optional) | [InterruptionLevel](./notifications.md#interruptionlevel) | - |
| launchImageName | `string \| null` | 因该通知而启动应用时使用的图片或 storyboard 名称。 |
| summaryArgument(optional) | `string \| null` | 系统添加到通知摘要中以提供额外上下文的文本。 |
| summaryArgumentCount(optional) | `number` | 当通知代表多个条目时，系统添加到通知摘要中的数字。 |
| targetContentIdentifier(optional) | `string` | 应用用来确定显示哪个场景以处理该通知的值。 |
| threadIdentifier | `string \| null` | 将相关通知归为一组的标识符。 |

### `NotificationDelivery`

支持的平台：Android。

字面量类型：`string`

控制在 Android 上由哪个 `AlarmManager` API 安排墙钟时间触发器。

-   `'bestEffort'`：默认值。使用 `setExactAndAllowWhileIdle()`，在大多数设备上会按请求的时间投递。某些 OEM Android 构建为了省电会将这些闹钟推迟几分钟。在没有精确闹钟权限的情况下，系统可能会比请求的时间更晚投递通知。
-   `'alarmClock'`：使用 `setAlarmClock()`。系统会在请求的时间投递这些闹钟，并且不会为了电池优化而推迟它们。仅用于时间关键的闹钟，例如闹钟或服药提醒。在通知投递之前，状态栏会显示闹钟图标。在 Android 12 及更高版本上需要 `SCHEDULE_EXACT_ALARM` 或 `USE_EXACT_ALARM` 权限。没有该权限时，通知会按 `'bestEffort'` 安排。

可接受的值为：`'bestEffort'` | `'alarmClock'`

### `NotificationHandlingError`

支持的平台：Android, iOS。

字面量类型：`union`

可接受的值为：`NotificationTimeoutError` | [Error](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)

### `NotificationTaskPayload`

支持的平台：Android, iOS。

后台通知处理器任务的载荷。参见[在收到传入通知时运行 JavaScript](./notifications.md#run-javascript-in-response-to-incoming-notifications)。

类型：[NotificationResponse](./notifications.md#notificationresponse) 或如下面所示的 `object`：

| Property | Type | Description |
| --- | --- | --- |
| aps(optional) | `Record<string, unknown>` | 支持的平台：iOS。描述该远程通知的详细的原始对象。参见 [Apple 的载荷键参考](https://developer.apple.com/documentation/usernotifications/generating-a-remote-notification#Payload-key-reference)。 |
| data | `{ dataString: string }` | `dataString` 以 JSON 字符串的形式携带通知的数据载荷。 |
| notification | `Record<string, unknown> \| null` | 描述该远程通知的对象。对于无头后台通知为 `null`。 |

### `NotificationTrigger`

支持的平台：Android, iOS。

字面量类型：`union`

一个联合类型，包含可能使通知被投递到应用的不同触发器。

可接受的值为：[PushNotificationTrigger](./notifications.md#pushnotificationtrigger) | [LocationNotificationTrigger](./notifications.md#locationnotificationtrigger) | [NotificationTriggerInput](./notifications.md#notificationtriggerinput) | [UnknownNotificationTrigger](./notifications.md#unknownnotificationtrigger)

### `NotificationTriggerInput`

支持的平台：Android, iOS。

字面量类型：`union`

一个表示可用于安排通知的可能的触发器的类型。`null` 触发器表示该通知应立即投递。

可接受的值为：`null` | [ChannelAwareTriggerInput](./notifications.md#channelawaretriggerinput) | [SchedulableNotificationTriggerInput](./notifications.md#schedulablenotificationtriggerinput)

### `PermissionExpiration`

支持的平台：Android, iOS。

字面量类型：`union`

权限过期时间。目前所有权限都是永久授予的。

可接受的值为：`'never'` | `number`

### `PermissionResponse`

支持的平台：Android, iOS。

一个通过权限获取和请求函数得到的对象。

| Property | Type | Description |
| --- | --- | --- |
| canAskAgain | `boolean` | 指示是否可以再次向用户请求特定权限。如果不可以，应引导用户前往“设置”应用以启用/禁用该权限。 |
| expires | `PermissionExpiration` | 确定权限过期的时间。 |
| granted | `boolean` | 一个便利布尔值，指示权限是否已授予。 |
| status | [PermissionStatus](./expo.md#permissionstatus) | 确定权限的状态。 |

### `PushNotificationTrigger`

支持的平台：Android, iOS。

| Property | Type | Description |
| --- | --- | --- |
| payload(optional) | `Record<string, unknown>` | 支持的平台：iOS。 |
| remoteMessage(optional) | [FirebaseRemoteMessage](./notifications.md#firebaseremotemessage) | 支持的平台：Android。 |
| type | `'push'` | - |

### `PushTokenListener(token)`

支持的平台：Android, iOS。

一个接受设备推送令牌（[`DevicePushToken`](./notifications.md#devicepushtoken)）作为参数的函数。

> **注意：** 你不应在此函数内部调用 `getDevicePushTokenAsync`，因为它会触发监听器，可能导致无限循环。

| Parameter | Type |
| --- | --- |
| `token` | [DevicePushToken](./notifications.md#devicepushtoken) |

返回值：

`void`

### `SchedulableNotificationTriggerInput`

支持的平台：Android, iOS。

字面量类型：`union`

基于时间的可安排触发器的输入。对于这些触发器，你可以使用 [`getNextTriggerDateAsync`](./notifications.md#getnexttriggerdateasynctrigger) 查询下一次触发日期。如果你传入 `number`（Unix 时间戳）或 `Date`，它将被作为 [`SchedulableTriggerInputTypes.DATE`](./notifications.md#date) 类型的触发器输入处理。否则，输入必须是一个对象，其 `type` 值设为 [`SchedulableTriggerInputTypes`](./notifications.md#schedulabletriggerinputtypes) 中允许的值之一。如果输入是对象，传入的日期各部分会被校验，如果超出允许范围则会抛出错误（例如 `minute` 和 `second` 部分必须在 0 到 59 之间（含））。

可接受的值为：[CalendarTriggerInput](./notifications.md#calendartriggerinput) | [TimeIntervalTriggerInput](./notifications.md#timeintervaltriggerinput) | [DailyTriggerInput](./notifications.md#dailytriggerinput) | [WeeklyTriggerInput](./notifications.md#weeklytriggerinput) | [MonthlyTriggerInput](./notifications.md#monthlytriggerinput) | [YearlyTriggerInput](./notifications.md#yearlytriggerinput) | [DateTriggerInput](./notifications.md#datetriggerinput)

> **已废弃：** 请改用 [`EventSubscription`](./notifications.md#eventsubscription) 类型

### `Subscription`

支持的平台：Android, iOS。

类型：`EventSubscription`

### `TimeIntervalTriggerInput`

支持的平台：Android, iOS。

此触发器输入会使通知在 `seconds` 时间流逝后投递一次或多次（取决于 `repeats` 字段）。

> **在 iOS 上**，当 `repeats` 为 `true` 时，时间间隔必须为 60 秒或更长。否则通知不会被触发。

| Property | Type | Description |
| --- | --- | --- |
| channelId(optional) | `string` | - |
| repeats(optional) | `boolean` | - |
| seconds | `number` | - |
| type | `SchedulableTriggerInputTypes.TIME_INTERVAL` | - |

### `WeeklyTriggerInput`

支持的平台：Android, iOS。

此触发器输入会使通知在 `weekday`、`hour` 和 `minute` 日期各部分与指定值匹配时每周投递一次。

> **注意：** 星期几用 `1` 到 `7` 的数字指定，其中 `1` 表示星期日。

| Property | Type | Description |
| --- | --- | --- |
| channelId(optional) | `string` | - |
| delivery(optional) | [NotificationDelivery](./notifications.md#notificationdelivery) | 默认值：`'bestEffort'` |
| hour | `number` | - |
| minute | `number` | - |
| type | `SchedulableTriggerInputTypes.WEEKLY` | - |
| weekday | `number` | - |

### `YearlyTriggerInput`

支持的平台：Android, iOS。

此触发器输入会使通知在 `day`、`month`、`hour` 和 `minute` 日期各部分与指定值匹配时每年投递一次。

> **注意：** 所有属性都按 JavaScript `Date` 对象的取值范围指定（即一月表示为 0）。

| Property | Type | Description |
| --- | --- | --- |
| channelId(optional) | `string` | - |
| day | `number` | - |
| delivery(optional) | [NotificationDelivery](./notifications.md#notificationdelivery) | 默认值：`'bestEffort'` |
| hour | `number` | - |
| minute | `number` | - |
| month | `number` | - |
| type | `SchedulableTriggerInputTypes.YEARLY` | - |

## 枚举

### `AndroidAudioContentType`

支持的平台：Android。

#### `UNKNOWN`

`AndroidAudioContentType.UNKNOWN = 0`

#### `SPEECH`

`AndroidAudioContentType.SPEECH = 1`

#### `MUSIC`

`AndroidAudioContentType.MUSIC = 2`

#### `MOVIE`

`AndroidAudioContentType.MOVIE = 3`

#### `SONIFICATION`

`AndroidAudioContentType.SONIFICATION = 4`

### `AndroidAudioUsage`

支持的平台：Android。

#### `UNKNOWN`

`AndroidAudioUsage.UNKNOWN = 0`

#### `MEDIA`

`AndroidAudioUsage.MEDIA = 1`

#### `VOICE_COMMUNICATION`

`AndroidAudioUsage.VOICE_COMMUNICATION = 2`

#### `VOICE_COMMUNICATION_SIGNALLING`

`AndroidAudioUsage.VOICE_COMMUNICATION_SIGNALLING = 3`

#### `ALARM`

`AndroidAudioUsage.ALARM = 4`

#### `NOTIFICATION`

`AndroidAudioUsage.NOTIFICATION = 5`

#### `NOTIFICATION_RINGTONE`

`AndroidAudioUsage.NOTIFICATION_RINGTONE = 6`

#### `NOTIFICATION_COMMUNICATION_REQUEST`

`AndroidAudioUsage.NOTIFICATION_COMMUNICATION_REQUEST = 7`

#### `NOTIFICATION_COMMUNICATION_INSTANT`

`AndroidAudioUsage.NOTIFICATION_COMMUNICATION_INSTANT = 8`

#### `NOTIFICATION_COMMUNICATION_DELAYED`

`AndroidAudioUsage.NOTIFICATION_COMMUNICATION_DELAYED = 9`

#### `NOTIFICATION_EVENT`

`AndroidAudioUsage.NOTIFICATION_EVENT = 10`

#### `ASSISTANCE_ACCESSIBILITY`

`AndroidAudioUsage.ASSISTANCE_ACCESSIBILITY = 11`

#### `ASSISTANCE_NAVIGATION_GUIDANCE`

`AndroidAudioUsage.ASSISTANCE_NAVIGATION_GUIDANCE = 12`

#### `ASSISTANCE_SONIFICATION`

`AndroidAudioUsage.ASSISTANCE_SONIFICATION = 13`

#### `GAME`

`AndroidAudioUsage.GAME = 14`

### `AndroidImportance`

支持的平台：Android。

#### `UNKNOWN`

`AndroidImportance.UNKNOWN = 0`

#### `UNSPECIFIED`

`AndroidImportance.UNSPECIFIED = 1`

请改用 `DEFAULT`。此值出于兼容性原因而存在。

#### `NONE`

`AndroidImportance.NONE = 2`

#### `MIN`

`AndroidImportance.MIN = 3`

#### `LOW`

`AndroidImportance.LOW = 4`

#### `DEFAULT`

`AndroidImportance.DEFAULT = 5`

#### `HIGH`

`AndroidImportance.HIGH = 6`

#### `MAX`

`AndroidImportance.MAX = 7`

### `AndroidNotificationPriority`

支持的平台：Android。

一个枚举，对应适用于 Android [`Notification#priority`](https://developer.android.com/reference/android/app/Notification#priority) 字段的值。

#### `DEFAULT`

`AndroidNotificationPriority.DEFAULT = "default"`

#### `HIGH`

`AndroidNotificationPriority.HIGH = "high"`

#### `LOW`

`AndroidNotificationPriority.LOW = "low"`

#### `MAX`

`AndroidNotificationPriority.MAX = "max"`

#### `MIN`

`AndroidNotificationPriority.MIN = "min"`

### `AndroidNotificationVisibility`

支持的平台：Android。

#### `UNKNOWN`

`AndroidNotificationVisibility.UNKNOWN = 0`

#### `PUBLIC`

`AndroidNotificationVisibility.PUBLIC = 1`

#### `PRIVATE`

`AndroidNotificationVisibility.PRIVATE = 2`

#### `SECRET`

`AndroidNotificationVisibility.SECRET = 3`

### `BackgroundNotificationTaskResult`

支持的平台：iOS。

指示后台获取操作结果的常量。对应于 [`UIBackgroundFetchResult`](https://developer.apple.com/documentation/uikit/uibackgroundfetchresult)。

#### `NewData`

`BackgroundNotificationTaskResult.NewData = 0`

#### `NoData`

`BackgroundNotificationTaskResult.NoData = 1`

#### `Failed`

`BackgroundNotificationTaskResult.Failed = 2`

### `IosAlertStyle`

支持的平台：iOS。

#### `NONE`

`IosAlertStyle.NONE = 0`

#### `BANNER`

`IosAlertStyle.BANNER = 1`

#### `ALERT`

`IosAlertStyle.ALERT = 2`

### `IosAllowsPreviews`

支持的平台：iOS。

#### `NEVER`

`IosAllowsPreviews.NEVER = 0`

#### `ALWAYS`

`IosAllowsPreviews.ALWAYS = 1`

#### `WHEN_AUTHENTICATED`

`IosAllowsPreviews.WHEN_AUTHENTICATED = 2`

### `IosAuthorizationStatus`

支持的平台：iOS。

#### `NOT_DETERMINED`

`IosAuthorizationStatus.NOT_DETERMINED = 0`

#### `DENIED`

`IosAuthorizationStatus.DENIED = 1`

#### `AUTHORIZED`

`IosAuthorizationStatus.AUTHORIZED = 2`

#### `PROVISIONAL`

`IosAuthorizationStatus.PROVISIONAL = 3`

#### `EPHEMERAL`

`IosAuthorizationStatus.EPHEMERAL = 4`

### `PermissionStatus`

支持的平台：Android, iOS。

#### `DENIED`

`PermissionStatus.DENIED = "denied"`

用户已拒绝该权限。

#### `GRANTED`

`PermissionStatus.GRANTED = "granted"`

用户已授予该权限。

#### `UNDETERMINED`

`PermissionStatus.UNDETERMINED = "undetermined"`

用户尚未授予或拒绝该权限。

### `SchedulableTriggerInputTypes`

支持的平台：Android, iOS。

可安排的触发器输入（不是纯日期值或时间值）必须把 "type" 属性设置为以下值之一。

#### `CALENDAR`

`SchedulableTriggerInputTypes.CALENDAR = "calendar"`

#### `DAILY`

`SchedulableTriggerInputTypes.DAILY = "daily"`

#### `DATE`

`SchedulableTriggerInputTypes.DATE = "date"`

#### `MONTHLY`

`SchedulableTriggerInputTypes.MONTHLY = "monthly"`

#### `TIME_INTERVAL`

`SchedulableTriggerInputTypes.TIME_INTERVAL = "timeInterval"`

#### `WEEKLY`

`SchedulableTriggerInputTypes.WEEKLY = "weekly"`

#### `YEARLY`

`SchedulableTriggerInputTypes.YEARLY = "yearly"`
