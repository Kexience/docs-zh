---
source_url: https://zed.dev/docs/languages/emmet
source_hash: sha256:e430b3eb379318523065bb7d8348598c059aafbd7b67c9c291754e74d64173ec
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Emmet

Emmet 支持通过 [Emmet 扩展](https://github.com/zed-extensions/emmet)提供。

[Emmet](https://emmet.io/) 是一套 Web 开发者工具包，可以极大改善你的 HTML 与 CSS 工作流。

- 语言服务器：[olrtg/emmet-language-server](https://github.com/olrtg/emmet-language-server)

## 用缩写包裹

安装 Emmet 扩展后，你可以把当前选区用展开后的 [Emmet 缩写](https://docs.emmet.io/abbreviations/)包裹：

1. 选中要包裹的文本。当选区为空时，会包裹所在的外层 HTML 元素；如果无法确定外层元素，则改为包裹当前行。
2. 从命令面板运行 `editor: wrap with abbreviation`。上次使用的缩写会被预填并选中，因此输入会替换它；`up` 和 `down` 会在之前用过的缩写之间循环。
3. 在选区下方出现的输入框中输入缩写，例如 `div.wrapper>ul>li*3`。输入时会在输入框下方显示展开预览。
4. 按 `enter` 应用，或按 `escape` 取消。如果缩写没有产生任何展开，错误会显示在输入框旁，输入框会保持打开，方便你修正。

对于单个选区，展开内容会作为代码片段插入，光标会放在展开内容的末尾。有多个选区时，每个选区会被分别包裹；重叠的选区会被合并并只包裹一次。

[文档中记录的包裹行为](https://docs.emmet.io/actions/wrap-with-abbreviation/)均受支持：

- 逐行包裹：用 `*`（不带数字）标记重复元素，例如 `ul>li*`，每个选中的行会被包裹在其自己的元素中。`$` 编号同样有效：`ul>li.item$*>a`。
- 移除列表标记：追加 trim 过滤器 `|t`，例如 `ul>li*|t`，会从被包裹的行中剥除 `*`、`-` 或 `1.` 等列表标记。
- 控制输出位置：在属性值或文本节点中使用 `$#` 占位符，例如 `ul>li[title=$#]*>{$#}`。
- [注释过滤器](https://docs.emmet.io/filters/#comment-tags-c) `|c` 和 [BEM 过滤器](https://docs.emmet.io/filters/bem/) `|bem` 也受支持，并且可以组合使用，例如 `div#page>p.intro|c|bem`。

部分覆盖开始或结束标签的选区会在包裹前扩展到整个元素。包裹是一个标记语言操作：在样式表中不提供该操作，那里由 Emmet 提供补全。

该操作没有默认快捷键。要添加一个，请在键位映射中绑定它：

```json 
[
  {
    "context": "Editor && mode == full",
    "bindings": {
      "ctrl-alt-w": "editor::WrapWithAbbreviation"
    }
  }
]
```

<!--
TBD: Document Emmet usage in zed with: HTML, PHP, ERB, Javascript, TSX, CSS
-->
