---
source_url: https://reactnative.dev/contributing/bots-reference
source_hash: sha256:0f255f50fdf8e94166f301e4b74d41e57e08446513621893276f2265f3823783
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 机器人参考

## pull-bot

这个 pull request 检查机器人会在每次创建 pull request 时执行基本的健全性检查。如果它在描述中找不到测试计划（test plan）或变更日志（changelog），或者发现 pull request 不是针对 `main` 分支发起的，就可能在 pull request 上留下评论。该机器人使用 [Danger](https://danger.systems)，其配置见 [`dangerfile.js`](https://github.com/react/react-native/blob/main/packages/react-native-bots/dangerfile.js)。

## analysis-bot

代码分析机器人会在 pull request 中加入提交时，收集来自 Prettier、eslint 和 Flow 等工具的反馈。如果这些工具发现代码有问题，机器人会把它们作为行内评审评论添加到 pull request 上。其配置见核心仓库中的 [`analyze_code.sh`](https://github.com/react/react-native/blob/main/scripts/circleci/analyze_code.sh) 文件。

## label-actions

根据标签对 issue 或 pull request 执行操作的机器人。配置见 [`.github/workflows/on-issue-labeled.yml`](https://github.com/react/react-native/blob/main/.github/workflows/on-issue-labeled.yml)。

## github-actions

执行 GitHub workflow 中所定义操作的机器人。workflow 配置在 [`.github/workflows`](https://github.com/react/react-native/tree/main/.github/workflows) 中。

## facebook-github-bot

Facebook 的 GitHub 机器人在 Meta 的多个开源项目中使用。就 React Native 而言，你最可能在 pull request 成功导入 Facebook 内部源码管理后，它向 `main` 推送合并提交时遇到它。它也会提示作者是否缺少贡献者许可协议。

## react-native-bot

React Native 机器人是一个帮助我们自动化本 wiki 中若干流程的工具。配置见 [`hramos/react-native-bot`](https://github.com/hramos/react-native-bot)。
