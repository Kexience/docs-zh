---
source_url: https://docs.pi.dev/latest/tui
source_hash: sha256:5fecd255d262bb2bb0746f0256c36aa6bdf686f8832bc2e7df180b78bb3f8181
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 终端 UI [#terminal-ui]

`@earendil-works/pi-tui` 提供 Pi 使用的终端组件系统。当内置对话框、通知、状态文本和小组件不足以实现所需交互时，扩展会使用它。

先从[扩展](extensions.md#interact-with-the-user)的 `ctx.ui` 方法开始。只有当 UI 需要自己的渲染、键盘或鼠标输入、焦点、布局或生命周期时，才构建自定义组件。

## 选择集成点 [#choose-an-integration-point]

| 需求 | 使用 |
|---|---|
| 选择、确认、输入或多行编辑器 | `ctx.ui.select()`、`confirm()`、`input()` 或 `editor()` |
| 非阻塞反馈 | `ctx.ui.notify()` 或 `setStatus()` |
| 编辑器附近的持久内容 | `ctx.ui.setWidget()` |
| 替换头部、页脚或编辑器 | 相应的 `ctx.ui` 组件工厂 |
| 临时交互界面或覆盖层 | `ctx.ui.custom()` |
| 为工具或会话条目自定义渲染 | 扩展渲染器 |

这些 API 会在需要时接收 Pi 当前的主题和快捷键。不要在扩展内再创建一个终端渲染器。

## 理解组件模型 [#understand-the-component-model]

组件按可用宽度渲染一组终端行。它可以选择处理键盘和鼠标输入，并且在其状态或依赖主题的内容变化时必须使缓存输出失效。

把 `render()` 返回的行视为只读，包括子类中 `super.render()` 的返回值。`Container`、`Box`、`Text` 和 `Markdown` 等内置组件在没有变化时返回同一个缓存数组，因此原地修改它会破坏后续帧。请先复制，例如 `const lines = [...super.render(width)]`；若代价高则缓存结果。输出变化时返回新数组：父级会复用未变化的数组而不再读取。

每个渲染行都必须适配给定宽度。测量可见终端列而非字符串长度，因为 ANSI 转义、宽字符、emoji 和组合字符都会改变显示宽度。

请使用 `visibleWidth()`、`truncateToWidth()`、`sliceByColumn()` 和 `wrapTextWithAnsi()`，而不要自行实现终端宽度处理。Pi 会在每行之后重置样式和超链接，因此要在每个渲染行上重新应用样式。

更改组件状态后，使受影响的组件失效并调用注入的 `tui.requestRender()`。TUI 会合并渲染请求并更新终端。

## 组合内置组件 [#compose-built-in-components]

该包包含用于常见布局和控件的组件：

- `Text`、`Markdown`、`Image` 和 `TruncatedText` 渲染内容。
- `Container`、`VStack`、`HStack`、`Box` 和 `Spacer` 组合布局。
- `Input` 和 `Editor` 接受文本。
- `SelectList` 和 `SettingsList` 实现可搜索的选择与设置流程。
- `ScrollView` 提供有边界的可滚动视口。
- `Loader` 和 `CancellableLoader` 报告正在进行的工作。
- `MouseRegion` 为另一个组件添加指针行为。

优先使用这些组件，而不是重建选择、滚动、文本编辑或宽度处理。扩展示例展示了如何把它们与 Pi 的边框和主题组合。

## 处理键盘输入与焦点 [#handle-keyboard-input-and-focus]

终端键盘输入请使用 `matchesKey()` 和 `Key`。解析器会考虑受支持的终端协议和按键修饰符。扩展组件应使用注入的 `KeybindingsManager` 处理可配置的应用操作。

显示文本光标的组件应实现 `Focusable`，并把 `CURSOR_MARKER` 紧放在其视觉光标之前。用 `renderFakeCursor()` 包裹光标单元，使 TUI 以反显方式绘制它，或在显示硬件光标时于 `CURSOR_MARKER` 之后隐藏它。TUI 使用该标记为输入法定位硬件光标。

包裹 `Input` 或 `Editor` 的容器必须把自身的 `focused` 状态传播给该子组件。没有传播时，中文、日文、韩文及其他 IME 候选窗口可能出现在错误的屏幕位置。

替换主编辑器时，请继承 Pi 的 `CustomEditor`。它会保留应用快捷键和智能体控制。

把你编辑器不拥有的按键转发给基类实现，并通过清空自定义编辑器工厂来恢复默认。

## 处理鼠标输入 [#handle-mouse-input]

全屏模式把规范化后的鼠标事件路由给组件。处理器可以把事件标记为已处理、捕获拖拽序列、请求焦点或请求渲染。

未处理的滚轮事件会滚动最近的 `ScrollView`。未处理的主键拖拽仍可用于转录选择。OSC 8 链接优先于其所在的可点击区域。

常规模式把鼠标输入留给终端，因为终端拥有回滚缓冲。即使全屏鼠标输入可用，也要为每种交互设计键盘路径。

## 使用自定义界面和覆盖层 [#use-custom-screens-and-overlays]

`ctx.ui.custom()` 临时把交互区域的控制权交给一个组件，并在该组件调用提供的完成回调时解析。

### 构建最小自定义界面 [#build-a-minimal-custom-screen]

这个完整的扩展示范了自定义组件的生命周期：在给定宽度内渲染、使用注入的快捷键、在状态变化后使缓存输出失效、请求渲染，并通过 `done()` 结束。

```typescript
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import { truncateToWidth } from "@earendil-works/pi-tui";

export default function (pi: ExtensionAPI) {
  pi.registerCommand("pick-target", {
    description: "Pick a deployment target",
    handler: async (_args, ctx) => {
      if (ctx.mode !== "tui") {
        ctx.ui.notify("pick-target requires interactive mode", "error");
        return;
      }

      const choices = ["development", "staging", "production"];
      const selected = await ctx.ui.custom<string | undefined>((tui, theme, keybindings, done) => {
        let selectedIndex = 0;
        let cachedWidth: number | undefined;
        let cachedLines: string[] | undefined;

        const invalidate = () => {
          cachedWidth = undefined;
          cachedLines = undefined;
        };

        return {
          render(width: number): string[] {
            if (cachedLines && cachedWidth === width) return cachedLines;

            cachedWidth = width;
            cachedLines = [
              theme.fg("accent", "Choose a deployment target"),
              ...choices.map((choice, index) => `${index === selectedIndex ? "> " : "  "}${choice}`),
              theme.fg("dim", "up/down move, enter selects, escape cancels"),
            ].map((line) => truncateToWidth(line, width));
            return cachedLines;
          },
          handleInput(data: string): void {
            if (keybindings.matches(data, "tui.select.up")) {
              selectedIndex = (selectedIndex - 1 + choices.length) % choices.length;
            } else if (keybindings.matches(data, "tui.select.down")) {
              selectedIndex = (selectedIndex + 1) % choices.length;
            } else if (keybindings.matches(data, "tui.select.confirm")) {
              done(choices[selectedIndex]);
              return;
            } else if (keybindings.matches(data, "tui.select.cancel")) {
              done(undefined);
              return;
            } else {
              return;
            }

            invalidate();
            tui.requestRender();
          },
          invalidate,
        };
      });

      if (selected) ctx.ui.notify(`Selected ${selected}`, "info");
    },
  });
}
```

该组件不显示文本光标，因此不需要 `Focusable`。包含 `Input` 或 `Editor` 的组件必须实现 `Focusable` 并把其 `focused` 值传播给该子组件。

自定义组件不会报告 Pi 正在等待用户，因为 `ctx.ui.custom()` 也承载加载器和其他非阻塞 UI。当组件等待回答时，传入 `blocked: { kind: "question", message: "Pick a color" }`，让支持[程序状态](terminal-setup.md#program-status)的终端把 Pi 显示为阻塞。`kind` 为 `"question"`、`"permission"` 或 `"auth"`。内联组件在其可见期间报告阻塞：替代它显示的新对话框或组件会报告自己的状态。覆盖层从其显示时起到调用 `done()` 前报告阻塞，包括被 `setHidden()` 隐藏或被其他覆盖层遮挡期间。当同时打开多个阻塞提示时，最近显示的提供 `kind` 和 `message`。

传入 `overlay: true` 可绘制在现有内容之上。覆盖层选项控制大小、锚点、偏移、边距和响应式可见性。覆盖层句柄可以更改焦点，或在交互仍活跃时用 `setHidden()` 临时隐藏和显示覆盖层。

有焦点的覆盖层在普通渲染之间保持输入所有权。若希望其他组件在覆盖层仍可见时接收输入，请通过句柄显式释放或重定向焦点。

把每个自定义组件实例视为属于一次交互。再次开始该交互时创建新实例。

用提供给组件工厂的完成回调结束交互。它会解析 `ctx.ui.custom()` 的 promise 并释放该组件。不要对由 `ctx.ui.custom()` 创建的覆盖层调用 `OverlayHandle.hide()`。

定位、堆叠、焦点、响应式可见性和动画行为的示例见 [`overlay-qa-tests.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/overlay-qa-tests.ts)。

## 正确应用主题 [#apply-themes-correctly]

使用传给扩展或组件回调的主题。主题辅助函数会为强调色、次要文本、成功、警告、错误、工具输出和 Markdown 等语义颜色生成带 ANSI 样式的字符串。

用 `theme.style()` 把前景色和背景色与文本属性组合：

```typescript
return new Text(
  theme.style("Done!", {
    fg: "success",
    bg: "toolSuccessBg",
    bold: true,
  }),
  0,
  0,
);
```

样式颜色可以是语义主题令牌或具体的 `Color`。前景令牌可作为 `fg` 传入，背景令牌可作为 `bg`；要在另一位置使用某令牌的颜色，请传入其具体颜色，例如 `{ fg: theme.colors.userMessageBg }`。通过 `theme.colors` 访问具体颜色，需要颜色运算时使用 `@earendil-works/pi-tui` 的 `mixColors()` 等工具。主题设为终端默认值的令牌会以终端自身的颜色渲染；`theme.colors` 报告终端为其公布的颜色，未公布时给出猜测值。用 `theme.appearance`（`"dark"` 或 `"light"`）决定例如是提亮还是压暗某颜色。Pi 会根据终端能力把结果转换为真彩色或 256 色输出。主题令牌每个主题只转换一次；尽量在渲染路径之外计算具体颜色。

现有的 `theme.fg()` 和 `theme.bg()` 辅助函数仍可用于应用单个语义颜色。

不要永久保存带主题颜色的字符串，除非 `invalidate()` 会重建它们。主题更改会清除渲染缓存，但无法移除嵌入应用状态中的旧 ANSI 颜色。

在渲染期间求值的主题回调无需特殊重建。无状态组件也可以在每次渲染时计算主题化输出。

使用[主题](themes.md)创建终端调色板。渲染应与当前应用主题一致的 Markdown 时，使用 Pi 的 `getMarkdownTheme()`。

## 保持渲染响应迅速 [#keep-rendering-responsive]

渲染运行在交互路径上。按宽度和内容缓存昂贵的布局与高亮工作，并在 `invalidate()` 中清除该缓存。

保持默认视图紧凑，通过展开或专门的界面显示细节。对于自定义工具渲染，要处理部分结果，并在可以安全更新时复用先前的组件。

诊断渲染问题时，用 `PI_TUI_WRITE_LOG` 捕获原始 ANSI 流。请测试窄宽度、宽字符、尺寸变化事件、主题变化、焦点切换，以及常规和全屏两种模式。

## 示例与源码 [#examples-and-source]

仓库中经过检查的扩展示例覆盖了主要模式：

- [`preset.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/preset.ts) 和 [`tools.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/tools.ts) 使用选择列表和设置列表。
- [`qna.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/qna.ts) 使用可取消的异步 UI。
- [`modal-editor.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/modal-editor.ts) 替换编辑器。
- [`custom-footer.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/custom-footer.ts) 替换页脚。
- [`widget-placement.ts`](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/examples/extensions/widget-placement.ts) 在编辑器周围放置持久内容。
- [`doom-overlay/`](https://github.com/earendil-works/pi/tree/main/packages/coding-agent/examples/extensions/doom-overlay/) 演示持续渲染的覆盖层。

公共导出定义在 [`packages/tui/src/index.ts`](https://github.com/earendil-works/pi/blob/main/packages/tui/src/index.ts)。扩展生命周期、状态、工具、事件和模式行为见[扩展](extensions.md)。
