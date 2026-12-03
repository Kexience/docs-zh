---
source_url: https://zed.dev/docs/extensions/publishing/publishing-guide
source_hash: sha256:69560b164b5f849baa1664ee812300bcaa4a75a2200b527376c6b4f8bb9d77c2
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 发布指南 {#publishing-your-extension}

> 在开始发布流程之前，请阅读并确保你的扩展满足所有[发布前置条件](./prerequisites.md)和[许可证要求](./license-requirements.md)。只有在满足这些要求之后才继续下面的步骤。否则发布可能被延迟或直接被拒绝。

请仔细遵循每一步，以便发布流程顺利进行。

## 拉取请求规则 {#pull-request-rules}

为了让待审队列保持在可控范围内，以下规则适用于每一个针对 `zed-industries/extensions` 仓库的 PR：

- 每个 PR 必须添加或更新**且仅一个扩展**。
- 你同时最多可以有**三个未关闭的 PR**。
- 在**3 周内**回复维护者的反馈，否则你的 PR 会被关闭。

不遵守这些规则的 PR 会被直接关闭，不再另行反馈。反复违反这些规则可能导致临时禁止或永久禁止向扩展仓库提交。

## Fork 并克隆仓库

1. Fork `zed-industries/extensions` 仓库。

> **注意：** 如果你把 `zed-industries/extensions` 仓库 fork 到个人 GitHub 账号而不是 GitHub 组织，会非常有帮助，因为这样 Zed 团队成员可以直接向你的 PR 推送所需改动，以加快发布流程。

2. 把仓库克隆到本地机器。

```sh
# Substitute the URL of your fork here:
git clone https://github.com/your-username/extensions
cd extensions
git submodule init
git submodule update
```

## 提交你的扩展 {#submitting-your-extension}

要发布扩展，请向 [the `zed-industries/extensions` 仓库](https://github.com/zed-industries/extensions)提交一个 PR。

在你的 PR 中，请做以下事情：

1. 把扩展作为 Git 子模块添加到 `extensions/` 目录下，路径为 `extensions/{extension-id}`。
   - 子模块必须使用 HTTPS URL，而不是 SSH URL（`git@github.com`）。
   - 你的扩展仓库必须公开可用。
   - 检出的子模块提交必须存在于某个分支上，因此不能是游离提交。

```sh
git submodule add https://github.com/your-username/foobar-zed.git extensions/my-extension
git add extensions/my-extension
```

2. 在顶层 `extensions.toml` 文件中为你的扩展添加一个新条目：
   - 确保 `version` 与该提交处 `extension.toml` 中设置的版本一致。

```toml
[my-extension]
submodule = "extensions/my-extension"
version = "0.0.1"
```

如果你的扩展位于子模块内的某个子目录中，你可以用 `path` 字段指向扩展所在位置：

```toml
[my-extension]
submodule = "extensions/my-extension"
path = "packages/zed"
version = "0.0.1"
```

3. 运行 `pnpm sort-extensions`，确保 `extensions.toml` 和 `.gitmodules` 已排序。

就是这样！一旦你的 PR 被接受并合并，扩展就会被打包并发布到 Zed 扩展注册表。

## 审核流程 {#review-process}

你的 PR 打开后，维护者会对其进行审核，并可能要求改动。请牢记[拉取请求规则](#pull-request-rules)：**在维护者反馈后 3 周内没有回应**，提交就会被关闭。

关于其他所有问题——审核需要多长时间、我们为什么执行这个时限、PR 被关闭后该怎么办——见[常见问题](./faq.md)。
