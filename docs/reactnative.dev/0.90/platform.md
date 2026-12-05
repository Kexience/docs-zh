---
source_url: https://reactnative.dev/docs/platform
source_hash: sha256:38d7e692bdd9d182c3d5291617d64f6471d209b15bb5cb5551ca75358d5bbe15
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# Platform

## 示例

```tsx
import {Platform, StyleSheet, Text, ScrollView} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  return (
    <SafeAreaProvider>
      <SafeAreaView style={styles.safeArea}>
        <ScrollView contentContainerStyle={styles.container}>
          <Text>OS</Text>
          <Text style={styles.value}>{Platform.OS}</Text>
          <Text>OS Version</Text>
          <Text style={styles.value}>{Platform.Version}</Text>
          <Text>isTV</Text>
          <Text style={styles.value}>{Platform.isTV.toString()}</Text>
          {Platform.OS === 'ios' && (
            <>
              <Text>isPad</Text>
              <Text style={styles.value}>{Platform.isPad.toString()}</Text>
            </>
          )}
          <Text>Constants</Text>
          <Text style={styles.value}>
            {JSON.stringify(Platform.constants, null, 2)}
          </Text>
        </ScrollView>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
  value: {
    fontWeight: '600',
    padding: 4,
    marginBottom: 8,
  },
  safeArea: {
    flex: 1,
  },
});

export default App;
```

# 参考

## 属性

### `constants`

```tsx
static constants: PlatformConstants;
```

返回一个对象，包含与该平台相关的所有可用通用常量和专有常量。

**属性：**

|
名称
                   | 类型    | 可选 | 描述 |
| --------------------------------------------------------- | ------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| isDisableAnimations                                       | boolean | 是      | 动画是否应被禁用。未设置时默认为 `isTesting` 的值。 |
| isTesting                                                 | boolean | 否      | |
| reactNativeVersion                                        | object  | 否      | React Native 版本信息。键为 `major`、`minor`、`patch`，可选 `prerelease`，值为 `number`。 |
| Version Android      | number  | 否      | Android 专有的操作系统版本常量。 |
| Release Android      | string  | 否      | |
| Serial Android       | string  | 否      | Android 设备的硬件序列号。 |
| Fingerprint Android  | string  | 否      | 唯一标识该构建的字符串。 |
| Model Android        | string  | 否      | Android 设备面向最终用户的名称。 |
| Brand Android        | string  | 否      | 产品或硬件所关联的、消费者可见的品牌。 |
| Manufacturer Android | string  | 否      | Android 设备的制造商。 |
| ServerHost Android   | string  | 是      | |
| uiMode Android       | string  | 否      | 可能取值有：`'car'`、`'desk'`、`'normal'`、`'tv'`、`'watch'` 和 `'unknown'`。阅读更多关于 [Android ModeType](https://developer.android.com/reference/android/app/UiModeManager.html) 的内容。 |
| forceTouchAvailable iOS  | boolean | 否      | 表示设备上 3D Touch 是否可用。 |
| interfaceIdiom iOS       | string  | 否      | 设备的界面类型。阅读更多关于 [UIUserInterfaceIdiom](https://developer.apple.com/documentation/uikit/uiuserinterfaceidiom) 的内容。 |
| osVersion iOS            | string  | 否      | iOS 专有的操作系统版本常量。 |
| systemName iOS           | string  | 否      | iOS 专有的操作系统名称常量。 |

### `isDisableAnimations`

```tsx
static isDisableAnimations: boolean;
```

当动画被关闭时返回 `true`，通常是在自动化测试期间。如果未设置，则回退到 [`isTesting`](#istesting)。在 Android 上，可以通过 `IS_DISABLE_ANIMATIONS` 系统属性设置。

| 类型 |
| ------- |
| boolean |

### `isPad` （iOS）

```tsx
static isPad: boolean;
```

返回一个布尔值，表示设备是否为 iPad。

| 类型 |
| ------- |
| boolean |

### `isTV`

```tsx
static isTV: boolean;
```

返回一个布尔值，表示设备是否为 TV。

| 类型 |
| ------- |
| boolean |

### `isVision`

```tsx
static isVision: boolean;
```

返回一个布尔值，表示设备是否为 Apple Vision。_如果你使用的是 [Apple Vision Pro（Designed for iPad）](https://developer.apple.com/documentation/visionos/determining-whether-to-bring-your-app-to-visionos)，`isVision` 会是 `false`，但 `isPad` 会是 `true`_

| 类型 |
| ------- |
| boolean |

### `isTesting`

```tsx
static isTesting: boolean;
```

返回一个布尔值，表示应用是否以设置了测试标志的开发者模式运行。

| 类型 |
| ------- |
| boolean |

### `OS`

```tsx
static OS: 'android' | 'ios';
```

返回表示当前操作系统的字符串值。

| 类型 |
| -------------------------- |
| enum(`'android'`, `'ios'`) |

### `Version`

```tsx
static Version: 'number' | 'string';
```

返回操作系统的版本。

| 类型 |
| ---------------------------------------------------------------------------------------------------- |
| number Androidstring iOS |

## 方法

### `select()`

```tsx
static select(config: Record<string, T>): T;
```

返回针对你当前所运行平台最合适的值。

#### 参数：

| 名称 | 类型 | 必填 | 描述 |
| ------ | ------ | -------- | ----------------------------- |
| config | object | 是 | 见下面的 config 说明。 |

select 方法返回针对你当前所运行平台最合适的值。也就是说，如果你在手机上运行，`android` 和 `ios` 键会优先。如果它们没有指定，则使用 `native` 键，然后使用 `default` 键。

`config` 参数是一个具有以下键的对象：

- `android`（any）
- `ios`（any）
- `native`（any）
- `default`（any）

**用法示例：**

```tsx
import {Platform, StyleSheet} from 'react-native';

const styles = StyleSheet.create({
  container: {
    flex: 1,
    ...Platform.select({
      android: {
        backgroundColor: 'green',
      },
      ios: {
        backgroundColor: 'red',
      },
      default: {
        // other platforms, web for example
        backgroundColor: 'blue',
      },
    }),
  },
});
```

这将使容器在所有平台上具有 `flex: 1`，在 Android 上背景色为绿色，在 iOS 上背景色为红色，在其他平台上背景色为蓝色。

由于对应平台键的值可以是 `any` 类型，[`select`](./platform.md#select) 方法也可以用来返回平台特定的组件，如下所示：

```tsx
const Component = Platform.select({
  ios: () => require('ComponentIOS'),
  android: () => require('ComponentAndroid'),
})();

<Component />;
```

```tsx
const Component = Platform.select({
  native: () => require('ComponentForNative'),
  default: () => require('ComponentForWeb'),
})();

<Component />;
```
