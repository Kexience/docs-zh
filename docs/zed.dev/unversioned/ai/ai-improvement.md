---
source_url: https://zed.dev/docs/ai/ai-improvement
source_hash: sha256:b1d87141deda6a769a5904b0dcdbe2e84f8b9b201f48eabdee81c4ec3530d608
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 反馈与训练数据

Zed 不会保留正常的 AI 请求。对于
[Zed 托管模型](../account/zed-hosted-models.md)，提供方协议
禁止用你的提示词或代码上下文进行训练，并要求零数据
保留，但
[提供方指定的带安全保留的模型](./privacy-and-security.md#provider-safety-retention)除外，
例如 Anthropic 的 Covered Models。
本页介绍 Zed 可能因为你明确分享或选择加入而保留 AI 数据的各种情形。

Zed 中的 AI 功能包括：

- [智能体面板](./agent-panel.md)
- [编辑预测](./edit-prediction.md)
- [行内助手](./inline-assistant.md)
- [Git 提交信息生成](../git.md#ai-support-in-git)

关于更广泛的请求路径和提供方数据边界，见
[AI 隐私](./privacy-and-security.md)。

## Zed 托管模型承诺 {#data-retention-and-training}

Zed 托管模型的零数据保留和不训练承诺，包括对提供方指定的带安全保留的模型
（例如 Anthropic 的 Covered Models）的例外，都记录在
[AI 隐私](./privacy-and-security.md#data-retention-and-training) 页面上。

## 响应评价与反馈 {#ai-feedback-with-ratings}

你可以评价 AI 响应或提交反馈，以帮助改进 Zed 的系统提示词、
工具和 AI 产品体验。每次分享都是选择加入，分享一次并不会
授予未来收集的许可。

> **警告：** 评价 AI 响应会把对话会话发送给 Zed。该
> 对话会话包含你的消息、AI 响应和会话元数据。
> 如果你不希望 Zed 持久保存该会话，请不要评价该响应。

### 从反馈中收集的数据 {#data-collected-ai-feedback}

对于你通过评价或反馈明确分享的对话会话，Zed
可能存储：

- 对话会话中你的消息和 AI 响应
- 你在评价或反馈中包含的任何评论
- 会话元数据，例如所用模型、token 数量和时戳
- 关于你 Zed 安装的元数据

如果你不评价响应也不提交反馈，Zed 不会存储与你的 AI 功能用量
相关的客户数据用于改进。

与 Zed 的 AI 功能相关的遥测会单独收集。它包括
诸如所用 AI 功能以及与功能的高层交互之类的元数据，用于了解性能，
例如智能体响应时间或编辑接受与拒绝情况。详见[遥测](../telemetry.md)。

收集到的反馈数据存储在 Snowflake 中。Zed 定期审查这些
数据以改进提示词、工具和产品行为。存储的反馈数据
会匿名化，并去除访问令牌、用户 ID 和
电子邮件地址等敏感信息。

## 编辑预测训练数据 {#edit-predictions}

除非满足以下所有条件，否则 Zed 不会为编辑预测模型收集训练数据：

1. 你在编辑预测状态栏菜单的 **Privacy** 区域中切换
   **Training Data Collection** 以选择加入。
2. 项目为开源，通过是否存在许可证文件来判定。见
   [许可证检测逻辑](https://github.com/zed-industries/zed/blob/main/crates/edit_prediction/src/license_detection.rs)。
3. 文件未被 `edit_predictions.disabled_globs` 排除。

编辑预测的设置和提供方配置位于
[编辑预测](./edit-prediction.md) 页面。本页只涉及训练数据
收集与保留。

### 文件排除 {#file-exclusions}

某些文件始终被排除在编辑预测训练数据收集之外，
无论是否选择加入：

```json 
{
  "edit_predictions": {
    "disabled_globs": [
      "**/.env*",
      "**/*.pem",
      "**/*.key",
      "**/*.cert",
      "**/*.crt",
      "**/.dev.vars",
      "**/secrets.yml"
    ]
  }
}
```

你可以把额外的路径或文件扩展名添加到 Zed 设置文件（[如何编辑](https://zed.dev/docs/configuring-zed#settings-files)）中的
[`edit_predictions.disabled_globs`](../reference/all-settings.md#edit-predictions)
以显式排除它们：

```json 
{
  "edit_predictions": {
    "disabled_globs": ["secret_dir/*", "**/*.log"]
  }
}
```

### 从编辑预测训练中收集的数据 {#data-collected-edit-prediction-training}

对于你选择加入的开源项目，Zed 可能收集：

- 光标附近的代码摘录
- 最近的编辑差异
- 生成的预测
- 仓库 URL 和 git 修订版本
- 缓冲区大纲和诊断

收集到的数据存储在 Snowflake 中。Zed 定期审查这些数据
以挑选训练样本纳入模型训练数据集。被纳入的数据
会匿名化，并去除访问令牌、用户 ID 和
电子邮件地址等敏感信息。

训练数据集公开发布在
[huggingface.co/datasets/zed-industries/zeta](https://huggingface.co/datasets/zed-industries/zeta)。

### 训练数据集与模型输出 {#training-dataset-and-model-output}

Zed 使用该训练数据集微调
[Qwen2.5-Coder-7B](https://huggingface.co/Qwen/Qwen2.5-Coder-7B)，并把
得到的模型发布在
[huggingface.co/zed-industries/zeta](https://huggingface.co/zed-industries/zeta)。

## Business 控制项 {#business-controls}

在 Zed Business 上，数据共享默认关闭，由组织
管理员控制。管理员可以阻止成员提交智能体会话
反馈或选择加入编辑预测训练数据收集。见
[Business 隐私](../business/privacy.md) 和
[管理员控制](../business/admin-controls.md#data-sharing)。

## 适用条款 {#applicable-terms}

更多内容见 [Zed 服务条款](https://zed.dev/terms)。
