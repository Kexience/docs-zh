---
source_url: https://reactnative.dev/contributing/how-to-contribute-code
source_hash: sha256:a870223ddfc898098580ee1361ffc84e07940437943eb51b026235da4593dd43
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 如何贡献代码

感谢你对参与 React Native 贡献的兴趣！从评论和分类 issue，到评审和提交 PR，[所有形式的贡献都受欢迎](./overview.md)。本文介绍向 React Native 贡献代码的步骤。

如果你迫不及待想马上开始写代码，我们准备了一份 [`Good first issues` 清单](https://github.com/react/react-native/labels/good%20first%20issue)，其中的 bug 范围相对有限。
标注为 [`Help wanted`](https://github.com/react/react-native/issues?utf8=%E2%9C%93&q=is%3Aissue+is%3Aopen+label%3A%22help+wanted+%3Aoctocat%3A%22+sort%3Aupdated-desc+) 的 issue 也很适合提交 PR。

## 前置条件

:::info
请参考[环境配置](../environment-setup.md)指南，根据你使用的平台以及你要为其开发的平台，安装所需工具并配置开发环境。
:::

## 开发工作流

克隆 React Native 后，进入该目录并运行 `yarn` 安装依赖。

现在你就准备好运行这些命令了：

- `yarn start` 启动 Metro 打包服务器。
- `yarn lint` 检查代码风格。
- `yarn format` 自动格式化代码。
- `yarn test` 运行基于 Jest 的 JavaScript 测试套件。
  - `yarn test --watch` 运行交互式的 JavaScript 测试监视器。
  - `yarn test <pattern>` 运行文件名匹配的 JavaScript 测试。
- `yarn flow` 运行 [Flow](https://flow.org/) 类型检查。
  - `yarn flow-check-android` 对 `*.android.js` 文件做完整的 Flow 检查。
  - `yarn flow-check-ios` 对 `*.ios.js` 文件做完整的 Flow 检查。
- `yarn test-typescript` 运行 [TypeScript](https://www.typescriptlang.org/) 类型检查。
- `yarn test-ios` 运行 iOS 测试套件（需要 macOS）。
- `yarn build` 构建所有已配置的包——一般而言，这条命令只需要 CI 在发布前运行。
  - 需要构建的包配置在 [scripts/build/config.js](https://github.com/react/react-native/blob/main/scripts/build/config.js) 中。
- `yarn build-types` 为公共 API 生成 TypeScript 类型并更新快照。

## 测试你的改动

测试帮助我们防止回归问题被引入代码库。我们建议在改动过程中运行 `yarn test` 或上面提到的平台专属脚本，确保没有引入任何回归。

GitHub 仓库通过 CircleCI [持续测试](./how-to-run-and-write-tests.md#continuous-testing)，其结果可以通过[提交](https://github.com/react/react-native/commits/main)和 pull request 上的 Checks 功能查看。

你可以在[如何运行和编写测试](./how-to-run-and-write-tests.md)页面进一步了解运行与编写测试。

## 编码风格

我们用 Prettier 格式化 JavaScript 代码。这能为你省时省力：你可以通过编辑器集成，或手动运行 `yarn run prettier`，让 Prettier 自动修好所有格式问题。我们还用 linter 捕捉代码中可能存在的风格问题。你可以运行 `yarn run lint` 检查代码风格的状况。

不过，仍有一些风格是 linter 无法检查的，尤其是在 Java 或 Objective-C 代码中。

### Objective-C

- `@property` 声明后加空格
- **每个** `if` 都有花括号，且在**同一**行
- `- method`、`@interface` 和 `@implementation` 的左花括号放在下一行
- **尽量**把行长控制在 80 个字符左右（有时做不到……）
- `*` 运算符与变量名放在一起（例如 `NSObject *variableName;`）

### Java

- 如果方法调用跨多行，右花括号与最后一个参数在同一行。
- 如果方法签名一行放不下，每个参数单独占一行。
- 行长 100 个字符

## 提交 Pull Request

对 React Native 的代码级贡献通常以 [pull request](https://help.github.com/en/articles/about-pull-requests) 的形式出现。向 React Native 提议改动的流程可以概括为：

1. Fork React Native 仓库，并从 `main` 创建你的分支。
2. 如果你新增了应当被测试的代码，请补充测试。
3. 如果你修改了 API，请更新文档。
4. 确保测试套件通过——可以在本地运行，也可以在打开 pull request 后由 CI 运行。
5. 确保代码通过 lint（例如运行 `yarn lint --fix`）。
6. 用 `yarn build-types --validate` 确认你的代码是否修改了 JS 公共 API。如果修改了，用 `yarn build-types` 重新生成快照。
7. 把改动推送到你的 fork。
8. 向 React Native 仓库创建 pull request。
9. 处理你 pull request 上的评论。
10. 机器人可能会评论给出建议。一般我们会请你先解决这些建议，维护者才会评审你的代码。
11. 如果你还没提交，请提交[贡献者许可协议（“CLA”）](#contributor-license-agreement)。

如果一切顺利，你的 pull request 会被合并。如果没有被合并，维护者会尽力说明理由。

如果这是你第一次提交 pull request，我们准备了一份[分步指南帮你入门](./how-to-open-a-pull-request.md)。关于 pull request 如何被处理的更多细节，见[管理 Pull Request 页面](./managing-pull-requests.md)。

### 贡献者许可协议

为了接受你的 pull request，我们需要你提交一份[贡献者许可协议（CLA）](./contribution-license-agreement.md)。参与 Meta 的任意开源项目只需签一次。一分钟就能完成，所以你可以在等待依赖安装时顺手做完。

## 许可证

参与 React Native 贡献，即表示你同意你的贡献将依据 React Native 仓库根目录下的 [LICENSE](https://github.com/react/react-native/blob/main/LICENSE) 文件授权。
