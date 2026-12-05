---
source_url: https://reactnative.dev/docs/typescript
source_hash: sha256:bb4168d58f74084c9156e47f6a4a3001976f818057b0f41e7efc4fe64a787265
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 使用 TypeScript

[TypeScript][ts] 是一种通过添加类型定义来扩展 JavaScript 的语言。新的 React Native 项目默认面向 TypeScript，但也支持 JavaScript 和 Flow。

## TypeScript 入门

用 [React Native CLI](./getting-started-without-a-framework.md#step-1-creating-a-new-application) 或 [Ignite][ignite] 之类流行模板创建的新项目会默认使用 TypeScript。

TypeScript 也可以与 [Expo][expo] 一起使用，Expo 维护着 TypeScript 模板，或者会在你向项目中添加 `.ts` 或 `.tsx` 文件时提示你自动安装并配置 TypeScript。

```shell
npx create-expo-app --template
```

## 向已有项目添加 TypeScript

1. 向项目添加 TypeScript、类型定义和 ESLint 插件。

#### npm

```shell
npm install -D typescript @react-native/typescript-config @types/jest @types/react @types/react-test-renderer
```

#### Yarn

```shell
yarn add --dev typescript @react-native/typescript-config @types/jest @types/react @types/react-test-renderer
```

:::note
该命令会安装每个依赖的最新版本。这些版本可能需要修改，以匹配你项目已使用的包。你可以用 [React Native Upgrade Helper](https://react-native-community.github.io/upgrade-helper/) 之类的工具查看 React Native 随附的版本。
:::

2. 添加 TypeScript 配置文件。在项目根目录创建 `tsconfig.json`：

```json title="tsconfig.json"
{
  "extends": "@react-native/typescript-config"
}
```

3. 把一个 JavaScript 文件重命名为 `*.tsx`

:::warning
你应该保持 `./index.js` 入口文件原样，否则在打包生产构建时可能会遇到问题。
:::

4. 运行 `tsc` 对你的新 TypeScript 文件做类型检查。

#### npm

```shell
npx tsc
```

#### Yarn

```shell
yarn tsc
```

## 改用 JavaScript 而不是 TypeScript

React Native 默认让新应用使用 TypeScript，但仍然可以使用 JavaScript。扩展名为 `.jsx` 的文件会被当作 JavaScript 而非 TypeScript，并且不会做类型检查。TypeScript 模块仍然可以导入 JavaScript 模块，反之亦然。

## TypeScript 与 React Native 如何协作

开箱情况下，TypeScript 源码在打包时由 [Babel][babel] 转换。我们建议你只用 TypeScript 编译器做类型检查。这是新建应用中 `tsc` 的默认行为。如果你有已有的 TypeScript 代码要迁移到 React Native，改用 Babel 替代 TypeScript 有[一两点注意事项][babel-7-caveats]。

## React Native + TypeScript 是什么样的

你可以通过 `React.Component<Props, State>` 为 React 组件的 [Props](./props.md) 和 [State](./state.md) 提供接口，这会在 JSX 中使用该组件时提供类型检查和编辑器自动补全。

```tsx title="components/Hello.tsx"
import {useState} from 'react';
import {Button, StyleSheet, Text, View} from 'react-native';

export type Props = {
  name: string;
  baseEnthusiasmLevel?: number;
};

function Hello({name, baseEnthusiasmLevel = 0}: Props) {
  const [enthusiasmLevel, setEnthusiasmLevel] = useState(
    baseEnthusiasmLevel,
  );

  const onIncrement = () =>
    setEnthusiasmLevel(enthusiasmLevel + 1);
  const onDecrement = () =>
    setEnthusiasmLevel(
      enthusiasmLevel > 0 ? enthusiasmLevel - 1 : 0,
    );

  const getExclamationMarks = (numChars: number) =>
    numChars > 0 ? Array(numChars + 1).join('!') : '';

  return (
    <View style={styles.container}>
      <Text style={styles.greeting}>
        Hello {name}
        {getExclamationMarks(enthusiasmLevel)}
      </Text>
      <View>
        <Button
          title="Increase enthusiasm"
          accessibilityLabel="increment"
          onPress={onIncrement}
          color="blue"
        />
        <Button
          title="Decrease enthusiasm"
          accessibilityLabel="decrement"
          onPress={onDecrement}
          color="red"
        />
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  greeting: {
    fontSize: 20,
    fontWeight: 'bold',
    margin: 16,
  },
});

export default Hello;
```

你可以在 [TypeScript playground][tsplay] 中进一步探索语法。

## 在哪里找到有用的建议

- [TypeScript 手册][ts-handbook]
- [React 关于 TypeScript 的文档][react-ts]
- [React + TypeScript 速查表][cheat]对如何把 React 与 TypeScript 一起使用有很好的概述

## 在 TypeScript 中使用自定义路径别名

要在 TypeScript 中使用自定义路径别名，你需要让路径别名在 Babel 和 TypeScript 中都能工作。做法如下：

1. 编辑 `tsconfig.json`，加入你的[自定义路径映射][path-map]。让 `src` 根目录下的任何内容都可以在不带前置路径引用的情况下访问，并允许通过 `tests/File.tsx` 访问任何测试文件：

```diff
{
-  "extends": "@react-native/typescript-config"
+  "extends": "@react-native/typescript-config",
+  "compilerOptions": {
+    "baseUrl": ".",
+    "paths": {
+      "*": ["src/*"],
+      "tests": ["tests/*"],
+      "@components/*": ["src/components/*"],
+    },
+  }
}
```

2. 把 [`babel-plugin-module-resolver`][bpmr] 作为开发依赖加入项目：

#### npm

```shell
npm install --save-dev babel-plugin-module-resolver
```

#### Yarn

```shell
yarn add --dev babel-plugin-module-resolver
```

3. 最后，配置你的 `babel.config.js`（注意 `babel.config.js` 的语法与 `tsconfig.json` 不同）：

```diff
{
   presets: ['module:metro-react-native-babel-preset'],
+  plugins: [
+    [
+       'module-resolver',
+       {
+         root: ['./src'],
+         extensions: ['.ios.js', '.android.js', '.js', '.ts', '.tsx', '.json'],
+         alias: {
+           tests: ['./tests/'],
+           "@components": "./src/components",
+         }
+       }
+    ]
+  ]
}
```

[react-ts]: https://react.dev/learn/typescript
[ts]: https://www.typescriptlang.org/
[flow]: https://flow.org
[ts-template]: https://github.com/react-native-community/react-native-template-typescript
[babel]: /docs/javascript-environment#javascript-syntax-transformers
[babel-7-caveats]: https://babeljs.io/docs/en/next/babel-plugin-transform-typescript
[cheat]: https://github.com/typescript-cheatsheets/react-typescript-cheatsheet#reacttypescript-cheatsheets
[ts-handbook]: https://www.typescriptlang.org/docs/handbook/intro.html
[path-map]: https://www.typescriptlang.org/docs/handbook/module-resolution.html#path-mapping
[bpmr]: https://github.com/tleunen/babel-plugin-module-resolver
[expo]: https://expo.io
[ignite]: https://github.com/infinitered/ignite
[tsplay]: https://www.typescriptlang.org/play?strictNullChecks=false&jsx=3#code/JYWwDg9gTgLgBAJQKYEMDG8BmUIjgcilQ3wG4BYAKFEljgG8AhAVxhggDsAaOAZRgCeAGyS8AFkiQweAFSQAPaXABqwJAHcAvnGy4CRdDAC0HFDGAA3JGSpUFteILBI4ABRxgAznAC8DKnBwpiBIAFxwnjBQwBwA5hSUgQBGKJ5IAKIcMGLMnsCpIAAySFZCAPzhHMwgSUhQCZq2lGickXAAEkhCQhDhyIYAdABiAMIAPO4QXgB8vnAAFPRBKCE8KWmZ2bn5nkUlXXMADHCaAJS+s-QBcC0cbQDaSFk5eQXFpTxpMJsvO3ulAF05v0MANcqIYGYkPN1hlnts3vshKcEtdbm1OABJDhoIghLJzebnHyzL4-BG7d5deZPLavSlIuAAajgAEYUWjWvBOAARJC4pD4+B+IkXCJScn0-7U2m-RGlOCzY5lOCyinSoRwIxsuDhQ4cyicu7wWIS+RoIQrMzATgAWRQUAA1t4RVUQCMxA7PJVqrUoMTZm6PV7FXBlXAAIJQKAoATzIOeqDeFnsgYAKwgMXm+AAhPhzuF8DZDYk4EQYMwoBwFtdAmNVBoIoRD56JFhEhPANbpCYnVNNNa4E4GM5Iomx3W+2RF3YkQpDFYgOh8OOl0evR8ARGqXV4F6MEkDu98P6KbvubLSBrXaHc6afCpVTkce92MAPRjmCD3fD+tqdQfxPOsWDYTgVz3cwYBbAAibEBVSFw1SlGCINXdA0E7PIkmAIRgEEQoUFqIQfBgmIBSFVDfxPTh3Cw1ssRxPFaVfYCbggHooFIpIhGYJAqLY98gOAsZQPYDg0OHKDYL5BC0lVR8-gEti4AwrDgBwvCCKIrpSIAE35ZismUtjaKITxPAYjhZKMmBWOAlpONIog9JMvchIgj8G0AocvIA4SDU0VFmi5CcZzmfgO3ESQYG7AwYGhK5Sx7FA+ygcIktXTARHkcJWS4IcUDw2IOExBKQG9OAYMwrI6hggrfzTXJzEwAQRk4BKsnCaraTq65NAawI5xixcMqHTAOt4YAAC8wjgAAmQ5BuHCasgAdSQYBYjEGBCySDi9PwZbAmvKBYhiPKADZloGqgzmC+xoHgAzMBQZghHgTpuggBIgA
