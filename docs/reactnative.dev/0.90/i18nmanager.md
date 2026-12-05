---
source_url: https://reactnative.dev/docs/i18nmanager
source_hash: sha256:2e6f1570480b34f63bfe16e5c0bbd805bce7a1058e10590fc586d532b4b16a64
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# I18nManager

`I18nManager` 模块提供了用于管理从右到左（RTL）布局支持的工具，适用于阿拉伯语、希伯来语等语言。它提供控制 RTL 行为以及检查当前布局方向的方法。

## 示例

### 根据 RTL 调整位置与动画

如果你用绝对定位让元素与其他 flexbox 元素对齐，那么在 RTL 语言下它们可能对不齐。可以用 `isRTL` 来调整对齐方式或动画。

```tsx
import {I18nManager, Text, View} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  // Change to `true` to see the effect in a non-RTL language
  const isRTL = I18nManager.isRTL;
  return (
    <SafeAreaProvider>
      <SafeAreaView>
        <View
          style={{
            position: 'absolute',
            left: isRTL ? undefined : 0,
            right: isRTL ? 0 : undefined,
          }}>
          {isRTL ? <Text>Back &gt;</Text> : <Text>&lt; Back</Text>}
        </View>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

export default App;
```

### 开发期间

```tsx
import {useState} from 'react';
import {Alert, I18nManager, StyleSheet, Switch, Text, View} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

const App = () => {
  const [rtl, setRTL] = useState(I18nManager.isRTL);
  return (
    <SafeAreaProvider>
      <SafeAreaView>
        <View style={styles.container}>
          <View style={styles.forceRtl}>
            <Text>Force RTL in Development:</Text>
            <Switch
              value={rtl}
              onValueChange={value => {
                setRTL(value);
                I18nManager.forceRTL(value);
                Alert.alert(
                  'Reload this page',
                  'Please reload this page to change the UI direction! ' +
                    'All examples in this app will be affected. ' +
                    'Check them out to see what they look like in RTL layout.',
                );
              }}
            />
          </View>
        </View>
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const styles = StyleSheet.create({
  container: {
    padding: 20,
  },
  forceRtl: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
  },
});

export default App;
```

# 参考

## 属性

### `isRTL`

```typescript
static isRTL: boolean;
```

一个布尔值，表示应用当前是否处于 RTL 布局模式。

`isRTL` 的值由以下逻辑决定：

- 如果 `forceRTL` 为 `true`，`isRTL` 返回 `true`
- 如果 `allowRTL` 为 `false`，`isRTL` 返回 `false`
- 否则，在满足以下条件时 `isRTL` 为 `true`：
  - **iOS：**
    - 设备上用户偏好的语言是 RTL 语言
    - 应用定义的本地化语言（在 Xcode 项目文件（`knownRegions = (...)`）中定义）包含用户所选的语言
  - **Android：**
    - 设备上用户偏好的语言是 RTL 语言
    - 应用的 `AndroidManifest.xml` 在 `<application>` 元素上定义了 `android:supportsRTL="true"`

### `doLeftAndRightSwapInRTL`

```typescript
static doLeftAndRightSwapInRTL: boolean;
```

一个布尔值，表示在 RTL 模式下是否应自动交换左右样式属性。启用后，在 RTL 布局中 left 会变成 right，right 会变成 left。

## 方法

### `allowRTL()`

```typescript
static allowRTL: (allowRTL: boolean) => void;
```

启用或禁用应用的 RTL 布局支持。

**参数：**

- `allowRTL`（boolean）：是否允许 RTL 布局

**重要说明：**

- 改动在下次应用启动时生效，而不是立即生效
- 该设置在应用重启后仍然保留

### `forceRTL()`

```typescript
static forceRTL: (forced: boolean) => void;
```

强制应用使用 RTL 布局，无论设备语言设置如何。这主要适用于在开发期间测试 RTL 布局。

避免在生产应用中强制 RTL，因为它需要完全重启应用才能生效，会导致糟糕的用户体验。

**参数：**

- `forced`（boolean）：是否强制 RTL 布局

**重要说明：**

- 改动在下次应用启动时才完全生效，而不是立即生效
- 该设置在应用重启后仍然保留
- 仅用于开发和测试。在生产环境中，你应当彻底禁止 RTL，或妥善处理它（见 `isRTL`）

### `swapLeftAndRightInRTL()`

```typescript
static swapLeftAndRightInRTL: (swapLeftAndRight: boolean) => void;
```

在 RTL 模式下交换左右样式属性。启用后，在 RTL 布局中 left 会变成 right，right 会变成 left。不影响 `isRTL` 的值。
