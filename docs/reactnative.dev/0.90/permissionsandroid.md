---
source_url: https://reactnative.dev/docs/permissionsandroid
source_hash: sha256:53a299e7d806e44eab0da8e1432909d1af9dd504f0e55c8527b631b14bd7b85d
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# PermissionsAndroid

### 需要原生代码的项目
  下面这一节只适用于暴露了原生代码的项目。如果你使用的是 Expo 托管工作流，请参阅 Expo 文档中的[权限](https://docs.expo.dev/guides/permissions/)指南以获取相应的替代方案。

`PermissionsAndroid` 提供对 Android M 新权限模型的访问。只要在 `AndroidManifest.xml` 中声明了所谓的"普通"权限，应用安装时它们就会被默认授予。但是，"危险"权限需要弹出对话框请求。对于这些权限，你应使用本模块。

在 SDK 版本 23 之前的设备上，只要权限在 manifest 中出现就会自动授予，因此 `check` 应始终返回 `true`，`request` 应始终 resolve 为 `PermissionsAndroid.RESULTS.GRANTED`。

如果用户之前关闭了你请求的某个权限，操作系统会建议你的应用说明需要该权限的理由。可选的 `rationale` 参数仅在必要时显示对话框——否则会显示普通的权限提示。

### 示例

```tsx
import {
  Button,
  PermissionsAndroid,
  StatusBar,
  StyleSheet,
  Text,
} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const requestCameraPermission = async () => {
  try {
    const granted = await PermissionsAndroid.request(
      PermissionsAndroid.PERMISSIONS.CAMERA,
      {
        title: 'Cool Photo App Camera Permission',
        message:
          'Cool Photo App needs access to your camera ' +
          'so you can take awesome pictures.',
        buttonNeutral: 'Ask Me Later',
        buttonNegative: 'Cancel',
        buttonPositive: 'OK',
      },
    );
    if (granted === PermissionsAndroid.RESULTS.GRANTED) {
      console.log('You can use the camera');
    } else {
      console.log('Camera permission denied');
    }
  } catch (err) {
    console.warn(err);
  }
};

const App = () => (
  <SafeAreaProvider>
    <SafeAreaView style={styles.container}>
      <Text style={styles.item}>Try permissions</Text>
      <Button title="request permissions" onPress={requestCameraPermission} />
    </SafeAreaView>
  </SafeAreaProvider>
);

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    paddingTop: StatusBar.currentHeight,
    backgroundColor: '#ecf0f1',
    padding: 8,
  },
  item: {
    margin: 24,
    fontSize: 18,
    fontWeight: 'bold',
    textAlign: 'center',
  },
});

export default App;
```

### 需要提示用户的权限

以下常量可在 `PermissionsAndroid.PERMISSIONS` 下使用：

- `READ_CALENDAR`：'android.permission.READ_CALENDAR'
- `WRITE_CALENDAR`：'android.permission.WRITE_CALENDAR'
- `CAMERA`：'android.permission.CAMERA'
- `READ_CONTACTS`：'android.permission.READ_CONTACTS'
- `WRITE_CONTACTS`：'android.permission.WRITE_CONTACTS'
- `GET_ACCOUNTS`：'android.permission.GET_ACCOUNTS'
- `ACCESS_FINE_LOCATION`：'android.permission.ACCESS_FINE_LOCATION'
- `ACCESS_COARSE_LOCATION`：'android.permission.ACCESS_COARSE_LOCATION'
- `ACCESS_BACKGROUND_LOCATION`：'android.permission.ACCESS_BACKGROUND_LOCATION'
- `RECORD_AUDIO`：'android.permission.RECORD_AUDIO'
- `READ_PHONE_STATE`：'android.permission.READ_PHONE_STATE'
- `CALL_PHONE`：'android.permission.CALL_PHONE'
- `READ_CALL_LOG`：'android.permission.READ_CALL_LOG'
- `WRITE_CALL_LOG`：'android.permission.WRITE_CALL_LOG'
- `ADD_VOICEMAIL`：'com.android.voicemail.permission.ADD_VOICEMAIL'
- `USE_SIP`：'android.permission.USE_SIP'
- `PROCESS_OUTGOING_CALLS`：'android.permission.PROCESS_OUTGOING_CALLS'
- `BODY_SENSORS`：'android.permission.BODY_SENSORS'
- `SEND_SMS`：'android.permission.SEND_SMS'
- `RECEIVE_SMS`：'android.permission.RECEIVE_SMS'
- `READ_SMS`：'android.permission.READ_SMS'
- `RECEIVE_WAP_PUSH`：'android.permission.RECEIVE_WAP_PUSH'
- `RECEIVE_MMS`：'android.permission.RECEIVE_MMS'
- `READ_EXTERNAL_STORAGE`：'android.permission.READ_EXTERNAL_STORAGE'
- `WRITE_EXTERNAL_STORAGE`：'android.permission.WRITE_EXTERNAL_STORAGE'
- `BLUETOOTH_CONNECT`：'android.permission.BLUETOOTH_CONNECT'
- `BLUETOOTH_SCAN`：'android.permission.BLUETOOTH_SCAN'
- `BLUETOOTH_ADVERTISE`：'android.permission.BLUETOOTH_ADVERTISE'
- `ACCESS_MEDIA_LOCATION`：'android.permission.ACCESS_MEDIA_LOCATION'
- `ACCEPT_HANDOVER`：'android.permission.ACCEPT_HANDOVER'
- `ACTIVITY_RECOGNITION`：'android.permission.ACTIVITY_RECOGNITION'
- `ANSWER_PHONE_CALLS`：'android.permission.ANSWER_PHONE_CALLS'
- `READ_PHONE_NUMBERS`：'android.permission.READ_PHONE_NUMBERS'
- `UWB_RANGING`：'android.permission.UWB_RANGING'
- `BODY_SENSORS_BACKGROUND`：'android.permission.BODY_SENSORS_BACKGROUND'
- `READ_MEDIA_IMAGES`：'android.permission.READ_MEDIA_IMAGES'
- `READ_MEDIA_VIDEO`：'android.permission.READ_MEDIA_VIDEO'
- `READ_MEDIA_AUDIO`：'android.permission.READ_MEDIA_AUDIO'
- `POST_NOTIFICATIONS`：'android.permission.POST_NOTIFICATIONS'
- `NEARBY_WIFI_DEVICES`：'android.permission.NEARBY_WIFI_DEVICES'
- `READ_VOICEMAIL`：'com.android.voicemail.permission.READ_VOICEMAIL',
- `WRITE_VOICEMAIL`：'com.android.voicemail.permission.WRITE_VOICEMAIL',

### 请求权限的结果字符串

以下常量可在 `PermissionsAndroid.RESULTS` 下使用：

- `GRANTED`：'granted'
- `DENIED`：'denied'
- `NEVER_ASK_AGAIN`：'never_ask_again'

# 参考

## 方法

### `check()`

```tsx
static check(permission: Permission): Promise<boolean>;
```

返回一个 resolve 为布尔值的 promise，表示指定的权限是否已被授予。

**参数：**

| 名称 | 类型 | 必填 | 描述 |
| ---------- | ------ | -------- | ---------------------------- |
| permission | string | 是 | 要检查的权限。 |

### `request()`

```tsx
static request(
  permission: Permission,
  rationale?: Rationale,
): Promise<PermissionStatus>;
```

提示用户启用某个权限，并返回一个 resolve 为字符串值的 promise（见上面的结果字符串），表示用户是允许还是拒绝了请求，或者不希望再被询问。

如果提供了 `rationale`，该函数会先与操作系统确认是否有必要弹出对话框解释为什么需要该权限（https://developer.android.com/training/permissions/requesting.html#explain），然后再显示系统权限对话框。

**参数：**

| 名称 | 类型 | 必填 | 描述 |
| ---------- | ------ | -------- | -------------------------- |
| permission | string | 是 | 要请求的权限。 |
| rationale | object | 否 | 见下面的 `rationale`。 |

**Rationale：**

| 名称 | 类型 | 必填 | 描述 |
| -------------- | ------ | -------- | -------------------------------- |
| title | string | 是 | 对话框的标题。 |
| message | string | 是 | 对话框的消息。 |
| buttonPositive | string | 是 | 肯定按钮的文字。 |
| buttonNegative | string | 否 | 否定按钮的文字。 |
| buttonNeutral | string | 否 | 中性按钮的文字。 |

### `requestMultiple()`

```tsx
static requestMultiple(
  permissions: Permission[],
): Promise<{[key in Permission]: PermissionStatus}>;
```

在同一个对话框中提示用户启用多个权限，并返回一个对象，键为权限、值为字符串（见上面的结果字符串），表示用户是允许还是拒绝了请求，或者不希望再被询问。

**参数：**

| 名称 | 类型 | 必填 | 描述 |
| ----------- | ----- | -------- | -------------------------------- |
| permissions | array | 是 | 要请求的权限数组。 |
