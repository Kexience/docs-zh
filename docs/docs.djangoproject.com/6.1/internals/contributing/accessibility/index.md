---
source_url: https://docs.djangoproject.com/en/6.1/internals/contributing/accessibility/
source_hash: sha256:903ca8e0372145430fd438b933df0d877d8494cd58904b0e474b47405fe85386
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 无障碍

Django 项目致力于确保用 Django 构建的网站对包括残障人士在内的每个人都可用。Django 的内置组件，例如管理界面和默认表单渲染，应当遵守既有的无障碍标准，并达到我们自己在支持特定输入设备和辅助技术方面的目标。

## 无障碍标准

我们努力符合 [Web 内容无障碍指南](https://www.w3.org/TR/WCAG22/)（WCAG）2.2 版的 AA 级别。WCAG 是 Web 无障碍领域最成熟的标准。[AA 级指南](https://www.w3.org/WAI/WCAG22/quickref/?currentsidebar=%23col_overview&levels=aaa)是全球最常见的法律合规目标。

我们也力求遵循其他最佳实践，例如：

- WCAG 2.2 [AAA 级指南](https://www.w3.org/WAI/WCAG22/quickref/?currentsidebar=%23col_overview&levels=a%2Caa)——超出 AA 级的更严格标准。
- 即将推出的 [WCAG 3.0](https://www.w3.org/TR/wcag-3.0/) 指南——一个旨在统一并改进此前各版 WCAG 的新标准，仍在演进中。
- [创作工具无障碍指南](https://www.w3.org/TR/ATAG20/)（ATAG）2.0——针对用于生成 Web 内容的软件和服务的指南。

如果想在不直接钻研标准的情况下了解无障碍，我们推荐 [The A11Y Project](https://www.a11yproject.com/)，这是一个由社区推动、旨在让数字无障碍更容易的项目。

## 支持目标与测试

在标准之外，我们希望确保 Django 对于使用各种输入设备和辅助技术的人确实可用。这样做有个好处，就是能让 Django [对每个人都](https://en.wikipedia.org/wiki/Curb_cut_effect)更好用。有效做到这一点的最好办法，是在设计特性时就把无障碍因素考虑进去。如有疑问，请咨询依赖辅助技术的用户或无障碍专家。你可以通过 [Django 无障碍论坛话题](https://forum.djangoproject.com/c/internals/accessibility/26)或 [Django Discord 服务器](https://chat.djangoproject.com)上的 `#accessibility` 频道联系[无障碍团队](https://www.djangoproject.com/foundation/teams/#accessibility-team)。

### 测试基线

设计 UI 时就把无障碍放在心上，那么测试就只需要作为最后一道检查。对于更复杂的界面，请与其他贡献者商讨确定测试目标。联系[无障碍团队](https://www.djangoproject.com/foundation/teams/#accessibility-team)获取支持并协调测试。

请始终用以下方式测试用户界面的改动：

- 仅用键盘导航。常见问题包括：

  - 无法用 Tab 键或方向键到达某个交互元素。
  - 某个交互元素“困住”输入焦点，使人无法把焦点移走。
  - 某个交互元素获得输入焦点时没有给出可见的提示。
  - 焦点顺序与通过视觉传达的逻辑顺序不一致。
- [Accessibility Insights](https://accessibilityinsights.io/) 浏览器扩展的自动检查功能，或者带有 [Axe](https://github.com/dequelabs/axe-core) 检查器的等效工具。

如果 UI 改动可能影响这些交互方式，还要用以下方式测试：

- 仅用触摸导航。常见问题包括：

  - 触摸目标（交互元素）太小。
  - 基于悬停的交互无法转换为触摸操作，例如仅在悬停时显示的工具提示。
- 浏览器缩放至 400%。常见问题包括：

  - 缩放时内容被截断或消失。
  - 本身不需要二维布局的内容导致两个方向（垂直和水平）都要滚动。对于图片、地图、视频和数据表格这类需要两个维度才能使用的内容，二维滚动是可以接受的。
- 强制颜色模式（例如 Windows 对比度主题）。请注意，可以通过[截图测试](../writing-code/unit-tests/index.md#screenshot-tests)中的 `"high_contrast"` 模式来测试这一点。常见问题包括：

  - 过度依赖颜色来传达含义，而在强制颜色模式下这种含义会丢失。
  - 使用 `!important` 或内联样式可能破坏强制颜色模式。

### 推荐的辅助技术

如果 UI 改动可能影响辅助技术，以下是我们推荐用于测试的流行的免费选项。

对于 Windows：

- [NVDA](https://www.nvaccess.org/) - 推荐配合 Firefox ESR 使用
- [讲述人](https://support.microsoft.com/en-us/windows/complete-guide-to-narrator-e4397a0d-ef4f-b386-d8ae-c172f109bdb1) - 推荐配合 Microsoft Edge 使用
- Windows 放大镜
- Windows 语音识别
- [对比度主题](https://support.microsoft.com/en-us/windows/change-color-contrast-in-windows-fedc744c-90ac-69df-aed5-c8a90125e696)

对于 macOS：

- [VoiceOver](https://support.apple.com/en-gb/guide/voiceover-guide/welcome/web) - 推荐配合 Safari 使用
- macOS 缩放
- macOS 语音控制

对于 Linux：

- [Orca](https://help.gnome.org/users/orca/stable/) - 推荐配合 Firefox ESR 使用

对于移动电话或平板电脑：

- iOS 上的 VoiceOver，或 Android 上的 [TalkBack](https://support.google.com/accessibility/android/answer/6283677)

以下是流行的商业授权选项。如果你是这些产品的用户，或者能与持有许可证的用户合作，也请针对以下产品进行测试：

- Windows 上的 [JAWS](https://www.freedomscientific.com/products/software/jaws/)
- Windows 上的 [Dragon](https://www.nuance.com/en-gb/dragon.html)

## 已知问题以及如何帮忙

Django 有一些部分尚未达到我们的无障碍目标。我们在积极地修复问题，既包括日常维护的一部分，也包括更大的整体改造。要了解已知问题并参与进来，请见：

- [Django Discord 服务器](https://chat.djangoproject.com)上的 `#accessibility`。
- [Django 无障碍论坛话题](https://forum.djangoproject.com/c/internals/accessibility/26)。
- [工单跟踪器上的无障碍问题](https://code.djangoproject.com/query?status=!closed&keywords=~accessibility)。
- 我们的 [Django 无障碍改进](https://github.com/orgs/django/projects/7)项目看板。
- [无障碍团队](https://www.djangoproject.com/foundation/teams/#accessibility-team)。
