---
source_url: https://orca.dev/docs/browser/overview
source_hash: sha256:cbfda26ce67d534ba1244362ab1fd3d4ee9de5c84d678797d209faaf2a0d7559
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 按工作区的浏览器

每个 Orca 工作区都有自己的浏览器。它就是一个真正的 Chromium 窗口——地址栏、历史、devtools——嵌在一个窗格里。标签页限定在工作区内，所以你正在开发的应用不会碍着你其他的工作。

![带地址栏和标签条的按工作区浏览器窗格](https://orca.dev/whats-new/posters/orca-design-mode.jpg)

带地址栏和标签条的按工作区浏览器窗格

## 控件

- 带历史和模糊 URL 补全的地址栏。非 URL 的文本会用你的[默认搜索引擎](../settings.md)搜索——也就是[新标签页全能框](../model/quick-open.md#新标签页全能框)所用的同一个引擎。在 **+** 字段里给查询加前缀 `?` 可强制搜索。像其他浏览器一样，双击可以选中一个词。
- 后退 / 前进 / 重新加载 / 停止。悬停重新加载控件可以看到普通重载的快捷键；右键（或长按）可以看到带快捷键的 **Reload** 和 **Hard Reload**——当你反复调试本地前端资源时，硬重载会绕过缓存。
- `Cmd-F` —— 页内查找。
- 打开 **⋯ → Open browser devtools** 检查当前页面。你可以把工具停靠到窗格的一侧、调整大小，或在需要更大页面空间时把它们弹出。
- 正在播放声音的标签页会显示扬声器指示；选中它可以静音或取消静音该标签页。当你悬停或聚焦某个链接时，Orca 会在页面底部显示它的目标地址。
- 用 **Annotate** 及其箭头菜单标注或抓取页面元素，或在截图上绘制。**⋯** 菜单包含浏览器动作，包括缩放、视口尺寸、配置档和扩展。非默认的缩放和视口尺寸会显示在地址字段中；选择芯片即可重置。参见 [设计模式](design-mode.md)。
- `Cmd-T` —— 新建标签页，限定在这个工作区。在 macOS 上，`Cmd-Option-B` 在右侧分屏中打开一个浏览器标签页；你可以在 Settings → Keyboard 中修改这个快捷键。
- `Cmd-Shift-T` —— 重新打开上次关闭的标签页。
- 链接和 `window.open` 遵循 Chrome 的路由规则：在 Chrome 中会打开新标签页的页面链接或脚本打开的标签页，会在 Orca 中打开新标签页，并使用开启者标签页的浏览器配置档。具名弹窗或 OAuth 风格弹窗仍可能打开在独立窗口中。
- 新标签页即使未激活也会在后台加载，所以当你切过去时它们的 URL、标题和导航状态都已就绪。被恢复的非活动标签页仍可能延迟加载。
- HTML 预览会在地址栏中暴露它的文档路径。输入一个网页 URL 可以就地把它转换成浏览器标签页；在浏览器标签页里输入工作区 HTML 路径可以把它转换回预览。当标签页中间没有其他历史时，**Back** 会跨越这次转换。

页面获得焦点时，Orca 的快捷键、分屏聚焦和鼠标前进 / 后退键仍然可用。从终端或聊天中打开的链接会打开在提供它的那个窗格旁边。当智能体使用浏览器时，它的光标和活动徽章会出现在页面上；点击聊天里的浏览器链接可以跳到那个页面。

## 工作区范围

标签页按工作区过滤。切换工作区会恢复该工作区的浏览器标签页和滚动位置。

![带持久会话的按工作区浏览器标签页——一键从 Chrome 或 Edge 导入 cookie。Google 登录不会被导入；请直接在 Orca 中登录 Google。](https://orca.dev/whats-new/posters/browser-2-demo.jpg)

带持久会话的按工作区浏览器标签页——一键从 Chrome 或 Edge 导入 cookie。Google 登录不会被导入；请直接在 Orca 中登录 Google。

## 内存节省

内存节省（Memory Saver）默认在页面离开视野四小时后释放合格的浏览器页面。标签页保持打开，你回来时会重新加载；它的标题、历史、cookie 和已保存的站点数据都会保留，但滚动位置和仅存在于页面中的状态可能重置。有未保存编辑、或无法安全评估其编辑的桌面页面会保持加载。在 **Settings → Browser** 中修改空闲间隔或关闭内存节省。它同样适用于更新过的 `orca serve` 主机上合格的标签页，以及已配对服务器中隐藏的 **This device** 标签页；当智能体需要时，那些标签页也会重新加载。

## 远程工作区

对于已配对[远程 Orca 服务器](../remote-servers.md)上的工作区，新的浏览器页面默认在这台桌面端渲染，而 HTTP(S)、WebSocket、DNS 和回环流量仍然经过远程主机。输入、选择和弹窗保持在本设备的原生行为，同时不改变页面的网络身份。浏览器工具栏里的主机指示器显示流量去向。

在 [Settings → Browser → Remote server workspaces](../settings.md) 下，选择 **This device** 或 **Server (streamed)**。该选择只应用于新页面；不会移动已经打开的页面。如果本地渲染的远程页面无法启动，**Reopen on server** 会在它最后的地址上打开一个新的服务器托管页面（登录状态或表单状态可能不同）。

对于 SSH 工作区，**Browse through SSH workspace hosts** 控制浏览器流量和 DNS 是经过工作区的 SSH 主机还是本设备。从客户端托管的远程页面发起的下载会留在远程工作区主机上，上传也会先暂存在那里，然后页面才收到它们。

## 链接路由

在 [Settings → Browser → Link Routing](../settings.md) 下，选择来自终端、Markdown 和编辑器的 http(s) 链接是在 Orca 的按工作区浏览器中打开，还是在系统浏览器中打开。

一个嵌套的 **Hold Shift…** 开关会用平台修饰键（macOS 上 `⇧⌘-click`，Windows / Linux 上 `Shift+Ctrl+click`）为一次点击反转该默认行为：

- 当链接在 **Orca** 中打开时，修饰键会把单个链接送到系统浏览器。
- 当链接在**系统浏览器**中打开时，打开该开关后修饰键会把单个链接打开到 Orca 内置浏览器里（普通点击仍然是系统浏览器）。

通过能力验证的已配对运行时或合格的 SSH 工作区，可以为其终端链接提供同样的 Orca / 系统浏览器选择。来自较旧运行时的链接仍然只能走系统浏览器。参见 [终端 → 链接操作](../terminal.md#链接操作)。

## 密码管理器

在 **Settings → Browser** 中启用密码管理器，即可在 Orca 的浏览器中保存并填充登录。登录之后，你可以从地址栏的密码提示中保存该登录；在登录字段里选择已保存的登录即可填充。用浏览器设置里的 **Manage** 编辑登录，或从 Chrome 和其他受支持的浏览器或 CSV 文件导入密码。

每个浏览器配置档都有自己的保险库，用操作系统的安全存储加密。安全存储不可用时，保险库也不可用。它适用于桌面浏览器中的本地和 SSH 工作区页面；串流的已配对服务器页面和 Web 客户端没有保险库。参见 [浏览器配置档](profiles.md)。

## Chrome 扩展

要安装扩展，打开 **Settings → Experimental → Browser extensions** 并重启 Orca。在 Orca 浏览器标签页中打开 Chrome Web Store，选择 **Add to Orca**。扩展也会在 SSH 工作区标签页中使用桌面配置档运行，并在 **This device** 标签页中使用已配对服务器的 Default 配置档和桌面 Default 配置档的扩展运行。其他已配对服务器配置档和 **Server (streamed)** 页面不运行这些扩展。广告拦截器可以安装但暂时不会拦截，且有些扩展（例如 Tampermonkey）无法工作。

在本地工作区中，使用侧面板的扩展可以在页面旁打开一个可调整大小的面板。侧面板在 SSH 或 **This device** 标签页上不可用。选择扩展的工具栏按钮即可打开它的面板。扩展弹窗也支持粘贴、复制和全选。

## 下载

浏览器下载在进行中或刚完成时会显示在工具栏下方的架子里，带有取消进行中的下载、打开已完成的文件、在文件夹中显示，或忽略该行的动作。

## 作为 artifact 分享

在工作区浏览器中打开的本地 HTML 文件，可以在地址字段里用 **Share as artifact** 通过你已登录的 Orca 账号生成一个公开查看链接（与 Markdown 相同的选择加入门槛和管理界面）。共享内容限制为每个文件 **10 MiB**。相对路径的 HTML 资源不会被上传——请分享自包含的文件，或使用绝对资源 URL。参见 [Settings → Artifacts](../settings.md#artifact) 和 [CLI 参考 → Artifacts](../cli/reference.md#artifact)。

## 视口尺寸模拟

在浏览器标签页上设置自定义视口尺寸，就能在不调整整个窗格大小的情况下测试响应式布局。Orca 底层使用 Chrome DevTools Protocol 的设备模拟，所以页面会在 `window.innerWidth` 和媒体查询中看到模拟后的尺寸。

## 自动化

浏览器还可以被智能体通过 [Orca CLI](../cli/overview.md) 脚本化——`orca snapshot`、`orca click`、`orca fill` 等。与你交互的是同一个浏览器、同一批标签页。

![智能体通过 CLI 驱动 Orca 内置浏览器——同样的标签页，同样的会话](https://orca.dev/whats-new/posters/orca-browser-use.jpg)

智能体通过 CLI 驱动 Orca 内置浏览器——同样的标签页，同样的会话

## 下一步

- [设计模式](design-mode.md) —— 把浏览器变成"指哪改哪"的反馈循环。
- [浏览器使用配置档](profiles.md) —— 以特定的登录、cookie 罐或 user agent 运行浏览器。
