---
source_url: https://reactnative.dev/releases/overview
source_hash: sha256:f38576f35d3465efb484e1b8efab71992cd7edcf411127930dc5044eb919dcce
translated_at: 2026-12-05T14:21:03+08:00
translation_version: 1
---

# 发布总览

## 时间安排

下面是近期与即将到来的 React Native 发布的时间安排与当前状态：

### 稳定性承诺

为了支持用户升级 React Native 版本，我们承诺维护**最近 3 个次要系列**（例如当 0.78 是最新版本时，维护 0.78.x、0.77.x 与 0.76.x）。

对于这些版本，我们会定期发布更新和 bug 修复。

关于我们的支持策略，可以在 [react-native-releases 工作组](https://github.com/reactwg/react-native-releases/blob/main/docs/support.md)了解更多。

关于版本管理以及我们对破坏性变更的界定，见我们的[版本策略](./versioning-policy.md)。

### 支持级别的定义

表中出现的不同支持级别定义如下：

- **Future（未来）**
  - 新的版本分支切出后，创建新的候选版本（Release Candidate）让社区测试即将发布的版本非常重要。新的 RC 版本会以较快的节奏发布，一旦可行就发布。
- **Active（活跃）**
  - 处于活跃支持期的稳定版本会收到频繁更新。最新稳定版的优先级最高，在其稳定周期的起始阶段（.0 发布后不久），会尽快发布多个补丁来稳定该版本，并确保社区有良好的升级体验。
- **End of Cycle（周期末）**
  - 处于这一支持档位的版本会收到更少的补丁，除非有重要的回归问题需要处理。当下一个版本成为新的最新稳定版之后、该版本移入 Unsupported 之前，会发布最后一个补丁，包含最近收到的 pick 请求。
- **Unsupported（不再支持）**
  - 当版本进入不再支持的阶段，就不应再期待有新发布。只有非常重要的回归问题才可能成为例外；建议使用不受支持版本的代码库尽快升级。

## 发布通道

React Native 通过三个发布通道发布到 [npm](https://www.npmjs.com/package/react-native)，每个通道由一个 npm [dist-tag](https://docs.npmjs.com/cli/v10/commands/npm-dist-tag) 标识。它们在稳定性与你收到新变更的早晚之间做权衡。

| 通道      | 安装方式               | 稳定性         | 适用场景                         |
| --------- | ---------------------- | -------------- | -------------------------------- |
| `latest`  | `react-native@latest`  | 稳定           | 生产环境应用                     |
| `next`    | `react-native@next`    | ⚠️ 候选版本    | 测试即将发布的版本               |
| `nightly` | `react-native@nightly` | ⚠️ 不稳定      | 跟踪 `main` 以提供早期反馈       |

:::note

**候选版本与每夜构建（nightly）不适用于生产环境。** 本节最相关的读者是从事框架、库或开发者工具开发的开发者。主要用 React Native 构建面向用户应用的开发者，无需关心 `latest` 以外的发布通道。

:::

- **候选版本（Release Candidates）**
  - 在每个稳定版发布之前，以 `next` 标签发布，从 `rc.0` 开始（版本号形如 `0.79.0-rc.0`）。
- **每夜构建（Nightlies）**
  - 每天从 [`react/react-native`](https://github.com/react/react-native) 的 `main` 分支发布，版本号形如 `0.80.0-nightly-<DATE>-<SHA>`（`<DATE>` 是构建日期，`<SHA>` 是源码提交）。
