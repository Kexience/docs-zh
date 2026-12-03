---
source_url: https://zed.dev/docs/tab-switcher
source_hash: sha256:c30881cd53a1e92985ae6832a047492057c1ede5889cc1e41e8cdabe8fb1ab00
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 标签页切换器

标签页切换器提供了一种在 Zed 中已打开标签页之间快速导航的方式。它按最近使用顺序显示已打开标签页的列表，让你轻松回到刚才正在处理的内容。

![包含多个窗格的标签页切换器](https://zed.dev/img/features/tab-switcher.png)

## 快速切换

用 <kbd class="keybinding">ctrl-tab&#124;ctrl-tab</kbd> 打开标签页切换器时（而不是从命令面板运行 <code class="hljs">tab switcher: toggle</code>），只要按住 <kbd class="keybinding">ctrl</kbd> 键，它就会保持活动状态。

按住 <kbd class="keybinding">ctrl</kbd> 时，之后每次按 <kbd
class="keybinding">tab</kbd> 都会循环到下一项（按 <kbd
class="keybinding">shift</kbd> 则向后循环），松开 <kbd
class="keybinding">ctrl</kbd> 时，会确认所选项并关闭切换器。

## 打开标签页切换器

标签页切换器也可以通过 <code class="hljs">tab switcher: toggle</code>（<kbd class="keybinding">ctrl-tab&#124;ctrl-tab</kbd>）
或 <code class="hljs">tab switcher: toggle all</code>（<div>No default binding</div>）打开。

标签页切换器打开时，你可以：

- 按 <kbd class="keybinding">down&#124;down</kbd> 移动到列表中的下一个标签页
- 按 <kbd class="keybinding">up&#124;up</kbd> 移动到上一个标签页
- 按 <kbd class="keybinding">cmd-enter&#124;ctrl-enter</kbd> 确认所选标签页并关闭切换器
- 按 <kbd class="keybinding">escape&#124;escape</kbd> 关闭切换器并返回到打开切换器时所在的原始标签页
- 按 <kbd class="keybinding">ctrl-backspace&#124;ctrl-backspace</kbd> 关闭当前选中的标签页

当你在列表中导航时，Zed 会把窗格的活动项更新为所选标签页。

## 操作参考

| 操作                                      | 说明                                              |
| ----------------------------------------- | ------------------------------------------------- |
| <code class="hljs">tab switcher: toggle</code>            | 为当前窗格打开标签页切换器                |
| <code class="hljs">tab switcher: toggle all</code>         | 打开标签页切换器，显示所有窗格中的标签页 |
| <code class="hljs">tab switcher: close selected item</code> | 关闭标签页切换器中选中的标签页            |
