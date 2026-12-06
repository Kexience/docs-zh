---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/proxy-go
source_hash: sha256:7a532c2c31e2570ec04900c22f1244cba9eb068b3df01dd20befefd2a50bcf44
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# proxy.go

> 该功能目前是实验性的，可能发生变化，不建议用于生产环境。欢迎尝试并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享你的反馈。

`proxy.go` 在请求被路由之前运行 Go 代码，使用 Go 的 `net/http` API。

```go highlight={9,10} title="proxy.go"
package proxy

import (
  "net/http"
  "next/go/proxy"
)

func Proxy(w http.ResponseWriter, r *http.Request) {
  w.Header().Set("x-proxy", "go")
  proxy.Next(w)
}
```

要使用它，请启用 `experimental.goRoutes`，按照 [Go 环境搭建](./route-go.md#setup)操作，并在 `app` 旁边（或 `src` 内）创建 `proxy.go`。在 `proxy.go` 中用上面的签名声明 `Proxy` 函数。它可以调用同级已编译的 `.go` 文件中的辅助函数。一个项目只能有一个 Proxy 文件，因此 `proxy.go` 不能与 `proxy.ts` 或 `proxy.js` 同时使用。

## 参考

导入 `next/go/proxy` 以使用 Proxy 辅助函数。该导入需要一个 Go module：如果你的项目没有 `go.mod`，可以用 `go mod init example.com/app` 创建一个。`next dev` 和 `next build` 会添加 `next/go` 依赖项，以及一个指向已安装的 `next` 包中 SDK 的替换项。

| 辅助函数                                    | 行为                                       |
| ------------------------------------------- | ------------------------------------------ |
| `proxy.Next(w, options...)`                 | 继续路由该请求。                           |
| `proxy.Rewrite(w, destination, options...)` | 将请求路由到另一个 URL。                   |
| 不调用二者直接返回                          | 直接发送写入 `w` 的响应。                  |

其他所有事情请使用标准 Go API，例如用 `http.Redirect` 做重定向、用 `http.SetCookie` 设置 cookie。当请求继续或已被重写时，通过 `http.SetCookie` 设置的 cookie 可以在处理该请求的页面或路由中通过 [`cookies()`](../functions/cookies.md) 使用。

传给 `http.Redirect` 或 `proxy.Rewrite` 的相对目标地址会相对于传入的请求 URL 解析。

### WithRequestHeaders

把 `proxy.WithRequestHeaders(headers)` 传给 `proxy.Next` 或 `proxy.Rewrite`，以替换下游请求头。省略该选项或使用 `proxy.WithRequestHeaders(nil)` 则保持不变。空的 `http.Header{}` 会移除全部请求头。

逐跳（hop-by-hop）请求头会被忽略，例如 `Connection`、`Keep-Alive`、`Upgrade`、`Transfer-Encoding`，以及由 `Connection` 指名的请求头。克隆 `r.Header` 还会把 `X-Forwarded-Proto` 转发到下游。如果下游请求不应收到它，请从克隆中删除。

### 配置

在 `proxy.go` 中声明 `Config` 以选择哪些请求运行代理。没有匹配器时，它会在每个请求上运行。静态配置只从 `proxy.go` 读取；在同级文件中声明的 `Config` 会被忽略，尽管同级函数会与代理一起编译。

```go
var Config = proxy.Config{
  Matcher: []proxy.Matcher{
    {Source: "/account/:path*"},
    {
      Source: "/special",
      Has: []proxy.Condition{{Type: "header", Key: "x-special"}},
    },
  },
}
```

使用 `Has` 或 `Missing` 来检查请求头、cookie、查询参数或主机。值必须是字面量，不支持函数调用和计算值。

查询条件的语义与 `proxy.ts` 一致：当某个键重复出现时，带 `Value` 的条件会测试它的最后一个值。Go 的 `r.URL.Query().Get` 和 JavaScript 的 `URLSearchParams.get` 则返回第一个值。例如，对于 `?resource=private&resource=public`，`Key: "resource", Value: "private"` 的 `Has` 条件会跳过代理，而 `r.URL.Query().Get("resource")` 返回 `"private"`。下文说明的请求头和 cookie 歧义检查不覆盖查询参数。不要依据单值查询 getter 用查询条件来跳过授权；请在为该路径运行的代理中校验重复值。

在自托管和使用适配器时支持请求头和 cookie 条件。条件请求头取值存在歧义的请求（例如重复的请求头字段被 JavaScript 合并而 Go 分开读取）会收到 `400` 响应。自托管请求会校验每一个来源与路径匹配的条件，即使另一个匹配器已经选中了代理。调整匹配器顺序不会改变这种校验行为。适配器构建的 Go 路由即使因某个条件而被平台跳过代理，也会校验条件请求头。

cookie 条件还会生成一个匹配器，在路由继续之前把重复的 cookie 名送去校验。即使原始条件会跳过代理、且目标运行 JavaScript，这些请求也会收到 `400` 响应。

重复的 `Cookie` 请求头字段在转发给 Go 之前会合并为一个字段，各值之间用 `; ` 连接。标准 Go cookie 方法支持这种格式；直接读取 `r.Header["Cookie"]` 的代码会收到单个元素。

## 示例

### 重写请求

调用 `proxy.Rewrite` 来提供另一个路径，同时在浏览器中保留原始 URL。

```go highlight={10,14} title="proxy.go"
package proxy

import (
  "net/http"
  "next/go/proxy"
)

func Proxy(w http.ResponseWriter, r *http.Request) {
  if r.URL.Path == "/old-path" {
    proxy.Rewrite(w, "/new-path")
    return
  }

  proxy.Next(w)
}
```

### 修改请求头

克隆传入的请求头，修改后再通过 `proxy.WithRequestHeaders` 传入。Go 把主机保存在 `r.Host` 而不是 `r.Header` 中，因此克隆请求头时需要显式设置它。

```go highlight={10-14} title="proxy.go"
package proxy

import (
  "net/http"
  "next/go/proxy"
)

func Proxy(w http.ResponseWriter, r *http.Request) {
  headers := r.Header.Clone()
  headers.Set("Host", r.Host)
  headers.Set("x-proxy", "go")
  headers.Del("x-example")
  proxy.Next(w, proxy.WithRequestHeaders(headers))
}
```

## Good to know

- 除非 `Config.Matcher` 加以限制，Go Proxy 会在每个请求上运行。
- Go 选择与 `proxy.go` 同目录的其他 `.go` 文件会与其一起编译，并且必须使用相同且可导入的包名，例如 `package proxy`。Go 会应用构建约束和平台文件名后缀，并排除 `_test.go` 文件。该目录不能使用 `package main`：Next.js 会生成单独的程序入口来导入它。不要创建 `zz_next_route_*.go` 文件，它们保留给生成的代码。如果你的项目根目录已包含 Go 代码，请把代理放在 `src/proxy.go`，并把共享代码放在 `proxy.go` 导入的包中。
- Go Proxy 仅在 App Router 应用中受支持。如果项目同时包含 Pages Router 路由（`pages` 目录中的页面或 API 路由），或设置了 `i18n` 配置，构建就会失败。自定义的 `_app`、`_document` 和 `_error` 文件是允许的。
- `r.URL` 与 JavaScript Proxy 收到的请求 URL 一致，但有以下例外，以便 Go Proxy 授权的资源与路由使用的资源相同：
  - 以 `.rsc` 结尾的查询值按原样保留。
  - 名称以 `nxtP` 或 `nxtI` 开头的查询参数按原样保留。
  - 段预取请求使用其页面所属的 URL。
  - 移除 RSC 后缀后路径仍以 `.rsc` 结尾的请求（包括通过 `%2Ersc` 这类百分号编码），会在 Go Proxy 运行之前收到 `404` 响应。
- HTTP 请求目标中任意位置（包括查询字符串）含字面量 `#` 的请求，会在 Go Proxy 运行之前收到 `404` 响应。百分号编码的 `%23` 仍然受支持。
- 查询字符串超过 64 KiB 或参数超过 4,096 个的请求，会在 Go Proxy 运行之前收到 `414 URI Too Long` 响应。空参数也计入该限制。
- 只支持一个代理文件。Go 代理和 JavaScript 代理不能组合使用。
- Go Proxy 支持 gzip、zlib 包装的 deflate 和 Brotli 响应压缩。
- Go Proxy 需要 Turbopack，并作为编译后的 Go 可执行文件运行。
- 自托管使用 `next build` 和 `next start`，或使用 [`output: 'standalone'`](../config/next-config-js/output.md) 配合 `node .next/standalone/server.js`。不支持 `output: 'export'`。平台部署需要支持 Go 中间件的适配器。
