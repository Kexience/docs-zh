---
source_url: https://reactnative.dev/docs/layoutanimation
source_hash: sha256:14a95376223bee330f1c39b1166dac548436cca1119496f354734b5180cf0edc
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# LayoutAnimation

在下一次布局发生时，自动把视图动画到它们的新位置。

使用此 API 的常见方式是在函数组件中更新 state Hook 之前、在类组件中调用 `setState` 之前调用它。

:::note
在 **Android** 上，使用**旧架构**时，你需要通过 `UIManager` 启用布局动画。该标志会全局启用布局动画，只需在触发任何布局动画之前调用一次（例如在应用的根入口文件 `index.js` 或根组件中）：

```js
if (Platform.OS === 'android') {
  if (UIManager.setLayoutAnimationEnabledExperimental) {
    UIManager.setLayoutAnimationEnabledExperimental(true);
  }
}
```

在**新架构**上，布局动画会自动启用，无需调用 `setLayoutAnimationEnabledExperimental`（它是空操作）。
:::

## 示例

```tsx
import {useState} from 'react';
import {
  LayoutAnimation,
  Platform,
  StyleSheet,
  Text,
  TouchableOpacity,
  UIManager,
  View,
} from 'react-native';
import {SafeAreaView, SafeAreaProvider} from 'react-native-safe-area-context';

if (
  Platform.OS === 'android' &&
  UIManager.setLayoutAnimationEnabledExperimental
) {
  UIManager.setLayoutAnimationEnabledExperimental(true);
}
const App = () => {
  const [expanded, setExpanded] = useState(false);

  return (
    <SafeAreaProvider>
      <SafeAreaView style={style.container}>
        <TouchableOpacity
          onPress={() => {
            LayoutAnimation.configureNext(LayoutAnimation.Presets.spring);
            setExpanded(!expanded);
          }}>
          <Text>Press me to {expanded ? 'collapse' : 'expand'}!</Text>
        </TouchableOpacity>
        {expanded && (
          <View style={style.tile}>
            <Text>I disappear sometimes!</Text>
          </View>
        )}
      </SafeAreaView>
    </SafeAreaProvider>
  );
};

const style = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    gap: 16,
  },
  tile: {
    backgroundColor: 'lightgrey',
    borderWidth: 0.5,
    borderColor: '#d6d7da',
    padding: 4,
  },
});

export default App;
```

# 参考

## 方法

### `configureNext()`

```tsx
static configureNext(
  config: LayoutAnimationConfig,
  onAnimationDidEnd?: () => void,
  onAnimationDidFail?: () => void,
);
```

安排在下一次布局时执行一次动画。

#### 参数：

| 名称               | 类型     | 是否必填 | 说明                       |
| ------------------ | -------- | -------- | -------------------------- |
| config             | object   | 是       | 见下面的 config 说明。     |
| onAnimationDidEnd  | function | 否       | 动画结束时调用。           |
| onAnimationDidFail | function | 否       | 动画失败时调用。           |

`config` 参数是一个包含下列键的对象。[`create`](./layoutanimation.md#create) 会返回一个可用作 `config` 的对象，而 [`Presets`](./layoutanimation.md#presets) 中的对象也都可以直接作为 `config` 传入。

- `duration`，单位为毫秒
- `create`，用于为新视图做进入动画的可选配置
- `update`，用于为已更新的视图做动画的可选配置
- `delete`，用于为被移除的视图做动画的可选配置

传给 `create`、`update` 或 `delete` 的配置包含以下键：

- `type`，要使用的[动画类型](./layoutanimation.md#types)
- `property`，要做动画的[布局属性](./layoutanimation.md#properties)（可选，但对 `create` 和 `delete` 推荐设置）
- `springDamping`（number，可选，仅用于 `type: Type.spring`）
- `initialVelocity`（number，可选）
- `delay`（number，可选）
- `duration`（number，可选）

### `create()`

```tsx
static create(duration, type, creationProp)
```

一个辅助方法，用于创建一个对象（含 `create`、`update` 和 `delete` 字段）以便传给 [`configureNext`](./layoutanimation.md#configurenext)。`type` 参数是一个[动画类型](./layoutanimation.md#types)，`creationProp` 参数是一个[布局属性](./layoutanimation.md#properties)。

**示例：**

```tsx
import {useState} from 'react';
import {
  View,
  Platform,
  UIManager,
  LayoutAnimation,
  StyleSheet,
  Button,
} from 'react-native';

if (
  Platform.OS === 'android' &&
  UIManager.setLayoutAnimationEnabledExperimental
) {
  UIManager.setLayoutAnimationEnabledExperimental(true);
}

const App = () => {
  const [boxPosition, setBoxPosition] = useState('left');

  const toggleBox = () => {
    LayoutAnimation.configureNext({
      duration: 500,
      create: {type: 'linear', property: 'opacity'},
      update: {type: 'spring', springDamping: 0.4},
      delete: {type: 'linear', property: 'opacity'},
    });
    setBoxPosition(boxPosition === 'left' ? 'right' : 'left');
  };

  return (
    <View style={styles.container}>
      <View style={styles.buttonContainer}>
        <Button title="Toggle Layout" onPress={toggleBox} />
      </View>
      <View
        style={[styles.box, boxPosition === 'left' ? null : styles.moveRight]}
      />
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'flex-start',
    justifyContent: 'center',
  },
  box: {
    height: 100,
    width: 100,
    borderRadius: 5,
    margin: 8,
    backgroundColor: 'blue',
  },
  moveRight: {
    alignSelf: 'flex-end',
    height: 200,
    width: 200,
  },
  buttonContainer: {
    alignSelf: 'center',
  },
});

export default App;
```

## 属性

### Types

动画类型的枚举，用于 [`create`](./layoutanimation.md#create) 方法，或 [`configureNext`](./layoutanimation.md#configurenext) 的 `create`/`update`/`delete` 配置中。（用法示例：`LayoutAnimation.Types.easeIn`）

| Types         |
| ------------- |
| spring        |
| linear        |
| easeInEaseOut |
| easeIn        |
| easeOut       |
| keyboard      |

### Properties

布局属性的枚举，用于 [`create`](./layoutanimation.md#create) 方法，或 [`configureNext`](./layoutanimation.md#configurenext) 的 `create`/`update`/`delete` 配置中，表示要做动画的布局属性。（用法示例：`LayoutAnimation.Properties.opacity`）

| Properties |
| ---------- |
| opacity    |
| scaleX     |
| scaleY     |
| scaleXY    |

### Presets

一组预定义的动画配置，可以传给 [`configureNext`](./layoutanimation.md#configurenext)。

| Presets       | 值                                                                                                                                                             |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| easeInEaseOut | `create(300, 'easeInEaseOut', 'opacity')`                                                                                                                      |
| linear        | `create(500, 'linear', 'opacity')`                                                                                                                             |
| spring        | `{duration: 700, create: {type: 'linear', property: 'opacity'}, update: {type: 'spring', springDamping: 0.4}, delete: {type: 'linear', property: 'opacity'} }` |

### `easeInEaseOut`

以 `Presets.easeInEaseOut` 调用 `configureNext()`。

### `linear`

以 `Presets.linear` 调用 `configureNext()`。

### `spring`

以 `Presets.spring` 调用 `configureNext()`。

**示例：**

```tsx
import {useState} from 'react';
import {
  View,
  Platform,
  UIManager,
  LayoutAnimation,
  StyleSheet,
  Button,
} from 'react-native';

if (
  Platform.OS === 'android' &&
  UIManager.setLayoutAnimationEnabledExperimental
) {
  UIManager.setLayoutAnimationEnabledExperimental(true);
}

const App = () => {
  const [firstBoxPosition, setFirstBoxPosition] = useState('left');
  const [secondBoxPosition, setSecondBoxPosition] = useState('left');
  const [thirdBoxPosition, setThirdBoxPosition] = useState('left');

  const toggleFirstBox = () => {
    LayoutAnimation.configureNext(LayoutAnimation.Presets.easeInEaseOut);
    setFirstBoxPosition(firstBoxPosition === 'left' ? 'right' : 'left');
  };

  const toggleSecondBox = () => {
    LayoutAnimation.configureNext(LayoutAnimation.Presets.linear);
    setSecondBoxPosition(secondBoxPosition === 'left' ? 'right' : 'left');
  };

  const toggleThirdBox = () => {
    LayoutAnimation.configureNext(LayoutAnimation.Presets.spring);
    setThirdBoxPosition(thirdBoxPosition === 'left' ? 'right' : 'left');
  };

  return (
    <View style={styles.container}>
      <View style={styles.buttonContainer}>
        <Button title="EaseInEaseOut" onPress={toggleFirstBox} />
      </View>
      <View
        style={[
          styles.box,
          firstBoxPosition === 'left' ? null : styles.moveRight,
        ]}
      />
      <View style={styles.buttonContainer}>
        <Button title="Linear" onPress={toggleSecondBox} />
      </View>
      <View
        style={[
          styles.box,
          secondBoxPosition === 'left' ? null : styles.moveRight,
        ]}
      />
      <View style={styles.buttonContainer}>
        <Button title="Spring" onPress={toggleThirdBox} />
      </View>
      <View
        style={[
          styles.box,
          thirdBoxPosition === 'left' ? null : styles.moveRight,
        ]}
      />
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'flex-start',
    justifyContent: 'center',
  },
  box: {
    height: 100,
    width: 100,
    borderRadius: 5,
    margin: 8,
    backgroundColor: 'blue',
  },
  moveRight: {
    alignSelf: 'flex-end',
  },
  buttonContainer: {
    alignSelf: 'center',
  },
});

export default App;
```
