---
source_url: https://reactnative.dev/docs/reactnativeversion
source_hash: sha256:81095146f7b7c9083d0f0a6fed0e1008ab420ad60157cbc91bc26fb90cd072f9
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# ReactNativeVersion

```tsx
import {ReactNativeVersion} from 'react-native';
```

`ReactNativeVersion` API 在 JS 侧暴露解析后的 `react-native` 包版本。应用和库可以用它检查兼容性，或开启与版本相关的行为。

:::note

另外，我们的公共 API 中已经有 [`Platform.constants.reactNativeVersion`](./platform.md#constants)。**不过**那是各平台**原生上报**的 React Native 版本。

:::

## 示例

```tsx
import {ReactNativeVersion} from 'react-native';

const version = ReactNativeVersion.getVersionString(); // 0.88.1
const {major, minor, patch, prerelease} = ReactNativeVersion;
major; // 0
minor; // 88
patch; // 1
prerelease; // null
```

# 参考

## 属性

### `major`

```tsx
static major: number;
```

解析后的 `react-native` 包的主版本号。

### `minor`

```tsx
static minor: number;
```

解析后的 `react-native` 包的次版本号。

### `patch`

```tsx
static patch: number;
```

解析后的 `react-native` 包的补丁版本号。

### `prerelease`

```tsx
static prerelease: string | null;
```

解析后的 `react-native` 包的预发布标签；稳定版为 `null`。

## 方法

### `getVersionString()`

```tsx
static getVersionString(): string;
```

返回完整版本字符串，格式为 `major.minor.patch` 或 `major.minor.patch-prerelease`。
