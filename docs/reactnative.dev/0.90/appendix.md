---
source_url: https://reactnative.dev/docs/appendix
source_hash: sha256:00df16acab4dfbdff6b6524271edb6b4c1d2394a51070b8607f1fdf3607388a6
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 附录

## I. 术语

- **规格（Spec）** - 描述 Turbo 原生模块或 Fabric 原生组件 API 的 TypeScript 或 Flow 代码。**Codegen** 用它来生成样板代码。

- **原生模块（Native Modules）** - 没有面向用户的界面（UI）的原生库。例如持久化存储、通知、网络事件。你的 JavaScript 应用代码可以把它们作为函数和对象来访问。
- **原生组件（Native Component）** - 通过 React 组件提供给你的应用 JavaScript 代码的原生平台视图。

- **旧版原生组件（Legacy Native Components）** - 运行在旧 React Native 架构上的组件。
- **旧版原生模块（Legacy Native Modules）** - 运行在旧 React Native 架构上的模块。

## II. Codegen 类型

你可以用下表作为参考，了解支持哪些类型以及它们在各平台中映射为什么：

| Flow                                                                       | TypeScript                                          | Flow Nullable Support                                   | TypeScript Nullable Support                          | Android (Java)                       | iOS (ObjC)                                                     |
| -------------------------------------------------------------------------- | --------------------------------------------------- | ------------------------------------------------------- | ---------------------------------------------------- | ------------------------------------ | -------------------------------------------------------------- |
| `string`                                                                   | `string`                                            | `?string`                                               | `string &#124; null`                      | `string`                             | `NSString`                                                     |
| `boolean`                                                                  | `boolean`                                           | `?boolean`                                              | `boolean &#124; null`                     | `Boolean`                            | `NSNumber`                                                     |
| Object Literal<br />`&#123;&#124; foo: string, ...&#124;&#125;` | `&#123; foo: string, ...&#125; as const` | `?&#123;&#124; foo: string, ...&#124;&#125;` | `?&#123; foo: string, ...&#125; as const` | \-                                   | \-                                                             |
| Object [[1](#notes)]                                                       | Object [[1](#notes)]                                | `?Object`                                               | `Object &#124; null`                      | `ReadableMap`                        | `@` (untyped dictionary)                                       |
| `Array<T>`                                                | `Array<T>`                         | `?Array<T>`                            | `Array<T> &#124; null`              | `ReadableArray`                      | `NSArray` (or `RCTConvertVecToArray` when used inside objects) |
| `Function`                                                                 | `Function`                                          | `?Function`                                             | `Function &#124; null`                    | \-                                   | \-                                                             |
| `Promise<T>`                                              | `Promise<T>`                       | `?Promise<T>`                          | `Promise<T> &#124; null`            | `com.facebook.react.bridge.Promise`  | `RCTPromiseResolve` and `RCTPromiseRejectBlock`                |
| Type Unions<br />`'SUCCESS'&#124;'FAIL'`                        | Type Unions<br />`'SUCCESS'&#124;'FAIL'` | Only as callbacks                                       |                                                      | \-                                   | \-                                                             |
| Callbacks<br />`() =>`                                                     | Callbacks<br />`() =>`                              | Yes                                                     |                                                      | `com.facebook.react.bridge.Callback` | `RCTResponseSenderBlock`                                       |
| `number`                                                                   | `number`                                            | No                                                      |                                                      | `double`                             | `NSNumber`                                                     |

### 说明：

**[1]** 我们强烈建议使用对象字面量（Object literal）而不是 Object。

:::info
你也许还会发现参考 React Native 中核心模块的 JavaScript 规格很有用。它们位于 React Native 仓库的 `Libraries/` 目录下。
:::
