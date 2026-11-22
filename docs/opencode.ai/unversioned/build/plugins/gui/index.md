---
source_url: https://opencode.ai/docs/build/plugins/gui/
source_hash: sha256:256a93d2ba6e8bd0dd679dce0c082da7c8b242f44ecc2efe9a6472367717c7d4
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# GUI

GUI 插件通过 GUI 插件 SDK `@opencode/plugin/gui` 为 OpenCode Desktop 添加面板、命令、设置页面和原生集成。它是[插件包](../index.md)的 `./gui-experimental` 部分，可单独存在，也可与[服务器部分](../server/index.md)和 [TUI 部分](../cli/index.md)并列。

<Callout type="note">
  GUI 插件 API 是实验性的，可能会在版本之间发生变化。`-experimental` 导出名已在你的包中说明了这一点。
</Callout>

`./gui-experimental` 文件默认导出 `Plugin.define`，与服务器部分和 TUI 部分一样：

```tsx title="src/gui.tsx"
import { Command, Plugin } from "@opencode/plugin/gui"
import { Acme } from "./rpc"

export default Plugin.define({
  i18n: { en: { "command.open": "Open Acme" } },
  setup(ctx) {
    ctx.add(Command, () => ({
      id: "open",
      title: ctx.t("command.open"),
      run: () => void ctx.client.rpc(Acme).open({}),
    }))
  },
  main(ctx) {
    ctx.log.write("info", "acme started")
  },
})
```

GUI 插件可在两个进程中运行：

- **`setup`** 在每个桌面应用窗口中运行。它提供面板、命令、设置页面、插槽、服务器源、链接处理器和样式。参见[窗口](../../../README.md#the-window)。
- **`main`** 仅运行一次，位于 Electron 主进程。它提供带类型的 `Ipc` 契约、原生菜单项、`WebContentsView` 嵌入，以及 Node 和 Electron 集成。参见[主进程](../../../README.md#the-main-process)。

## 包

一个插件包可以从同一个 npm 包中发布服务器、TUI 和 GUI 代码。在 `./tui` 旁边添加一个 `./gui-experimental` 导出，OpenCode Desktop 就会在其自己的后台服务器上为每个插件加载它。

```json title="package.json"
{
  "name": "opencode-acme-plugin",
  "type": "module",
  "exports": {
    ".": "./src/index.ts",
    "./tui": "./src/tui.tsx",
    "./gui-experimental": "./dist/gui-experimental.cjs"
  },
  "dependencies": {
    "@opencode/plugin": "latest"
  },
  "devDependencies": {
    "solid-js": "^1.9.0",
    "vite": "^7.0.0",
    "vite-plugin-solid": "^2.11.0"
  }
}
```

用户像安装任何其他插件一样安装它；没有单独的 GUI 安装步骤。

```jsonc title="opencode.jsonc"
{
  "plugins": ["opencode-acme-plugin"],
}
```

GUI 不声明 id：它采用插件的 id、服务器部分的 `id`，或者对于没有服务器部分的包，采用包名（没有 `name` 的本地目录使用目录名）。可通过 `ctx.id` 读取。

### 一个文件，两个进程

每个进程都会执行整个 `./gui-experimental` 文件并读取其默认导出。窗口运行 `setup`，桌面应用的主进程运行 `main`。

```tsx title="src/gui.tsx"
import { shell } from "electron"
import { Plugin } from "@opencode/plugin/gui"

export default Plugin.define({
  setup(ctx) {
    // Window code: Solid components, ctx.layout, ctx.add(Command, …).
  },
  main(ctx) {
    // Main code: electron, Node built-ins, ctx.windows.
    ctx.windows.on("open", () => shell.beep())
  },
})
```

由于两个进程都会执行同一个文件，因此每个进程都会为另一个进程的模块提供惰性占位符：

- **在窗口中，** `electron` 和 Node 内置模块是惰性占位符。
- **在主进程中，** Solid 和仅限窗口的模块是惰性占位符。

占位符会接受模块作用域内的任意属性读取、调用或构造，例如 Solid 的提升模板或打包器提升的 `require` 调用。请将各进程的代码放在各自的 setup 内：在错误进程中运行的代码得到的是占位符，而不是可用的值。

`Plugin.define` 和契约辅助函数在两个进程中来自同一个 SDK。在主进程中，`@opencode/plugin/gui` 解析为主 SDK，它导出相同的 `Plugin`、`Store`、`Ipc`、`Contract` 和 `Registry`。一个定义即可服务两个进程。其仅限窗口的导出（例如 `Command`、`bindPlugin` 和 `createKeyed`）在主进程中为 `undefined`，因此只能在 `setup` 内使用它们。

## 构建 bundle

`./gui-experimental` 必须是一个预构建的 CommonJS 文件。使用来自 `@opencode/plugin/gui/vite` 的 Vite 预设构建它：

```ts title="vite.config.ts"
import { defineConfig } from "vite"
import { gui } from "@opencode/plugin/gui/vite"

export default defineConfig({ plugins: [gui()] })
```

```bash
vite build
```

该预设会执行以下操作：

- 使用 `vite-plugin-solid` 编译 Solid JSX。
- 输出一个 CommonJS 文件并内联所有动态 `import()`，因为应用无法加载第二个 chunk。
- 将应用的[共享模块](../../../README.md#shared-modules)、Electron 和 Node 内置模块保留为外部依赖，并打包其他所有依赖。
- 遇到其他任何 `effect/*`、`solid-js/*` 或 `@opencode/*` 模块时构建失败。应用不提供该模块，而打包后的副本无法共享应用的实例。

```text
effect/Schema is not a module the OpenCode app provides to plugin GUIs: effect, @opencode/plugin/gui, …
```

请改为从共享入口导入，例如 `import { Schema } from "effect"`。

### 预设选项

向 `gui()` 传递选项以更改入口或输出文件。

```ts title="vite.config.ts"
export default defineConfig({ plugins: [gui({ entry: "src/desktop.tsx", outFile: "dist/desktop.cjs" })] })
```

- `entry` 是默认导出 `Plugin.define` 的文件。默认为 `src/gui.tsx`。
- `outFile` 是 `./gui-experimental` 导出指向的 bundle。默认为 `dist/gui-experimental.cjs`。

#### 参考

```ts
function gui(options?: GuiOptions): Plugin[]

interface GuiOptions {
  entry?: string
  outFile?: string
}
```

### 依赖

将构建工具添加为 devDependencies。应用在运行时提供 `@opencode/plugin/gui`，因此 bundle 只需从 `@opencode/plugin` 依赖中获取其类型。

```bash
bun add -d vite vite-plugin-solid solid-js
```

对于 `main` 中的 Electron 和 Node 类型，还需添加 `electron` 和 `@types/node`：

```bash
bun add -d electron @types/node
```

### 共享模块

每个进程都会向 bundle 提供这些模块。如果 require 的模块两个进程都不提供，则插件的 GUI 会加载失败。

```ts
import { Schema } from "effect" // Both processes
import { createSignal } from "solid-js" // Windows; an inert placeholder in the main process
import { readFile } from "node:fs/promises" // The main process; an inert placeholder in windows
```

- **两个进程：** `effect`、`@opencode/plugin/gui`、`@opencode/plugin/gui/main`、`@opencode/plugin/rpc`、`@opencode/schema/rpc`、`@opencode/client` 和 `@opencode/client/effect`。
- **仅窗口：** `solid-js`、`solid-js/web`、`solid-js/store`、`@opencode/client/solid` 和 `@opencode/plugin/gui/{file,review,browser}`。主进程会得到惰性占位符。
- **仅主进程：** `electron` 和 Node 内置模块，例如 `node:fs`。窗口会得到惰性占位符。

## GUI 条目加载位置

OpenCode Desktop 从其自己的后台服务器加载 GUI 条目，该服务器已加载你配置中的插件，因此它们绝不会新增代码来源。在全局 `opencode.json(c)` 中配置插件，以使其 GUI 在每个窗口中可用。

<Callout type="note">
  TUI 从 `cli.json` 读取其插件，但桌面应用只读取 `opencode.json(c)`。一个仅发布 TUI 部分且用户在 `cli.json` 中列出的包，在添加 `./gui-experimental` 后，也必须列在 `opencode.json(c)` 中。
</Callout>

桌面应用的主进程会列出插件，并使用只有它持有的凭据从其自己的服务器读取它们的 bundle，然后将同一组内容发送给窗口。窗口无法提供主进程代码。

服务器部分加载失败的插件没有 GUI。

## 重新加载与更新

从本地目录加载插件，并在每次更改时重新构建：

```bash
vite build --watch
```

- 如果本地目录的 `package.json` 中包含 `name` 和 `exports`，则通过它们解析 `./gui-experimental`。如果没有，则加载根目录下的 `gui-experimental.cjs`（或 `.js`）。入口必须是 `.cjs` 或 `.js`；其他文件会被忽略。
- 每次重新构建都会在每个窗口和主进程中重新加载插件的 GUI。服务器入口不会重启。
- 已安装包的 GUI 仅随其版本变化。
- 在 `opencode.json(c)` 中更改插件的 `options` 会重新加载插件。
- `opencode plugin update` 会在更新完成后替换包的 GUI。
- [**Settings > Extensions > Plugins**](../../../plugins/index.md#desktop) 会列出该插件，并提供一个可关闭其 GUI 的开关。要移除它，请从 `opencode.json(c)` 中移除，或运行 `opencode plugin remove <package>`。

<Callout type="note">
  应用自带的插件保留了它们的 id。如果你的插件 id 是其中之一、通过 `.` 嵌套在某个 id 下、有某个 id 嵌套在它下面，或位于 `opencode` 命名空间中，则其 GUI 不会加载，且 **Settings > Extensions > Plugins** 会将其列为未加载。
</Callout>

## 定义 GUI 插件

`Plugin.define` 声明插件运行所在的系统、其存储的窗口状态、图标和文案。宿主会在任一 setup 运行之前读取这些声明。

```ts title="src/gui/definition.ts"
import { Schema } from "effect"
import { Plugin, Store } from "@opencode/plugin/gui"

export const definition = Plugin.define({
  os: ["macos", "linux"],
  stores: {
    prefs: Store.global(Schema.Struct({ enabled: Schema.Boolean }), { enabled: true }),
  },
  i18n: {
    en: { title: "Acme", "command.open": "Open Acme" },
    de: { title: "Acme", "command.open": "Acme öffnen" },
  },
})
```

- 宿主会为插件提供其 id，即 `ctx.id`：服务器部分的 `id`，或者对于没有服务器部分的包，为包名（对于没有 `name` 的本地目录，为目录名）。它会为插件创建的每个 id 添加前缀：命令（`<id>.<command>`）、面板键（`<id>:<tab>`）、存储键（`plugin.<id>.<key>`），以及它提供的[契约和 Ipc](../../../README.md#contracts-and-tokens) 的 id。
- `os` 将插件限制在某些操作系统上。省略它则可在所有操作系统上运行。如果插件的 `os` 未包含当前系统，则该插件不会运行，且 **Settings > Extensions > Plugins** 会保留其行并显示“Not available on this system.”。
- `stores` 声明窗口的[存储状态](../../../README.md#stored-state)。可通过 `ctx.stores.<key>` 读取。
- `icons` 声明插件[自己的图标](../../../README.md#icons)，每个图标都是一个 SVG 文件的文本。可通过 `ctx.icons.<name>` 读取图标名称。
- `i18n` 按区域设置保存文案。每个区域设置都需内联编写；英语会填充某个区域设置缺少的每个键。可通过 `ctx.t(key, params)` 和 `ctx.plural(key, count)` 读取。在窗口中，`ctx.t` 还会读取应用的共享键，例如 `common.*`。在 `main` 中，缺少的键会返回该键本身。
- 定义 `setup`、`main` 或两者。两者都没有的 GUI 会加载失败。
- 如果没有 setup，`Plugin.define` 会将声明作为 `Plugin.Declarations` 返回，因此其他文件中的 setup 可以基于它们进行类型标注。`Plugin.Definition` 是完整定义的类型。
- 插件不声明它提供或使用的契约。它在运行时提供并读取这些契约；参见[契约和令牌](../../../README.md#contracts-and-tokens)。

#### 参考

```ts
interface Declarations {
  os?: ("macos" | "windows" | "linux")[]
  stores?: Record<string, StoreDeclaration>
  icons?: Record<string, string>
  i18n?: { en: Messages; [locale: string]: Messages }
}

interface Definition extends Declarations {
  setup?(ctx: SetupContext<this>): Cleanup | void
  main?(ctx: MainContext): Cleanup | void | Promise<Cleanup | void>
}

type Messages = Record<string, string>

type Cleanup = () => void | Promise<void>
```
### 拆分到多个文件

小型 GUI 插件放在 `src/gui.tsx` 中就足够了。对于更大的插件，在 `definition.ts` 中声明插件，把共享令牌放在
`contract.ts` 中，将每个 setup 写在各自文件中，然后在 `src/gui.tsx` 中组合它们。

```text
src/
├── index.ts            Server part: Plugin.define from @opencode/plugin
├── rpc.ts              RPC contract between the server part and its clients
├── gui.tsx             ./gui-experimental entry: export default Plugin.define({ ...definition, setup, main })
└── gui/
    ├── definition.ts   Plugin.define: os, stores, icons, i18n
    ├── contract.ts     Tokens other code may import: Ipc, Contract, Registry
    ├── window.tsx      Window setup: Plugin.Setup<typeof definition>
    ├── main.ts         Main setup: Plugin.MainSetup (desktop only)
    ├── page.tsx        Components that panels and pages render
    ├── icons/logo.svg  The plugin's own icons
    └── i18n/en.ts      English copy
```

当窗口启动时，整个 `./gui-experimental` 文件都会执行，因此请保持模块作用域和 `setup` 轻量。在那里注册
贡献项，并把开销大的工作放到组件、`createKeyed` 或 `createLatest` 中执行。

对于更大的插件，先声明插件，根据声明为每个 setup 标注类型，然后用这些声明定义插件。

```ts title="src/gui/definition.ts"
import { Schema } from "effect"
import { Plugin, Store } from "@opencode/plugin/gui"

export const definition = Plugin.define({
  stores: { notes: Store.global(Schema.Struct({ count: Schema.Number }), { count: 0 }) },
})
```

```tsx title="src/gui/window.tsx"
import type { Plugin } from "@opencode/plugin/gui"
import { Notes } from "./contract"
import type { definition } from "./definition"

export const setup: Plugin.Setup<typeof definition> = (ctx) => {
  ctx.provide(Notes, { count: () => ctx.stores.notes.value.count })
}
```

```ts title="src/gui/main.ts"
import type { Plugin } from "@opencode/plugin/gui"

export const main: Plugin.MainSetup = (ctx) => {
  ctx.log.write("info", "acme started")
}
```

```tsx title="src/gui.tsx"
import { Plugin } from "@opencode/plugin/gui"
import { definition } from "./gui/definition"
import { main } from "./gui/main"
import { setup } from "./gui/window"

export default Plugin.define({ ...definition, setup, main })
```

- `Plugin.Setup<typeof definition>` 是窗口 setup 的类型。它会根据已声明的 stores 为 `ctx.stores` 提供类型，并根据已声明的 icons 为
  `ctx.icons` 提供类型。
- `Plugin.MainSetup` 是 main setup 的类型，`Plugin.Cleanup` 是任一 setup 可能返回的清理函数的类型。
- 从 `@opencode/plugin/gui` 导入注册表、令牌以及诸如 `Command`、`SettingsPage`、`Panel`、`Slot`、`Contract`、`Ipc`、
  `Registry`、`Store`、`createKeyed`、`usePlugin` 和 `bindPlugin` 等辅助项。
- 从 `@opencode/plugin/gui/main` 导入仅限 main 的注册表，例如 `MenubarItem`。

## 共享上下文

两种 setup 都会收到插件的选项、OpenCode 服务端的客户端以及应用元数据，与服务端部分和 TUI
部分类似。

### 选项

`ctx.options` 保存插件 `opencode.json(c)` 条目中的 `options`：与服务端部分获得的值相同。

```jsonc title="opencode.jsonc"
{
  "plugins": [{ "package": "opencode-acme-plugin", "options": { "team": "core" } }],
}
```

```ts
setup(ctx) {
  const team = ctx.options.team
}
```

- 更改选项会重新加载插件。

### 服务端客户端

`ctx.client` 是运行插件的服务端的 OpenCode 客户端，即桌面应用自己的服务端。用它通过 [RPC](../rpc/index.md) 调用
你的服务端部分。

```ts
import { Command } from "@opencode/plugin/gui"
import { Acme } from "./rpc"

ctx.add(Command, () => ({
  id: "search",
  title: ctx.t("command.search"),
  run: async () => {
    const result = await ctx.client.rpc(Acme).search({ query: "todo" })
    console.log(result)
  },
}))
```

- 在调用处读取 `ctx.client`。该服务端重启后它会变化。
- 服务端不可达时，每次调用都会被拒绝。

### 应用元数据

`ctx.app` 描述正在运行的应用。

```ts
if (!ctx.app.packaged) console.log(`Acme on ${ctx.app.name} ${ctx.app.version} (${ctx.app.channel})`)
```

- `name` 为 `"opencode"`，与服务端插件的 `ctx.app.name` 相同。
- `platform` 在 Electron 应用和 `main` 中为 `"desktop"`，在浏览器标签页中为 `"web"`。
- 桌面应用以打包方式运行时，`packaged` 为 `true`。在 web 上它始终为 `false`。
- 服务端插件会获得 `name`、`version` 和 `channel`；TUI 插件会获得 `version` 和 `channel`。

#### 参考

```ts
interface App {
  name: string
  version: string
  channel: "local" | "dev" | "beta" | "prod"
  platform: "web" | "desktop"
  packaged: boolean
}
```

## 契约与令牌

令牌让 GUI 插件能够跨进程通信，也能彼此通信，而无需导入彼此的运行时代码。把每个
令牌都放在 `contract.ts` 中。令牌只保存其种类和 id，以及 `Ipc` 的 schema，因此其他插件可以导入它
而无需引入你的运行时代码。

- `ctx.provide(token, impl)` 提供你自己的某个令牌：窗口 setup 中的 `Contract`，或
  `main` 中的 `Ipc`。
- `ctx.use(token)` 跟随另一个插件提供的契约或 `Ipc`。它返回一个
  [`Live`](../../../README.md#live-dependencies-and-failure-handling) 访问器。
- `ctx.main(ipc)` 返回一个客户端，用于访问你自己的 `main` 提供的 `Ipc`。

插件只能提供 id 等于自身 id 或以自身 id 开头的令牌，形式为 `<id>.<name>`。对于任何其他
id，`ctx.provide` 会抛出错误；对于你 id 之外的 `Ipc`，`ctx.main` 会抛出错误。本页示例使用插件 id `acme`，因此
它们的令牌 id 以 `acme.` 开头。

```ts
Contract.define<AcmeBadge, "acme.badge">("acme.badge") // Plugin acme can provide it.
Contract.define<AcmeBadge, "badge">("badge") // ctx.provide throws in plugin acme.
```

### 契约

当一个插件的窗口 setup 向其他插件的窗口 setup 暴露 API 或 Solid 组件时，使用 `Contract.define`。

```ts title="src/gui/contract.ts"
import type { JSX } from "solid-js"
import { Contract } from "@opencode/plugin/gui"

export interface AcmeBadge {
  Badge(props: { readonly label: string }): JSX.Element
  count(): number
}

export const AcmeBadge = Contract.define<AcmeBadge, "acme.badge">("acme.badge")
```

在窗口 setup 中通过 `ctx.provide` 提供它。当契约包含组件时，在 setup 期间用 `bindPlugin`
包装它。这样，组件内部的 `usePlugin()` 读取的是 provider 的上下文，而不是消费方的上下文。

```tsx title="src/gui.tsx"
import { bindPlugin, Plugin } from "@opencode/plugin/gui"
import { AcmeBadge } from "./gui/contract"

export default Plugin.define({
  i18n: { en: { title: "Acme" } },
  setup(ctx) {
    ctx.provide(AcmeBadge, {
      Badge: bindPlugin((props: { readonly label: string }) => (
        <span>
          {ctx.t("title")}: {props.label}
        </span>
      )),
      count: () => 42,
    })
  },
})
```

- 为你用 `bindPlugin` 包装的组件标注 props，例如 `bindPlugin((props: FileTreeProps) => ...)`。
  TypeScript 无法在 `ctx.provide` 内部推断它们。
- 数据方法（例如 `count`）不要包装。
- `ctx.provide` 返回一个函数，可提前撤回契约。宿主也会连同当前所有者一起撤回它，
  否则会在插件停止时撤回。

### 使用另一个插件的契约

从你的包中导出 `contract.ts`，例如导出为 `./contract`，以便其他插件可以导入其令牌。另一个
插件通过 `ctx.use(token)` 跟随该契约。访问器的值会随着 provider 启动、停止和
重启而变化，因此请在使用处读取它。

```tsx title="src/gui.tsx"
import { Plugin, Slot } from "@opencode/plugin/gui"
import { AcmeBadge } from "opencode-acme-plugin/contract"

export default Plugin.define({
  setup(ctx) {
    const badge = ctx.use(AcmeBadge)

    const count = () => {
      const live = badge()

      return live.status === "active" ? live.value.count() : 0
    }

    ctx.add(Slot, { at: "window.bottom", render: () => <span>{count()}</span> })
  },
})
```

- 对于同一个令牌，每次调用 `ctx.use` 都会返回同一个访问器。
- provider 关闭时，消费方仍可继续工作。参见
  [Live dependencies and failure handling](../../../README.md#live-dependencies-and-failure-handling)。

### main 与窗口之间的 IPC

使用 `Ipc.define` 和 Effect `Schema` 编解码器定义 `main` 与 `setup` 之间的类型化桥接。`main` 通过
`ctx.provide` 实现它，窗口通过 `ctx.main` 调用它。

```ts title="src/gui/contract.ts"
import { Schema } from "effect"
import { Ipc } from "@opencode/plugin/gui"

export const KeepAwake = Ipc.define({
  id: "acme.awake",
  methods: {
    screenActive: { output: Schema.Boolean },
    setScreenActive: { input: Schema.Boolean },
  },
})
```

```ts
const awake = ctx.main(KeepAwake)

await awake.setScreenActive(true)
```

- 其他插件像跟随契约一样，通过 `ctx.use(KeepAwake)` 跟随你的 `Ipc`。
- 有关状态、事件和 provider 的信息，参见 [Define and provide an Ipc](../../../README.md#define-and-provide-an-ipc)。

### 你的插件拥有的注册表

使用 `Registry.define` 定义你的插件拥有的列表。其他插件通过 `ctx.add` 贡献项，你的插件通过
`ctx.list` 读取它们。

```ts title="src/gui/contract.ts"
import { Registry } from "@opencode/plugin/gui"

export interface Exporter {
  readonly id: string
  readonly title: string
  run(text: string): void
}

export const Exporter = Registry.define<Exporter>("acme.exporter")
```

```tsx
// Another plugin contributes an item.
ctx.add(Exporter, () => ({ id: "gist", title: ctx.t("exporter.gist"), run: (text) => upload(text) }))

// The owner lists every contribution. Reactive: read it in render or in a memo.
const exporters = () => ctx.list(Exporter)
```

## 窗口

插件的 `setup` 会在每个桌面应用窗口中运行。在插件的 [`./gui-experimental` file](../../../README.md#define-the-gui-plugin) 中，将它传给
`@opencode/plugin/gui` 的 `Plugin.define`。`setup` 是同步的，并且可以返回一个
清理函数；参见 [Lifetimes and cleanup](../../../README.md#lifetimes-and-cleanup)。

```tsx title="src/gui.tsx"
import { Command, Plugin } from "@opencode/plugin/gui"

export default Plugin.define({
  i18n: { en: { open: "Open Acme" } },
  setup(ctx) {
    ctx.add(Command, () => ({
      id: "open",
      title: ctx.t("open"),
      run: () => ctx.system.openExternal("https://acme.example"),
    }))
  },
})
```

## 组件

在 Solid 组件内部，调用 `usePlugin<typeof definition>()` 可获得与 `setup` 收到的相同的上下文对象。根据
各自文件中的声明为它标注类型（[split across files](../../../README.md#split-across-files)），这样
组件和定义就不会相互导入。

```tsx title="src/gui/window.tsx"
import { Slot, usePlugin, type Plugin } from "@opencode/plugin/gui"
import type { definition } from "./definition"

function StatusLabel() {
  const ctx = usePlugin<typeof definition>()

  return <span>{ctx.t("title")}</span>
}

export const setup: Plugin.Setup<typeof definition> = (ctx) => {
  ctx.add(Slot, { at: "window.bottom", render: () => <StatusLabel /> })
}
```

在插件贡献项之外，`usePlugin` 会抛出错误。在另一个插件渲染的组件中，它返回那个插件的
上下文，因此请用 `bindPlugin` 包装你通过契约提供的组件；参见 [Contracts](../../../README.md#contracts)。

## 图标

SDK 的每个 `icon` 字段以及 `ctx.ui.Icon` 都接受一个 `IconName`：应用自带图标的名称，或
你的插件声明的图标名称。任何其他字符串都无法通过编译。

```ts
ctx.add(TitlebarItem, () => ({ id: "sync", label: ctx.t("sync"), icon: "server", run: () => sync() }))
```

### 声明你自己的图标

对于应用没有的图形素材，例如你的产品标识，将 SVG 文件保留在你的包中，并在
`icons` 中声明它。使用 `?raw` 导入该文件，`gui()` preset 会将其作为文本打包。

```ts title="src/gui/definition.ts"
import { Plugin } from "@opencode/plugin/gui"
import logo from "./icons/logo.svg?raw"

export const definition = Plugin.define({
  icons: { logo },
})
```

然后在任何需要 `IconName` 的地方传入 `ctx.icons` 中的图标名称。

```tsx title="src/gui/window.tsx"
import { ComposerPill, Slot, type Plugin } from "@opencode/plugin/gui"
import type { definition } from "./definition"

export const setup: Plugin.Setup<typeof definition> = (ctx) => {
  ctx.add(ComposerPill, {
    id: "sync",
    show: () => ({ label: ctx.t("synced"), icon: ctx.icons.logo, tone: "success" }),
  })

  ctx.add(Slot, { at: "window.bottom", render: () => <ctx.ui.Icon name={ctx.icons.logo} size="small" /> })
}
```

- 你声明的每个图标在 `ctx.icons` 中都有一个名称。未声明的名称无法通过编译。
- 宿主会在 `setup` 运行前注册你的图标，并在插件消失时撤回它们。
- 不是 SVG 文档的值会导致插件在启动时失败。
- 为了让 `?raw` 导入通过类型检查，请在 `tsconfig.json` 的 `types` 中添加 `"vite/client"`。
### 绘制图标

宿主绘制你的图标的方式与绘制自身图标相同：使用显示它的位置所规定的尺寸和颜色。

```xml title="src/gui/icons/logo.svg"
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" fill="none">
  <circle cx="8" cy="8" r="6.5" stroke="currentColor" />
  <path d="M5 8.5 7 10.5 11 6" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" />
</svg>
```

- `viewBox` 定义绘图范围；如果没有 `viewBox`，则由 `width` 和 `height` 定义。宿主会将其缩放到 14、16 或 20 像素，因此请按 16 像素网格绘制。
- 使用 `currentColor` 绘制。这样图标会采用所在位置的颜色，例如 pill 的 `tone` 或菜单行的弱化图标颜色。
- 绘图中的 `id` 属于整个窗口。请保持 id 唯一，或省略它们。

### 为图标添加动画

图标可以动起来，例如用来表示工作正在进行。请在文件中使用 SVG 动画元素，例如 `animate` 和 `animateTransform`。

```xml title="src/gui/icons/working.svg"
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" fill="none">
  <circle cx="8" cy="8" r="6.5" stroke="currentColor" />
  <circle cx="8" cy="8" r="2" fill="currentColor">
    <animate attributeName="r" values="2;4.5;2" dur="2.4s" repeatCount="indefinite" />
  </circle>
</svg>
```

- 每个显示该图标的位置都会同步运动。
- 当宿主重新渲染该位置时（例如 pill 的 `show` 再次运行时），动画会继续。
- 在用户启用“减少动态效果”设置时，宿主会将每个图标停留在第一帧。请将第一帧设为静止状态下的绘图。
- 没有任何位置显示的图标不会产生开销。

### 存储的图标名称

图标名称是一个字符串 `<plugin id>:<name>`，因此宿主会像存储自身图标名称一样存储它。[composer 便签或引用](../../../README.md#attach-to-the-composer) 会把它随草稿和已发送消息一起保存，[已关闭的标签页](../../../README.md#reopen-closed-tabs) 会把它随会话布局一起保存。

```ts
ctx.screen.current()?.composer.attach({
  type: "note",
  origin: ctx.id,
  commentID: crypto.randomUUID(),
  label: "button#submit",
  icon: ctx.icons.logo,
  subject: 'element <button id="submit">Save</button>',
  comment: "",
})
```

- 当你的插件未激活时，图标不绘制任何内容，但保留其尺寸。
- 在使用图标名称的位置从 `ctx.icons` 读取它。手写的名称会导致编译失败。

#### 参考

```ts
type IconName = AppIconName | PluginIconName

// One of the app's own icons, such as "folder", "github" or "terminal".
type AppIconName = string

// The name of an icon the plugin declared, from ctx.icons.
type PluginIconName = string

interface Declarations {
  icons?: Record<string, string>
}

interface SetupContext<D> extends Context {
  icons: Record<string, PluginIconName>
}
```

## 注册表

将注册表 token 和项传递给 `ctx.add`，即可向窗口外壳贡献内容。当项依赖响应式状态（例如语言）时，请以函数 `() => item | undefined` 的形式传递它。宿主会在其读取的内容发生变化时再次运行该函数。返回 `undefined` 可撤回该项，直到该函数再次返回一个项。

```ts
ctx.add(Command, () => ({ id: "open", title: ctx.t("command.open"), run: () => open() }))
```

- 在函数内部使用 `ctx.t` 读取标签。在固定项中只读取一次的标签会保留读取时所使用的语言。
- 当项包含字面量类型字段（例如 `hidden: true`、`section`、`icon` 或菜单名）时，请标注函数的返回类型：`(): Command => ({ ... })`。否则 TypeScript 会将该字段拓宽为 `string` 或 `boolean`，导致没有重载匹配。
- 当项永不变化时（例如[样式](../../../README.md#styles)），请传递固定项。
- 宿主会保持某些对象稳定：面板从 `list` 返回的标签页，以及带有 `render` 的项（例如面板和设置页面）。请通过 getter 读取它们的标签，例如 `get title() { return ctx.t("title") }`。
- `ctx.add` 返回一个函数，可用于提前撤回该项。

### 命令

`Command` 会向命令面板、**Settings > Shortcuts** 以及可选的 composer `/` 菜单添加一个操作。宿主会以 `<plugin id>.<command id>` 的形式发布该命令。

```ts
import { Command } from "@opencode/plugin/gui"

ctx.add(
  Command,
  (): Command => ({
    id: "toggle",
    title: ctx.t("command.toggle"),
    keywords: "notes scratch",
    group: ctx.t("command.category.view"),
    section: "terminal",
    bind: "ctrl+`",
    slash: { name: "notes", after: "open" },
    featured: true,
    enabled: !!ctx.sessions.current(),
    run: () => {
      const session = ctx.sessions.current()

      if (session) ctx.layout.toggle(`${ctx.id}:main`, session)
    },
  }),
)
```

- `title` 是命令面板标签，`description` 是其第二行，`group` 是其分类，均为翻译后的文本。
- `keywords` 保存命令面板会匹配的额外单词，以空格分隔。
- `section` 是 **Settings > Shortcuts** 中的分区。默认为 `general`。
- `bind` 是默认键位，例如 `mod+shift+t`。用户可以更改它。
- `slash` 还会在 `/` 菜单中提供该命令。使用 `arguments: true` 时，名称后的文本会传给 `run(input)`。
- `hidden` 会让命令不出现在命令面板中，但其键位仍然有效。
- `suggested` 会在命令启用时同时将其列在 **Suggested** 下。`featured` 会在命令面板无查询内容打开时列出该命令。
- `enabled: false` 会让命令从命令面板中移除，并关闭其键位。该字段是响应式的。
- `scope` 是一个 CSS 选择器，键盘焦点必须位于其中，绑定才会生效。使用 `editable` 时，文本字段获得焦点时绑定也会触发。
- 要从自己的代码中运行命令，请使用 `ctx.commands.run`；参见[运行命令](../../../README.md#run-commands)。

通过键位触发时，`run` 可以返回 `false` 来拒绝该按键。随后事件会继续传递到其目标，就像该命令没有键位一样。下面的命令会在用户在空提示词中按下 Enter 时继续会话，并把其他所有 Enter 留给提示词：

```ts
ctx.add(Command, () => ({
  id: "continue",
  title: ctx.t("command.continue"),
  bind: "enter",
  editable: true,
  hidden: true,
  run: () => {
    const composer = ctx.screen.current()?.composer
    const session = ctx.sessions.current()

    if (!composer?.focused() || composer.text().trim() || !session) return false
    void session.server.client.session.prompt({ sessionID: session.id, text: ctx.t("continue") })
  },
}))
```

- 同步返回 `false`；返回 promise 则会处理该按键。
- 从命令面板或斜杠命令返回 `false` 不会再执行其他操作。

#### 参考

```ts
interface Command {
  id: string
  title: string
  description?: string
  keywords?: string
  group?: string
  section?: "general" | "session" | "navigation" | "model" | "terminal" | "prompt"
  bind?: string
  slash?: { name: string; arguments?: true; after?: string }
  hidden?: true
  suggested?: boolean
  featured?: true
  enabled?: boolean
  scope?: string
  editable?: true
  run(input?: string): void | false | Promise<void>
}
```

### 面板

`Panel` 会向会话的侧边区域（`region: "side"`）贡献标签页。用户可以将标签页拖到时间线下方底部窗格中。

```tsx
import { Panel, type PanelTab } from "@opencode/plugin/gui"

const mainTab: PanelTab = {
  id: "main",
  get title() {
    return ctx.t("panel.title")
  },
  closable: "compact",
  fallback: true,
}

ctx.add(Panel, {
  id: "main",
  region: "side",
  mobile: {
    get title() {
      return ctx.t("panel.title")
    },
    order: 45,
    kind: "menu",
    icon: "file-tree",
  },
  list: (input) => (input.open.includes("main") ? [mainTab] : []),
  render: (props) => <NotesView session={props.session} screen={props.screen} tab={props.tab} />,
})
```

所有面板回调（`list`、`render`、`focus`、`enter`、`close`、`closed`、`restore`、`normalize`）都接收单个输入对象：

- 在使用 `props.session` 和 `props.tab` 的位置，将它们作为响应式 getter 读取。不要在 `render` 顶部解构它们：当用户从会话 A 切换到会话 B 时，面板保持挂载，`props.session` 会原地更新。
- `props.screen` 是拥有 `SessionScreen`（`file`、`comment`、`composer`）的常量。它的操作始终针对当前路由到的会话。
- 当标签页未变化时，从 `list` 返回同一个 `PanelTab` 对象，这样宿主不会重新挂载其触发器。通过 getter 读取其标签，使其无需新对象也能跟随语言变化。

面板的回调：

- `list` 返回要显示的标签页。`input.open` 保存此插件存储在会话中的标签页 id。它是响应式的。
- `render` 渲染一次标签页内容。
- 选中标签页时运行 `focus`。对于区域挂载时带有的选择，`restored` 为 `true`。
- 当用户通过开关在侧边区域打开该标签页且标签页已显示在屏幕上时，运行 `enter`。请将键盘焦点移动到标签页自己的目标，例如文本字段。当焦点仍在区域外时，宿主会聚焦该区域。
- 宿主移除标签页后运行 `close`。
- `closed` 和 `restore` 允许用户重新打开已关闭的标签页；参见[重新打开已关闭的标签页](../../../README.md#reopen-closed-tabs)。
- `normalize` 返回存储的标签页 id 的规范形式；该 id 可能有多种存储方式。

面板选项：

- `mobile` 为面板添加窄屏视图。使用 `cached: true` 时，当用户显示另一个视图，该视图保持挂载。默认情况下，每次显示时都会挂载该视图。
- `wide` 在侧边区域打开时请求更宽的会话最小宽度。
- `width` 为面板提供自己的侧边区域宽度；参见[面板宽度](../../../README.md#panel-width)。
- `transient` 面板的标签页不会被恢复。

#### 面板宽度

默认情况下，侧边区域中的每个标签页都共享对话区域的宽度。当你的面板需要比审查视图或浏览器更少或更多的空间时，请设置 `width`。传入 CSS 像素值，或传入 `"narrow"` 表示该区域的最小宽度。

```ts
ctx.add(Panel, {
  id: "quota",
  region: "side",
  width: "narrow",
  list: (input) => (input.open.includes("quota") ? [tab] : []),
  render: () => <Quota />,
})
```

- 当侧边窗格显示该面板的某个标签页时，该宽度生效。其他标签页保持对话区域的宽度。
- 当用户拖动该面板某个标签页上的分隔条时，宿主会在整个应用范围内为该面板保留该宽度，以替代 `width`。
- 宿主会让对话区域保持最小宽度，并让侧边区域至少为 `"narrow"`。
- `ctx.layout.side.width(panel)` 读取存储的宽度，`ctx.layout.side.resize(panel, width)` 存储一个宽度，效果与拖动相同。即使面板没有 `width`，存储的宽度也会生效。

标签页选项：

- `id` 是标签页 id；其宿主键为 `<plugin id>:<id>`。`title` 是其无障碍名称，`label` 渲染自定义触发器内容。
- `pinned` 标签页会列出但不会打开，排在最前，并且永远不会被关闭或拖动。
- `draggable` 允许用户重新排序标签页。默认值为 `true`。
- `closable` 设置关闭按钮的外观：`"compact"`、`"hover"`，或 `false` 表示不显示。
- `transient` 标记启动器标签页（例如 **Open file**），它会被下一次预览替换。
- 当存储的选择缺失时，`fallback` 会启用回退选择。
- 同一 `group` 中的标签页共享一个保持挂载的渲染。
- `missing` 会给标签页添加删除线，例如用于不再存在的文件。
- 当标签页内容尚不可知时，`hidden` 会让恢复的标签页保持列出且可选择，但不绘制。
- `file` 是标签页显示的工作区路径，会作为会话的打开文件之一列出。
- `tabbable` 会将标签页面板放入 Tab 键顺序中，适用于没有可聚焦元素的内容。

#### 参考

```ts
interface Panel {
  id: string
  region: "side"
  mobile?: MobileView
  wide?: boolean
  width?: number | "narrow"
  transient?: boolean
  list(input: { session: MountedSession; screen: SessionScreen; open: string[] }): PanelTab[]
  render(props: PanelProps): JSX.Element
  focus?(input: PanelProps & { restored: boolean }): void
  enter?(input: PanelProps): void
  close?(input: PanelProps): void
  closed?(input: PanelProps): ClosedPanelTab | false | undefined
  restore?(input: { session: MountedSession; screen: SessionScreen; id: string; data?: string }): void
  normalize?(input: { id: string; session: MountedSession; screen: SessionScreen }): string
}

interface PanelProps {
  tab: PanelTab
  session: MountedSession
  screen: SessionScreen
}

interface PanelTab {
  id: string
  title: string
  label?(state: { active: boolean; preview: boolean; session: MountedSession }): JSX.Element
  pinned?: boolean
  draggable?: boolean
  closable?: "compact" | "hover" | false
  transient?: boolean
  fallback?: boolean
  group?: string
  missing?: boolean
  hidden?: boolean
  file?: string
  tabbable?: boolean
}

interface MobileView {
  title: string
  order: number
  kind: "tab" | "menu" | "drawer"
  icon?: IconName
  cached?: boolean
}
```
### 重新打开已关闭的标签页

宿主会为用户关闭的每个侧边标签页保留一条记录。当焦点位于侧边区域时，⌘⇧T 会重新打开最新关闭的
那个标签页。侧边区域的 **New tab** 视图会在 **Recently closed** 下列出显示 `file` 的已关闭标签页。添加 `closed` 和
`restore`，以控制标签页在该处的显示方式以及它如何恢复。

```tsx
ctx.add(Panel, {
  id: "page",
  region: "side",
  list: (input) => input.open.map(pageTab),
  render: (props) => <PageView tab={props.tab} />,
  closed: (input) => {
    const url = pages.get(input.tab.id)

    return url ? { icon: "globe", detail: new URL(url).host, data: url } : false
  },
  restore: (input) => {
    if (input.data) openPage(input.session, input.data)
  },
})
```

- `closed` 会在用户关闭标签页时运行。此时捕获重新打开所需的内容：返回该行的显示方式，以及 `restore` 所需的
  `data`；当标签页无法恢复时返回 `false`。
- `title` 默认使用标签页的标题，`icon` 默认使用面板的移动端图标。带有 `file` 的标签页会显示其文件图标，
  并将其文件夹作为 `detail`。
- 宿主会存储这条记录，因此请让 `data` 保持精简，例如一个 URL。
- `restore` 接收已关闭标签页的 `id` 和 `closed` 返回的 `data`。如果没有 `restore`，宿主会再次打开
  同一个 key。
- 如果没有 `closed`，非 `transient` 的标签页会在其标题下列出，并在同一个 key 下重新打开。

#### 参考

```ts
interface ClosedPanelTab {
  title?: string
  icon?: IconName
  detail?: string
  data?: string
}
```

### 设置页面

`SettingsPage` 会向 **Settings** 贡献一个页面、向宿主页面贡献一个分区（`page: "general"` 或 `page: "servers"`），
或向宿主的 General 分区贡献若干行（`page: "general", section: "general"`）。

```tsx
import { SettingsPage } from "@opencode/plugin/gui"
import { AcmeSettings } from "./settings"

ctx.add(SettingsPage, {
  id: "acme",
  icon: "server",
  get title() {
    return ctx.t("title")
  },
  get entries() {
    return [{ id: "sync", title: ctx.t("settings.sync"), keywords: "sync remote" }]
  },
  render: (input) => <AcmeSettings highlight={input.target} />,
})
```

- `id` 是页面的设置标签页值（`/settings?tab=<id>`），也是 `ctx.layout.settings` 的参数。
- `page` 会向宿主页面添加一个分区，而不是添加一个页面。使用 `section: "general"` 时，它会向该页面的 General
  分区添加若干行。
- `title` 和 `icon` 是页面的导航标签和图标。
- `entries` 是搜索元数据，会在不挂载页面的情况下建立索引。当搜索命中某个条目时，`render` 会接收其
  id 作为 `target`。
- 设置页面带有 `render`，因此宿主会保持其稳定。请通过 getter 读取其标签和条目。

使用应用的设置组件渲染该页面，使其外观与应用自身的页面一致，并让搜索能够显示其各行：

```tsx
const ui = ctx.ui

const AcmeSettings = () => (
  <ui.SettingsLayout title={ctx.t("title")} description={ctx.t("description")}>
    <ui.SettingsSection title={ctx.t("settings.section")}>
      <ui.SettingsRow id="sync" title={ctx.t("settings.sync")} description={ctx.t("settings.sync.description")}>
        <ui.Switch label={ctx.t("settings.sync")} hideLabel checked={sync()} onChange={setSync} />
      </ui.SettingsRow>
    </ui.SettingsSection>
  </ui.SettingsLayout>
)
```

- 你自己的页面渲染 `SettingsLayout`，宿主页面上的分区（`page`）渲染 `SettingsSection`，而宿主分区中的行
  （`section`）渲染 `SettingsRow`。
- 行的 `id` 是用于显示该行的 `SettingEntry.id`：搜索会滚动到该行并高亮它。
- 它们的 props 见[设置组件](../../../README.md#settings-components)。

#### 参考

```ts
interface SettingsPage {
  id: string
  page?: "general" | "servers"
  section?: "general"
  title: string
  icon?: IconName
  entries?: SettingEntry[]
  render(input: { target?: string }): JSX.Element
}

interface SettingEntry {
  id: string
  title: string
  description?: string
  keywords?: string
}
```

### 插槽

`Slot` 会将 UI 渲染到四个窗口插槽之一。

```tsx
import { Slot } from "@opencode/plugin/gui"

ctx.add(Slot, {
  at: "session.header",
  order: 10,
  render: (input) => <UsageRing session={input.session} active={input.active} />,
})
```

- `window.bottom` 是窗口底部、toast 上方的全宽条带。
- `session.header` 是会话时间线的标题行。缓存的时间线在隐藏时仍保持挂载，此时 `active`
  为 `false`。
- `session.location.menu` 会将条目添加到项目菜单中，位于其位置详情之后。
- `session.panel.end` 在侧边区域标签栏的尾端放置操作。
- `order` 用于对一个插槽中的条目排序。

`session.location.menu` 会接收 `shown`，当项目菜单打开时其为 `true`。仅在它为 `true` 时订阅位置数据：

```tsx
ctx.add(Slot, {
  at: "session.location.menu",
  render: (input) => <BranchStatus session={input.session} screen={input.screen} shown={input.shown} />,
})
```

项目菜单是宿主菜单：使用 `ctx.ui.MenuItem`、`MenuSub`、`MenuGroup` 和 `MenuSeparator` 渲染其行，
这样它们就能像宿主自己的行一样支持键盘导航，并关闭菜单。见[菜单行](../../../README.md#menu-rows)。

```tsx
ctx.add(Slot, {
  at: "session.location.menu",
  render: (input) => <ctx.ui.MenuItem label={ctx.t("usage")} icon="status" onSelect={() => openUsage(input.session)} />,
})
```

#### 参考

```ts
type Slot = {
  [At in keyof SlotMap]: { at: At; order?: number; render(input: SlotMap[At]): JSX.Element }
}[keyof SlotMap]

interface SlotMap {
  "window.bottom": Record<string, never>
  "session.header": { screen: SessionScreen; session: MountedSession; active: boolean }
  "session.location.menu": { screen: SessionScreen; session: MountedSession; shown: boolean }
  "session.panel.end": { screen: SessionScreen; session: MountedSession }
}
```

### 菜单项

`MenuItem` 会向侧边面板的 **+** 菜单（`"session.panel"`）、**Add server** 菜单（`"server.add"`），
或设置中每个服务器的行菜单（`"server.row"`）添加一个条目。

```ts
import { MenuItem } from "@opencode/plugin/gui"

ctx.add(MenuItem, (): MenuItem => {
  const session = ctx.sessions.current()

  return {
    menu: "session.panel",
    id: "open",
    title: ctx.t("menu.open"),
    icon: "folder",
    keybind: `${ctx.id}.open`,
    opened: !!session && ctx.layout.state(`${ctx.id}:main`, session) !== "closed",
    run: () => {
      if (session) ctx.layout.open(`${ctx.id}:main`, session)
    },
  }
})
```

- `order` 会按升序对条目排序。默认值为 `0`。
- `server.row` 条目的 `run` 会接收该行的服务器 key。`when` 只在部分行上列出该条目，而 `enabled`
  则在其他行上将其显示为禁用状态。

`session.panel` 条目同时也是一个启动器。当用户在没有任何标签页的情况下打开侧边区域，或在没有任何条目为
`primary` 时点击 **+**，宿主会显示一个 **New tab** 视图，列出这些启动器。

- `icon` 是条目的图标，`keybind` 是一个已发布命令的 id，条目会显示该命令的快捷键。
- `description` 是启动器行中标题后的简短弱化详情，例如数量。
- `opened: true` 表示该条目打开的标签页已经打开。启动器列表会省略该条目，而 **+** 菜单
  仍会列出它。
- `primary: true` 会让 **+** 直接运行该条目，而不是显示启动器。`order` 中的第一个 primary 条目
  生效。在没有任何标签页的情况下打开侧边区域仍会显示 **New tab** 视图，其中列出非
  primary 且未打开的条目。
- `ctx.layout.side.menu()` 会列出每个插件的 `session.panel` 条目，可用于你自己的启动器；见
  [布局](../../../README.md#layout)。

#### 参考

```ts
type MenuItem = SessionPanelMenuItem | ServerAddMenuItem | ServerRowMenuItem

interface SessionPanelMenuItem {
  menu: "session.panel"
  id: string
  title: string
  order?: number
  icon?: IconName
  keybind?: string
  description?: string
  opened?: boolean
  primary?: true
  run(): void
}

interface ServerAddMenuItem {
  menu: "server.add"
  id: string
  title: string
  order?: number
  run(): void
}

interface ServerRowMenuItem {
  menu: "server.row"
  id: string
  title: string
  order?: number
  when?(server: string): boolean
  enabled?(server: string): boolean
  run(server: string): void
}
```

### 标题栏项

`TitlebarItem` 会在窗口标题栏或标签页页脚中渲染一个胶囊按钮。其标签会在悬停时显示。

```ts
import { TitlebarItem } from "@opencode/plugin/gui"

ctx.add(TitlebarItem, (): TitlebarItem | undefined =>
  syncing() ? { id: "sync", label: ctx.t("syncing"), icon: "server", busy: true, run: () => sync() } : undefined,
)
```

- `title` 是在其与 `label` 不同时使用的无障碍名称。
- `busy` 会显示加载指示器并禁用胶囊按钮。`pressed` 会将其显示为按下状态。
- `run` 会在点击时运行。对于仅用于展示的条目，可以省略它。

#### 参考

```ts
interface TitlebarItem {
  id: string
  label: string
  title?: string
  icon?: IconName
  busy?: boolean
  pressed?: boolean
  run?(): void
}
```

### 输入框胶囊

`ComposerPill` 会向会话输入框上方的一行添加一个胶囊，位于应用的后台工作和待办胶囊旁边。
将其用于属于用户当前工作会话的状态，例如该会话分支的拉取请求。胶囊
会浮动在时间线上方，因此胶囊的出现或消失永远不会改变输入框的大小。该行会遵循用户的
后台活动对齐方式，并且不会在子 agent 的会话中显示。

`show` 会为一个会话返回胶囊，或返回 `undefined` 以在该会话中不显示任何胶囊。宿主会为每个已挂载的
输入框运行它，并在其读取的内容发生变化时再次运行。此插件通过其服务器部分的 [RPC](../rpc/index.md)
列出每个会话目录中打开的拉取请求，并将它们显示为一个胶囊：

```tsx
import { createStore } from "solid-js/store"
import { ComposerPill, createKeyed } from "@opencode/plugin/gui"
import { GitHub, type Pull } from "./rpc"

const [pulls, setPulls] = createStore<Record<string, readonly Pull[]>>({})

createKeyed(
  () => ctx.sessions.current()?.directory,
  (directory) =>
    void ctx.client
      .rpc(GitHub)
      .pulls({ directory })
      .then((list) => setPulls(directory, list)),
)

ctx.add(ComposerPill, {
  id: "pulls",
  show: (input) => {
    const list = pulls[input.session.directory] ?? []

    if (list.length === 0) return undefined

    return {
      icon: "github",
      label: ctx.plural("pulls", list.length),
      tone: list.some((pull) => pull.checks === "failure") ? "danger" : undefined,
      title: ctx.t("pulls.title"),
      rows: list.map((pull) => ({
        id: String(pull.number),
        label: `#${pull.number} ${pull.title}`,
        icon: pull.checks === "failure" ? "circle-x" : "circle-check",
        tone: pull.checks === "failure" ? "danger" : "success",
        detail: pull.branch,
        run: () => ctx.system.openExternal(pull.url),
      })),
    }
  },
})
```

- `label` 是胶囊的文本，过长时会截断。`icon` 是可选的。
- `tone` 会为图标着色：`"success"`、`"warning"` 或 `"danger"`。
- 对于应用没有的字形，例如会变化的状态标记，请[声明你自己的图标](../../../README.md#icons)并传入
  `ctx.icons.<name>`。它会像任何图标一样接受 `tone`，并且在 `show` 再次运行期间，其动画会继续播放。
- `rows` 会让胶囊在标题 `title` 下打开一个菜单；如果没有 `title`，则在 `label` 下打开。每一行都有自己的 `icon`、
  `tone` 和弱化的 `detail`，并在被选中时运行 `run`；没有 `run` 的行仅用于展示。
- 如果没有 `rows`，胶囊会在点击时运行 `run`。
- 当 `title` 与 `label` 不同时，它也是胶囊的无障碍名称。
- `order` 会在其他插件的胶囊之间对你的胶囊排序，数值最小者优先。应用自身的胶囊排在最前面。
- 抛出异常的 `show` 只会使你的插件贡献的部分失败。

#### 参考

```ts
interface ComposerPill {
  id: string
  order?: number
  show(input: ComposerPillProps): ComposerPillView | undefined
}

interface ComposerPillProps {
  session: MountedSession
  screen: SessionScreen
}

interface ComposerPillView {
  label: string
  icon?: IconName
  tone?: ComposerPillTone
  title?: string
  rows?: ComposerPillRow[]
  run?(): void
}

interface ComposerPillRow {
  id: string
  label: string
  icon?: IconName
  tone?: ComposerPillTone
  detail?: string
  run?(): void
}

type ComposerPillTone = "success" | "warning" | "danger"
```
### 代码块

`CodeBlock` 会将你列出的语言的围栏代码块渲染为你自己的 UI，替代高亮后的代码。对于以绘制形式呈现比源码更易读的内容，可使用它，例如 ` ```csv ` 表格或 ` ```latex ` 公式：

```tsx
import { For } from "solid-js"
import { CodeBlock } from "@opencode/plugin/gui"

ctx.add(CodeBlock, {
  languages: ["csv"],
  render: (props) => {
    const rows = props.code.split("\n").map((line) => line.split(","))

    if (rows.length < 2) return undefined

    return (
      <table>
        <tbody>
          <For each={rows}>
            {(row) => (
              <tr>
                <For each={row}>{(cell) => <td>{cell}</td>}</For>
              </tr>
            )}
          </For>
        </tbody>
      </table>
    )
  },
})
```

- `languages` 会与围栏信息字符串的第一个单词比较，并转为小写：` ```CSV title="Q3" ` 匹配 `csv`。宿主不会解析别名，因此请列出你接受的每个名称。
- `render` 会接收代码块的 `code`、其 `language` 以及显示它的 `session`。返回 `undefined` 或 `null` 可保留高亮后的代码，例如源码无法解析时。
- 渲染器抛出异常时，错误会记录在你的插件下，该代码块会显示其代码。你的其他贡献仍会继续工作。
- 当多个插件都列出同一语言时，由最先贡献的插件渲染。当你列出 `mermaid` 时，你的渲染器也会替换应用自带的 Mermaid 图表。

#### 流式传输

宿主仅当代码块的结束围栏到达后才渲染该代码块。在代码块流式传输期间，以及消息在代码块中途停止时，用户看到的是高亮后的代码；随后你的 UI 会就地替换它。你的渲染永远不会看到半个代码块。

#### 适用范围

| 界面区域                                                     | 代码块内容         |
| -------------------------------------------------------------- | ------------------ |
| 时间线：助手文本和工具输出                                   | 是                 |
| 会话屏幕上的侧边面板，例如 Markdown 预览                     | 是                 |
| 在会话屏幕上渲染的 `ctx.ui.Markdown`                         | 是                 |
| `ctx.ui.Code`，以及你自己的 `CodeBlock` 渲染内部的 Markdown  | 否                 |
| 设置页面、对话框以及屏幕外的其他界面区域                     | 否                 |

#### 布局与性能

- 对于没有插件列出的语言，代码块不会产生任何开销；只有已列出语言的代码块才会渲染你的 UI，并且仅当其时间线行在屏幕上时。
- 代码块会随你的 UI 增大或缩小。请为异步内容设置最小高度，这样内容到达时时间线位移更小。
- 代码块会保留其 Copy 按钮（复制源代码），并在其右上角保留你的 `CodeBlockAction` 按钮。

### 代码块操作

`CodeBlockAction` 会在你列出的语言的代码块的 Copy 按钮旁添加一个按钮。`run` 会接收到与 `CodeBlock` 渲染器相同的代码块：

```ts
import { CodeBlockAction } from "@opencode/plugin/gui"

ctx.add(CodeBlockAction, {
  id: "run",
  languages: ["sh", "bash", "shell", "zsh"],
  icon: "terminal",
  get title() {
    return ctx.t("run")
  },
  run: (input) => runInTerminal(input.code, input.session),
})
```

- 仅当代码块的结束围栏到达后，按钮才会显示，因此它绝不会对半条命令执行操作。
- 按钮与 Copy 一样在悬停或键盘聚焦时显示，位于 Copy 之前，按 `order` 升序排列。
- 请从 getter 读取 `title`，以便它跟随语言区域设置。
- `run` 抛出异常或返回被拒绝的 Promise 时，会记录在你的插件下，并且不会改变其他任何内容。

#### 参考

```ts
interface CodeBlock {
  languages: string[]
  render(props: CodeBlockProps): JSX.Element | undefined
}

interface CodeBlockAction {
  id: string
  languages: string[]
  icon: IconName
  title: string
  order?: number
  run(input: CodeBlockProps): void | Promise<void>
}

interface CodeBlockProps {
  code: string
  language: string
  session?: MountedSession
}
```

### 链接处理器

`LinkHandler` 用于打开用户在消息或输入区 chip 中点击的本地文件或自定义链接。`match` 返回 true 且 `priority` 最高的处理器会打开该链接。

```ts
import { LinkHandler } from "@opencode/plugin/gui"

ctx.add(LinkHandler, {
  priority: 10,
  match: (link) => link.href.endsWith(".acme"),
  open: (link) => openAcmeFile(link.href, link.session),
  exists: (link) => acmeFileExists(link.href),
})
```

- `href` 是目标：路径、URL 或 `file://` 链接。
- `origin` 是生成该链接项的插件。
- `exact` 表示该路径是已知的工作区文件，而不是从文本推测出来的。
- `background` 链接不得切换窄屏视图。
- `base` 是书写该链接时所在的工作区相对目录。
- 如果没有 `exists`，`ctx.links.exists` 会返回 `false`，因此文本绝不会看起来像处理器无法打开的链接。

#### 参考

```ts
interface LinkHandler {
  priority?: number
  match(link: Link): boolean
  open(link: Link): void
  exists?(link: Link): boolean | Promise<boolean>
}

interface Link {
  href: string
  origin?: string
  exact?: boolean
  background?: boolean
  base?: string
  session?: SessionRef
}
```

### 服务器

`Server` 贡献一个服务器连接列表，例如你的插件在其他机器上启动的服务器。

```ts
import { Server } from "@opencode/plugin/gui"

ctx.add(
  Server,
  (): Server => ({
    ready: loaded(),
    entries: machines().map((machine) => ({
      id: machine.id,
      name: machine.name,
      label: "Acme",
      state: machine.url ? "ready" : "starting",
      http: machine.url ? { url: machine.url } : undefined,
    })),
  }),
)
```

- 启动时会等待每个来源变为 `ready`。就绪来源的条目就是其完整清单。
- `order` 按升序对来源排序。
- 每个条目的键为 `<plugin id>:<id>`。`label` 是其 `name` 旁的短徽标。
- `auth` 表示服务器等待用户登录，`incompatible` 表示它运行的版本不受此应用支持。
- `listed: false` 会使该条目不出现在应用的服务器列表中。设置中仍会显示它。
- 一旦服务器为 `ready`，`http` 就是端点。
- `reconnect` 重新解析掉线的端点，`connect` 准备尚未就绪的服务器，`remove` 在移除条目之前运行。
- `row` 渲染该服务器的设置行，`cover` 在服务器未就绪时覆盖路由到的会话。
- `row` 会接收宿主的状态 `Indicator`、最新的 `health()` 检查结果以及该行的 `server.row` 菜单 `Items`。其 `remove()` 会运行条目的 `remove`，然后关闭服务器的标签页。

#### 参考

```ts
interface Server {
  ready: boolean
  order?: number
  entries: ServerEntry[]
}

interface ServerEntry {
  id: string
  name: string
  label?: string
  state: "stopped" | "starting" | "auth" | "ready" | "failed" | "incompatible"
  listed?: boolean
  http?: { url: string; password?: string }
  reconnect?(signal: AbortSignal): Promise<{ url: string; password?: string }>
  connect?(): Promise<boolean>
  remove?(): Promise<void>
  row?(row: ServerRow): JSX.Element
  cover?(input: { tab: string }): JSX.Element
}

interface ServerRow {
  key: string
  health(): ServerHealth | undefined
  Indicator(props: { health?: ServerHealth; connecting?: boolean; auth?: boolean }): JSX.Element
  remove(): Promise<void>
  Items(): JSX.Element
}

interface ServerHealth {
  healthy: boolean
  version?: string
  incompatible?: boolean
  checking?: boolean
}
```

### 样式

`Style` 在贡献处于活动状态时向文档注入一段 CSS 字符串。

```ts
import { Style } from "@opencode/plugin/gui"
import css from "./panel.css?inline"

ctx.add(Style, css)
```

### 主题

`Theme` 向设置 › 外观 › 主题添加一个颜色主题。它采用与应用自带主题文件相同的格式，因此主题文件可按原样导入。

```ts
import { Theme } from "@opencode/plugin/gui"
import midnight from "./midnight.json"

ctx.add(Theme, midnight)
```

主题文件会自行命名，并提供浅色和深色两个变体。每个变体从 `palette` 或 `seeds` 开始，二者只能选其一，并且可以通过 `overrides` 固定单个 token。

```json
{
  "$schema": "https://opencode.ai/desktop-theme.json",
  "name": "Midnight",
  "id": "midnight",
  "light": {
    "palette": {
      "neutral": "#eceff4",
      "ink": "#2e3440",
      "primary": "#5e81ac",
      "success": "#8fbcbb",
      "warning": "#d08770",
      "error": "#bf616a",
      "info": "#81a1c1"
    }
  },
  "dark": {
    "palette": {
      "neutral": "#1b1f27",
      "ink": "#e5e9f0",
      "primary": "#88c0d0",
      "success": "#a3be8c",
      "warning": "#d08770",
      "error": "#bf616a",
      "info": "#81a1c1"
    },
    "overrides": { "syntax-keyword": "#88c0d0" }
  }
}
```

- 选择器会将插件主题与应用主题一起列出，按 `name` 字母顺序排列。
- 宿主以 `<plugin id>:<theme id>` 作为每个主题的键，因此它绝不会替换应用主题或其他插件的主题。
- 撤回主题或禁用插件会将其从选择器中移除。已选择该主题的用户会保留该选择：在主题恢复之前，窗口显示默认主题。
- 启动时，窗口会显示上次运行缓存的颜色，直到插件再次贡献该主题。

## 宿主 API

宿主 API 是 `ctx` 的属性。在应用界面挂载之前，它们都不会抛出异常：读取会返回其文档中说明的默认值，而早期写入（例如 `ctx.layout.open`、`ctx.dialogs.open` 以及 store 更新）会等待，并在首个路由渲染后按调用顺序应用。

```ts
ctx.add(Command, () => ({
  id: "copy-directory",
  title: ctx.t("command.copyDirectory"),
  run: () => {
    const session = ctx.sessions.current()

    if (session) void ctx.system.copy(session.directory)
  },
}))
```

以下各节介绍每个 API。`ctx.options`、`ctx.client` 和 `ctx.app` 属于[共享上下文](../../../README.md#shared-context)，`ctx.provide`、`ctx.use` 和 `ctx.main` 与[契约和 token](../../../README.md#contracts-and-tokens) 配合工作，`ctx.stores` 保存插件[声明](../../../README.md#define-the-gui-plugin)的 store，`ctx.icons` 保存其声明的[图标](../../../README.md#icons)名称。

#### 参考

```ts
interface SetupContext<D> extends Context {
  stores: Record<string, Persisted<unknown> | ((session: SessionRef) => Persisted<unknown>)>
  icons: Record<string, PluginIconName>
}

interface Context {
  id: string
  options: PluginOptions
  client: OpenCodeClient
  app: App
  signal: AbortSignal
  add<T>(registry: Registry<T>, item: () => T | undefined): Cleanup
  add<T>(registry: Registry<T>, item: T): Cleanup
  list<T>(registry: Registry<T>): T[]
  provide<T>(token: Contract<T>, impl: T): Cleanup
  use<T>(token: Contract<T>): () => Live<T>
  use<S extends IpcSpec>(token: Ipc<S>): () => Live<IpcClient<S>>
  main<S extends IpcSpec>(token: Ipc<S>): IpcClient<S>
  t(key: string, params?: Record<string, string | number | boolean>): string
  plural(key: string, count: number, params?: Record<string, string | number | boolean>): string
  layout: Layout
  sessions: Sessions
  screen: Screen
  servers: Servers
  storage: Storage
  dialogs: Dialogs
  toast: Toasts
  attention: Attention
  tabs: Tabs
  keybinds: Keybinds
  commands: Commands
  links: Links
  embeds: Embeds
  ui: Ui
  system: System
  desktop: Desktop | undefined
  locale: Locale
  appearance: Appearance
  router: Router
  workspaces: Workspaces
}
```
### Layout

`ctx.layout.open(key, session, options?)` 按 key（`<plugin id>:<tab id>`）打开面板标签页。对未挂载的会话同样可用。

```ts
const session = ctx.sessions.current()

if (session) ctx.layout.open(`${ctx.id}:main`, session, { tab: "select", background: true })
```

- `tab: "open"`（默认值）在预览槽中选中该标签页。`"preview"` 使其成为新的预览，`"append"` 添加但不选中，`"select"` 添加并选中，同时保留预览。
- `background: true` 在窄屏上保持当前视图，并打开侧边区域，适用于用户并非从面板发起的操作。
- `close(key, session)` 移除标签页并调用其面板的 `close`。`toggle(key, session)` 关闭可见的标签页，否则打开它。
- `hide(key, session)` 隐藏显示可见标签页的窗格，但不关闭标签页：侧边区域，或用户移到那里的底部窗格。再次打开该标签页会显示其窗格。
- `state(key, session)` 的取值：标签页不在标签栏中时为 `"closed"`；在标签栏中但其窗格显示的是另一个标签页时为 `"open"`；其窗格显示该标签页但窗格处于隐藏状态（侧边区域已关闭，或底部窗格已隐藏）时为 `"active"`；在屏幕上可见时为 `"visible"`。
- `stored(session)` 是存储在会话侧边标签栏中的本插件标签页 id。
- `ready()` 在存储的布局加载完成后为 `true`，`narrow()` 在视口宽度小于 768px 时为 `true`。
- `side.opened(session)` 在侧边区域打开时为 `true`，`side.toggle(session)` 打开或关闭它。
- `side.menu()` 按 `order` 列出每个插件的 `session.panel` [菜单项](../../../README.md#menu-items)，供你自己实现启动器。
- `side.width(panel)` 和 `side.resize(panel, width)` 读取并存储你的某个面板的侧边区域宽度；参见 [面板宽度](../../../README.md#panel-width)。
- `sidebar.opened()` 是所有侧边面板共享的内层侧边栏偏好设置。
- `scroll` 按会话和 key 存储滚动偏移。
- `settings(page?)` 打开设置。`project(server, title)` 打开项目的目录选择器和一个新草稿。
- `draft({ server, directory, prompt })` 在自己的标签页中打开新草稿会话，并填入提示词供用户审阅和发送。

```ts
const session = ctx.sessions.current()
const launchers = () => ctx.layout.side.menu().filter((item) => !item.primary && !item.opened)

if (session) {
  ctx.layout.draft({ server: session.server.id, directory: session.directory, prompt: ctx.t("setup.prompt") })
}
```

#### 参考

```ts
interface Layout {
  open(key: string, session: SessionRef, options?: OpenOptions): void
  close(key: string, session: SessionRef): void
  toggle(key: string, session: SessionRef): void
  hide(key: string, session: SessionRef): void
  state(key: string, session: SessionRef): PanelState
  stored(session: SessionRef): string[]
  ready(): boolean
  narrow(): boolean
  side: {
    opened(session: SessionRef): boolean
    toggle(session: SessionRef): void
    menu(): SessionPanelMenuItem[]
    width(panel: string): number | undefined
    resize(panel: string, width: number): void
  }
  sidebar: {
    opened(): boolean
  }
  scroll: {
    get(session: SessionRef, key: string): { x: number; y: number } | undefined
    set(session: SessionRef, key: string, value: { x: number; y: number }): void
  }
  settings(page?: string): void
  project(server: string, title: string): void
  draft(input: { server: string; directory: string; prompt: string }): void
}

type PanelState = "closed" | "open" | "active" | "visible"

interface OpenOptions {
  tab?: "open" | "preview" | "append" | "select"
  background?: boolean
}
```

### 会话与会话屏幕

`ctx.sessions.current()` 是当前路由到的会话，`ctx.screen.current()` 是它的屏幕。在 Home 和草稿上两者均为 `undefined`。在你要执行操作的地方读取它们，绝不要在 `setup` 中读取一次。

```ts
const session = ctx.sessions.current()
const file = ctx.screen.current()?.file

if (session && file) void file.sync("README.md")
```

- `key` 是 `<server id>\n<session id>`，跨服务器唯一。用它作为每个会话状态的 key。
- `tab` 是拥有该会话的 shell 标签页的 key。`pending` 在服务器仍在创建会话时为 `true`。
- `directory` 是会话的工作区目录，当该目录是项目根目录时 `local` 为 `true`。
- `listedProject` 是该会话所属的侧边栏项目。
- 每次会话被路由时，`visit` 都是一个新对象。
- `background` 列出该会话正在运行的子 agent 和 shell 命令。
- `ctx.sessions.list()` 返回已打开的 shell 标签页的会话。
- 屏幕的 `file` 读取工作区的文件，`comment` 保存下一条提示词的行注释。`composer` 是下一条提示词：其文本、附加部分和模型；参见[附加到 composer](../../../README.md#attach-to-the-composer)。
- `file.sync(path)` 加载文件并请求服务器监视其变更。当文件的标签页关闭时，调用 `file.unwatch(path)`。

#### 参考

```ts
interface Sessions {
  list(): SessionRef[]
  current(): MountedSession | undefined
}

interface SessionRef {
  key: string
  id: string
  tab: string
  server: ServerRef
  pending: boolean
  location: LocationRef | undefined
}

interface MountedSession extends SessionRef {
  visit: object
  project: Project | undefined
  listedProject: { worktree: string; name?: string; icon?: Project["icon"] } | undefined
  directory: string
  local: boolean
  background: BackgroundTask[]
}

interface Screen {
  current(): SessionScreen | undefined
}

interface SessionScreen {
  file: Files
  comment: Comments
  composer: Composer
}

interface Files {
  root: string
  ready(): boolean
  resolve(path: string): string
  absolute(path: string): boolean
  get(path: string): FileState | undefined
  missing(path: string): boolean
  sync(path: string, options?: { force?: boolean; silent?: boolean }): Promise<void>
  unwatch(path: string): void
  exists(path: string): Promise<boolean>
  search(query: string, options?: { kind?: "file" | "any"; limit?: number; signal?: AbortSignal }): Promise<string[]>
  selection: {
    get(path: string): LineRange | null | undefined
    set(path: string, range: LineRange | null): void
  }
  scroll: {
    get(path: string): { top?: number; left?: number }
    set(path: string, value: { top?: number; left?: number }): void
  }
  tree: {
    list(path: string): FileNode[]
    state(path: string): { expanded: boolean; loaded?: boolean; loading?: boolean; error?: string } | undefined
    sync(path: string, options?: { force?: boolean }): Promise<void>
    expand(path: string, options?: { list?: boolean }): void
    collapse(path: string): void
  }
}

interface Comments {
  list(file?: string): Comment[]
  add(input: Omit<Comment, "id" | "time">): Comment
  update(id: string, comment: string): void
  remove(id: string): void
  focus: {
    current(): { file: string; id: string } | null
    set(value: { file: string; id: string } | null): void
  }
  active: {
    current(): { file: string; id: string } | null
    set(value: { file: string; id: string } | null): void
  }
}
```

### 附加到 composer

在事件处理程序或命令中使用 `ctx.screen.current()?.composer`，将文件、备注或引用附加到用户的下一条提示词。

```ts
const composer = ctx.screen.current()?.composer

composer?.attach({
  type: "note",
  origin: ctx.id,
  commentID: crypto.randomUUID(),
  label: "button#submit",
  icon: "globe",
  subject: 'element <button id="submit">Save</button>',
  comment: "Make this button primary and disable it while saving.",
  href: "http://localhost:3000/settings",
})
```

- `attach` 保持键盘焦点不变。调用 `focus()` 可将焦点移到提示词。
- `update(commentID, { comment?, preview? })` 修改已附加的部分；备注或引用只接受新的 `comment`。
- `detach(commentID)` 移除已附加的部分。
- 备注的 `live` 在备注留在此应用进程期间替换其 `subject` 和 `href`，用于只有此进程能解析的引用，例如页面元素。存储的草稿会丢弃它，revert 或 fork 恢复的已发送消息同样会丢弃它。

引用是用户从插件所展示的内容（例如日志输出）中引用的文本，可附带备注。它的渲染效果与会话时间线中的引用相同，位于来源的图标和标签下。先检查 `quotable()`：在子 agent 的会话中（没有 composer），以及 composer 运行 shell 命令期间，它为 `false`。

```ts
const composer = ctx.screen.current()?.composer

if (composer?.quotable()) {
  const commentID = crypto.randomUUID()

  composer.attach({
    type: "quote",
    commentID,
    text: selection,
    source: { label: ctx.t("source.label"), icon: "console", subject: "the Acme log" },
  })
  composer.focus(commentID)
}
```

- `source.subject` 为模型命名来源，例如 `the terminal`。它不做本地化。
- 省略 `comment`，让用户从 chip 中添加备注。
- `focus(commentID)` 打开已附加引用的备注编辑器。当 composer 未显示时（例如在显示面板的窄屏上），编辑器会在 composer 显示后打开。
- 模型会读到 `The user quoted the following from <subject>:`，然后是每行以 `> ` 为前缀的文本，最后是备注（如果有）。

#### 参考

```ts
interface ComposerFile {
  type: "file"
  path: string
  selection?: { startLine: number; endLine: number; startChar: number; endChar: number }
  preview?: string
  comment?: string
  commentID?: string
  commentOrigin?: "review" | "file"
}

interface ComposerNote {
  type: "note"
  origin: string
  commentID: string
  label: string
  icon: IconName
  subject: string
  comment: string
  href?: string
  live?: { subject: string; href?: string }
}

interface ComposerQuote {
  type: "quote"
  commentID: string
  text: string
  comment?: string
  source: { label: string; icon: IconName; subject: string }
}
```

### 读写提示词

用 `text()` 读取用户输入的内容，用 `focused()` 判断用户是否正在输入：

```ts
const composer = ctx.screen.current()?.composer
const empty = !composer?.text().trim()
```

- `text()` 是提示词的纯文本形式：提及读作其 `@` 文本，附件和附加部分不包含在内。在 shell 模式下，它是 shell 命令。在会话草稿加载完成之前，以及在没有 composer 的子 agent 会话中，它为 `""`。它是响应式的。
- 当键盘焦点在提示词中时，`focused()` 为 `true`。它不是响应式的，所以在你要执行操作的地方读取它，例如命令的 `run` 中。

`insert(text)` 将文本键入提示词，供用户审阅和发送。composer 上没有任何方法会发送提示词。

```ts
const composer = ctx.screen.current()?.composer

composer?.insert(`Explain ${path}`)
composer?.focus()
```

- `insert` 在用户在提示词中最后留下的光标处添加文本，否则在末尾添加，并将光标移到其后。它不会替换选中的文本。
- 该文本不会被解析：`@path` 仍是文本，而不是提及。
- `setText(text)` 替换提示词的文本，包括提及。附件和附加部分保持不变。`setText("")` 清空文本。
- 两者都保持键盘焦点不变。调用 `focus()` 可将焦点移到提示词。
- 在会话存储的草稿加载完成之前进行的写入（`insert`、`setText`、`attach`、`update` 或 `detach`）会等待其加载。然后它会按调用顺序应用到调用时路由到的会话。它绝不会替换已存储的草稿。
- 在子 agent 的会话中（没有 composer），这些写入不会产生任何效果。
### 选择模型

`model()` 是下一条提示词发送时使用的模型，`setModel` 则像模型选择器一样选择一个模型：

```ts
const composer = ctx.screen.current()?.composer

if (composer && !composer.setModel({ providerID: "anthropic", modelID: "claude-sonnet-4-5", variant: "high" })) {
  ctx.toast.show({ variant: "error", title: ctx.t("model.unavailable") })
}
```

- `model()` 是用户在路由会话中的选择，否则是 agent 的默认模型，否则是应用的默认模型。在模型目录加载期间、没有已连接的 provider 提供该模型时，以及在 subagent 的会话中，它为 `undefined`。它是响应式的。
- `setModel` 会将模型设为该会话的选择，并将其设为第一个最近使用的模型。不传 `variant` 时，模型会保留选择器为该模型显示的 variant。
- `setVariant(variant)` 选择当前模型的一个 variant。`undefined` 会选择该模型的默认 variant。
- 在目录加载期间、没有已连接的 provider 提供该模型时，或该模型没有此 variant 时，`setModel` 返回 `false`，且不做任何更改。
- 当没有当前模型，或该模型没有此 variant 时，`setVariant` 返回 `false`，且不做任何更改。
- 在 subagent 的会话中，两者都返回 `false`。

#### 参考

```ts
interface Composer {
  text(): string
  insert(text: string): void
  setText(text: string): void
  model(): ComposerModel | undefined
  setModel(model: ComposerModel): boolean
  setVariant(variant: string | undefined): boolean
  attach(part: ComposerFile | ComposerNote | ComposerQuote): void
  quotable(): boolean
  focus(commentID?: string): void
  update(id: string, patch: { comment?: string; preview?: string }): void
  detach(id: string): void
  focused(): boolean
}

interface ComposerModel {
  providerID: string
  modelID: string
  variant?: string
}
```

### 服务器与服务器事件

`ctx.servers.get(id)` 返回一个实时的 `ServerRef`。桌面应用自身的服务器（运行你的插件）的 id 为 `"sidecar"`。使用 `data.on` 响应其事件：

```ts
import { onCleanup } from "solid-js"
import { createKeyed } from "@opencode/plugin/gui"

createKeyed(
  () => ctx.servers.get("sidecar")?.data,
  (data) => onCleanup(data.on("session.created", (event) => console.log(event))),
)
```

- `id` 是主机键：`"sidecar"`、一个 http URL，或对于[由插件贡献的服务器](../../../README.md#servers)而言的 `<plugin id>:<id>`。
- `data` 是该服务器同步的数据，例如会话和项目，并提供用于其事件的 `on(type, handler)`。它是响应式的。
- 对于应用自身的服务器，`builtin` 为 `true`。
- 当服务器版本与此应用兼容时，`compatible` 为 `true`；当其事件连接正常时，`connected` 为 `true`。
- `password` 是用户配置的 HTTP basic 密码（如果有）。
- 每次都从实时的 `ServerRef` 读取 `client`、`data` 和 `url`：重启后的服务器会在相同 id 下获得新的 client。
- `ctx.servers.list()` 返回应用列出的服务器 id。

#### 参考

```ts
interface Servers {
  list(): string[]
  get(id: string): ServerRef | undefined
}

interface ServerRef {
  id: string
  name: string
  url: string
  password?: string
  client: OpenCodeClient
  data: Data
  local: boolean
  builtin: boolean
  compatible: boolean
  connected: boolean
}
```

### 对话框

`ctx.dialogs.open(render, { replace? })` 在已打开的对话框之上打开一个对话框，并返回一个句柄，其 `close()` 会关闭该对话框。当拥有它的作用域结束时，该对话框也会关闭。

```tsx
const handle = ctx.dialogs.open((dialog) => <ConfirmDialog onDone={dialog.close} />)
```

- `replace: true` 会先关闭所有已打开的对话框，包括宿主和其他插件的对话框。
- 当任意对话框打开时，`ctx.dialogs.active()` 为 `true`。
- 将内容渲染在 `ctx.ui.Dialog` 中，以使用应用的对话框框架；请参阅[应用组件](../../../README.md#app-components)。

### 询问用户

`confirm`、`alert`、`prompt` 和 `select` 通过应用自身的对话框进行询问，因此你的插件无需自带对话框 UI。每个方法都返回答案的 Promise。

```ts
const ok = await ctx.dialogs.confirm({ title: ctx.t("end.title"), confirm: ctx.t("end"), danger: true })
```

- 仅在用户确认时，`confirm` 才会解析为 `true`。`danger` 会将确认按钮样式设为破坏性，并初始聚焦到“取消”。
- 每个对话框都像 `open` 那样打开，并会随发起询问的所有者关闭；否则随你的插件关闭。
- 取消、按下 Escape、点击外部、有对话框以替换方式打开，或所有者结束，都会使 `confirm` 解析为 `false`，并使 `prompt` 和 `select` 解析为 `undefined`。

`alert` 通过一个按钮告知用户必须确认的信息。无论对话框如何关闭，它都会在对话框关闭后解析：

```ts
await ctx.dialogs.alert({ title: ctx.t("export.done"), description: path })
```

`prompt` 请求一行文本。其初始 `value` 会被选中，因此输入会将其替换。它绝不会解析为空字符串：字段为空时，提交不会执行任何操作。`secret: true` 会隐藏用户输入的内容，用于密码或 token：

```ts
const token = await ctx.dialogs.prompt({ title: ctx.t("token.title"), placeholder: "ghp_…", secret: true })
```

`select` 在可搜索列表中列出选项，类似命令面板，并解析所选选项的 `value`：

```ts
const url = await ctx.dialogs.select({
  title: ctx.t("links.title"),
  options: links.map((link) => ({ title: link.title, description: link.url, value: link.url, group: link.host })),
})

if (url) ctx.system.openExternal(url)
```

- 搜索会匹配每个选项的 `title` 和 `description`。
- 具有相同 `group` 的选项会一起列在该标题下。
- `current` 是要首先高亮的选项的值。

#### 参考

```ts
interface Dialogs {
  open(render: (dialog: DialogHandle) => JSX.Element, options?: { replace?: boolean }): DialogHandle
  confirm(options: ConfirmOptions): Promise<boolean>
  alert(options: AlertOptions): Promise<void>
  prompt(options: PromptOptions): Promise<string | undefined>
  select<T>(options: SelectOptions<T>): Promise<T | undefined>
  active(): boolean
}

interface DialogHandle {
  close(): void
}

interface ConfirmOptions {
  title: string
  description?: string
  confirm?: string
  cancel?: string
  danger?: boolean
}

interface AlertOptions {
  title: string
  description?: string
  ok?: string
}

interface PromptOptions {
  title: string
  description?: string
  placeholder?: string
  value?: string
  secret?: boolean
  submit?: string
}

interface SelectOptions<T> {
  title: string
  placeholder?: string
  options: { title: string; value: T; description?: string; group?: string }[]
  current?: T
}
```
### 应用组件

插件包无法导入 `@opencode/ui`，因此 `ctx.ui` 提供应用自身的组件。它们按用户的主题、字体和语言渲染，因此插件的 UI 外观和行为与应用一致。

```tsx
import { Show } from "solid-js"
import { createLatest, Panel } from "@opencode/plugin/gui"

const ui = ctx.ui
const summary = createLatest(
  () => ctx.sessions.current()?.directory,
  (directory, signal) => fetchSummary(directory, signal),
)

ctx.add(Panel, {
  id: "summary",
  region: "side",
  list: () => [summaryTab],
  render: () => (
    <div>
      <ui.Tooltip value={ctx.t("copy")}>
        <ui.IconButton icon="copy" label={ctx.t("copy")} onClick={() => void ctx.system.copy(summary.latest ?? "")} />
      </ui.Tooltip>
      <Show when={summary.latest} fallback={<ui.Loader size="large" />}>
        {(text) => <ui.Markdown text={text()} />}
      </Show>
    </div>
  ),
})
```

- `Icon`、`Button` 和 `IconButton` 接受任意 `IconName`，与 SDK 的每个 `icon` 字段一样：可以是应用的内置图标，也可以是 `ctx.icons` 中[你自己的图标](../../../README.md#icons)。`IconButton` 的 `label` 是其无障碍名称；将其包裹在 `Tooltip` 中可在悬停时显示。
- 按钮上的 `busy` 会将其图标替换为加载指示器，并禁用按钮，直到它再次为 `false`。
- 对于非 AI 工作时的所有加载状态，例如窗格、搜索或正在加载的连接，请使用 `Loader`。
- `Menu` 打开一个 `items` 列表：操作项、`{ type: "separator" }` 和 `{ type: "group", label, items }`。
- `Switch` 和 `TextInput` 不保存状态：将从 `onChange` 或 `onInput` 获得的值传回 `checked` 或 `value`。
- `Keybind` 以 chip 形式显示按键，例如 `ctx.keybinds.keybind(command)`。
- `Markdown` 的渲染方式与时间线渲染消息一致，`Code` 显示带高亮、只读的代码块。两者在挂载后不久填充内容。

`Dialog` 是应用的对话框框架：标题、内容和按钮。从 `ctx.dialogs.open` 渲染它；在其他地方渲染不会产生有用的内容。

```tsx
const ui = ctx.ui

ctx.dialogs.open((dialog) => (
  <ui.Dialog
    title={ctx.t("rename.title")}
    footer={
      <ui.Button variant="contrast" onClick={dialog.close}>
        {ctx.t("done")}
      </ui.Button>
    }
  >
    <ui.TextInput label={ctx.t("rename.label")} value={name()} onInput={setName} onSubmit={dialog.close} autofocus />
  </ui.Dialog>
))
```

- `size` 默认为 `"fit"`：宽 480px，高度随内容。`"normal"`、`"large"` 和 `"x-large"` 是固定尺寸。
- 按 Escape 和点击外部会关闭对话框。`closable: false` 会隐藏头部的关闭按钮。

#### 菜单行

`MenuItem`、`MenuSub`、`MenuGroup` 和 `MenuSeparator` 是宿主渲染的菜单中的行，例如 `session.location.menu` 插槽。它们支持键盘导航，显示宿主的弱化图标和快捷键 chip，并在选中后关闭菜单。

```tsx
import { For } from "solid-js"

const ui = ctx.ui

ctx.add(Slot, {
  at: "session.location.menu",
  render: (input) => (
    <>
      <ui.MenuItem
        label={ctx.t("usage")}
        icon="status"
        keys={["Ctrl", "U"]}
        onSelect={() => openUsage(input.session)}
      />
      <ui.MenuSub label={ctx.t("openIn")} icon="outline-share">
        <For each={apps()}>{(app) => <ui.MenuItem label={app.name} onSelect={() => launch(app, input.session)} />}</For>
      </ui.MenuSub>
    </>
  ),
})
```

- `MenuItem` 接受与 `Menu` 的 `items` 条目相同的字段。
- `MenuSub` 在行旁边以子菜单打开其子项。`onOpenChange` 会告知打开状态，因此你可以仅在其打开时加载其行。
- `MenuGroup` 将行置于标题下，`MenuSeparator` 在行之间画一条线。
- `MenuItem`、`MenuSub` 和 `MenuGroup` 在菜单外会抛出异常：宿主记录错误，并且不渲染该贡献的任何内容。

#### 选择器

`Select` 从选项列表中选择一项，就像应用的设置行选择语言一样。其值是字符串；`options` 的类型会收窄它。

```tsx
const [period, setPeriod] = createSignal<"day" | "month">("day")

<ui.Select
  label={ctx.t("period")}
  options={[
    { value: "day", label: ctx.t("period.day") },
    { value: "month", label: ctx.t("period.month") },
  ]}
  value={period()}
  onChange={setPeriod}
/>
```

- `label` 是选择器的无障碍名称；显示的是所选选项的 `label`。
- 若 `value` 不对应任何选项，则显示 `placeholder`。再次选择已选中的选项不会调用 `onChange`。

#### 设置组件

`SettingsLayout`、`SettingsSection` 和 `SettingsRow` 以应用渲染自身设置页的方式渲染[设置页](../../../README.md#settings-pages)：页面头部、标题位于带边框列表上方的分区，以及末尾带标题、描述和控件的行。

```tsx
<ui.SettingsLayout title={ctx.t("title")} description={ctx.t("description")} actions={<HelpButton />}>
  <ui.SettingsSection title={ctx.t("section.display")} footer={<Show when={error()}>{ctx.t("error")}</Show>}>
    <ui.SettingsRow id="acme-period" title={ctx.t("period")} description={ctx.t("period.description")}>
      <ui.Select label={ctx.t("period")} options={periods()} value={period()} onChange={setPeriod} />
    </ui.SettingsRow>
  </ui.SettingsSection>
</ui.SettingsLayout>
```

- 自己的页面使用 `SettingsLayout`，宿主页面上的分区使用 `SettingsSection`，宿主分区中的行则单独使用 `SettingsRow`。无论哪种情况，行都会与宿主的行对齐。
- 行上的 `id` 是显示该行的 `SettingEntry.id`。搜索并显示出页面自身的 id 时，会高亮标题。
- `actions` 位于标题行的末尾。分区的 `footer` 位于其列表下方、边框之外。
- 它们的外观来自 Settings 屏幕的样式，因此请从 `SettingsPage` 渲染它们。

#### 参考

```ts
interface Ui {
  Icon(props: UiIconProps): JSX.Element
  Button(props: UiButtonProps): JSX.Element
  IconButton(props: UiIconButtonProps): JSX.Element
  Tooltip(props: UiTooltipProps): JSX.Element
  Menu(props: UiMenuProps): JSX.Element
  MenuItem(props: UiMenuItem): JSX.Element
  MenuSeparator(): JSX.Element
  MenuGroup(props: UiMenuGroupProps): JSX.Element
  MenuSub(props: UiMenuSubProps): JSX.Element
  Loader(props: UiLoaderProps): JSX.Element
  Dialog(props: UiDialogProps): JSX.Element
  Switch(props: UiSwitchProps): JSX.Element
  TextInput(props: UiTextInputProps): JSX.Element
  Select<T extends string>(props: UiSelectProps<T>): JSX.Element
  Keybind(props: UiKeybindProps): JSX.Element
  Markdown(props: UiMarkdownProps): JSX.Element
  Code(props: UiCodeProps): JSX.Element
  SettingsLayout(props: UiSettingsLayoutProps): JSX.Element
  SettingsSection(props: UiSettingsSectionProps): JSX.Element
  SettingsRow(props: UiSettingsRowProps): JSX.Element
}

interface UiIconProps {
  name: IconName
  size?: "small" | "normal" | "large"
  class?: string
}

interface UiButtonProps {
  children: JSX.Element
  onClick?: (event: MouseEvent) => void
  variant?: "neutral" | "contrast" | "ghost" | "ghost-muted" | "danger"
  size?: "small" | "normal" | "large"
  icon?: IconName
  disabled?: boolean
  busy?: boolean
  type?: "button" | "submit"
  autofocus?: boolean
  class?: string
}

interface UiIconButtonProps {
  icon: IconName
  label: string
  onClick?: (event: MouseEvent) => void
  variant?: "neutral" | "ghost" | "ghost-muted"
  size?: "small" | "normal" | "large"
  disabled?: boolean
  pressed?: boolean
  busy?: boolean
  class?: string
}

interface UiTooltipProps {
  value: JSX.Element
  keys?: string[]
  placement?: "top" | "bottom" | "left" | "right"
  children: JSX.Element
}

interface UiMenuProps {
  label: string
  items: UiMenuEntry[]
  trigger?: "icon" | "button"
  icon?: IconName
  placement?: "bottom-start" | "bottom-end" | "top-start" | "top-end"
  disabled?: boolean
}

type UiMenuEntry = UiMenuItem | UiMenuSeparator | UiMenuGroup

interface UiMenuItem {
  type?: "item"
  label: string
  icon?: IconName
  keys?: string[]
  disabled?: boolean
  onSelect(): void
}

interface UiMenuSeparator {
  type: "separator"
}

interface UiMenuGroup {
  type: "group"
  label: string
  items: UiMenuItem[]
}

interface UiMenuGroupProps {
  label: string
  children: JSX.Element
}

interface UiMenuSubProps {
  label: string
  icon?: IconName
  disabled?: boolean
  onOpenChange?: (open: boolean) => void
  children: JSX.Element
}

interface UiLoaderProps {
  size?: "small" | "normal" | "large"
  class?: string
}

interface UiDialogProps {
  title: string
  description?: string
  children?: JSX.Element
  footer?: JSX.Element
  size?: "fit" | "normal" | "large" | "x-large"
  closable?: boolean
}

interface UiSwitchProps {
  checked: boolean
  onChange: (checked: boolean) => void
  label: string
  hideLabel?: boolean
  description?: string
  disabled?: boolean
}

interface UiTextInputProps {
  value: string
  onInput: (value: string) => void
  label: string
  placeholder?: string
  onSubmit?: (value: string) => void
  type?: "text" | "password" | "search" | "url"
  size?: "normal" | "large"
  disabled?: boolean
  invalid?: boolean
  autofocus?: boolean
  class?: string
}

interface UiKeybindProps {
  keys: string[]
  class?: string
}

interface UiMarkdownProps {
  text: string
  class?: string
}

interface UiCodeProps {
  content: string
  language?: string
  class?: string
}

interface UiSelectProps<T extends string> {
  options: UiSelectOption<T>[]
  value: T | undefined
  onChange: (value: T) => void
  label: string
  placeholder?: string
  disabled?: boolean
  invalid?: boolean
  placement?: "bottom-start" | "bottom-end" | "top-start" | "top-end"
  class?: string
}

interface UiSelectOption<T extends string> {
  value: T
  label: string
}

interface UiSettingsLayoutProps {
  title: string
  description?: string
  actions?: JSX.Element
  children: JSX.Element
}

interface UiSettingsSectionProps {
  title?: string
  children: JSX.Element
  footer?: JSX.Element
}

interface UiSettingsRowProps {
  title: JSX.Element
  description?: JSX.Element
  id?: string
  children?: JSX.Element
}
```

### Toast 通知

`ctx.toast.show` 在窗口角落显示一条短消息，并返回一个句柄，其 `dismiss()` 会关闭它。

```ts
ctx.toast.show({ variant: "success", title: ctx.t("invite.copied") })
```

- `variant` 为 `"default"`、`"success"`、`"error"` 或 `"loading"`。`success` toast 会显示对勾图标，除非你设置了 `icon`。
- `duration` 是 toast 显示的时长，单位为毫秒。默认为 5 秒。
- `persistent: true` 会保持 toast 直到用户或 `dismiss()` 将其关闭，并忽略 `duration`。
- 如果新 toast 与仍在显示的某个 toast 相同，则会替换它，而不是叠加一份副本。
- 插件的 toast 会在插件停止时关闭，因此没有按钮会比其运行的代码存活更久。toast 不会随显示它的组件或 `createKeyed` 运行而关闭。

在工作运行时显示 `loading` toast，并在工作结束时将其关闭：

```ts
const saving = ctx.toast.show({ variant: "loading", title: ctx.t("saving"), persistent: true })
await save()
saving.dismiss()
```

`actions` 添加按钮。点击会运行操作并关闭 toast：

```ts
ctx.toast.show({
  variant: "error",
  title: ctx.t("sync.failed"),
  actions: [{ label: ctx.t("retry"), run: () => void sync() }],
})
```

#### 参考

```ts
interface Toasts {
  show(options: ToastOptions): ToastHandle
}

interface ToastHandle {
  dismiss(): void
}

interface ToastOptions {
  title: string
  description?: string
  variant?: "default" | "success" | "error" | "loading"
  icon?: IconName
  duration?: number
  persistent?: boolean
  actions?: ToastAction[]
}

interface ToastAction {
  label: string
  run(): void
}
```
### 通知

`ctx.attention.notify` 会在用户注意力在别处时提醒用户：显示系统通知并播放声音，规则与应用自身的通知相同。

```ts
const session = ctx.sessions.current()

if (session) {
  void ctx.attention.notify({
    title: ctx.t("tests.done"),
    message: ctx.t("tests.summary", { failed: 0 }),
    session: { server: session.server.id, id: session.id },
    id: run.id,
  })
}
```

- 仅当没有任何应用窗口获得焦点时，才会显示系统通知。无论是否显示通知，声音都会播放。
- 两者都遵循 **Settings > Notifications**。`variant: "default"` 遵循 **Agent** 行的设置，`variant: "error"` 遵循 **Errors** 行的设置。两者的桌面通知默认关闭；声音默认开启。
- `sound: false` 时绝不播放声音。
- 点击通知会将应用带到前台；如果提供了 `session`，还会打开该会话。
- 每个应用窗口都会运行你自己的插件副本。传入事件的 `id`（例如某次运行的 id），这样只有第一个发送该事件 id 的窗口会发出通知并播放声音。不传 `id` 时，每次调用都会发出通知。
- 在应用界面挂载之前，`notify` 会等待其挂载。

`notify` 从不 reject。它会 resolve 实际执行结果：当应用请求系统显示通知时，`notification` 为 `true`；当声音开始播放时，`sound` 为 `true`。

```ts
const result = await ctx.attention.notify({ title: ctx.t("deploy.failed"), variant: "error" })

if (!result.notification) ctx.toast.show({ variant: "error", title: ctx.t("deploy.failed") })
```

- 当用户关闭了通知、某个应用窗口获得焦点，或另一个窗口已经发送过该 `id` 时，`notification` 为 `false`。即使应用请求显示通知，系统仍可能将其隐藏，例如用户拒绝了浏览器权限。

#### 参考

```ts
interface Attention {
  notify(options: NotifyOptions): Promise<NotifyResult>
}

interface NotifyOptions {
  title: string
  message?: string
  variant?: "default" | "error"
  session?: { server: string; id: string }
  sound?: boolean
  id?: string
}

interface NotifyResult {
  notification: boolean
  sound: boolean
}
```

### 用量数据

会话的 token、成本和套餐数据位于其 server 的 data 中，也就是应用为标题栏的 "28k · $0.28" 读取的同一个响应式 store。应从那里读取，而不是从 opencode 的数据库读取。

```ts
import { lastAssistantWithUsage } from "@opencode/client/solid"

const data = session.server.data
const info = () => data.session.get(session.id)

const tokens = () => info()?.tokens // this session's tokens by kind
const cost = () => data.session.cost(session.id) // USD, with subagent sessions
const step = () => lastAssistantWithUsage(data.session.message.list(session.id), info()?.revert?.messageID)
const limits = () => (session.location ? data.location.usage.limits(session.location) : undefined)
```

- `step()` 是当前其 token 填充上下文窗口的 assistant 步骤，与应用上下文环所使用的步骤相同。将其 `tokens` 与 `data.location.model.list` 中模型的 `limit.context` 进行比较。
- 一旦 `data.location.usage.sync(location)` 加载完成，`limits()` 就包含 OpenCode Console 的预算和 Go 套餐额度。当 server 未报告任何额度时，它为 `null`。

### 标签页

`ctx.tabs` 读取并修改 shell 的标签栏：会话和草稿以标签页形式打开。以下代码会在某次运行完成时，将该会话的标签页移到最前面：

```ts
import { onCleanup } from "solid-js"
import { createKeyed } from "@opencode/plugin/gui"

createKeyed(
  () => ctx.servers.get("sidecar")?.data,
  (data) =>
    onCleanup(
      data.on("session.execution.succeeded", (event) => {
        const tab = ctx.tabs.list().find((item) => item.session?.id === event.data.sessionID)

        if (tab) ctx.tabs.move(tab.key, 0)
      }),
    ),
)
```

- `list()` 按标签栏顺序返回已打开的标签页。它是响应式的。草稿的标签页中 `session` 为 `undefined`，当前显示在屏幕上的标签页 `active` 为 `true`。
- `open({ server, id }, { focus? })` 在标签栏末尾将会话作为标签页打开；除非 `focus` 为 `true`，否则在后台打开。已经打开的会话会保留其标签页；其父标签页所显示的子 agent 也会保留标签页。
- `focus(key)` 显示一个标签页，`move(key, index)` 移动它，`close(key)` 像用户操作一样关闭它。
- 如果没有任何已打开的标签页具有该 key，则不会执行任何操作。在应用界面挂载之前进行的写入会等待其挂载。

#### 参考

```ts
interface Tabs {
  list(): ShellTab[]
  open(session: { server: string; id: string }, options?: { focus?: boolean }): void
  focus(key: string): void
  move(key: string, index: number): void
  close(key: string): void
}

interface ShellTab {
  key: string
  session: SessionRef | undefined
  active: boolean
}
```

### 快捷键绑定

`ctx.keybinds` 读取用户为已发布命令 id 设置的快捷键。

```ts
const label = ctx.keybinds.keybind(`${ctx.id}.open`)
const chord = ctx.keybinds.keys("mod+k")
const pressed = (event: KeyboardEvent) => ctx.keybinds.matches(`${ctx.id}.open`, event)
```

- `keybind(command)` 返回命令最终生效的按键绑定的显示片段，例如 `["Ctrl", "K"]`。当命令未绑定时，它为空。
- `keys(bind)` 返回应用不拥有的组合键的显示片段，例如由页面自行处理的组合键。
- 当事件与命令最终生效的按键绑定匹配时，`matches(command, event)` 为 `true`。

#### 参考

```ts
interface Keybinds {
  keybind(command: string): string[]
  keys(bind: string): string[]
  matches(command: string, event: KeyboardEvent): boolean
}
```

### 运行命令

`ctx.commands.run(id)` 运行命令，效果等同于在命令面板中选择该命令。当命令无法运行时，它返回 `false`：

```ts
if (!ctx.commands.run("terminal.toggle")) ctx.toast.show({ title: ctx.t("terminal.unavailable") })
```

- `id` 是任意插件已发布的插件命令 `<plugin id>.<command id>`，或是应用自身的命令之一，例如 `command.palette`。
- 应用的命令 id 不是稳定的 API，可能在不同版本之间发生变化。
- 当没有已启用的命令具有该 id 时，`run` 返回 `false`。已列出但被禁用的命令不会运行。
- 在应用界面挂载之前，没有注册任何命令，因此 `run` 返回 `false`。
- `run` 不会等待命令的异步工作完成。

#### 参考

```ts
interface Commands {
  run(id: string): boolean
}
```

### 系统与环境

`ctx.system` 在所有平台上都可用。`ctx.desktop` 增加了仅桌面端可用的能力，在 Web 端为 `undefined`。

```ts
const show = async (path: string) => {
  if (ctx.desktop && (await ctx.desktop.reveal(path))) return
  await ctx.system.copy(path)
}
```

- `system.save` 在桌面端显示保存对话框，在 Web 端执行下载。当用户取消对话框时，它返回 `false`。
- `system.openExternal` 在系统浏览器中打开 URL。对于应用内的链接，请使用 `ctx.links.open`，它会将 `Link` 路由到其 [link handler](../../../README.md#link-handlers)。
- `desktop.launch(path, app?)` 使用指定应用或默认应用打开路径。`desktop.reveal(path)` 在文件管理器中显示该路径。
- `ctx.embeds` 在窗口中渲染主进程的 Web 视图；参见 [Embedded web views](../../../README.md#embedded-web-views)。
- `ctx.locale` 读取界面语言及其书写方向。`ctx.appearance.font("mono")` 返回用户终端字体的 CSS font-family。
- `ctx.router` 读取当前路由路径以及是否有路由切换正在进行。
- 当用户从某个 server 中移除 workspace 目录时，会运行 `ctx.workspaces.on("remove", handler)`，以便你清理作用域为该目录的 store。

`desktop.pick(options)` 通过系统的打开对话框让用户选择文件或文件夹，并 resolve 它们的绝对路径：

```ts
const [folder] = (await ctx.desktop?.pick({ directory: true, title: ctx.t("pick.folder") })) ?? []

if (folder) await ctx.client.rpc(Acme).index({ directory: folder })
```

- `directory: true` 选择文件夹而不是文件，`multiple: true` 允许用户选择多个。
- `extensions` 限制可供选择的文件，不带点号，例如 `["json"]`。对于文件夹，会忽略此项。
- `title` 是对话框标题。并非所有系统都会显示它。
- 用户取消时，路径为空。当对话框无法打开时，`pick` 会 reject。
- `pick` 仅限桌面端：浏览器绝不会告诉页面所选文件的位置。

`ctx.appearance.mode()` 是界面显示的配色方案，为 `"light"` 或 `"dark"`。它是响应式的：

```ts
const background = () => (ctx.appearance.mode() === "dark" ? "#000" : "#fff")
```

- 它遵循用户在 **Settings > Appearance** 中的选择，其中 **System** 会解析为系统当前的配色方案。
- 在应用界面挂载之前，它是系统的配色方案。

#### 参考

```ts
interface System {
  copy(text: string): Promise<void>
  save(file: { name: string; content: string }): Promise<boolean>
  openExternal(url: string): void
}

interface Desktop {
  os: "macos" | "windows" | "linux"
  zoom(): number
  launch(path: string, app?: string): Promise<void>
  reveal(path: string): Promise<boolean>
  installed(app: string): Promise<boolean>
  pick(options?: PickOptions): Promise<string[]>
}

interface PickOptions {
  directory?: boolean
  multiple?: boolean
  title?: string
  extensions?: string[]
}

interface Links {
  open(link: Link): boolean
  exists(link: Link): boolean | Promise<boolean>
}

interface Locale {
  locale(): string
  direction(): "ltr" | "rtl"
}

interface Appearance {
  font(kind: "mono"): string
  mode(): "light" | "dark"
}

interface Router {
  path(): string
  routing(): boolean
}

interface Workspaces {
  on(event: "remove", handler: (value: { server: string; directory: string }) => void): Cleanup
}
```

## 存储状态

桌面窗口通过 IPC 加载存储状态，而 Web 端会直接读取 `localStorage`。在 `Plugin.define({ stores })` 中声明 store，宿主会为你加载它们。

- **`Store.global`** 为整个应用保留一个值。它在 `setup` 运行之前加载，因此 `ctx.stores.name.value` 永远不会是 `undefined`。
- **`Store.session`** 为每个会话保留一个值。它在会话挂载时加载；在此之前，`ctx.stores.name(session).value` 为 `undefined`。

声明的 store 面向窗口。`main` 使用 `ctx.storage.store` 打开其状态，该方法是同步读取的；参见 [Main context](../../../README.md#main-context)。

使用 `update(draft => …)` 就地修改值（该函数不得返回任何内容），或使用 `set(next)` 替换它：

```ts
const enabled = ctx.stores.prefs.value.enabled

ctx.stores.prefs.update((draft) => {
  draft.enabled = !draft.enabled
})
```

- 值加载完成后，`ready()` 为 `true`。在此之前进行的写入会等待，并按调用顺序应用。
- `from` 指定其他存储键，以便在 store 尚无值时从中导入一次值，例如你重命名过的 store 的键：`"plugin.acme.settings"`。传入列表可按从新到旧的顺序尝试多个键。另一个键会保留其副本，直到该 store 被移除。

```ts
stores: {
  prefs: Store.global(Prefs, { enabled: true }, ["plugin.acme.settings.v2", "plugin.acme.settings"]),
}
```

#### 参考

```ts
const Store: {
  global(schema: Schema, initial: T, from?: string | string[]): StoreDeclaration
  session(schema: Schema, initial: T, from?: string | string[]): StoreDeclaration
}

interface Persisted<T, V = T | undefined> {
  value: V
  ready(): boolean
  update(mutate: (draft: T) => undefined): void
  set(next: T): void
}
```
### 运行时存储

`ctx.storage.store(key, options)` 为仅在运行时才可知的 key 打开一个存储。`scope` 让每个服务器、目录或会话各保留一个值。

```tsx
import { Schema } from "effect"
import { usePlugin, type MountedSession } from "@opencode/plugin/gui"
import type { definition } from "./definition"

function DraftView(props: { readonly session: MountedSession }) {
  const ctx = usePlugin<typeof definition>()

  const draft = ctx.storage.store("draft", {
    schema: Schema.Struct({ text: Schema.String }),
    initial: { text: "" },
    scope: { server: props.session.server.id, directory: props.session.directory },
  })

  return <p>{draft.value?.text}</p>
}
```

- `scope: "global"` 是默认值，为整个应用保留一个值。
- `scope: { server, directory? }` 为每个服务器保留一个值，或为服务器上的每个工作区目录保留一个值。
- `scope: { session }` 为每个会话保留一个值；当会话移动到新目录时会重新打开。
- 运行时存储的 `value` 在加载完成前为 `undefined`。
- `ctx.storage.memory(key, { initial })` 保留窗口本地状态，该状态在插件重新加载后仍然存在，但窗口重新加载后不会保留。
- `ctx.storage.remove(key, { scope, from })` 删除该值，因此该 key 再次读取时返回 `initial`。

#### 参考

```ts
interface Storage {
  store(key: string, options: StoreOptions): Persisted<T>
  memory(key: string, options: { initial: T }): [Store<T>, (mutation: (draft: T) => void) => void]
  remove(key: string, options?: { scope?: StorageScope; from?: string | string[] }): void
}

interface StoreOptions {
  schema: Schema
  initial: T
  scope?: StorageScope
  from?: string | string[]
}

type StorageScope = "global" | { server: string; directory?: string } | { session: SessionRef }
```

## 响应式原语

相比原始的 `createEffect`、`createRenderEffect` 和 `createComputed`，更推荐使用这些辅助函数。它们遵循插件的生命周期及其依赖项的重启，而手写 effect 往往容易在这方面出错。

### createKeyed

`createKeyed(source, fn, { otherwise?, equals? })` 为每个 key 在一个全新的 owner 中运行 `fn`：`ctx.use` 访问器的每个活跃生成，或普通访问器的每个值。在 `fn` 内部注册的任何内容都会随该次运行结束而结束。

```tsx
import { onCleanup } from "solid-js"
import { createKeyed, usePlugin, type SessionScreen } from "@opencode/plugin/gui"
import { Changes } from "@opencode/plugin/gui/review"

function ChangedFiles(props: { readonly screen: SessionScreen }) {
  const ctx = usePlugin()

  // Each active generation of Changes keeps this view's changes loaded; the watch ends with it.
  createKeyed(ctx.use(Changes), (changes) => onCleanup(changes.watch(props.screen, "files")))

  return <FileMarkers screen={props.screen} />
}
```

- 当 source 没有 key 时运行 `otherwise`：未激活的 `Live` 访问器，或值为 `undefined`、`null` 或 `false` 的普通访问器。
- `equals` 判断普通访问器的新值是否为同一个 key，从而不再运行 `fn`。当 source 每次都构建新对象时使用它。`Live` 访问器始终按生成来键控。

#### 参考

```ts
function createKeyed<T>(
  source: () => Live<T> | T,
  fn: (value: T) => void,
  options?: { otherwise?(): void; equals?(previous: T, next: T): boolean },
): void
```

### createLatest

`createLatest(source, (value, signal) => promise)` 在 `source` 变化时发起请求，中止过期的请求，并且从不挂起。

```ts
const summary = createLatest(
  () => ctx.sessions.current()?.directory,
  (directory, signal) => fetchSummary(directory, signal),
)
const text = () => summary.latest ?? ""
```

- `latest` 是上一次的结果，在较新的请求运行期间仍然保留。首次请求之前为 `undefined`。
- 当针对当前值的请求正在进行时，`loading` 为 `true`。
- `error` 是当前请求的拒绝原因（如有）。

#### 参考

```ts
function createLatest<S, T>(
  source: () => Live<S> | S,
  fetch: (value: S, signal: AbortSignal) => Promise<T>,
): { latest: T | undefined; loading: boolean; error: unknown }
```

### createVisitState

`createVisitState(initial)` 创建一个 `[value, setValue]` 信号，每当用户离开会话再返回时重置。

```ts
const [expanded, setExpanded] = createVisitState(false)
```

#### 参考

```ts
function createVisitState<T>(initial: T): [value: () => T, set: (next: T) => void]
```

### usePanel 与 useDrawer

`usePanel()` 读取所在的面板框架，在面板渲染之外会抛出异常。`useDrawer()` 返回围绕某个贡献项的移动端抽屉，不在其中时返回 `undefined`。

```ts
const panel = usePanel()
const drawer = useDrawer()
const compact = () => panel.placement() === "mobile"
const close = () => drawer?.close()
```

- `placement()` 在侧边区域为 `"side"`，在窄屏视图中为 `"mobile"`。
- 当区域打开且此标签页被选中时，`visible()` 为 `true`。当区域播放关闭动画时，`present()` 保持为 `true`。
- `reserve()` 用于在头部末尾为宿主的区域切换按钮留出空间。
- `sidebar` 是所有侧边面板共享的内部侧边栏偏好设置。带侧边栏的面板会渲染自己的切换按钮。
- `drawer.open(view)` 用内容替换抽屉的视图，并带有一个返回控件。

#### 参考

```ts
function usePanel(): PanelFrame
function useDrawer(): { close(): void; open(view: DrawerView): void } | undefined

interface PanelFrame {
  visible(): boolean
  present(): boolean
  placement(): "side" | "mobile"
  reserve(): boolean
  animate(): boolean
  open(): string[]
  sidebar: {
    opened(): boolean
    width(): number
    transition(): boolean
    resize(width: number): void
    toggle(): void
  }
}

interface DrawerView {
  title: string
  content: JSX.Element
  trigger: HTMLElement
}
```

## 应用契约

应用向每个插件提供这些契约。使用 `ctx.use(token)` 跟随某个契约，并在其不是 `active` 时进行处理，就像处理任何其他插件的契约一样。例如，`Browser` 在 Web 上为 `inactive`。

### 文件

`@opencode/plugin/gui/file` 导出应用的文件树和 **Open in** 按钮，以及 `FileViewer` 注册表。

```tsx
import { bindPlugin } from "@opencode/plugin/gui"
import { FileViewer, type FileViewerProps } from "@opencode/plugin/gui/file"

// A viewer for a kind of file the file view does not render itself.
ctx.add(FileViewer, {
  kinds: ["document"],
  View: bindPlugin((props: FileViewerProps) => <AcmeDoc bytes={props.bytes} onError={props.onError} />),
})
```

- **`FileTree`** 是一个契约。`Tree` 和 `List` 渲染带变更标记的虚拟化工作区文件树或列表。使用 `ctx.use(FileTree)` 读取它。树的 `labels` 会在文件夹名称后添加文本，例如其中的条目数。
- **`OpenInApp`** 是一个契约。`Button` 是会话工作区的桌面 **Open in** 按钮。
- **`FileViewer`** 是一个注册表。查看器列出其渲染的 `kinds`，可以通过 `problem` 拒绝字节，并渲染一个报告 `onDetails` 和 `onError` 的 `View`。

#### 参考

```ts
interface FileTree {
  Tree(props: FileTreeProps): JSX.Element
  List(props: FileListProps): JSX.Element
}

interface FileTreeProps {
  screen: SessionScreen
  session: MountedSession
  allowed: string[]
  kinds?: Map<string, ChangeKind>
  labels?: Map<string, string>
  active?: string
  onFileClick(path: string): void
}

interface FileListProps {
  screen: SessionScreen
  session: MountedSession
  files: string[]
  kinds?: Map<string, ChangeKind>
  active?: string
  highlighted?: string
  onFileClick(path: string): void
}

interface OpenInApp {
  Button(props: { screen: SessionScreen; session: MountedSession }): JSX.Element
}

interface FileViewer {
  kinds: ArtifactKind[]
  problem?(bytes: Uint8Array): string | undefined
  View: Component<FileViewerProps>
}

interface FileViewerProps {
  bytes: Uint8Array
  onDetails(details: string[]): void
  onError(reason?: string): void
}
```

### 审查变更

`@opencode/plugin/gui/review` 导出 `Changes`（应用对会话变更的视图）和 `ChangeKind`（`"add"`、`"del"` 或 `"mix"`）。

```ts
import { Changes } from "@opencode/plugin/gui/review"

const changes = ctx.use(Changes)

const count = () => {
  const live = changes()
  const session = ctx.sessions.current()

  return live.status === "active" && session ? live.value.diffs(session).length : 0
}
```

- `diffs(session)` 是当前审查模式的差异，`ready(session)` 在加载完成后为 `true`。两者都是响应式的。只有被路由的会话有变更；其他会话读取为空。
- `kinds(session)` 将每个变更的文件和目录映射到其 `ChangeKind`。
- `active(session)` 是审查面板显示的文件。
- `details(session)` 是会话目录中未提交的变更，与审查模式无关。
- `focus(session, path)` 在审查面板中显示一个文件，`open(session)` 显示所有变更。
- `watch(screen, source)` 在视图显示变更期间保持其加载状态，跨视图的会话切换。从面板或插槽输入中传入所属的 screen。它返回一个停止监视的函数；参见 [createKeyed](../../../README.md#createkeyed)。
- `tree` 监视是持久的变更列表：打开侧边区域会刷新它。`details` 监视加载 `details(session)`。

#### 参考

```ts
interface Changes {
  diffs(session: SessionRef): FileDiffInfo[]
  ready(session: SessionRef): boolean
  kinds(session: SessionRef): Map<string, ChangeKind>
  active(session: SessionRef): string | undefined
  details(session: SessionRef): FileDiffInfo[] | undefined
  focus(session: SessionRef, path: string): void
  open(session: SessionRef): void
  watch(screen: SessionScreen, source: "tree" | "files" | "details"): () => void
}

type ChangeKind = "add" | "del" | "mix"
```

### Browser

`@opencode/plugin/gui/browser` 导出 `Browser`，即会话的桌面浏览器窗格。

```ts
import { Browser } from "@opencode/plugin/gui/browser"

const session = ctx.sessions.current()
const live = ctx.use(Browser)()
const url = "http://localhost:3000"

if (session && live.status === "active" && live.value.canOpen(session, url)) live.value.open(session, url)
```

- 当会话有浏览器窗格时，`attached(session)` 为 `true`。
- 当工作区文件或 http(s) URL 可以在窗格中打开时，`canOpen(session, path?)` 为 `true`。
- `open(session, url)` 在会话的侧边面板中将 URL 作为浏览器标签页打开。
- `openFile(session, path)` 将工作区文件作为 `file://` 标签页打开。

#### 参考

```ts
interface Browser {
  attached(session: SessionRef): boolean
  canOpen(session: SessionRef, path?: string): boolean
  open(session: SessionRef, url: string): void
  openFile(session: SessionRef, path: string): void
}
```

## 主进程

在 OpenCode Desktop 上，插件的 `main` 设置会在 Electron 主进程中作为应用级单例运行一次。它可以完全访问 Node.js 内置模块、`electron` 以及主宿主 API。将其传递给插件 [`./gui-experimental` 文件](../../../README.md#define-the-gui-plugin) 中的 `Plugin.define`，放在窗口 `setup` 旁边或单独放置。

```tsx title="src/gui.tsx"
import { Schema } from "effect"
import { powerSaveBlocker } from "electron"
import { Plugin } from "@opencode/plugin/gui"
import { KeepAwake } from "./gui/contract"

export default Plugin.define({
  main(ctx) {
    const stored = ctx.storage.store("keepScreenActive", { schema: Schema.Boolean, initial: false })
    let blockerId: number | undefined

    const release = () => {
      if (blockerId === undefined) return
      powerSaveBlocker.stop(blockerId)
      blockerId = undefined
    }

    const setActive = (enabled: boolean) => {
      if (enabled && blockerId === undefined) blockerId = powerSaveBlocker.start("prevent-display-sleep")
      if (!enabled) release()
      stored.set(enabled)
    }

    if (stored.value) setActive(true)

    ctx.provide(KeepAwake, {
      screenActive: () => blockerId !== undefined && powerSaveBlocker.isStarted(blockerId),
      setScreenActive: (enabled) => setActive(enabled),
    })

    return release
  },
})
```

在窗口中，`electron` 是一个惰性占位符，因此在共享的 `./gui-experimental` 文件中导入是安全的。参见 [One file, two processes](../../../README.md#one-file-two-processes)。
## 主进程上下文

`main` 接收一个 `MainContext`。与窗口的 `setup` 不同，`main` 可以是 `async`，并且可以返回一个清理函数，或 resolve 为清理函数。

```ts
main(ctx) {
  ctx.log.write("info", "acme started", { version: ctx.app.version })
}
```

- `ctx.options`、`ctx.client` 和 `ctx.app` 是[共享上下文](../../../README.md#shared-context)。在 `main` 中，`ctx.app.platform` 始终为 `"desktop"`。
- `ctx.storage.store(key, { schema, initial })` 会在插件的命名空间中同步打开一个 store。其 `value` 始终有定义，且每次 `set` 或 `update` 都会在返回前到达数据库。`ctx.storage.remove(key)` 会删除该值。
- 当插件被禁用、重新加载或移除，或者应用退出时，`ctx.signal` 会中止。此时 `ctx.onCleanup(fn)` 会运行 `fn`；参见[生命周期与清理](../../../README.md#lifetimes-and-cleanup)。
- `ctx.provide` 会在插件 id 下实现一个 `Ipc`；参见[定义并提供一个 Ipc](../../../README.md#define-and-provide-an-ipc)。
- `ctx.add` 会向主进程注册表（例如 [`MenubarItem`](../../../README.md#native-app-menu)）添加项。
- `ctx.windows` 列出应用的窗口，并在窗口打开或关闭时进行报告。
- `ctx.embeds` 会将 `WebContentsView` 放入窗口布局中；参见[嵌入式 Web 视图](../../../README.md#embedded-web-views)。
- `ctx.serverEndpoints.get(id)` 返回服务器的 URL 和凭据。桌面应用自身的服务器为 `"sidecar"`。
- `ctx.cli` 描述桌面应用运行的 OpenCode CLI。
- `ctx.log.write` 写入桌面日志文件。

#### 参考

`@opencode/plugin/gui/main` 将下面的 `MainStorage` 和 `MainEmbeds` 分别导出为 `Storage` 和 `Embeds`。

```ts
interface MainContext {
  id: string
  options: PluginOptions
  client: OpenCodeClient
  app: App
  signal: AbortSignal
  onCleanup(fn: Cleanup): void
  storage: MainStorage
  provide<S extends IpcSpec>(token: Ipc<S>, impl: IpcImpl<S>): IpcProvider<S>
  add<T>(registry: Registry<T>, item: () => T | undefined): Cleanup
  add<T>(registry: Registry<T>, item: T): Cleanup
  list<T>(registry: Registry<T>): T[]
  t(key: string, params?: Record<string, string | number | boolean>): string
  plural(key: string, count: number, params?: Record<string, string | number | boolean>): string
  windows: Windows
  embeds: MainEmbeds
  serverEndpoints: { get(id: string): ServerEndpoint | undefined }
  cli: { version: string; command: string[]; binary?: string; development: boolean }
  log: { write(level: "debug" | "info" | "warn" | "error", message: string, data?: Record<string, unknown>): void }
}

interface MainStorage {
  store(key: string, options: { schema: Schema; initial: T }): Persisted<T, T>
  remove(key: string): void
}

interface Windows {
  get(id: number): BrowserWindow | undefined
  list(): BrowserWindow[]
  focused(): BrowserWindow | undefined
  on(event: "open" | "close", handler: (window: BrowserWindow) => void): Cleanup
}

interface ServerEndpoint {
  id: string
  url: string
  headers: Record<string, string>
  sameMachine: boolean
  password?: string
}
```

## 定义并提供一个 Ipc

一个 `Ipc` 规范可以声明每个窗口的 `state`、可调用的 `methods` 以及推送的 `events`。Effect 的 `Schema` 会验证并编码每个跨桥传递的值。

```ts title="src/gui/contract.ts"
import { Schema } from "effect"
import { Ipc } from "@opencode/plugin/gui"

export const Counter = Ipc.define({
  id: "acme.counter",
  state: Schema.Struct({ count: Schema.Number }),
  methods: {
    increment: {
      input: Schema.Number,
      output: Schema.Number,
    },
    reset: {},
  },
  events: {
    overflow: Schema.Struct({ limit: Schema.Number }),
  },
})
```

- id 是你的插件 id，或以插件 id 开头，例如 `acme.counter`。对于任何其他 id，`main` 中的 `ctx.provide` 和窗口中的 `ctx.main` 都会抛出异常。
- 对于不接受参数的方法，省略 `input`；对于不返回任何内容的方法，省略 `output`。

#### 参考

```ts
interface IpcSpec {
  id: string
  state?: Schema
  methods: Record<string, { input?: Schema; output?: Schema }>
  events?: Record<string, Schema>
}
```

### 在 main 中实现 provider

每个方法接收解码后的输入和一个 `Caller`（`{ window, signal }`）。当 `state` 变化时，调用 `provider.changed(window?)` 将新快照推送给已订阅的窗口；或调用 `provider.emit(name, payload, window?)` 发送事件。

```ts title="src/gui/main.ts"
import type { Plugin } from "@opencode/plugin/gui"
import { Counter } from "./contract"

export const main: Plugin.MainSetup = (ctx) => {
  const counts = new Map<number, number>()

  const provider = ctx.provide(Counter, {
    state: (window: number) => ({ count: counts.get(window) ?? 0 }),
    increment: (step, caller) => {
      const next = (counts.get(caller.window) ?? 0) + step
      counts.set(caller.window, next)
      provider.changed(caller.window)

      if (next > 100) provider.emit("overflow", { limit: 100 }, caller.window)

      return next
    },
    reset: (_input, caller) => {
      counts.set(caller.window, 0)
      provider.changed(caller.window)
    },
  })
}
```

- 带有 `state` 的规范还需要在实现中提供 `state(window)`。当窗口订阅时以及每次 `changed` 时，主进程都会读取它。
- 抛出异常的方法会使窗口的调用被拒绝。
- 省略 `window` 时，`changed` 和 `emit` 会触达每个窗口。
- `dispose()` 会提前撤回 `Ipc`。窗口会看到它处于 `pending` 状态，并且 `ctx.main` 调用会等待，直到插件再次提供它或停止。插件停止时，宿主也会撤回它。

#### 参考

```ts
type IpcImpl<S extends IpcSpec> = {
  [Name in keyof S["methods"]]: (input: Input<Name>, caller: Caller) => Output<Name> | Promise<Output<Name>>
} & { state(window: number): State }

interface Caller {
  window: number
  signal: AbortSignal
}

interface IpcProvider<S extends IpcSpec> {
  changed(window?: number): void
  emit(name: keyof S["events"], data: EventData, window?: number): void
  dispose(): void
}
```

### 在窗口中使用 Ipc

在窗口中，`ctx.main(Counter)` 返回你的 `main` 所提供的 `Ipc` 的客户端。没有 `input` schema 的方法只接受可选的 `{ signal }` 调用选项。不要将 `undefined` 作为其第一个参数传入。

```tsx title="src/gui/window.tsx"
import { Command, type Plugin } from "@opencode/plugin/gui"
import { Counter } from "./contract"
import type { definition } from "./definition"

export const setup: Plugin.Setup<typeof definition> = (ctx) => {
  const counter = ctx.main(Counter)

  // Follows main across restarts; removed when the plugin stops.
  counter.on("overflow", (data) => console.log(`Counter exceeded ${data.limit}`))

  ctx.add(Command, () => ({
    id: "increment",
    title: ctx.t("command.increment"),
    enabled: ctx.app.platform === "desktop",
    run: async () => {
      await counter.increment(1, { signal: ctx.signal })
      await counter.reset({ signal: ctx.signal })
    },
  }))
}
```

- 调用会在 `main` 启动期间等待。当 `main` 无法应答时，调用会被拒绝：在 Web 上、插件的 `main` 关闭或失败期间，或方法抛出异常时。请在用户需要反馈的位置捕获该拒绝。
- `state()` 和 `on()` 会在 `main` 重启后继续跟随。监听器会随当前所有者结束，否则随插件结束。
- 对于使用同一 token 的每次调用，`ctx.main` 都返回同一个客户端。

使用 `client.state()` 读取此窗口的 `state`。在第一个快照到达之前，它为 `undefined`，并在 `main` 每次调用 `changed` 时更新。

```tsx
const count = () => ctx.main(Counter).state()?.count ?? 0
```

#### 参考

```ts
type IpcClient<S extends IpcSpec> = {
  [Name in keyof S["methods"]]: S["methods"][Name] extends { input: Schema }
    ? (input: Input<Name>, options?: { signal?: AbortSignal }) => Promise<Output<Name>>
    : (options?: { signal?: AbortSignal }) => Promise<Output<Name>>
} & {
  state(): State | undefined
  on(name: keyof S["events"], listener: (data: EventData) => void): Cleanup
}
```

在 `src/gui.tsx` 中使用两个 setup 定义插件：`Plugin.define({ ...definition, setup, main })`。

### 其他插件

另一个插件会通过 `ctx.use(Counter)` 跟随你的 `Ipc`，就像遵循契约一样。当它处于 `active` 状态时，其值就是同一个 `IpcClient`。

```ts
const counter = ctx.use(Counter)

const count = () => {
  const live = counter()

  return live.status === "active" ? (live.value.state()?.count ?? 0) : 0
}
```

- 在 Web 上，每个 `Ipc` 都处于 `inactive` 状态，因为那里没有主进程运行。

## 原生应用菜单

`main` 使用来自 `@opencode/plugin/gui/main` 的 `MenubarItem`，将菜单项添加到原生菜单（macOS 应用菜单，以及 File、Edit、View、Go、Window 和 Help）和 Windows 与 Linux 上的应用内菜单：

```ts
import { MenubarItem } from "@opencode/plugin/gui/main"

ctx.add(
  MenubarItem,
  (): MenubarItem => ({
    menu: "help",
    id: "diagnostics",
    after: "logs.export",
    label: ctx.t("menu.diagnostics"),
    enabled: () => true,
    run: (focusedWindow) => {
      focusedWindow?.webContents.focus()
    },
  }),
)
```

- `after` 指定该项跟随的菜单项：可以是通过 id 指定的本插件菜单项之一，或通过 command 指定的内置项，否则通过 action，再否则通过 role，例如 `logs.export`、`edit.copy` 或 `about`。当没有任何匹配时，该项会放在菜单末尾。
- `app` 项仅出现在 macOS 上。
- `run` 接收当前聚焦的窗口（如果有）。
- 主进程每次构建菜单时都会读取该函数，因此标签会跟随语言变化。

#### 参考

```ts
interface MenubarItem {
  menu: "app" | "file" | "edit" | "view" | "go" | "window" | "help"
  id: string
  label: string
  after?: string
  enabled?(): boolean
  run(window: BrowserWindow | undefined): void
}
```

## 嵌入式 Web 视图

要在面板中嵌入一个隔离的 `WebContentsView`，请在 `main` 中创建它，并从窗口渲染其区域。

```ts title="src/gui/main.ts"
import { type BrowserWindow, WebContentsView } from "electron"
import type { Plugin } from "@opencode/plugin/gui"

export const main: Plugin.MainSetup = (ctx) => {
  const attach = (window: BrowserWindow) => {
    const view = new WebContentsView()
    const embed = ctx.embeds.create(view, window)
    void view.webContents.loadURL("https://acme.example")
    embed.show(true)
    // Send embed.id to the window over your Ipc.
  }
  ctx.windows.list().forEach(attach)
  ctx.windows.on("open", attach)
}
```

```tsx title="src/gui/pane.tsx"
<ctx.embeds.View id={embedId} visible radius={8} />
```

- `"open"` 仅对之后打开的窗口触发，因此请先对 `ctx.windows.list()` 中的窗口执行附加。
- 窗口会将 embed 的 `id` 传给 `ctx.embeds.View` 和 `ctx.embeds.capture`。
- `show(visible)` 是页面侧的可见性控制：仅当窗口对其进行布局且 `show(true)` 保持时，视图才会显示。
- 当视图出现在屏幕上或离开屏幕时，`on("visible", handler)` 会运行，包括窗口在其位置绘制静态画面时。
- `capture()` 返回页面的静态画面；当视图隐藏时返回 `undefined`。
- `dispose()` 会从窗口中移除视图，但不会关闭其页面；使用完毕后，请调用 `view.webContents.close()`。插件消失时，宿主也会释放该 embed。
- 在窗口中，`View` 会用 embed 填充其区域。宿主会使视图的边界、缩放、圆角和对话框遮挡保持同步，并在窗口隐藏或对话框打开时隐藏它。
- `frozen` 会在实时视图的位置绘制静态画面，因此 DOM 内容可以浮动在其上方。`radius` 会使底部边角变圆，`background` 是边角显示的颜色。
- `page` 是 embed 显示的内容，例如其 URL。面板移动时，宿主会在其位置绘制 embed 的静态画面，并丢弃在 `page` 为其他值时拍摄的静态画面。
- 窗口的 `capture(id)` 返回 JPEG 静态画面；当 embed 隐藏时返回 `undefined`，在 Web 上则始终返回 `undefined`。

#### 参考

```ts
interface MainEmbeds {
  create(view: WebContentsView, window: BrowserWindow): Embed
}

interface Embed {
  id: string
  show(visible: boolean): void
  on(event: "visible", handler: (visible: boolean) => void): Cleanup
  capture(): Promise<NativeImage | undefined>
  dispose(): void
}

interface Embeds {
  View(props: EmbedProps): JSX.Element
  capture(id: string): Promise<Uint8Array | undefined>
}

interface EmbedProps {
  id: string | undefined
  visible: boolean
  frozen?: boolean
  page?: string
  radius?: number
  background?: string
  class?: string
  children?: JSX.Element
}
```
## Live 依赖与失败处理

`ctx.use(token)` 返回一个响应式 `Live<T>` 的访问器：即提供该 token 的插件的状态。你的
插件在该 provider 关闭时仍会继续运行，因此要处理非 `active` 的状态。任何控件都不应失效，
任何加载指示器都不应永远旋转。

```ts
import { Browser } from "@opencode/plugin/gui/browser"

const browser = ctx.use(Browser)

ctx.add(Command, () => {
  const live = browser()
  const session = ctx.sessions.current()

  return {
    id: "preview",
    title: ctx.t("command.preview"),
    enabled: live.status === "active" && !!session,
    run: () => {
      if (live.status === "active" && session) live.value.open(session, "http://localhost:3000")
    },
  }
})
```

- **`pending`：** provider 尚未启动，例如其插件正在加载或重启。显示加载
  状态，或隐藏可选控件。
- **`active`：** provider 正在运行，`value` 是其契约或 `Ipc` 客户端。`generation` 统计激活次数，因此
  重启后的 provider 会带着新的 `generation` 返回。
- **`inactive`、`disabled`：** provider 已关闭、不存在，或在此平台上不可用，因为在 Web 上每个
  `Ipc` 都是如此。显示不可用状态，或省略该控件。
- **`inactive`、`failed`：** provider 的 setup 抛出了错误。显示不可用状态。
- 你自己的 `main` 没有 `Live` 状态。通过 [`ctx.main`](../../../README.md#use-the-ipc-in-a-window) 发起的调用会在其启动期间等待，并在
  无法应答时拒绝。

#### 参考

```ts
type Live<T> =
  | { status: "pending" }
  | { status: "active"; value: T; generation: number }
  | { status: "inactive"; reason: "disabled" | "failed" }
```

## 生命周期与清理

通过 `ctx` 注册的所有内容（`ctx.add`、`ctx.provide`、`ctx.dialogs.open`、`ctx.embeds.create` 以及 `Ipc`
事件监听器）都会在其所属作用域结束时被撤销：

- 在组件或 `createKeyed` 回调内部，注册会在该组件或 `createKeyed` 运行实例被销毁时结束。
- 在 `setup` 顶层，注册会在插件被禁用、重新加载或移除，或其窗口关闭时结束。
- 在 `main` 中，注册会在插件被禁用、重新加载或移除，或应用退出时结束。embed 也会在其窗口关闭时结束。

对于其他资源，例如定时器或 socket，请从 setup 返回一个清理函数。它会在同一时间运行。

- **窗口 `setup`** 不能是 `async`，因为它在 Solid owner 下运行。返回清理函数，或使用
  `onCleanup` 或 `ctx.signal`。
- **`main`** 可以是 `async`。返回清理函数，或 resolve 为清理函数，或使用 `ctx.onCleanup(fn)`。

### 窗口 setup

窗口 `setup` 必须是同步的。请在 `createKeyed` 或 `createLatest` 内启动异步工作。

```tsx title="src/gui.tsx"
import { Command, createKeyed, Plugin } from "@opencode/plugin/gui"
import { Changes } from "@opencode/plugin/gui/review"

export default Plugin.define({
  i18n: { en: { changes: "Show changes" } },
  setup(ctx) {
    // Runs once per active generation of Changes; the command is withdrawn with it.
    createKeyed(ctx.use(Changes), (changes) => {
      ctx.add(Command, () => ({
        id: "changes",
        title: ctx.t("changes"),
        run: () => {
          const session = ctx.sessions.current()

          if (session) changes.open(session)
        },
      }))
    })

    const timer = setInterval(() => console.log("still here"), 60_000)

    return () => clearInterval(timer)
  },
})
```

### main setup

`main` 可以是 `async`。对于它打开的资源，返回清理函数，或 resolve 为清理函数，或通过
`ctx.onCleanup(fn)` 注册清理函数。

```ts
async main(ctx) {
  const socket = await connect(ctx.options)

  ctx.onCleanup(() => socket.close())
}
```

- `ctx.onCleanup` 会在插件被禁用、重新加载或移除，或应用退出时运行其函数，后注册的先运行。如果插件已经不存在，
  它会立即运行函数。
- 在 `await` 之后，如果 `ctx.signal` 已中止，请在注册或更改任何内容之前返回。
- `async` 清理会推迟退出，直到其 settle，最长 3 秒。
