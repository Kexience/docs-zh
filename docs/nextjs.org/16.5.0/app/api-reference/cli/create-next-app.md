---
source_url: https://nextjs.org/docs/app/api-reference/cli/create-next-app
source_hash: sha256:3739f1b8ffddeb580daaa5274e4211882ed541721a2b9595f5aca86a4b958c93
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# create-next-app

`create-next-app` CLI 允许你使用默认模板或来自公共 GitHub 仓库的[示例](https://github.com/vercel/next.js/tree/canary/examples)创建新的 Next.js 应用。这是上手 Next.js 最简单的方式。

基本用法：

**pnpm**

```bash
pnpm create next-app [project-name] [options]
```

**npm**

```bash
npx create-next-app@latest [project-name] [options]
```

**yarn**

```bash
yarn create next-app [project-name] [options]
```

**bun**

```bash
bun create next-app [project-name] [options]
```

## 参考

可以使用以下选项：

| 选项                                    | 描述                                                              |
| --------------------------------------- | ----------------------------------------------------------------- |
| `-h` 或 `--help`                        | 显示所有可用选项                                                  |
| `-v` 或 `--version`                     | 输出版本号                                                        |
| `--no-*`                                | 取反默认选项。例如 `--no-ts`                                      |
| `--ts` 或 `--typescript`                | 初始化为 TypeScript 项目（默认）                                  |
| `--js` 或 `--javascript`                | 初始化为 JavaScript 项目                                          |
| `--tailwind`                            | 使用 Tailwind CSS 配置初始化（默认）                              |
| `--react-compiler`                      | 启用 React Compiler 初始化                                        |
| `--cache-components`                    | 启用 Cache Components 初始化（App Router 的默认值）               |
| `--eslint`                              | 使用 ESLint 配置初始化                                            |
| `--biome`                               | 使用 Biome 配置初始化                                             |
| `--no-linter`                           | 跳过 linter 配置                                                  |
| `--app`                                 | 初始化为 App Router 项目                                          |
| `--api`                                 | 初始化一个仅包含路由处理器的项目                                  |
| `--src-dir`                             | 在 `src/` 目录内初始化                                            |
| `--rspack`                              | 启用 Rspack 作为打包器                                            |
| `--import-alias <alias-to-configure>`   | 指定要使用的导入别名（默认 "@/\*"）                               |
| `--empty`                               | 初始化空项目                                                      |
| `--use-npm`                             | 明确告诉 CLI 使用 npm 引导应用                                    |
| `--use-pnpm`                            | 明确告诉 CLI 使用 pnpm 引导应用                                   |
| `--use-yarn`                            | 明确告诉 CLI 使用 Yarn 引导应用                                   |
| `--use-bun`                             | 明确告诉 CLI 使用 Bun 引导应用                                    |
| `-e` 或 `--example [name] [github-url]` | 用于引导应用的示例                                                |
| `--example-path <path-to-example>`      | 单独指定示例的路径                                                |
| `--reset-preferences`                   | 明确告诉 CLI 重置所有已存储的偏好设置                             |
| `--skip-install`                        | 明确告诉 CLI 跳过安装依赖包                                       |
| `--disable-git`                         | 明确告诉 CLI 禁用 git 初始化                                      |
| `--agents-md`                           | 包含 `AGENTS.md` 以指导编码代理（默认）                           |
| `--agent-feedback`                      | 准备匿名化的 Next.js 反馈供你审阅                                 |
| `--no-agent-feedback`                   | 不准备匿名化的 Next.js 反馈供你审阅                               |
| `--yes`                                 | 对所有选项使用之前的偏好设置或默认值                              |

## 示例

### 使用默认模板

要使用默认模板创建新应用，请在终端中运行以下命令：

**pnpm**

```bash
pnpm create next-app
```

**npm**

```bash
npx create-next-app@latest
```

**yarn**

```bash
yarn create next-app
```

**bun**

```bash
bun create next-app
```

安装过程中，你会看到以下提示：

```txt title="Terminal"
What is your project named? my-app
Would you like to use the recommended Next.js defaults?
    Yes, use recommended defaults - TypeScript, ESLint, No React Compiler, Tailwind CSS, No src/ directory, Cache Components, AGENTS.md, Agent feedback
    No, reuse previous settings
    No, customize settings - Choose your own preferences
```

如果你选择 `customize settings`，会看到以下提示：

```txt title="Terminal"
Would you like to use TypeScript? No / Yes
Which linter would you like to use? ESLint / Biome / None
Would you like to use React Compiler? No / Yes
Would you like to use Tailwind CSS? No / Yes
Would you like your code inside a `src/` directory? No / Yes
Would you like to use Cache Components? No / Yes
Would you like to customize the import alias (`@/*` by default)? No / Yes
What import alias would you like configured? @/*
Would you like to include AGENTS.md to guide coding agents to write up-to-date Next.js code? No / Yes
Would you like to help improve Next.js by letting agents prepare anonymized feedback for your review as you code? (Disable anytime with `experimental.agentFeedback: false`.) No / Yes
```

在提示之后，`create-next-app` 会创建以你项目名称命名的文件夹，并安装所需的依赖。

### Linter 选项

**ESLint**：传统且最流行的 JavaScript linter。包含来自 `@next/eslint-plugin-next` 的 Next.js 专用规则。

**Biome**：一个快速、现代的 linter 和格式化工具，融合了 ESLint 和 Prettier 的功能。内置 Next.js 和 React 领域支持，以获得最佳性能。

**None**：完全跳过 linter 配置。你随时可以之后再添加 linter。

回答完提示后，就会用你选择的配置创建新项目。

### 使用官方 Next.js 示例

要使用官方 Next.js 示例创建新应用，请使用 `--example` 标志。例如：

**pnpm**

```bash
pnpm create next-app --example [example-name] [your-project-name]
```

**npm**

```bash
npx create-next-app@latest --example [example-name] [your-project-name]
```

**yarn**

```bash
yarn create next-app --example [example-name] [your-project-name]
```

**bun**

```bash
bun create next-app --example [example-name] [your-project-name]
```

你可以在 [Next.js 仓库](https://github.com/vercel/next.js/tree/canary/examples)中查看所有可用示例的列表以及设置说明。

### 使用任意公共 GitHub 示例

要使用任意公共 GitHub 示例创建新应用，请将 GitHub 仓库的 URL 与 `--example` 选项一起使用。例如：

**pnpm**

```bash
pnpm create next-app --example "https://github.com/.../" [your-project-name]
```

**npm**

```bash
npx create-next-app@latest --example "https://github.com/.../" [your-project-name]
```

**yarn**

```bash
yarn create next-app --example "https://github.com/.../" [your-project-name]
```

**bun**

```bash
bun create next-app --example "https://github.com/.../" [your-project-name]
```
