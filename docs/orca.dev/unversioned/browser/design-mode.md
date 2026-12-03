---
source_url: https://orca.dev/docs/browser/design-mode
source_hash: sha256:8ee0a1e8ac9f996bfa0d9b93ffa3895ff2e684fb817987be6cb941f16202d120
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 设计模式

设计模式把 Orca 浏览器变成一个"指哪改哪"的工具。打开它，点击渲染页面上任意 UI 元素，该元素就会连同 DOM、计算样式和截图作为富上下文落进智能体聊天里。

![设计模式：点击一个按钮，它落进智能体聊天](https://orca.dev/whats-new/posters/orca-design-mode.jpg)

设计模式：点击一个按钮，它落进智能体聊天

## 打开它

点击浏览器工具栏里的 **Annotate**。它的箭头菜单还提供 **Grab page element** 和 **Draw on screenshot**。浮动调色板在远程浏览器页面上同样可用，无论页面是在本设备渲染还是从服务器串流过来。用 `A`、`G` 或 `D` 切换工具，选择 **Done** 或按 `Esc` 退出。光标会变成拾取器；悬停会高亮它下面的元素。**Annotate page element** 动作也可以在 [Settings → Shortcuts](../settings.md) 下绑定为可改键的快捷键。

## 落进聊天

点击一个元素。Orca 会捕获：

- 该元素的 HTML（外层以及邻近的一小片）。
- 它的计算 CSS——颜色、字体、间距。
- 该元素的一张裁剪截图。
- 如果有 dev 模式的 source map，还会带上源文件和行号。

这些内容会作为一个附件送进活动智能体终端，然后你输入想改什么。

## 查看页面标注

用标注托盘在页面上保留多条笔记，然后再发给智能体。悬停某条笔记并选择 **Edit** 可就地修改它的评论或意图；完成后选择 **Save** 或 **Cancel**。

Send 和 Copy 默认会为每条笔记附一段简短摘要，笔记里也可以包含粘贴的图片。要包含完整页面细节，在 Send 菜单里选择 **Include page details**；Orca 会为该浏览器窗格记住这个选择。

未发送的文本笔记会在重载或重启后回来。关闭带有未发送笔记的标签页时会先询问是否丢弃。桌面端智能体可以在你发送之前用 `orca tab annotations` 读取它们。

提示词投递之后，Orca 会移除它已发送的标注。投递进行期间你添加或编辑的笔记会留在页面上。

## 使用结果

智能体改源码，Orca 热重载，你再点一次验证。这个循环最紧凑的版本就是那份主打操作指南 [用设计模式修一个 UI bug](../recipes/design-mode-fix.md)。
