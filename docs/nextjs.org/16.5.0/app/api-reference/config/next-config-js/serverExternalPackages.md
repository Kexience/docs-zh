---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/serverExternalPackages
source_hash: sha256:b03a2571a456190e7fddfcdafd77b0fbc8cdc5ea340381095cac714ad55d04e2
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# serverExternalPackages

在[服务器组件](../../../getting-started/server-and-client-components.md)和[路由处理器](../../file-conventions/route.md)中使用的依赖会被 Next.js 自动打包。

如果某个依赖使用了 Node.js 特有的功能，你可以选择让特定依赖退出服务器组件打包，改用 Node.js 原生的 `require`。

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  serverExternalPackages: ['@acme/ui'],
}

module.exports = nextConfig
```

Next.js 包含一份[热门软件包的简短列表](https://github.com/vercel/next.js/blob/canary/packages/next/src/lib/server-external-packages.jsonc)，这些包目前正在处理兼容性问题，已被自动排除在打包之外：

- `@alinea/generated`
- `@appsignal/nodejs`
- `@aws-sdk/client-s3`
- `@aws-sdk/s3-presigned-post`
- `@blockfrost/blockfrost-js`
- `@highlight-run/node`
- `@huggingface/transformers`
- `@jpg-store/lucid-cardano`
- `@libsql/client`
- `@mikro-orm/core`
- `@mikro-orm/knex`
- `@next/safe-image-optimization`
- `@node-rs/argon2`
- `@node-rs/bcrypt`
- `@prisma/client`
- `@react-pdf/renderer`
- `@sentry/profiling-node`
- `@sparticuz/chromium`
- `@sparticuz/chromium-min`
- `@statsig/statsig-node-core`
- `@swc/core`
- `@xenova/transformers`
- `@zenstackhq/runtime`
- `argon2`
- `autoprefixer`
- `aws-crt`
- `bcrypt`
- `better-sqlite3`
- `canvas`
- `chromadb-default-embed`
- `config`
- `cpu-features`
- `cypress`
- `dd-trace`
- `eslint`
- `express`
- `firebase-admin`
- `htmlrewriter`
- `import-in-the-middle`
- `isolated-vm`
- `jest`
- `jsdom`
- `keyv`
- `libsql`
- `mdx-bundler`
- `mongodb`
- `mongoose`
- `newrelic`
- `next-mdx-remote`
- `next-seo`
- `node-cron`
- `node-pty`
- `node-web-audio-api`
- `onnxruntime-node`
- `oslo`
- `pg`
- `pino`
- `pino-pretty`
- `pino-roll`
- `playwright`
- `playwright-core`
- `postcss`
- `prettier`
- `prisma`
- `puppeteer-core`
- `puppeteer`
- `ravendb`
- `require-in-the-middle`
- `rimraf`
- `sharp`
- `shiki`
- `sqlite3`
- `thread-stream`
- `ts-morph`
- `ts-node`
- `typescript`
- `vscode-oniguruma`
- `webpack`
- `websocket`
- `zeromq`

| 版本      | 变更                                                                                                          |
| --------- | ------------------------------------------------------------------------------------------------------------- |
| `v15.0.0` | 从实验性转为稳定。由 `serverComponentsExternalPackages` 重命名为 `serverExternalPackages`                      |
