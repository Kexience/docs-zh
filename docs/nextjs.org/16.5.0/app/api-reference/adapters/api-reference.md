---
source_url: https://nextjs.org/docs/app/api-reference/adapters/api-reference
source_hash: sha256:6ece61e35a7f7b3e203ecee7c8476f15857cc0a8764f2a9a8fc8aa30bfba2b70
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# API 参考

## `async modifyConfig(config, context)`

对于任何加载 `next.config.js` 文件的 CLI 命令都会调用，以允许修改配置。

**参数：**

- `config`：完整的 Next.js 配置对象
- `context.phase`：当前构建阶段（参见[阶段](../config/next-config-js.md#phase)）
- `context.nextVersion`：正在使用的 Next.js 版本
- `context.projectDir`：Next.js 项目目录的绝对路径

**返回：** 修改后的配置对象（可以是异步的）

## `getCapabilities(context)`

在 Next.js 创建适配器输出之前调用，用于声明部署目标支持哪些能力。该 hook 是可选的，并且是同步的。

**参数：**

- `context.config`：最终的 Next.js 配置（已应用 `modifyConfig`）

**返回：** 一个包含以下可选能力的对象。省略某项能力或将其设为 `false`，会保持默认的输出行为。

- `supportsHtmlLimitedBotPrerenders`：部署目标在提供预渲染页面时会遵循所配置的 [`htmlLimitedBots`](../config/next-config-js/htmlLimitedBots.md) 模式，因此匹配的用户代理会在初始 HTML 的 `<head>` 中收到完整的元数据。Next.js 随后会在[预渲染输出](./output-types.md#prerenders-outputsprerenders)的 `config.bypassFor` 中省略该用户代理条件。
- `supportsPrerenderMethodBypass`：部署目标支持预渲染缓存绕过规则中的 HTTP 方法条件。Next.js 随后会将 `config.bypassFor` 中的服务器操作请求头条件和 multipart 条件替换为一个 `{ type: 'method', value: 'POST' }` 条件。

## `async onBuildComplete(context)`

在构建过程完成后调用，携带有关路由和输出的详细信息。

**参数：**

- `context.routing`：包含 Next.js 路由阶段和元数据的对象
  - `routing.beforeMiddleware`：在中间件之前执行的路由（包括请求头和重定向处理）
  - `routing.middlewareMatchers`：本次构建的中间件匹配器定义，用于判断给定请求是否应调用中间件
  - `routing.beforeFiles`：在文件系统路由匹配之前检查的重写路由
  - `routing.afterFiles`：在文件系统路由匹配之后检查的重写路由
  - `routing.dynamicRoutes`：动态路由匹配表
  - `routing.onMatch`：匹配成功后应用的路由（例如不可变静态资源的缓存请求头）
  - `routing.fallback`：最终的重写回退路由
  - `routing.shouldNormalizeNextData`：匹配期间是否应规范化 `/_next/data/<buildId>/...` URL
  - `routing.rsc`：用于 React 服务器组件路由行为的路由元数据
- `context.outputs`：按类型组织的所有构建输出的详细信息
- `context.projectDir`：Next.js 项目目录的绝对路径
- `context.repoRoot`：检测到的仓库根目录的绝对路径
- `context.distDir`：构建输出目录的绝对路径
- `context.config`：最终的 Next.js 配置（已应用 `modifyConfig`）
- `context.nextVersion`：正在使用的 Next.js 版本
- `context.buildId`：当前构建的唯一标识符
