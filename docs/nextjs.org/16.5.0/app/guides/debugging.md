---
source_url: https://nextjs.org/docs/app/guides/debugging
source_hash: sha256:2d6401cee6bc857b937850f34cd88c4721d43e3f684b58bcc88416b5b9fc23c0
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何在 Next.js 中使用调试工具

本文介绍如何借助 [VS Code 调试器](https://code.visualstudio.com/docs/editor/debugging)、[Chrome DevTools](https://developers.google.com/web/tools/chrome-devtools) 或 [Firefox DevTools](https://firefox-source-docs.mozilla.org/devtools-user/)，在完整支持 source map 的情况下调试 Next.js 的前端和后端代码。

任何能附加到 Node.js 的调试器都可以用来调试 Next.js 应用。更多细节可参阅 Node.js 的[调试指南](https://nodejs.org/learn/getting-started/debugging/)。

## 使用 VS Code 调试

在项目根目录创建名为 `.vscode/launch.json` 的文件，内容如下：

```json title="launch.json"
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Next.js: debug server-side",
      "type": "node-terminal",
      "request": "launch",
      "command": "npm run dev -- --inspect"
    },
    {
      "name": "Next.js: debug client-side",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:3000"
    },
    {
      "name": "Next.js: debug client-side (Firefox)",
      "type": "firefox",
      "request": "launch",
      "url": "http://localhost:3000",
      "reAttach": true,
      "pathMappings": [
        {
          "url": "webpack://_N_E",
          "path": "${workspaceFolder}"
        }
      ]
    },
    {
      "name": "Next.js: debug full stack",
      "type": "node",
      "request": "launch",
      "program": "${workspaceFolder}/node_modules/next/dist/bin/next",
      "runtimeArgs": ["--inspect"],
      "skipFiles": ["<node_internals>/**"],
      "serverReadyAction": {
        "action": "debugWithEdge",
        "killOnServerStop": true,
        "pattern": "- Local:.+(https?://.+)",
        "uriFormat": "%s",
        "webRoot": "${workspaceFolder}"
      }
    }
  ]
}
```

> **注意：**
>
> 要在 VS Code 中调试 Firefox，需要安装 [Firefox Debugger 扩展](https://marketplace.visualstudio.com/items?itemName=firefox-devtools.vscode-firefox-debug)。

如果使用 Yarn，可以把 `npm run dev` 换成 `yarn dev`；如果使用 pnpm，则换成 `pnpm dev`。

在“Next.js: debug full stack”配置中，`serverReadyAction.action` 指定服务器就绪时打开哪个浏览器。`debugWithEdge` 表示启动 Edge 浏览器。如果你使用 Chrome，请把该值改为 `debugWithChrome`。

如果你[修改了应用启动的端口号](https://nextjs.org/docs/pages/api-reference/cli/next#next-dev-options)，请把 `http://localhost:3000` 中的 `3000` 替换为你实际使用的端口。

如果你在非根目录下运行 Next.js（例如使用 Turborepo），则需要在服务端调试任务和全栈调试任务中添加 `cwd`。例如 `"cwd": "${workspaceFolder}/apps/web"`。

现在打开调试面板（Windows/Linux 上为 `Ctrl+Shift+D`，macOS 上为 `⇧+⌘+D`），选择一个启动配置，然后按 `F5`，或从命令面板中选择 **Debug: Start Debugging** 来开始调试会话。

## 在 Jetbrains WebStorm 中使用调试器

点击列出运行配置的下拉菜单，然后点击 `Edit Configurations...`。创建一个 `JavaScript Debug` 调试配置，URL 填 `http://localhost:3000`。按你的偏好调整（例如调试用的浏览器、保存为项目文件），然后点击 `OK`。运行这个调试配置，所选浏览器应会自动打开。此时你应该有两个处于调试模式的应用：Next.js 的 Node 应用，以及客户端/浏览器应用。

## 使用浏览器 DevTools 调试

### 客户端代码

像往常一样运行 `next dev`、`npm run dev` 或 `yarn dev` 启动开发服务器。服务器启动后，在你偏好的浏览器中打开 `http://localhost:3000`（或你的备用 URL）。

对于 Chrome：

- 打开 Chrome 开发者工具（Windows/Linux 上为 `Ctrl+Shift+J`，macOS 上为 `⌥+⌘+I`）
- 切换到 **Sources** 标签页

对于 Firefox：

- 打开 Firefox 开发者工具（Windows/Linux 上为 `Ctrl+Shift+I`，macOS 上为 `⌥+⌘+I`）
- 切换到 **Debugger** 标签页

在任一浏览器中，只要客户端代码执行到 [`debugger`](https://developer.mozilla.org/docs/Web/JavaScript/Reference/Statements/debugger) 语句，代码执行就会暂停，该文件也会出现在调试区域中。你也可以搜索文件来手动设置断点：

- 在 Chrome 中：Windows/Linux 上按 `Ctrl+P`，macOS 上按 `⌘+P`
- 在 Firefox 中：Windows/Linux 上按 `Ctrl+P`，macOS 上按 `⌘+P`，或使用左侧面板的文件树

注意，搜索时源文件的路径会以 `webpack://_N_E/./` 开头。

### React 开发者工具

如需针对 React 的调试，请安装 [React Developer Tools](https://react.dev/learn/react-developer-tools) 浏览器扩展。这个必备工具可以帮助你：

- 检查 React 组件
- 编辑 props 和 state
- 定位性能问题

### 服务端代码

要用浏览器 DevTools 调试服务端的 Next.js 代码，需要传入 `--inspect` 标志：

**pnpm**

```bash
pnpm dev --inspect
```

**npm**

```bash
npm run dev -- --inspect
```

**yarn**

```bash
yarn dev --inspect
```

**bun**

```bash
bun run dev --inspect
```

`--inspect` 的值会传给底层的 Node.js 进程。高级用例请查看 [`--inspect` 文档](https://nodejs.org/api/cli.html#--inspecthostport)。

> **Good to know:**
>
> 使用 `--inspect=0.0.0.0` 可以允许 localhost 之外的远程调试访问，例如在 Docker 容器中运行应用时。

用 `--inspect` 标志启动 Next.js 服务器后，输出大致如下：

```bash title="Terminal"
Debugger listening on ws://127.0.0.1:9229/0cf90313-350d-4466-a748-cd60f4e47c95
For help, see: https://nodejs.org/learn/getting-started/debugging
ready - started server on 0.0.0.0:3000, url: http://localhost:3000
```

对于 Chrome：

1. 打开新标签页并访问 `chrome://inspect`
2. 在 **Remote Target** 区域找到你的 Next.js 应用
3. 点击 **inspect** 打开一个独立的 DevTools 窗口
4. 切换到 **Sources** 标签页

对于 Firefox：

1. 打开新标签页并访问 `about:debugging`
2. 点击左侧边栏中的 **This Firefox**
3. 在 **Remote Targets** 下找到你的 Next.js 应用
4. 点击 **Inspect** 打开调试器
5. 切换到 **Debugger** 标签页

调试服务端代码与调试客户端代码的方式类似。搜索文件时（`Ctrl+P`/`⌘+P`），源文件的路径会以 `webpack://{application-name}/./` 开头（其中 `{application-name}` 会被替换为你 `package.json` 文件中的应用名称）。

如需使用 `--inspect-brk` 或 `--inspect-wait`，必须改为指定 `NODE_OPTIONS`，例如 `NODE_OPTIONS=--inspect-brk next dev`。

### 使用浏览器 DevTools 检查服务器错误

遇到错误时，检查源代码有助于追溯错误的根本原因。

Next.js 会在错误覆盖层上 Next.js 版本指示器下方显示一个 Node.js 图标。点击该图标，DevTools 的 URL 就会被复制到剪贴板。你可以在新的浏览器标签页中打开该 URL，以检查 Next.js 服务器进程。

### 在 Windows 上调试

请确保机器上的 Windows Defender 已禁用。这个外部服务会检查*每一次文件读取*，据反馈这会显著增加 `next dev` 的 Fast Refresh 时间。这是一个已知问题，与 Next.js 无关，但确实会影响 Next.js 开发。

## 更多信息

想进一步了解如何使用 JavaScript 调试器，请参阅以下文档：

- [VS Code 中的 Node.js 调试：断点](https://code.visualstudio.com/docs/nodejs/nodejs-debugging#_breakpoints)
- [Chrome DevTools：调试 JavaScript](https://developers.google.com/web/tools/chrome-devtools/javascript)
- [Firefox DevTools：调试器](https://firefox-source-docs.mozilla.org/devtools-user/debugger/)
