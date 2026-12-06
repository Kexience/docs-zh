---
source_url: https://nextjs.org/docs/app/guides/local-development
source_hash: sha256:539e8bf965372961e17d29632f7667fa7f410887c6667210fbf65e0928b70306
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何优化本地开发环境

Next.js 的设计目标是提供出色的开发体验。随着应用增长，你可能会在本地开发时注意到编译时间变慢。本指南将帮助你定位并解决常见的编译期性能问题。

## 本地开发与生产环境

使用 `next dev` 的开发流程与 `next build` 和 `next start` 不同。

`next dev` 会在你打开或导航到某条路由时才编译该路由。这样你无需等待应用中的每条路由都编译完成就能启动开发服务器，既更快，也占用更少内存。运行生产构建还会应用其他优化，例如压缩文件、创建内容哈希，这些在本地开发中并不需要。

## 系统配置

### 1. 检查电脑的杀毒软件

杀毒软件会拖慢文件访问速度。这在 Windows 机器上更常见，但任何安装了杀毒工具的系统都可能遇到这个问题。

**在 Windows 上**，你可以把项目添加到 [Microsoft Defender 防病毒排除列表](https://support.microsoft.com/en-us/windows/virus-and-threat-protection-in-the-windows-security-app-1362f4cd-d71a-b52a-0b66-c2820032b65e#bkmk_threat-protection-settings)。

1. 打开 **“Windows 安全中心”** 应用，然后依次选择 **“病毒和威胁防护”** → **“管理设置”** → **“添加或删除排除项”**。
2. 添加一个 **“文件夹”** 排除项。选择你的项目文件夹。

或者，你可以启用并使用 [Dev Drive](#3-windows-use-dev-drive-or-wsl-2)，它会[使用 Microsoft Defender 的“性能模式”](https://learn.microsoft.com/en-us/windows/dev-drive/#understanding-security-risks-and-trust-in-relation-to-dev-drive)。

**在 macOS 上**，你可以在终端内禁用 [Gatekeeper](https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web)。

1. 在终端中运行 `sudo spctl developer-mode enable-terminal`。
2. 打开 **“系统设置”** 应用，然后依次选择 **“隐私与安全性”** → **“开发者工具”**。
3. 确保你的终端已列出并启用。如果你使用的是 iTerm 或 Ghostty 等第三方终端，请把它添加到列表中。
4. 重启终端。

![macOS 系统设置中“隐私与安全性”面板的截图](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/macos-gatekeeper-privacy-and-security.png)

![macOS 系统设置中“开发者工具”选项的截图](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/macos-gatekeeper-developer-tools.png)

如果你或你的雇主在系统上配置了其他杀毒方案，你应当检查这些产品的相关设置。

### 2. 避免常见的 Docker 陷阱

如果你在 Mac 或 Windows 上使用 Docker 进行开发，相比不使用 Docker 运行 Next.js，你可能会遇到明显更慢的性能。

这在生产环境中通常不是问题，当 Docker 原生运行在 Linux 上时也不是问题，因为项目文件不会跨越 Docker Desktop 的宿主机到虚拟机文件共享层。

当项目文件存储在 macOS 或 Windows 宿主机上，并通过 Docker Desktop 或类似工具挂载到容器中时，宿主机到虚拟机的文件共享层可能会延迟或无法传递文件系统事件。这可能导致[快速刷新](../../architecture/fast-refresh.md)耗时数秒甚至数分钟，而同一个应用在不使用 Docker 的宿主机上开发时更新却很快。

为获得最佳开发体验：

- 开发期间不使用 Docker 运行 Next.js（`npm run dev` 或 `pnpm dev`）。
- 把 Docker 留给生产部署和生产构建的测试。
- 如果必须在开发中使用 Docker，考虑在 Linux 机器或手动配置的虚拟机上原生运行 Docker。如果使用手动配置的虚拟机，请把源码移入虚拟机，而不要从宿主机共享。
- 如果你使用 Docker Desktop，可评估使用[同步文件共享](https://docs.docker.com/desktop/features/synchronized-file-sharing/)。与直接在宿主机上运行 Next.js 相比，同步文件共享仍会增加延迟，但可以在不诉诸轮询的情况下提升文件监听的可靠性。
- 不要用 `next.config.js` 中的 `watchOptions.pollIntervalMs` 来绕过快速刷新的问题。只把它作为最后的手段。轮询会显著增加延迟，并可能大幅提高 CPU 和 I/O 占用。

了解 [Docker 部署](../getting-started/deploying.md#docker)以用于生产环境。

### 3.（Windows）使用 Dev Drive 或 WSL 2

Windows 11 的 Dev Drive 功能使用另一种文件系统来提升常见开发工作流的性能。[Microsoft 提供了一份指南介绍如何配置](https://learn.microsoft.com/en-us/windows/dev-drive/)。

或者，Windows 提供了使用 [Windows Subsystem for Linux](https://learn.microsoft.com/en-us/windows/wsl/) 轻松搭建 Linux 虚拟机的方式。使用 WSL 2 你可能会获得更好的性能。

使用 WSL 2 时，请把项目目录存放在虚拟机内部的文件系统中（例如 `/home/$USER/project`），而不要放在 Windows 驱动器上（例如 `C:` 或 `/mnt/c`）。否则你会遇到更差的性能，并且开发中的文件更新可能无法正确反映。

## 提升应用开发性能

### 1. 更新 Next.js 并使用 Turbopack

确保你使用的是最新版本的 Next.js。每个新版本通常都包含性能改进。

Turbopack 现在是 Next.js 开发默认的打包工具，相比 webpack 带来了显著的性能提升。

**pnpm**

```bash
pnpm add next@latest
pnpm dev  # Turbopack is used by default
```

**npm**

```bash
npm install next@latest
npm run dev  # Turbopack is used by default
```

**yarn**

```bash
yarn add next@latest
yarn dev  # Turbopack is used by default
```

**bun**

```bash
bun add next@latest
bun dev  # Turbopack is used by default
```

如果你需要用 Webpack 代替 Turbopack，可以选择启用：

**pnpm**

```bash
pnpm dev --webpack
```

**npm**

```bash
npm run dev -- --webpack
```

**yarn**

```bash
yarn dev --webpack
```

**bun**

```bash
bun run dev --webpack
```

[进一步了解 Turbopack](https://nextjs.org/blog/turbopack-for-development-stable)。更多信息请参阅我们的[升级指南](./upgrading.md)和 codemods。

### 2. 检查你的导入

导入代码的方式会极大影响编译和打包时间。进一步了解[优化包打包](./package-bundling.md)，并探索 [Dependency Cruiser](https://github.com/sverweij/dependency-cruiser) 或 [Madge](https://github.com/pahen/madge) 等工具。

#### 图标库

像 `@material-ui/icons`、`@phosphor-icons/react` 或 `react-icons` 这样的库可能会导入数千个图标，即使你只使用其中几个。尽量只导入你需要的图标：

```jsx
// Instead of this:
import { TriangleIcon } from '@phosphor-icons/react'

// Do this:
import { TriangleIcon } from '@phosphor-icons/react/dist/csr/Triangle'
```

你通常可以在所用图标库的文档中找到该用哪种导入方式。这个示例遵循 [`@phosphor-icons/react`](https://www.npmjs.com/package/@phosphor-icons/react#import-performance-optimization) 的建议。

像 `react-icons` 这样的库包含许多不同的图标集。请选择一个图标集并坚持使用它。

例如，如果你的应用使用 `react-icons` 并导入了以下所有内容：

- `pi`（Phosphor Icons）
- `md`（Material Design Icons）
- `tb`（tabler-icons）
- `cg`（cssgg）

即使你只从每个图标集中导入一个图标，它们合起来也会是成千上万个编译器必须处理的模块。

#### 桶文件

“桶文件（barrel file）”是从其他文件导出许多条目的文件。它们可能拖慢构建，因为编译器需要解析它们，以便通过导入弄清楚模块作用域中是否存在副作用。

尽可能直接从具体文件导入。[进一步了解桶文件](https://vercel.com/blog/how-we-optimized-package-imports-in-next-js)以及 Next.js 中的内置优化。

#### 优化包导入

Next.js 可以自动优化某些包的导入。如果你使用的包采用了桶文件，请把它们添加到 `next.config.js` 中：

```jsx
module.exports = {
  experimental: {
    optimizePackageImports: ['package-name'],
  },
}
```

Turbopack 会自动分析导入并进行优化。它不需要这项配置。

### 3. 检查你的 Tailwind CSS 设置

如果你使用 Tailwind CSS，请确保配置正确。

一个常见错误是把 `content` 数组配置成包含 `node_modules` 或其他本不该扫描的大型文件目录。

Tailwind CSS 3.4.8 或更新版本会对可能拖慢构建的设置发出警告。

1. 在 `tailwind.config.js` 中，明确指定要扫描哪些文件：

   ```jsx
   module.exports = {
     content: [
       './src/**/*.{js,ts,jsx,tsx}', // Good
       // This might be too broad
       // It will match `packages/**/node_modules` too
       // '../../packages/**/*.{js,ts,jsx,tsx}',
     ],
   }
   ```

2. 避免扫描不必要的文件：

   ```jsx
   module.exports = {
     content: [
       // Better - only scans the 'src' folder
       '../../packages/ui/src/**/*.{js,ts,jsx,tsx}',
     ],
   }
   ```

### 4. 检查自定义 webpack 设置

如果你添加了自定义 webpack 设置，它们可能会拖慢编译。

请考虑本地开发是否真的需要它们。你可以选择只在生产构建中包含某些工具，或者探索使用默认的 Turbopack 打包工具并改为配置 [loader](../api-reference/config/next-config-js/turbopack.md#configuring-webpack-loaders)。

### 5. 优化内存占用

如果你的应用非常庞大，它可能需要更多内存。

[进一步了解如何优化内存占用](./memory-usage.md)。

### 6. 服务器组件与数据获取

对服务器组件的改动会导致整个页面在本地重新渲染，以显示新的改动，其中也包括为该组件获取新数据。

实验性的 `serverComponentsHmrCache` 选项允许你在本地开发中跨热模块替换（HMR）刷新缓存服务器组件中的 `fetch` 响应。这会带来更快的响应，并降低计费 API 调用的成本。

[进一步了解这个实验性选项](../api-reference/config/next-config-js/serverComponentsHmrCache.md)。

## 定位问题的工具

### 详细的 fetch 日志

使用 `next.config.js` 文件中的 `logging.fetches` 选项，查看开发过程中所发生事情的更详细信息：

```js
module.exports = {
  logging: {
    fetches: {
      fullUrl: true,
    },
  },
}
```

[进一步了解 fetch 日志](../api-reference/config/next-config-js/logging.md)。

### Turbopack 追踪

Turbopack 追踪是一个帮助你了解本地开发期间应用性能的工具。
它提供关于每个模块编译耗时以及它们之间关系的详细信息。

1. 确保你已安装最新版本的 Next.js。

2. 生成 Turbopack 追踪文件：

   **pnpm**

   ```bash
   pnpm dev --internal-trace
   ```

   **npm**

   ```bash
   npm run dev -- --internal-trace
   ```

   **yarn**

   ```bash
   yarn dev --internal-trace
   ```

   **bun**

   ```bash
   bun dev --internal-trace
   ```

3. 在应用中四处导航或修改文件以复现问题。

4. 停止 Next.js 开发服务器。

5. `.next-profiles` 文件夹中会出现一个名为 `trace-turbopack.bin` 的文件。

6. 你可以使用 `npx next internal trace [path-to-file]` 来解析该文件：

   ```bash
   npx next internal trace .next-profiles/trace-turbopack.bin
   ```

   在 `trace` 尚不可用的版本上，该命令名为 `turbo-trace-server`：

   ```bash
   npx next internal turbo-trace-server .next-profiles/trace-turbopack.bin
   ```

7. 追踪服务器运行后，你可以在 [https://trace.nextjs.org/](https://trace.nextjs.org/) 查看追踪结果。

8. 默认情况下，追踪查看器会聚合各段耗时。要查看每个单独的耗时，可以在查看器右上角从“Aggregated in order”切换到“Spans in order”。

> **Good to know：**
>
> 追踪文件位于项目根目录下的 `.next-profiles` 目录中。

### 仍有问题？

分享在 [Turbopack 追踪](#turbopack-tracing)一节中生成的追踪文件，并把它发布到 [GitHub Discussions](https://github.com/vercel/next.js/discussions) 或 [Discord](https://nextjs.org/discord)。
