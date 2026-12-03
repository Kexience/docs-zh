---
source_url: https://zed.dev/docs/extensions/publishing/updating-and-maintenance
source_hash: sha256:3d356adc765b55fdf32f1b682620265b37785263c068b366c3ffcea50452a1c5
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 更新扩展 {#updating-an-extension}

要更新扩展，请向 [the `zed-industries/extensions` 仓库](https://github.com/zed-industries/extensions)提交一个 PR。

> 更新 PR 与新提交遵循相同的[拉取请求规则](./publishing-guide.md#pull-request-rules)。

在你的 PR 中，请做以下事情：

1. 把扩展的子模块更新到新版本的提交。为此你可以运行

```sh
# From the root of the repository:
git submodule update --remote extensions/your-extension-name
```

把扩展更新到远程仓库中可用的最新提交。

2. 更新 `extensions.toml` 中该扩展的 `version` 字段。
   - 确保 `version` 与该提交处 `extension.toml` 中设置的版本一致。

如果你想自动化这一过程，可以使用一个[社区 GitHub Action](https://github.com/huacnlee/zed-extension-action)。

关于维护（或不再维护）扩展的问题，见[常见问题](./faq.md)。
