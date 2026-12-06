---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/adapterPath
source_hash: sha256:028ddc144d0d535f7cc52c594fcb72784caf28f6e401c272a815ebd561f3be26
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# adapterPath

Next.js 提供了内置的适配器 API。它允许部署平台或构建系统与 Next.js 构建过程集成。

完整的参考实现参见 [`nextjs/adapter-vercel`](https://github.com/nextjs/adapter-vercel) 适配器。

## 配置

要使用适配器，请在 `adapterPath` 中指定适配器模块的路径：

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  adapterPath: require.resolve('./my-adapter.js'),
}

module.exports = nextConfig
```

另外，也可以设置 `NEXT_ADAPTER_PATH`，以便在部署平台上实现零配置使用。

## 适配器

关于适配器实现的完整细节，请使用专门的适配器章节：

- [配置](../../adapters/configuration.md)
- [创建适配器](../../adapters/creating-an-adapter.md)
- [API 参考](../../adapters/api-reference.md)
- [测试适配器](../../adapters/testing-adapters.md)
- [使用 `@next/routing` 进行路由](../../adapters/routing-with-next-routing.md)
- [在适配器中实现 PPR](../../adapters/implementing-ppr-in-an-adapter.md)
- [运行时集成](../../adapters/runtime-integration.md)
- [调用入口点](../../adapters/invoking-entrypoints.md)
- [输出类型](../../adapters/output-types.md)
- [路由信息](../../adapters/routing-information.md)
- [用例](../../adapters/use-cases.md)

## 创建适配器

参见[创建适配器](../../adapters/creating-an-adapter.md)。

## API 参考

参见 [API 参考](../../adapters/api-reference.md)。

## 测试适配器

参见[测试适配器](../../adapters/testing-adapters.md)。

## 使用 `@next/routing` 进行路由

参见[使用 `@next/routing` 进行路由](../../adapters/routing-with-next-routing.md)。

## 在适配器中实现 PPR

参见[在适配器中实现 PPR](../../adapters/implementing-ppr-in-an-adapter.md)。

## 运行时集成

参见[运行时集成](../../adapters/runtime-integration.md)。

## 调用入口点

参见[调用入口点](../../adapters/invoking-entrypoints.md)。

## 输出类型

参见[输出类型](../../adapters/output-types.md)。

## 路由信息

参见[路由信息](../../adapters/routing-information.md)。

## 用例

参见[用例](../../adapters/use-cases.md)。

## 版本历史

| 版本 | 变更 |
| --------- | --------------------------------------------------------------------------------------------------------- |
| `v16.2.0` | `adapterPath` 已稳定，并从 `experimental.adapterPath` 移至顶层的 `adapterPath` 选项。 |
