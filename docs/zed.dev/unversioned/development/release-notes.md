---
source_url: https://zed.dev/docs/development/release-notes
source_hash: sha256:c5615402120fe87ed8a6e636c45d343a85166211cfcd0cc095a138bb41202e08
translated_at: 2026-12-03T16:14:15+08:00
translation_version: 1
---

# 发布说明

每当你打开一个拉取请求时，正文会根据这个[拉取请求模板](https://github.com/zed-industries/zed/blob/main/.github/pull_request_template.md)自动填充。

```md
...

Release Notes:

- N/A _or_ Added/Fixed/Improved ...
```

每周三，我们会从进入 preview 的拉取请求中收集 `Release Notes` 行，用来汇编发布说明。

`Release Notes` 行以下的所有内容都会被收录，还会附带元数据，例如拉取请求作者（如果不是 Zed 团队成员）以及指向该拉取请求的链接。
如果你使用 `N/A`，你的拉取请求会被完全跳过。

## 撰写 `Release Notes` 行的准则

- 只有在用户能在 Zed 中看到或感受到差异时，才应写 `Release Notes` 行。
- `Release Notes` 行应当写得让 Zed 用户能理解该改动是什么。
  不要假设用户懂技术性的编辑器开发者行话；请用他们作为文本编辑器用户能理解的语言来描述你的改动。
- 如果你想在拉取请求中包含供其他团队成员查看的技术细节，请写在 `Release Notes` 行之上。
- 文档的改动应标记为 `N/A`。
- 如果你的拉取请求新增/修改了某个设置项或快捷键，请始终提及该设置项或快捷键。
  不要让用户去翻文档或拉取请求才能找到这些信息（尽管文档中也应该包含这些信息）。
- 对于属于回滚的拉取请求：
  - 如果被回滚的内容**已经发布**，请写一行 `Release Notes` 说明我们为什么回滚，因为这是破坏性改动。
- 如果被回滚的内容**尚未发布**，请把原始 PR 的 `Release Notes` 行改为 `N/A`；否则它仍会被收录，而发布说明汇编器可能不知道要跳过它。
