---
source_url: https://reactnative.dev/docs/testing-overview
source_hash: sha256:a7d7f2626a53cd9a70434c7995ffbb23093e0fcb98ea0f80eb11796b509b48a5
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 测试

随着代码库不断扩张，你意想不到的小错误和边界情况可能会级联成更大的故障。bug 会带来糟糕的用户体验，最终造成商业损失。防止脆弱编程的一种方法，就是在把代码发布到真实环境之前先进行测试。

在本指南中，我们将介绍各种自动化的方式来确保你的应用按预期工作，从静态分析一直到端到端测试。

![测试是一个循环：修复、测试，然后要么通过以发布，要么失败并回到测试。](https://reactnative.dev/docs/assets/diagram_testing.svg)

## 为什么需要测试

我们是人，人都会犯错。测试很重要，因为它帮助你发现这些错误，并验证你的代码正常工作。也许更重要的是，当你在添加新功能、重构已有功能或升级项目的主要依赖时，测试能确保你的代码在未来继续正常工作。

测试的价值比你想象的要大。修复代码中 bug 的最佳方法之一，就是写一个能暴露它的失败测试。然后当你修复该 bug 并重新运行测试时，如果测试通过，就意味着 bug 已被修复，并且再也不会被引入代码库。

测试还可以作为新加入团队成员的文档。对于从未见过某个代码库的人来说，阅读测试可以帮助他们理解既有代码是如何工作的。

最后但同样重要的一点是，更多自动化测试意味着花在手动 QA 上的时间更少，从而释放出宝贵的时间。

## 静态分析

提升代码质量的第一步是开始使用静态分析工具。静态分析在你编写代码时就检查错误，但并不运行这些代码。

- **Linter** 分析代码以捕获未使用代码之类的常见错误，帮助避免陷阱，并标记不符合风格指南的做法，例如用制表符代替空格（或反之，取决于你的配置）。
- **类型检查**确保你传给函数的构造与函数设计上接受的类型匹配，例如防止把字符串传给一个期望数字的计数函数。

React Native 开箱即配置了两款这样的工具：[ESLint](https://eslint.org/) 用于 linting，[TypeScript](./typescript.md) 用于类型检查。

## 编写可测试的代码

要开始写测试，你首先需要写出可测试的代码。想想飞机制造流程——在任何一个机型首次起飞以证明其所有复杂系统协同工作良好之前，各个部件都会经过测试，以保证它们安全且功能正常。例如，机翼会在极端载荷下被弯曲测试；发动机部件会被测试其耐久性；挡风玻璃会被测试承受模拟的鸟类撞击。

软件也类似。与其把整个程序写在一个包含大量代码行的巨大文件里，不如把代码写成多个小模块，这样你可以比测试组装后的整体更彻底地测试它们。这样一来，编写可测试的代码就与编写整洁、模块化的代码紧密相连。

为了让应用更易于测试，首先要做的就是把应用的视图部分——你的 React 组件——与业务逻辑和应用 state 分离开（无论你使用的是 Redux、MobX 还是其他方案）。这样，你就可以让业务逻辑的测试——它不应依赖你的 React 组件——独立于组件本身，而组件的职责主要是渲染应用的 UI！

理论上，你甚至可以走得更远，把所有逻辑和数据获取都从组件中移出去。这样你的组件将只专注于渲染。你的 state 将完全独立于组件。应用的逻辑即使没有任何 React 组件也能工作！

:::tip
我们鼓励你在其他学习资源中进一步探索可测试代码这一主题。
:::

## 编写测试

写完可测试的代码之后，就该编写实际的测试了！React Native 的默认模板自带 [Jest](https://jestjs.io) 测试框架。它包含一个为此环境量身定制的预设，因此你无需调整配置和 mock 就能立刻上手——稍后会[进一步介绍 mock](#mocking)。你可以用 Jest 编写本指南中提到的所有类型的测试。

:::note
如果你做测试驱动开发，那你实际上是先写测试！这样，代码的可测试性就自然得到了保证。
:::

### 组织测试

你的测试应当简短，理想情况下只测试一件事。我们先从一个用 Jest 编写的单元测试示例开始：

```js
it('given a date in the past, colorForDueDate() returns red', () => {
  expect(colorForDueDate('2000-10-20')).toBe('red');
});
```

测试由传给 [`it`](https://jestjs.io/docs/en/api#testname-fn-timeout) 函数的字符串来描述。要用心撰写描述，让人清楚知道在测试什么。尽量覆盖以下内容：

1. **Given**（给定） - 某些前置条件
2. **When**（当） - 由你正在测试的函数执行的某个动作
3. **Then**（则） - 预期的结果

这也被称为 AAA（Arrange、Act、Assert，即安排、执行、断言）。

Jest 提供了 [`describe`](https://jestjs.io/docs/en/api#describename-fn) 函数来帮助你组织测试。用 `describe` 把属于同一功能的所有测试归到一组。如果需要，describe 也可以嵌套。你常用的其他函数还有 [`beforeEach`](https://jestjs.io/docs/en/api#beforeeachfn-timeout) 或 [`beforeAll`](https://jestjs.io/docs/en/api#beforeallfn-timeout)，可用于设置你正在测试的对象。更多内容见 [Jest api 参考](https://jestjs.io/docs/en/api)。

如果你的测试有很多步骤或很多断言，你可能想把它拆成多个更小的测试。同时，确保你的测试彼此完全独立。测试套件中的每个测试都必须能在不先运行其他测试的情况下独立执行。反过来说，如果你把所有测试一起运行，第一个测试绝不能影响第二个测试的输出。

最后，作为开发者，我们都喜欢自己的代码运行良好且不崩溃。而用测试时，情况往往相反。把一个失败的测试看作是一件*好事*！当测试失败时，往往说明有些地方不对。这给了你在问题影响用户之前修复它的机会。

## 单元测试

单元测试覆盖代码中最小的部分，例如单个函数或类。

当被测试的对象有任何依赖时，你通常需要把它们 mock 掉，如下一段所述。

单元测试的妙处在于编写和运行都很快。因此，随着你工作推进，你能快速获得测试是否通过的反馈。Jest 甚至有一个选项可以持续运行与你正在编辑的代码相关的测试：[监视模式](https://jestjs.io/docs/en/cli#watch)。

![ ](https://reactnative.dev/docs/assets/p_tests-unit.svg)

### Mock

有时，当被测试的对象有外部依赖时，你会想“把它们 mock 掉”。“Mock”就是用你自己的实现替换代码的某个依赖。

:::info
一般来说，在测试中使用真实对象比使用 mock 更好，但在有些情况下无法做到。例如：当你的 JS 单元测试依赖用 Java 或 Objective-C 编写的原生模块时。
:::

设想你在编写一个显示所在城市当前天气的应用，并且你使用了某个外部服务或其他依赖来提供天气信息。如果该服务告诉你正在下雨，你希望显示一张下雨云朵的图片。你不希望在测试中调用那个服务，因为：

- 它会让测试变慢且不稳定（因为涉及网络请求）
- 每次运行测试时该服务可能返回不同的数据
- 当你真的需要运行测试时，第三方服务可能会离线！

因此，你可以提供服务的一个 mock 实现，有效地替换掉数千行代码和一堆联网的温度计！

:::note
Jest [支持 mock](https://jestjs.io/docs/en/mock-functions#mocking-modules)，从函数级别的 mock 一直到模块级别的 mock。
:::

## 集成测试

在编写较大的软件系统时，它的各个部分需要相互交互。在单元测试中，如果你的单元依赖另一个单元，你有时会把该依赖 mock 掉，用一个假实现替换它。

在集成测试中，真实的各个单元被组合在一起（与你的应用中一样）并一起测试，以确保它们的协作按预期工作。这并不是说这里就不需要 mock：你仍然需要 mock（例如 mock 与天气服务的通信），但需要的程度远低于单元测试。

:::info
请注意，关于集成测试含义的术语并不总是一致的。此外，单元测试与集成测试之间的界线也不总是清晰的。在本指南中，如果你的测试满足以下任一条件，就属于“集成测试”：

- 如上所述组合了应用中的多个模块
- 使用了外部系统
- 对其他应用发起网络调用（例如天气服务 API）
- 进行任何类型的文件或数据库 I/O
  :::

![ ](https://reactnative.dev/docs/assets/p_tests-integration.svg)

## 组件测试

React 组件负责渲染你的应用，用户会直接与它们的输出交互。即使你应用的业务逻辑有很高的测试覆盖率且正确无误，没有组件测试你仍然可能给用户交付一个坏掉的 UI。组件测试可以归入单元测试和集成测试，但因为它对 React Native 来说是如此核心的一部分，我们把它单独拿出来讲。

在测试 React 组件时，你可能想测试两件事：

- 交互：确保组件在被用户交互时行为正确（例如当用户按下按钮时）
- 渲染：确保 React 使用的组件渲染输出是正确的（例如按钮在 UI 中的外观和位置）

例如，如果你有一个带 `onPress` 监听器的按钮，你会想测试按钮既显示正确，又能让组件正确处理对按钮的点按。

有几个库可以帮助你测试这些：

- [React Native Testing Library](https://callstack.github.io/react-native-testing-library/) 构建在 React 的测试渲染器之上，并添加了下一段所述的 `fireEvent` 和 `query` API。
- [已弃用] React 的 [Test Renderer](https://react.dev/blog/2024/04/25/react-19-upgrade-guide#deprecated-react-test-renderer)，它与核心一起开发，提供一个 React 渲染器，可以把 React 组件渲染成纯 JavaScript 对象，而不依赖 DOM 或原生移动环境。

:::warning
组件测试只是在 Node.js 环境中运行的 JavaScript 测试。它们**不**考虑任何支撑 React Native 组件的 iOS、Android 或其他平台代码。因此它们无法给你 100% 的信心保证一切对用户都能正常工作。如果 iOS 或 Android 代码中有 bug，它们也发现不了。
:::

![ ](https://reactnative.dev/docs/assets/p_tests-component.svg)

### 测试用户交互

除了渲染一些 UI 之外，你的组件还会处理诸如 `TextInput` 的 `onChangeText` 或 `Button` 的 `onPress` 之类的事件。它们还可能包含其他函数和事件回调。看下面的示例：

```tsx
function GroceryShoppingList() {
  const [groceryItem, setGroceryItem] = useState('');
  const [items, setItems] = useState<string[]>([]);

  const addNewItemToShoppingList = useCallback(() => {
    setItems([groceryItem, ...items]);
    setGroceryItem('');
  }, [groceryItem, items]);

  return (
    <>
      <TextInput
        value={groceryItem}
        placeholder="Enter grocery item"
        onChangeText={text => setGroceryItem(text)}
      />
      <Button
        title="Add the item to list"
        onPress={addNewItemToShoppingList}
      />
      {items.map(item => (
        <Text key={item}>{item}</Text>
      ))}
    </>
  );
}
```

在测试用户交互时，要从用户的视角来测试组件——页面上有什么？交互时会发生什么变化？

作为经验法则，优先使用用户能看到或听到的东西：

- 使用渲染出的文本或[无障碍辅助功能](https://reactnative.dev/docs/accessibility#accessibility-properties)来做断言

反过来说，你应该避免：

- 对组件的 props 或 state 做断言
- 使用 testID 查询

避免测试 props 或 state 这类实现细节——虽然这样的测试能用，但它们并不面向用户与组件交互的方式，而且往往因重构而失效（例如当你想重命名某些东西或用 hook 重写类组件时）。

:::info
React 类组件尤其容易让人去测试它们的实现细节，例如内部 state、props 或事件处理器。为避免测试实现细节，优先使用带 Hook 的函数组件，它们会让依赖组件内部变得*更难*。
:::

组件测试库（例如 [React Native Testing Library](https://callstack.github.io/react-native-testing-library/)）通过精心选择的 API，便于编写以用户为中心的测试。下面的示例使用了 `fireEvent` 的 `changeText` 和 `press` 方法，模拟用户与组件交互，并使用查询函数 `getAllByText` 在渲染输出中查找匹配的 `Text` 节点。

```tsx
test('given empty GroceryShoppingList, user can add an item to it', () => {
  const {getByPlaceholderText, getByText, getAllByText} = render(
    <GroceryShoppingList />,
  );

  fireEvent.changeText(
    getByPlaceholderText('Enter grocery item'),
    'banana',
  );
  fireEvent.press(getByText('Add the item to list'));

  const bananaElements = getAllByText('banana');
  expect(bananaElements).toHaveLength(1); // expect 'banana' to be on the list
});
```

这个示例并没有测试调用某个函数时 state 如何变化。它测试的是当用户在 `TextInput` 中修改文本并按下 `Button` 时会发生什么！

### 测试渲染输出

[快照测试](https://jestjs.io/docs/en/snapshot-testing)是 Jest 提供的一种高级测试方式。它是一个非常强大且底层的工具，因此使用时需要格外留意。

“组件快照”是由 Jest 内置的自定义 React 序列化器生成的类 JSX 字符串。该序列化器让 Jest 能把 React 组件树转换成人类可读的字符串。换一种说法：组件快照是你的组件渲染输出在测试运行期间*生成*的文本表示。它可能看起来像这样：

```tsx
<Text
  style={
    Object {
      "fontSize": 20,
      "textAlign": "center",
    }
  }>
  Welcome to React Native!
</Text>
```

使用快照测试时，你通常先实现组件，然后运行快照测试。快照测试随后会创建一个快照，并把它作为参考快照保存到仓库中的文件里。**该文件随后会被提交，并在代码审查时被检查**。以后对组件渲染输出的任何改动都会改变其快照，从而导致测试失败。然后你需要更新保存的参考快照才能使测试通过。这个改动同样需要被提交和审查。

快照有几个弱点：

- 对于作为开发者或审查者的你来说，很难判断快照中的变化是有意为之还是 bug 的证据。尤其是大型快照，很快就会变得难以理解，其附加价值也随之变低。
- 快照创建时，就被认为是正确的——即使渲染输出实际上是错的。
- 当快照失败时，很容易只用 `--updateSnapshot` jest 选项更新它，而不认真排查该变化是否在预期之内。因此需要一定的开发者自律。

快照本身并不确保你的组件渲染逻辑正确，它们只是擅长防止意外变化，以及检查被测 React 树中的组件是否接收到了预期的 props（样式等）。

我们建议只使用小快照（见 [`no-large-snapshots` 规则](https://github.com/jest-community/eslint-plugin-jest/blob/main/docs/rules/no-large-snapshots.md)）。如果你想测试两个 React 组件状态之间的*变化*，请使用 [`snapshot-diff`](https://github.com/jest-community/snapshot-diff)。如果拿不准，优先使用上一段所述的显式断言。

![ ](https://reactnative.dev/docs/assets/p_tests-snapshot.svg)

## 端到端测试

在端到端（E2E）测试中，你从用户的视角验证应用在设备（或模拟器 / 仿真器）上是否按预期工作。

做法是以 release 配置构建你的应用，并针对它运行测试。在 E2E 测试中，你不再需要考虑 React 组件、React Native API、Redux store 或任何业务逻辑。那不是 E2E 测试的目的，而且在 E2E 测试期间你甚至无法访问它们。

相反，E2E 测试库让你能够找到并控制应用屏幕上的元素：例如，你可以*真正地*点按按钮，或像真实用户那样向 `TextInputs` 中输入文本。然后你可以断言应用屏幕中是否存在某个元素、它是否可见、包含什么文本，等等。

E2E 测试能给你对应用某部分正常工作的最高信心。其代价包括：

- 与其他类型的测试相比，编写它们更耗时
- 运行更慢
- 更容易不稳定（“不稳定”测试是指在代码没有任何改动的情况下随机通过和失败的测试）

尽量用 E2E 测试覆盖应用的关键部分：认证流程、核心功能、支付等。对应用的非关键部分使用更快的 JS 测试。你添加的测试越多，信心越高，但同时你花在维护和运行它们上的时间也越多。请权衡利弊，决定最适合你的方案。

有几种可用的 E2E 测试工具：在 React Native 社区中，[Detox](https://github.com/wix/detox/) 是一个流行的框架，因为它专为 React Native 应用量身定制。在 iOS 和 Android 应用领域，其他流行的库还有 [Appium](https://appium.io/)、[Maestro](https://maestro.mobile.dev/) 或 [e2e](https://github.com/e2e-inc/e2e)。

![ ](https://reactnative.dev/docs/assets/p_tests-e2e.svg)

## 小结

我们希望你阅读愉快，并从本指南中学到了一些东西。测试应用的方式有很多，一开始可能很难决定用什么。不过我们相信，一旦你开始为出色的 React Native 应用添加测试，一切都会变得清晰。那你还在等什么？把覆盖率提上去吧！

### 链接

- [React 测试概览](https://react.dev/reference/react/act)
- [React Native Testing Library](https://callstack.github.io/react-native-testing-library/)
- [Jest 文档](https://jestjs.io/docs/en/tutorial-react-native)
- [Detox](https://github.com/wix/detox/)
- [Appium](https://appium.io/)
- [Maestro](https://maestro.mobile.dev/)

_本指南最初由 [Vojtech Novak](https://x.com/vonovak) 完整撰写并贡献。_
