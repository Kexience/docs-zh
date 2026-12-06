---
source_url: https://nextjs.org/docs/app/api-reference/adapters
source_hash: sha256:c4b5cda68795f002410dbeba25aa9cd8b1db9805f19fb7b83a9e3f138d590abd
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 适配器

使用本节内容构建并验证与 Next.js 构建和运行时模型集成的部署适配器。

- [配置](adapters/configuration.md)：配置 `adapterPath` 或 `NEXT\_ADAPTER\_PATH` 以使用自定义部署适配器。
- [创建适配器](adapters/creating-an-adapter.md)：创建一个实现 `NextAdapter` 接口的适配器模块。
- [API 参考](adapters/api-reference.md)：`NextAdapter` 接口中 `modifyConfig`、`getCapabilities` 和 `onBuildComplete` 的参考。
- [测试适配器](adapters/testing-adapters.md)：使用 Next.js 兼容性测试工具和自定义生命周期脚本验证适配器。
- [使用 @next/routing 进行路由](adapters/routing-with-next-routing.md)：在适配器中使用 `@next/routing` 应用 Next.js 的路由匹配行为。
- [在适配器中实现 PPR](adapters/implementing-ppr-in-an-adapter.md)：使用回退输出和缓存钩子在适配器中实现 Partial Prerendering 支持。
- [运行时集成](adapters/runtime-integration.md)：了解构建时适配器和运行时缓存接口如何协同工作。
- [调用入口点](adapters/invoking-entrypoints.md)：调用 JavaScript 构建处理器和实验性的 Go HTTP 服务器入口点。
- [输出类型](adapters/output-types.md)：适配器可访问的所有构建输出类型的参考。
- [路由信息](adapters/routing-information.md)：`onBuildComplete` 中暴露的路由阶段和路由字段的参考。
- [使用场景](adapters/use-cases.md)：部署适配器实现的常见模式与示例。
- [支持不可变静态资源](adapters/immutable-static-assets.md)：在适配器中支持不可变静态资源
