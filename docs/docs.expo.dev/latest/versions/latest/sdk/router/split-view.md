---
source_url: https://docs.expo.dev/versions/latest/sdk/router/split-view
source_hash: sha256:277da884e6706bf02cdc1fccc85c37d6d2d1dce914165530f3509a5335cfc0b0
translated_at: 2026-12-05T13:52:55+08:00
translation_version: 1
---

# Expo Router Split View

Expo Router 的一个子模块，提供原生分栏视图布局。

iOS

推荐版本：~58.0.34

> SplitView 是一个 [alpha](https://docs.expo.dev/more/release-statuses.md#alpha) API，在 **Expo SDK 55** 及更高版本中**仅支持 iOS**。该 API 可能会有破坏性变更，尚不适合用于生产环境。

`expo-router/unstable-split-view` 是 `expo-router` 的子模块，导出的组件可用于借助[平台原生系统分栏视图](https://developer.apple.com/design/human-interface-guidelines/split-views)构建分栏视图布局。

> 关于这个面向原生和 web 应用的基于文件的路由库的更多信息，见 [Expo Router](../router.md) 参考。

## 平台支持

Split View 仅在 iOS 上可用。在其他平台上，`SplitView` 组件会自动回退为按标准的 `Slot` 导航器渲染，确保你的应用无需条件代码即可在所有平台上工作。

## iPhone 支持

在 iPhone 上，`SplitView` 会自动把所有列折叠为单个视图，同一时间只显示一列。

### 选择初始列

用 `topColumnForCollapsing` 属性控制分栏视图折叠时显示哪一列：

```tsx
<SplitView topColumnForCollapsing="primary">{/* ... */}</SplitView>
```

可接受的值为 `primary`、`supplementary` 和 `secondary`。未设置时，系统使用其默认行为。

### 在各列之间导航

> `.show()` 方法需要 `react-native-screens` 4.24.0 或更高版本。SDK 55 捆绑的是 `~4.23.0`，因此要使用此特性，你需要手动安装 `react-native-screens@~4.24.0`。

使用 `ref` 通过 `show` 方法以编程方式显示指定列：

```tsx
import { useRef } from 'react';
import { Pressable, Text } from 'react-native';
import { SplitView } from 'expo-router/unstable-split-view';
import type { SplitHostCommands } from 'react-native-screens/experimental';

export default function Layout() {
  const ref = useRef<SplitHostCommands>(null);

  return (
    <SplitView ref={ref} topColumnForCollapsing="primary">
      <SplitView.Column>
        <Pressable onPress={() => ref.current?.show('secondary')}>
          <Text>Show main content</Text>
        </Pressable>
      </SplitView.Column>
    </SplitView>
  );
}
```

## 已知限制

#### 不能嵌套

导航层级中只能有一个 `SplitView`。尝试嵌套分栏视图会导致错误。

#### 不能用在其他导航器内部

`SplitView` 不能用在其他导航器内部（`Slot` 除外）。它必须在根布局层级使用。

#### 只允许特定子元素

`SplitView` 只接受 `SplitView.Column` 和 `SplitView.Inspector` 作为直接子元素。其他组件会被忽略并给出警告。

#### 标题栏暂不能自定义

分栏视图各列内的标题栏（导航栏）不能自定义。目前尚不支持自定义标题栏配置。

#### API 有限

当前 API 范围很小，可能无法覆盖所有用例。后续版本会添加更多属性和配置选项。

#### 在 iPhone 上返回上一列

要返回上一列，请点击导航栏中的系统返回按钮。后续版本会为返回导航提供更细粒度的编程控制。

> **注意：** 我们正在积极开发 `SplitView`，并期待你的反馈。你可以在 [Discord](https://chat.expo.dev) 上分享想法、[在 GitHub 上开 issue](https://github.com/expo/expo/issues)，或使用本页底部的 **Feedback** 按钮。

## 安装

要在项目中使用 `expo-router/unstable-split-view`，你需要在项目中安装 `expo-router`。请按 Expo Router 安装指南的说明操作：

[安装 Expo Router](../../../../router/installation.md) — 了解如何在项目中安装 Expo Router。

## 使用 `SplitView.Column`

`SplitView.Column` 在分栏视图布局中定义额外的列。在主内容区域之前，你最多可以添加两列。

### 两栏布局

一个带主内容的简单侧边栏：

图片：使用两栏分栏视图的 iPad 应用截图。

```tsx app/_layout.tsx
import { Link } from 'expo-router';
import { SplitView } from 'expo-router/unstable-split-view';
import { Text, Pressable } from 'react-native';
import { SafeAreaView } from 'react-native-screens/experimental';

export default function Layout() {
  return (
    <SplitView>
      <SplitView.Column>
        <SafeAreaView edges={{ left: true, top: true }} style={{ flex: 1 }}>
          <Link href="/inbox">
            <Pressable style={{ padding: 16 }}>
              <Text>Inbox</Text>
            </Pressable>
          </Link>
          <Link href="/sent">
            <Pressable style={{ padding: 16 }}>
              <Text>Sent</Text>
            </Pressable>
          </Link>
        </SafeAreaView>
      </SplitView.Column>
    </SplitView>
  );
}
```

### 三栏布局

一个带辅助列和主内容的侧边栏：

图片：使用三栏分栏视图的 iPad 应用截图。

```tsx app/_layout.tsx
import { Link, useGlobalSearchParams } from 'expo-router';
import { SplitView } from 'expo-router/unstable-split-view';
import { SafeAreaView } from 'react-native-screens/experimental';

export default function Layout() {
  const params = useGlobalSearchParams();

  return (
    <SplitView>
      <SplitView.Column>
        <SafeAreaView
          edges={{ left: true, top: true }}
          style={{
            flex: 1,
            gap: 16,
            padding: 16,
          }}>
          <Link href="/?col1=1" style={{ fontWeight: params.col1 === '1' ? 'bold' : 'normal' }}>
            Option 1
          </Link>
          <Link href="/?col1=2" style={{ fontWeight: params.col1 === '2' ? 'bold' : 'normal' }}>
            Option 2
          </Link>
          <Link href="/?col1=3" style={{ fontWeight: params.col1 === '3' ? 'bold' : 'normal' }}>
            Option 3
          </Link>
        </SafeAreaView>
      </SplitView.Column>
      <SplitView.Column>
        <SafeAreaView
          edges={{ left: true, top: true }}
          style={{
            flex: 1,
            gap: 16,
            padding: 16,
          }}>
          <Link href={`/?col1=${params.col1}&col2=1`}>Sub-Option 1</Link>
          <Link href={`/?col1=${params.col1}&col2=2`}>Sub-Option 2</Link>
          <Link href={`/?col1=${params.col1}&col2=3`}>Sub-Option 3</Link>
        </SafeAreaView>
      </SplitView.Column>
    </SplitView>
  );
}
```

## 使用 `SplitView.Inspector`

`SplitView.Inspector` 添加一个从尾侧滑入的辅助列，适合显示附加详细信息或元数据：

图片：使用含 inspector 的分栏视图的 iPad 应用截图。

```tsx
<SplitView>
  <SplitView.Column>{/* Sidebar */}</SplitView.Column>
  <SplitView.Inspector>
    <View style={{ flex: 1, padding: 16 }}>
      <Text>Inspector Panel</Text>
    </View>
  </SplitView.Inspector>
</SplitView>
```

## 完整示例

下面是一个三栏的密码管理器风格应用：

`app`

 `_layout.tsx`

 `index.tsx`

 `[type]`

  `[id].tsx`

  `index.tsx`

```tsx app/_layout.tsx
import { Link, Color, useGlobalSearchParams } from 'expo-router';
import { SplitView } from 'expo-router/unstable-split-view';
import { Pressable, ScrollView, StyleSheet, Text, View } from 'react-native';
import { SafeAreaView } from 'react-native-screens/experimental';

export default function Layout() {
  return (
    <SplitView showInspector>
      <SplitView.Column>
        <PasscodeList />
      </SplitView.Column>
      <SplitView.Column>
        <PasswordElementList />
      </SplitView.Column>
      <SplitView.Inspector>
        <InspectorContent />
      </SplitView.Inspector>
    </SplitView>
  );
}

function PasscodeList() {
  return (
    <SafeAreaView edges={{ top: true, left: true }} style={style.passcodeList}>
      <PasscodeCard title="All" param="all" />
      <PasscodeCard title="Passkeys" param="passkeys" />
      <PasscodeCard title="Codes" param="codes" />
      <PasscodeCard title="Security" param="security" />
      <PasscodeCard title="Deleted" param="deleted" />
    </SafeAreaView>
  );
}

const passkeys = ['Github', 'Google', 'Facebook', 'Twitter', 'Apple', 'Microsoft', 'Amazon'];
const security = ['Admin1234', 'Root'];

const all = [...passkeys, ...security];

function PasswordElementList() {
  const params = useGlobalSearchParams();
  const data = (() => {
    switch (params.type) {
      case 'all':
      case undefined:
        return all;
      case 'passkeys':
        return passkeys;
      case 'security':
        return security;
      default:
        return [];
    }
  })();
  return (
    <ScrollView contentInsetAdjustmentBehavior="automatic" style={{ backgroundColor: undefined }}>
      {data.map(item => (
        <PasswordElement key={item} title={item} />
      ))}
    </ScrollView>
  );
}

function PasscodeCard({ param, title }: { param: string; title: string }) {
  const params = useGlobalSearchParams();
  const isActive = params.type === param;
  return (
    <Link
      href={`/${param}/`}
      disabled={isActive}
      style={[
        style.passcodeCard,
        {
          backgroundColor: isActive ? Color.ios.systemBlue : Color.ios.systemGray6,
        },
      ]}
      asChild>
      <Pressable>
        <Text style={{ color: isActive ? 'white' : 'black', fontSize: 16 }}>{title}</Text>
      </Pressable>
    </Link>
  );
}

function PasswordElement({ title }: { title: string }) {
  const params = useGlobalSearchParams();
  const isActive = params.id === title;
  return (
    <Link href={`/${params.type}/${title}/`} asChild>
      <Pressable
        style={{
          backgroundColor: isActive ? Color.ios.systemBlue : undefined,
          padding: 12,
        }}>
        <SafeAreaView edges={{ left: true }}>
          <Text style={{ color: isActive ? 'white' : 'black', fontSize: 16 }}>{title}</Text>
        </SafeAreaView>
      </Pressable>
    </Link>
  );
}

function InspectorContent() {
  return (
    <View style={style.inspectorContent}>
      <Text>Inspector</Text>
    </View>
  );
}

const style = StyleSheet.create({
  passcodeList: {
    flex: 1,
    flexWrap: 'wrap',
    gap: 8,
    flexDirection: 'row',
    padding: 8,
  },
  passcodeCard: {
    width: '48%',
    padding: 12,
    borderRadius: 12,
    justifyContent: 'center',
    alignItems: 'center',
    height: 50,
  },
  inspectorContent: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
});
```

```tsx app/index.tsx
import { Redirect } from 'expo-router';

export default function Index() {
  return <Redirect href="/all/" />;
}
```

```tsx app/[type]/index.tsx
import { Color } from 'expo-router';
import { Text, View } from 'react-native';

export default function Index() {
  return (
    <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center' }}>
      <Text style={{ color: Color.ios.label, fontSize: 24, fontWeight: 'bold' }}>
        Nothing is selected
      </Text>
    </View>
  );
}
```

```tsx app/[type]/[id].tsx
import { useLocalSearchParams } from 'expo-router';
import { Text, View } from 'react-native';

export default function Id() {
  const { id } = useLocalSearchParams();

  return (
    <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center' }}>
      <Text>ID: {id}</Text>
    </View>
  );
}
```

## API

```js
import { SplitView } from 'expo-router/unstable-split-view';
```

## 组件

### `SplitView`

支持的平台：iOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[SplitViewProps](./split-view.md#splitviewprops)\>

受支持属性的完整列表见 [`SplitHostProps`](http://github.com/software-mansion/react-native-screens/blob/main/src/components/gamma/split/SplitHost.types.ts#L117)

SplitViewProps

### `activityEnabled`

支持的平台：iOS。

可选 • 类型：`boolean` • 默认值：`false`

为详情槽位渲染的屏幕启用 React Activity。

### `children`

支持的平台：iOS。

可选 • 类型：[ReactNode](https://reactnative.dev/docs/react-node)

#### 继承的属性

-   [Omit](https://www.typescriptlang.org/docs/handbook/utility-types.html#omittype-keys)<SplitHostProps, 'children'\>

### `SplitView.Column`

支持的平台：iOS。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[SplitViewColumnProps](./split-view.md#splitviewcolumnprops)\>

SplitViewColumnProps

### `children`

支持的平台：iOS。

可选 • 类型：[ReactNode](https://reactnative.dev/docs/react-node)

### `SplitView.Inspector`

支持的平台：iOS 26+。

类型：React.[Element](https://www.typescriptlang.org/docs/handbook/jsx.html#function-component)<[SplitViewColumnProps](./split-view.md#splitviewcolumnprops)\>
