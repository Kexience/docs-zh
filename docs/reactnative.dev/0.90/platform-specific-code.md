---
source_url: https://reactnative.dev/docs/platform-specific-code
source_hash: sha256:8fc78221d04de66c15d877447b8394b2dd0a9f33c46e3881d54518b5953ee05b
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 平台特定的代码

构建跨平台应用时，你会希望尽可能复用代码。但有时也会出现代码确实应该有差异的场景，例如你可能想为 Android 和 iOS 实现各自不同的视觉组件。

React Native 提供了两种按平台组织、分离代码的方式：

- 使用 [`Platform` 模块](./platform-specific-code.md#platform-module)。
- 使用[平台特定的文件扩展名](./platform-specific-code.md#platform-specific-extensions)。

某些组件可能带有只在某一个平台上生效的属性。所有这些 props 都标注了 `@platform`，并在网站上旁边带有一个小徽标。

## Platform 模块

React Native 提供了一个模块，用来检测应用运行所在的平台。你可以用检测逻辑来实现平台特定的代码。当组件的只有一小部分与平台相关时，用这种方式。

```tsx
import {Platform, StyleSheet} from 'react-native';

const styles = StyleSheet.create({
  height: Platform.OS === 'ios' ? 200 : 100,
});
```

在 iOS 上运行时 `Platform.OS` 为 `ios`，在 Android 上运行时为 `android`。

还有一个 `Platform.select` 方法：给定一个对象，其键可以是 `'ios' | 'android' | 'native' | 'default'` 之一，它会返回最适合当前运行平台的值。也就是说，如果你在手机上运行，`ios` 和 `android` 键会优先。如果它们没有指定，则使用 `native` 键，然后是 `default` 键。

```tsx
import {Platform, StyleSheet} from 'react-native';

const styles = StyleSheet.create({
  container: {
    flex: 1,
    ...Platform.select({
      ios: {
        backgroundColor: 'red',
      },
      android: {
        backgroundColor: 'green',
      },
      default: {
        // other platforms, web for example
        backgroundColor: 'blue',
      },
    }),
  },
});
```

这会让容器在所有平台上都带有 `flex: 1`，在 iOS 上为红色背景，在 Android 上为绿色背景，在其他平台上为蓝色背景。

由于它接受任意（`any`）值，你也可以用它返回平台特定的组件，如下所示：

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

### 检测 Android 版本（Android）

在 Android 上，`Platform` 模块还可以用来检测应用运行所在的 Android 平台版本：

```tsx
import {Platform} from 'react-native';

if (Platform.Version === 25) {
  console.log('Running on Nougat!');
}
```

**注意**：`Version` 是 Android API 版本，而不是 Android OS 版本。要查找对应关系，请参考 [Android 版本历史](https://en.wikipedia.org/wiki/Android_version_history#Overview)。

### 检测 iOS 版本（iOS）

在 iOS 上，`Version` 是 `-[UIDevice systemVersion]` 的结果，即一个表示当前操作系统版本的字符串。系统版本的一个例子是 "10.3"。例如，要在 iOS 上检测主版本号：

```tsx
import {Platform} from 'react-native';

const majorVersionIOS = parseInt(Platform.Version, 10);
if (majorVersionIOS <= 9) {
  console.log('Work around a change in behavior');
}
```

## 平台特定的扩展名

当平台特定的代码更复杂时，你应该考虑把代码拆到单独的文件里。React Native 会检测文件是否带有 `.ios.` 或 `.android.` 扩展名，并在其他组件需要时加载对应的平台文件。

例如，假设你的项目里有下面这些文件：

```shell
BigButton.ios.js
BigButton.android.js
```

你就可以这样引入该组件：

```tsx
import BigButton from './BigButton';
```

React Native 会根据运行平台自动选用正确的文件。

## 原生特定的扩展名（即与 NodeJS 和 Web 共享代码）

当一个模块需要在 NodeJS/Web 与 React Native 之间共享，但并没有 Android/iOS 差异时，你也可以使用 `.native.js` 扩展名。对于在 React Native 和 ReactJS 之间共享公共代码的项目，这尤其有用。

例如，假设你的项目里有下面这些文件：

```shell
Container.js # picked up by webpack, Rollup or any other Web bundler
Container.native.js # picked up by the React Native bundler for both Android and iOS (Metro)
```

你依然可以在不带 `.native` 扩展名的情况下引入它，如下所示：

```tsx
import Container from './Container';
```

**进阶提示：** 配置你的 Web 打包器忽略 `.native.js` 扩展名，以免生产环境的 bundle 里存在无用代码，从而减小最终 bundle 的体积。
