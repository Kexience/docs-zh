---
source_url: https://orca.dev/docs/review/diff-viewer
source_hash: sha256:f3d995423eb0dddd7267e7213464f8fb5bdaa6a66897ab31fd5a642a36ee3787
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# Diff 视图

Orca 的 diff 视图是为认真审阅 AI 生成的代码而设计的——不是随手扫一眼。每个工作区都有一个内置的、相对于其起始 ref 的 diff。

## 功能

- **合并 diff** —— 覆盖所有已暂存、未暂存和未跟踪的文件。
- **行号** —— 两侧都有，可开关。
- **图片 diff** —— 二进制图片支持并排、滑动和洋葱皮模式。
- **HTML 预览** —— 在 **View all** / 合并 diff 中，仍存在于工作树的 HTML 片段会在始终可见的打开文件控件旁显示 **Open Preview to the Side**（眼睛）。预览会在侧边浏览器分屏中打开工作树里的 HTML。已删除的 HTML 以及仅限提交的合并界面不显示眼睛。
- **合并冲突 UI** —— 三方视图与行内解决。
- **按 hunk 或按行暂存** —— 等同于 `git add -p`，但是可视化的。
- **Show Whitespace** —— 审阅 diff 时显示空格、制表符和其他空白字符。从 diff 视图的动作菜单中切换。
- **折叠未变更区域** —— 可选地把文件 diff 中较长的上下文折叠起来，让改动行留在视野内。从 diff 编辑器的动作菜单中打开；默认关闭。

## 范围

diff 默认显示相对于工作区起始 ref 的改动。你可以在 diff 工具栏中切换为与任意提交、分支或基础 ref 比较。

## 自动换行

打开 diff 自动换行后，长行会就地折行，宽 diff 可以自上而下阅读而不必横向滚动。它默认关闭。从 diff 编辑器头部的 **⋯** 动作菜单切换 **Word Wrap**，或在 **Settings → General → Diff Word Wrap** 下设置全局默认。两个控件共享同一个设置——从编辑器里切换会在所有地方一起翻转。

折叠未变更区域和自动换行应用于文件 diff；合并 diff 保留自己的文件树和 hunk 控件。

## 文件树

合并 diff 可以在 hunk 旁显示可折叠的文件树。拖动树的调整手柄（或用手柄上的方向键，按住 Shift 可放大步长）设置宽度——大小会跨会话记住。从合并 diff 工具栏折叠或显示该树。

## 键盘快捷键

- `j` / `k` —— 下一个 / 上一个改动文件。
- `n` / `p` —— 下一个 / 上一个 hunk。
- `F7` / `Shift+F7` —— 活动编辑器中的下一个 / 上一处改动。
- `s` —— 暂存光标下的 hunk。
- `c` —— 开始一条评论（[标注 AI diff](annotate-ai-diff.md)）。
