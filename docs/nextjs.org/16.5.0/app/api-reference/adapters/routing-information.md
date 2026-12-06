---
source_url: https://nextjs.org/docs/app/api-reference/adapters/routing-information
source_hash: sha256:9442e690bbb3069b843df145cee3014b65b0853d1edd53fc3f301322d2187f4d
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 路由信息

`onBuildComplete` 中的 `routing` 对象提供完整的路由信息，其中的模式已处理完毕、可直接用于部署：

## `routing.beforeMiddleware`

在中间件执行之前应用的路由。其中包括生成的头部和重定向行为。

## `routing.middlewareMatchers`

本次构建产出的中间件匹配器定义。可用它来判断某个请求是否应调用中间件。

## `routing.beforeFiles`

在文件系统路由匹配之前检查的重写路由。

## `routing.afterFiles`

在文件系统路由匹配之后检查的重写路由。

## `routing.dynamicRoutes`

由 `[slug]` 等路由段以及全捕获路由生成的动态匹配器。

## `routing.onMatch`

匹配成功之后应用的路由，例如为带哈希的静态资源设置的不可变缓存头部。

## `routing.fallback`

在前述阶段均未产生匹配时检查的最终重写路由。

## 通用路由字段

每个路由条目可包含：

- `source`：原始路由模式（对生成的内部规则而言是可选的）
- `sourceRegex`：用于匹配请求的编译后正则表达式
- `destination`：内部目标或重定向目标
- `headers`：要应用的头部
- `has`：正向匹配条件
- `missing`：反向匹配条件
- `status`：重定向状态码
- `priority`：内部路由优先级标志
