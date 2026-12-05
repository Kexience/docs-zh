---
source_url: https://reactnative.dev/docs/javascript-environment
source_hash: sha256:0d983e35c0c6880ecba69f760336f0c0ab867e3619606e53970db5083260a751
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# JavaScript 环境

## JavaScript 运行时

使用 React Native 时，你的 JavaScript 代码最多会在三种环境中运行：

- 大多数情况下，React Native 会使用 [Hermes](./hermes.md)，这是一个为 React Native 优化的开源 JavaScript 引擎。
- 如果禁用了 Hermes，React Native 会使用 [JavaScriptCore](https://trac.webkit.org/wiki/JavaScriptCore)，即支撑 Safari 的 JavaScript 引擎。注意在 iOS 上，由于 iOS 应用中没有可写的可执行内存，JavaScriptCore 不使用 JIT。
- 使用 Chrome 调试时，所有 JavaScript 代码都在 Chrome 内部运行，并通过 WebSockets 与原生代码通信。Chrome 使用 [V8](https://v8.dev/) 作为其 JavaScript 引擎。

尽管这些环境非常相似，你可能还是会遇到一些不一致的地方。最好避免依赖任何运行时的具体细节。

## JavaScript 语法转换器

语法转换器让你可以使用新的 JavaScript 语法而无需等待所有解释器支持，从而使写代码更愉快。

React Native 随附 [Babel JavaScript 编译器](https://babeljs.io)。关于它支持的转换，详情见 [Babel 文档](https://babeljs.io/docs/plugins/#transform-plugins)。

React Native 已启用转换的完整列表可在 [@react-native/babel-preset](https://github.com/react/react-native/tree/main/packages/react-native-babel-preset) 中找到。

| 转换 | 代码 |
| --- | --- |
| **ECMAScript 5** | |
| 保留字 | `promise.catch(function() {...});` |
| **ECMAScript 2015 (ES6)** | |
| [箭头函数](https://babeljs.io/docs/learn-es2015/#arrows) | `<C onPress={() => this.setState({pressed: true})} />` |
| [块级作用域](https://babeljs.io/docs/learn-es2015/#let-const) | `let greeting = 'hi';` |
| [调用展开](https://babeljs.io/docs/learn-es2015/#default-rest-spread) | `Math.max(...array);` |
| [类](https://babeljs.io/docs/learn-es2015/#classes) | `class C extends React.Component {render() { return <View />; }}` |
| [计算属性](https://babeljs.io/docs/learn-es2015/#enhanced-object-literals) | `const key = 'abc'; const obj = {[key]: 10};` |
| [常量](https://babeljs.io/docs/learn-es2015/#let-const) | `const answer = 42;` |
| [解构](https://babeljs.io/docs/learn-es2015/#destructuring) | `const {isActive, style} = this.props;` |
| [for…of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...of) | `for (var num of [1, 2, 3]) {...};` |
| [函数名](https://babeljs.io/docs/en/babel-plugin-transform-function-name) | `let number = x => x;` |
| [字面量](https://babeljs.io/docs/en/babel-plugin-transform-literals) | `const b = 0b11; const o = 0o7; const u = 'Hello\u{000A}\u{0009}!';` |
| [模块](https://babeljs.io/docs/learn-es2015/#modules) | `import {Component} from 'react';` |
| [对象简明方法](https://babeljs.io/docs/learn-es2015/#enhanced-object-literals) | `const obj = {method() { return 10; }};` |
| [对象简写表示法](https://babeljs.io/docs/learn-es2015/#enhanced-object-literals) | `const name = 'vjeux'; const obj = {name};` |
| [参数](https://babeljs.io/docs/en/babel-plugin-transform-parameters) | `function test(x = 'hello', {a, b}, ...args) {}` |
| [剩余参数](https://github.com/sebmarkbage/ecmascript-rest-spread) | `function(type, ...args) {};` |
| [简写属性](https://babeljs.io/docs/en/babel-plugin-transform-shorthand-properties) | `const o = {a, b, c};` |
| [粘性正则](https://babeljs.io/docs/en/babel-plugin-transform-sticky-regex) | `const a = /o+/y;` |
| [模板字面量](https://babeljs.io/docs/learn-es2015/#template-strings) | `const who = 'world'; const str = `Hello ${who}`;` |
| [Unicode 正则](https://babeljs.io/docs/en/babel-plugin-transform-unicode-regex) | `const string = 'foo💩bar'; const match = string.match(/foo(.)bar/u);` |
| **ECMAScript 2016 (ES7)** | |
| [幂运算符](https://babeljs.io/docs/en/babel-plugin-transform-exponentiation-operator) | `let x = 10 ** 2;` |
| **ECMAScript 2017 (ES8)** | |
| [异步函数](https://github.com/tc39/ecmascript-asyncawait) | `async function doStuffAsync() {const foo = await doOtherStuffAsync();};` |
| [函数尾随逗号](https://github.com/jeffmo/es-trailing-function-commas) | `function f(a, b, c,) {};` |
| **ECMAScript 2018 (ES9)** | |
| [对象展开](https://github.com/tc39/proposal-object-rest-spread) | `const extended = {...obj, a: 10};` |
| **ECMAScript 2019 (ES10)** | |
| [可选 catch 绑定](https://babeljs.io/docs/en/babel-plugin-proposal-optional-catch-binding) | `try {throw 0; } catch { doSomethingWhichDoesNotCareAboutTheValueThrown();}` |
| **ECMAScript 2020 (ES11)** | |
| [动态导入](https://babeljs.io/docs/en/babel-plugin-syntax-dynamic-import) | `const package = await import('package'); package.function()` |
| [空值合并运算符](https://babeljs.io/docs/en/babel-plugin-proposal-nullish-coalescing-operator) | `const foo = object.foo ?? 'default';` |
| [可选链](https://github.com/tc39/proposal-optional-chaining) | `const name = obj.user?.name;` |
| **ECMAScript 2022 (ES13)** | |
| [类字段](https://babeljs.io/docs/en/babel-plugin-proposal-class-properties) | `class Bork {static a = 'foo'; static b; x = 'bar'; y;}` |
| **Stage 1 提案** | |
| [Export Default From](https://babeljs.io/docs/en/babel-plugin-proposal-export-default-from) | `export v from 'mod';` |
| **其他** | |
| [Babel 模板](https://babeljs.io/docs/en/babel-template) | `template(`const %%importName%% = require(%%source%%);`);` |
| [Flow](https://flow.org/) | `function foo(x: ?number): string {};` |
| [ESM 转 CJS](https://babeljs.io/docs/en/babel-plugin-transform-modules-commonjs) | `export default 42;` |
| [JSX](https://react.dev/learn/writing-markup-with-jsx) | `<View style={{color: 'red'}} />` |
| [Object Assign](https://babeljs.io/docs/en/babel-plugin-transform-object-assign) | `Object.assign(a, b);` |
| [React 显示名](https://babeljs.io/docs/en/babel-plugin-transform-react-display-name) | `const bar = createReactClass({});` |
| [TypeScript](https://www.typescriptlang.org/) | `function foo(x: {hello: true, target: 'react native!'}): string {};` |

## Polyfill

所有受支持的 JavaScript 运行时上也提供了许多标准函数。

#### 浏览器

- [CommonJS `require`](https://nodejs.org/docs/latest/api/modules.html)
- `md [console.{log, warn, error, info, debug, trace, table, group, groupCollapsed, groupEnd}](https://developer.chrome.com/devtools/docs/console-api)`
- [`XMLHttpRequest`, `fetch`](./network.md)
- [`{set, clear}{Timeout, Interval, Immediate}, {request, cancel}AnimationFrame`](./timers.md)

#### ECMAScript 2015 (ES6)

- [`Array.from`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/from)
- `md Array.prototype.{[find](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/find), [findIndex](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/findIndex)}`
- [`Object.assign`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/assign)
- `md String.prototype.{[startsWith](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/startsWith), [endsWith](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/endsWith), [repeat](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/repeat), [includes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/includes)}`

#### ECMAScript 2016 (ES7)

- `md Array.prototype.[includes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/includes)`

#### ECMAScript 2017 (ES8)

- `md Object.{[entries](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/entries), [values](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/values)}`

#### 特定

- `__DEV__`
