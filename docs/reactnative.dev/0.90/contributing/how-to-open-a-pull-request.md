---
source_url: https://reactnative.dev/contributing/how-to-open-a-pull-request
source_hash: sha256:1010ca2b0d53a6250914ff6283170bd1c21fcd94246379bb4214330ff14dc4ea
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 如何提交 Pull Request

本文给出分步流程，帮助你把机器配置好，向 React Native 核心仓库做贡献，并创建你的第一个 pull request。

## 序章：做好准备

要构建和开发 React Native，你需要一些工具和依赖。这些在[环境配置](../environment-setup.md)指南的“用原生代码构建项目”一节中有介绍。

为了接受你的 pull request，我们需要你提交一份[贡献者许可协议（CLA）](./contribution-license-agreement.md)。参与 Meta 的任意开源项目只需签一次。一分钟就能完成，所以你可以在等待依赖安装时顺手做完。

## 第一章：欢迎来到开源

### 1. 安装 `git`

React Native 的源码托管在 GitHub 上。你可以通过 `git` 命令行程序与 git 版本控制交互。我们建议你按 [GitHub 的说明](https://help.github.com/articles/set-up-git/)在机器上配置 git。

### 2. 获取源码

虽然你可以在 [GitHub](https://github.com/react/react-native) 上浏览 React Native 的源码，但我们建议你在本机设置一个 fork。

1. 打开 https://github.com/react/react-native。
2. 点击右上角的 "Fork" 按钮。
3. 被询问时，选择你的用户名作为该 fork 的宿主。

现在你在 GitHub 上就有了一个位于 https://github.com/your_username/react-native 的 React Native fork。接下来，把源码取一份到本机。打开 shell，输入下面的命令：

```bash
git clone https://github.com/react/react-native.git
cd react-native
git remote add fork https://github.com/your_username/react-native.git
```

:::note
如果上面的内容对你来说很陌生，别害怕。在 macOS 和 Linux 上可以通过“终端”应用访问 shell，在 Windows 上则用 PowerShell。
:::

这会创建一个包含 React Native 核心仓库内容的新 `react-native` 目录。这个目录实际上是 React Native git 仓库的克隆，配置了两个远程：

- `origin` 指向上游的 https://github.com/react/react-native 仓库
- `fork` 指向你自己 GitHub 账号上的 React Native fork

### 3. 创建分支

我们建议在你的 fork 中创建新分支来跟踪你的改动：

```bash
git checkout -b my_feature_branch --track origin/main
```

## 第二章：实现你的改动

### 1. 安装依赖

React Native 是一个由 [Yarn Workspaces（Yarn Classic）](https://classic.yarnpkg.com/lang/en/docs/workspaces/)管理的 JavaScript monorepo。

运行项目级安装：

```sh
yarn
```

你还需要构建一次 `react-native-codegen` 包：

```sh
yarn --cwd packages/react-native-codegen build
```

### 2. 修改代码

现在你可以用喜欢的代码编辑器打开项目。[Visual Studio Code](https://code.visualstudio.com/) 在 JavaScript 开发者中很流行，如果你要对 React Native 做通用改动，推荐使用它。

各 IDE 的工程配置：

- **VS Code**：打开 `react-native.code-workspace` 文件。它应当会带着扩展推荐一起打开，并正确配置 Flow 语言服务及其他编辑器设置。
- **Android Studio**：打开仓库根文件夹（包含 `.idea` 配置目录）。
- **Xcode**：打开 `packages/rn-tester/RNTesterPods.xcworkspace`。

### 3. 运行你的改动

rn-tester 包可用来运行和验证你的改动。更多内容见 [RNTester 的 readme](https://github.com/react/react-native/blob/main/packages/rn-tester/README.md)。

### 4. 测试你的改动

确认你的改动正确，并且没有引入任何测试失败。更多内容见[运行和编写测试](./how-to-run-and-write-tests.md)。

### 5. 对代码做 lint

我们理解上手需要时间，熟悉核心 React Native 仓库中每种语言所遵循的风格也需要时间。开发者不必为细枝末节操心，所以只要可能，我们就会用工具自动把代码改写成符合约定的形式。

例如，我们用 [Prettier](https://prettier.io/) 格式化 JavaScript 代码。这能为你省时省力：你可以通过编辑器集成，或手动运行 `yarn run prettier`，让 Prettier 自动修好所有格式问题。

我们还用 linter 捕捉代码中可能存在的风格问题。你可以运行 `yarn run lint` 检查代码风格的状况。

想进一步了解编码约定，请参考[编码风格指南](./how-to-contribute-code.md#coding-style)。

### 6. 查看你的改动

许多流行编辑器都以某种方式与源码管理集成。你也可以在命令行用 `git status` 和 `git diff` 跟踪都有哪些改动。

## 第三章：提交你的改动

### 1. 提交改动

务必用 `git` 把你的改动加入版本控制：

```bash
git add <filename>
git commit -m <message>
```

提交信息可以写一句简短的描述。

:::note
担心写不好 git 提交信息？不用焦虑。之后你的 pull request 被合并时，所有提交都会被压缩成一个提交。用来填充这个压缩提交信息的，是你的 pull request 描述。
:::

本指南提供的信息足够帮你完成第一次贡献。GitHub 上有不少资源可以帮你入门 git：

- [使用 Git](https://help.github.com/en/categories/using-git)
- [GitHub Flow](https://guides.github.com/introduction/flow/)

### 2. 把改动推送到 GitHub

改动提交到版本控制之后，就可以推送到 GitHub 了。

```bash
git push fork <my_feature_branch>
```

如果一切顺利，你会看到一条鼓励你创建 pull request 的信息：

```
remote:
remote: Create a pull request for 'your_feature_branch' on GitHub by visiting:
remote:      https://github.com/your_username/react-native/pull/new/your_feature_branch
remote:
```

访问给出的 URL，继续下一步。

### 3. 创建 pull request

就快完成了！下一步是填写 pull request。用一个有描述性、又不太长的标题。然后确保填写默认 pull request 模板提供的所有字段：

- **Summary（摘要）：** 在这个字段说明你提交这个 pull request 的动机。你在修什么？
- **[Changelog（变更日志）](./changelogs-in-pull-requests.md)：** 简要描述如果 pull request 被合并将改动什么，帮助发布维护者撰写发布说明。
- **Test Plan（测试计划）：** 让评审者了解你是如何测试这些改动的。你考虑过哪些边界情况？你按哪些步骤确认改动达到了预期效果？更多内容见[什么是测试计划？](https://medium.com/@martinkonicek/what-is-a-test-plan-8bfc840ec171)。

### 4. 处理评审反馈

留意 GitHub 上你的 pull request 收到的评论和评审反馈。维护者会尽力给出有建设性、可执行的反馈，帮助你的改动准备好被合并进 React Native 核心仓库。
