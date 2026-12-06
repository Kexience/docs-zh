---
source_url: https://nextjs.org/docs/app/getting-started/deploying
source_hash: sha256:38b9000ee4eab745b65eae53e83d87551f42bce9c3f53b0192e815c6ddcf01e8
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 部署

Next.js 可以部署为 Node.js 服务器、Docker 容器、静态导出，或适配到不同平台上运行。

| 部署选项                | 特性支持                                                     |
| -------------------------------- | ------------------------------------------------------------------- |
| [Node.js 服务器](#nodejs-server) | 全部                                                                 |
| [Docker 容器](#docker)      | 全部                                                                 |
| [静态导出](#static-export)  | 有限                                                             |
| [适配器](#adapters)            | 视情况而定（[已验证](#verified-adapters)的适配器会运行测试套件） |

## Node.js 服务器

Next.js 可以部署到任何支持 Node.js 的提供商。请确保你的 `package.json` 中有 `"build"` 和 `"start"` 脚本：

```json title="package.json"
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start"
  }
}
```

然后运行 `npm run build` [构建你的应用](../guides/building.md)，运行 `npm run start` 启动 Node.js 服务器。该服务器支持所有 Next.js 特性。如有需要，你也可以切换为[自定义服务器](../guides/custom-server.md)。

Node.js 部署支持所有 Next.js 特性。了解如何针对你的基础设施[配置它们](../guides/self-hosting.md)。

### 模板

- [Flightcontrol](https://github.com/nextjs/deploy-flightcontrol)
- [Railway](https://github.com/nextjs/deploy-railway)
- [Replit](https://github.com/nextjs/deploy-replit)
- [Hostinger](https://github.com/hostinger/deploy-nextjs)

## Docker

Next.js 可以部署到任何支持 [Docker](https://www.docker.com/) 容器的提供商，包括 Kubernetes 这类容器编排系统或运行 Docker 的云提供商。关于容器化应用的最佳实践，请参阅 Docker 官方的 [Next.js](https://docs.docker.com/guides/nextjs) 和 [React.js](https://docs.docker.com/guides/reactjs) 指南。

Docker 部署支持所有 Next.js 特性。了解如何针对你的基础设施[配置它们](../guides/self-hosting.md)。

> **开发环境提示：**
>
> 虽然 Docker 非常适合生产部署，但在 Mac 和 Windows 上开发时，可以考虑使用本地开发（`npm run dev`）而不是 Docker，以获得更好的性能。[进一步了解如何优化本地开发](../guides/local-development.md)。

### 模板

以下示例展示了容器化 Next.js 应用的最佳实践：

- [Docker 独立输出](https://github.com/vercel/next.js/tree/canary/examples/with-docker) - 使用 `output: "standalone"` 部署 Next.js 应用，生成只包含所需运行时文件和依赖的极小化生产就绪 Docker 镜像。
- [Docker 导出输出](https://github.com/vercel/next.js/tree/canary/examples/with-docker-export-output) - 使用 `output: "export"` 部署完全静态的 Next.js 应用，生成优化后的 HTML 文件，可从轻量级容器或任何静态托管环境提供。
- [Docker 多环境](https://github.com/vercel/next.js/tree/canary/examples/with-docker-multi-env) - 针对开发、预发布和生产环境使用不同的环境变量管理各自的 Docker 配置。

此外，一些托管提供商也提供了部署 Next.js 的指南：

- [DigitalOcean](https://github.com/nextjs/deploy-digitalocean)
- [Fly.io](https://github.com/nextjs/deploy-fly)
- [Google Cloud Run](https://github.com/nextjs/deploy-google-cloud-run)
- [Render](https://github.com/nextjs/deploy-render)
- [SST](https://github.com/nextjs/deploy-sst)

## 静态导出

Next.js 允许你以静态站点或[单页应用（SPA）](../guides/single-page-applications.md)的形式起步，之后再按需升级以使用需要服务器的特性。

由于 Next.js 支持[静态导出](../guides/static-exports.md)，它可以部署并托管在任何能提供 HTML/CSS/JS 静态资源的 Web 服务器上，包括 AWS S3、Nginx 或 Apache 等工具。

以[静态导出](../guides/static-exports.md)方式运行**不**支持需要服务器的 Next.js 特性。[进一步了解](../guides/static-exports.md#unsupported-features)。

### 模板

- [GitHub Pages](https://github.com/nextjs/deploy-github-pages)

## 适配器

Next.js 可以适配到不同平台上运行，以支持各平台的基础设施能力。[部署适配器 API](../api-reference/config/next-config-js/adapterPath.md) 让平台可以自定义 Next.js 应用的构建与部署方式。

### 已验证的适配器

已验证的适配器是开源的，会运行完整的 [Next.js 兼容性测试套件](../api-reference/adapters/testing-adapters.md)，并托管在 [Next.js GitHub 组织](https://github.com/nextjs)下。Next.js 团队会在主版本发布前与这些平台协同测试。每个适配器的公开测试结果即将推出。[进一步了解已验证的适配器](../guides/deploying-to-platforms.md#verified-adapters)。

- [Vercel](https://vercel.com/docs/frameworks/full-stack/nextjs)
- [Bun](https://bun.com/docs/guides/ecosystem/nextjs)

Cloudflare 和 Netlify 正在基于适配器 API 构建已验证的适配器。在此期间，它们提供各自的 Next.js 集成（见下文）。

### 其他平台

以下平台提供各自的 Next.js 集成。这些集成并非基于公开的[适配器 API](../api-reference/config/next-config-js/adapterPath.md)，也未经过 Next.js 团队验证，因此特性支持和兼容性可能有所不同。详情请参阅各提供商的文档：

- [Appwrite Sites](https://appwrite.io/docs/products/sites/quick-start/nextjs)
- [AWS Amplify Hosting](https://docs.amplify.aws/nextjs/start/quickstart/nextjs-app-router-client-components)
- [Cloudflare](https://developers.cloudflare.com/workers/frameworks/framework-guides/nextjs)
- [Deno Deploy](https://docs.deno.com/examples/next_tutorial)
- [Firebase App Hosting](https://firebase.google.com/docs/app-hosting/get-started)
- [Netlify](https://docs.netlify.com/frameworks/next-js/overview/#next-js-support-on-netlify)

关于哪些 Next.js 特性需要特定平台能力的细节，请参阅[部署到平台](../guides/deploying-to-platforms.md)。
