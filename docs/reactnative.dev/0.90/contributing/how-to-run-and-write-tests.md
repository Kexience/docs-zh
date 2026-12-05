---
source_url: https://reactnative.dev/contributing/how-to-run-and-write-tests
source_hash: sha256:952e3f464790b41cc25786cf85a3f6606b24eb3ee8f85e3bead687bbe46775cd
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 如何运行和编写测试

## 运行测试

本节讲的是作为贡献者如何测试你对 React Native 的改动。如果你还没做，请按步骤为[用原生代码构建项目](../environment-setup.md)配置好开发环境。

### JavaScript 测试

运行 JavaScript 测试套件最简单的方式，是在你的 React Native 检出目录根目录下运行：

```bash
yarn test
```

这会用 [Jest](https://jestjs.io) 运行测试。

你还需要确保代码通过 [Flow](https://flow.org/) 和 lint 检查：

```bash
yarn flow
yarn lint
```

### iOS 测试

按 `packages/rn-tester` 目录中 [README.md](https://github.com/react/react-native/blob/main/packages/rn-tester/README.md) 的说明操作。

然后回到 React Native 检出目录根目录运行 `yarn`。这会安装你的 JavaScript 依赖。

此时，在 React Native 检出目录根目录运行下面的脚本就能执行 iOS 测试：

```bash
./scripts/objc-test.sh test
```

你也可以用 Xcode 运行 iOS 测试。打开 `RNTester/RNTesterPods.xcworkspace`，按 `Command + U`，或在菜单栏选择 `Product` 再选择 `Test`，即可在本地运行测试。

Xcode 还允许通过它的 Test Navigator 运行单个测试。你也可以使用 `Command + 6` 快捷键。

:::note
`objc-test.sh` 会确保你的测试环境已配置好可运行所有测试。它还会禁用那些已知不稳定或已损坏的测试。用 Xcode 运行测试时请记住这一点。如果遇到意外失败，先看看它是否在 `objc-test.sh` 中被禁用了。
:::

#### iOS Podfile/Ruby 测试

如果你修改了 `Podfile` 配置，有 Ruby 测试可以验证这些改动。

运行 Ruby 测试：

```bash
cd scripts
sh run_ruby_tests.sh
```

### Android 测试

Android 单元测试不在模拟器中运行，而是在你本机的 JVM 上运行。

要运行 Android 单元测试，在 React Native 检出目录根目录运行下面的脚本：

```bash
./gradlew test
```

## 编写测试

每当你在 React Native 中修 bug 或新增功能时，最好补一个覆盖它的测试。根据你所做的改动，合适的测试类型也有所不同。

### JavaScript 测试

JavaScript 测试位于 `__test__` 目录中，与被测试的文件放在一起。一个基础示例见 [`TouchableHighlight-test.js`][js-jest-test]。你也可以跟着 Jest 的[测试 React Native 应用][jest-tutorial]教程进一步了解。

[js-jest-test]: https://github.com/react/react-native/blob/main/Libraries/Components/Touchable/__tests__/TouchableHighlight-test.js
[jest-tutorial]: https://jestjs.io/docs/en/tutorial-react-native

### iOS 集成测试

React Native 提供了一些设施，便于测试需要原生与 JS 组件跨桥通信的集成组件。

两个主要组件是 `RCTTestRunner` 与 `RCTTestModule`。`RCTTestRunner` 会搭建 React Native 环境，并提供在 Xcode 中以 `XCTestCase` 运行测试的设施（`runTest:module` 是最简单的方法）。`RCTTestModule` 以 `NativeModules.TestModule` 的形式导出到 JavaScript。

测试本身用 JS 编写，结束时必须调用 `TestModule.markTestCompleted()`，否则测试会超时失败。

测试失败主要通过抛出 JS 异常来体现。也可以用 `runTest:module:initialProps:expectErrorRegex:` 或 `runTest:module:initialProps:expectErrorBlock:` 测试错误条件，它们期望抛出错误并验证错误符合给定条件。

用法示例与集成点见：

- [`IntegrationTestHarnessTest.js`][f-ios-test-harness]
- [`RNTesterIntegrationTests.m`][f-ios-integration-tests]
- [`IntegrationTestsApp.js`][f-ios-integration-test-app]

[f-ios-test-harness]: https://github.com/react/react-native/blob/main/IntegrationTests/IntegrationTestHarnessTest.js
[f-ios-integration-tests]: https://github.com/react/react-native/blob/main/RNTester/RNTesterIntegrationTests/RNTesterIntegrationTests.m
[f-ios-integration-test-app]: https://github.com/react/react-native/blob/main/IntegrationTests/IntegrationTestsApp.js

### iOS 快照测试

一种常见的集成测试是快照测试。这类测试渲染一个组件，并用 `TestModule.verifySnapshot()` 把屏幕快照与参考图片核对，底层使用 [`FBSnapshotTestCase`](https://github.com/facebook/ios-snapshot-test-case) 库。参考图片通过在 `RCTTestRunner` 上设置 `recordMode = YES` 再运行测试来录制。

32 位与 64 位、不同 OS 版本之间的快照会有细微差异，因此建议强制测试使用[正确的配置](https://github.com/react/react-native/blob/main/scripts/.tests.env)运行。

此外还强烈建议把所有网络数据以及其他可能有问题的依赖都 mock 掉。基础示例见 [`SimpleSnapshotTest`](https://github.com/react/react-native/blob/main/IntegrationTests/SimpleSnapshotTest.js)。

如果你在 pull request 中做了会影响快照测试的改动，例如给某个被快照的示例新增了一个示例用例，就需要重新录制快照参考图片。

做法是：在 [RNTester/RNTesterSnapshotTests.m](https://github.com/react/react-native/blob/136666e2e7d2bb8d3d51d599fc1384a2f68c43d3/RNTester/RNTesterIntegrationTests/RNTesterSnapshotTests.m#L29) 中把 `recordMode` 标志改成 `_runner.recordMode = YES;`，重新运行失败的测试，然后把 record 改回 `NO`，提交/更新你的 pull request，等待 CircleCI 构建是否通过。

### Android 单元测试

每当你处理的代码可以仅由 Java/Kotlin 代码测试时，最好补一个 Android 单元测试。Android 单元测试位于 `packages/react-native/ReactAndroid/src/test/`。

我们建议浏览这些测试，了解一个好的单元测试大概是什么样子。

## 持续测试

我们用 [CircleCI][config-circleci] 自动运行开源测试。每当 pull request 中加入提交，CircleCI 都会运行这些测试，以此帮助维护者判断某次代码改动是否引入了回归。测试也会在 `main` 与 `*-stable` 分支的提交上运行，以便跟踪这些分支的健康状况。

[config-circleci]: https://github.com/react/react-native/blob/main/.circleci/config.yml

还有另一组测试运行在 Meta 内部的测试基础设施中。其中一些是 React Native 内部使用方定义的集成测试（例如 Facebook 应用中某个 React Native 界面的单元测试）。

这些测试会在每一次提交到托管于 Facebook 源码管理中的 React Native 副本时运行，也会在 pull request 被导入 Facebook 源码管理时运行。

如果其中某个测试失败，需要 Meta 的人来看一下。由于 pull request 只能由 Meta 员工导入，导入该 pull request 的人应当能够协助处理相关细节。

:::note
**在本地运行 CI 测试：**
大多数开源协作者依靠 CircleCI 查看这些测试的结果。如果你更愿意用与 CircleCI 相同的配置在本地验证改动，CircleCI 提供了[命令行接口](https://circleci.com/docs/local-cli)，支持在本地运行作业。
:::

### 常见问题

#### 如何升级 CI 测试中使用的 Xcode 版本？

升级到新版本的 Xcode 时，首先确认它[受 CircleCI 支持](https://circleci.com/docs/testing-ios#supported-xcode-versions)。

你还需要更新测试环境配置，确保测试运行在 CircleCI 机器预装的 iOS 模拟器上。

这些信息也可以在 [CircleCI 的 Xcode 版本参考](https://circleci.com/docs/2.0/testing-ios/#supported-xcode-versions)中找到：点击所需版本，查看 Runtimes 一栏。

然后你可以编辑这两个文件：

- `.circleci/config.yml`

  编辑 `macos:` 下的 `xcode:` 行（搜索 `_XCODE_VERSION`）。

- `scripts/.tests.env`

  编辑 `IOS_TARGET_OS` 环境变量，使其与所需的 iOS Runtime 一致。

如果你打算在 GitHub 上合并这项改动，请务必通知一位 Meta 员工，因为他们在导入你的 pull request 时，需要更新 `react_native_oss.py` 中内部 Sandcastle RN OSS iOS 测试所用 `_XCODE_VERSION` 的值。
