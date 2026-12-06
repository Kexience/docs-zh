---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/route-go
source_hash: sha256:5a392ce9f00e0ef4b3ecb19766e96ebe3281df8e3334997832a393fda80bcb48
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# route.go

> 此功能目前处于实验阶段，可能会发生变化，不建议用于生产环境。欢迎试用并在 [GitHub](https://github.com/vercel/next.js/issues) 上分享你的反馈。

`route.go` 使用 Go 的 `net/http` 请求与响应 API，在 App Router 中定义一个 Go 路由处理器（API 端点）。

```go highlight={10} title="app/api/hello/route.go"
package route

import (
  "encoding/json"
  "net/http"
)

func GET(w http.ResponseWriter, r *http.Request) {
  w.Header().Set("Content-Type", "application/json")
  json.NewEncoder(w).Encode(map[string]string{"message": "Hello from Go!"})
}
```

> **Good to know:**
>
> - Go 路由处理器需要 `experimental.goRoutes` 和 Turbopack。不支持 Webpack。
> - Go 路由处理器始终动态执行。JavaScript 的路由段配置、ISR 和 `generateStaticParams` 均不适用。
> - Go 处理器以编译后的可执行文件形式运行。JavaScript 和 TypeScript 处理器、React 渲染以及 Pages Router 页面仍继续使用 Node.js。

## 设置

在 Next.js 配置中启用该实验性功能：

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  experimental: { goRoutes: true },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
module.exports = {
  experimental: { goRoutes: true },
}
```

在 `PATH` 中安装 Go 1.24 或更新版本，或者把 `TURBOPACK_GO` 设置为其可执行文件路径。`next dev` 和 `next build` 都需要 Go。`next start` 运行编译后的可执行文件，不需要 Go 编译器。没有 Go 处理器的应用不需要 Go。

要导入诸如 `next/go/proxy` 之类的 SDK 包，你的项目需要一个 Go 模块。如有需要，可用 `go mod init example.com/app` 创建，并在 `go.mod` 中使用 `go 1.21` 或更新版本。`next dev` 和 `next build` 会添加 `next/go` 依赖，以及指向你已安装的 `next` 包中 SDK 的本地替换。请提交更新后的 `go.mod`。

当已安装的 SDK 位置发生变化时（包括 pnpm 升级之后），这两个命令都会刷新该替换，并记录任何变更。这可能在 CI 构建期间修改已提交的 `go.mod`。

## 参考

### HTTP 方法

在 `route.go` 中定义名为 `GET`、`POST`、`PUT`、`PATCH`、`DELETE`、`HEAD` 或 `OPTIONS` 的顶层函数。每个函数处理对应的 HTTP 方法，遵循与 [`route.ts`](./route.md#http-methods) 相同的方法约定。

每个函数必须按此顺序接受 `http.ResponseWriter` 和 `*http.Request`，且不返回任何值。Go 编译器在编译路由时会校验函数签名。

| 方法                                | 行为                                                                                                                                                    |
| ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 存在匹配函数的方法                  | 调用该函数。                                                                                                                                            |
| 没有 `HEAD` 函数的 `HEAD`           | 如果定义了 `GET`，则以 `r.Method == "HEAD"` 调用它。HTTP 服务器会抑制响应体字节。否则返回 `405`。                                                       |
| 没有 `OPTIONS` 函数的 `OPTIONS`     | 返回 `204`，并带上按字母排序的 `Allow` 头，列出支持的方法，包括 `OPTIONS`，以及在定义了 `GET` 时的 `HEAD` 回退。                                        |
| 没有匹配函数的其他方法              | 返回 `405`。                                                                                                                                            |

例如，一条定义了 `GET` 和 `POST` 的路由会自动以 `Allow: GET, HEAD, OPTIONS, POST` 响应 `OPTIONS`。定义 `HEAD` 或 `OPTIONS` 可覆盖它们的自动实现。

### 参数

#### `w http.ResponseWriter`

使用 `w` 通过 Go 的 `net/http` API 写入响应：

- `w.Header()` 设置响应头，包括 `Content-Type` 和 `Set-Cookie`。
- `w.WriteHeader(status)` 设置 HTTP 状态码。如果没有显式设置状态码，第一次写入响应体会发送 `200`。
- `w.Write(body)` 写入响应体字节。

请在调用 `WriteHeader` 或写入响应体之前设置响应头。进行[流式渲染](#streaming)时使用 `http.Flusher`。

#### `r *http.Request`

使用 `r` 读取传入的请求：

| API                      | 行为                                                                       |
| ------------------------ | -------------------------------------------------------------------------- |
| `r.Method`               | 读取 HTTP 方法。                                                           |
| `r.PathValue("id")`      | 读取已解码的动态参数。通配段会用 `/` 连接。                                |
| `r.URL.Query()`          | 读取查询参数，包括重复出现的值。                                           |
| `r.Header`、`r.Cookie()` | 在 Next.js 代理处理之后读取传入的请求头和 Cookie。                         |
| `r.Body`                 | 读取流式请求体。                                                           |
| `r.Context().Done()`     | 在客户端断开连接时观察取消信号。                                           |

在开发和自托管部署中，Next.js 会在路由、重写和 [`proxy.ts`](./proxy.md) 处理之后选择处理器。处理器接收最终的目标 URL，包括其查询参数和任何 `basePath`。例如，`/alias?sort=asc` 被重写为 `/users/123` 后，到达 Go 的是 `/users/123?sort=asc`。`r.URL`、`r.RequestURI` 和动态参数都反映该目标。

### `ParamValues`

Next.js 会在路由包中生成一个辅助函数，用于读取各个已解码的参数值：

```go highlight={10} title="app/blog/[...slug]/route.go"
package route

import (
  "encoding/json"
  "net/http"
)

func GET(w http.ResponseWriter, r *http.Request) {
  w.Header().Set("Content-Type", "application/json")
  json.NewEncoder(w).Encode(ParamValues(r, "slug"))
}
```

`ParamValues(r, name)` 返回一个 `[]string`。对于单个动态段返回一个值，对于通配段返回各个值，对于不存在的参数返回 `nil`。

| 路由                            | URL             | `r.PathValue("slug")` | `ParamValues(r, "slug")` |
| ------------------------------- | --------------- | --------------------- | ------------------------ |
| `app/items/[slug]/route.go`     | `/items/a`      | `"a"`                 | `[]string{"a"}`          |
| `app/blog/[...slug]/route.go`   | `/blog/a/b`     | `"a/b"`               | `[]string{"a", "b"}`     |
| `app/blog/[...slug]/route.go`   | `/blog/a%2Fb/c` | `"a/b/c"`             | `[]string{"a/b", "c"}`   |
| `app/blog/[[...slug]]/route.go` | `/blog`         | `""`                  | `nil`                    |

当你需要区分段内编码后的斜杠与通配段之间的分隔符时，请使用 `ParamValues`。

### 处理器约定

每个路由目录都是一个普通的 Go 包，例如 `package route`。它不能是 `package main`：Next.js 会生成程序入口，并把路由目录作为包导入。HTTP 方法函数必须声明在 `route.go` 中；仅在同级 `.go` 文件中声明的函数不会被注册为处理器。Next.js 会在路由包中生成方法分发逻辑。不要创建 `zz_next_route_*.go` 文件，这些文件保留给生成的代码使用。

同级 `.go` 文件会与 `route.go` 一起编译，并且必须使用相同的包名。`route.go` 中的处理器可以调用这些文件中声明的辅助函数。Go 会对路由包应用其正常的文件选择规则，包括构建约束、平台文件名后缀，并排除 `_test.go` 文件。被 Go 排除的文件（例如带 `//go:build ignore` 的生成器）可以使用任意包名，包括 `main`。共享包可以通过普通的模块导入使用，包括从路由目录可见的 `internal` 包，例如 `<module>/internal/...`，对于 `app` 下的路由则是 `<module>/app/internal/...`。

直接执行 `go run` 和 `go test` 不会注入生成的包装代码或 `ParamValues` 辅助函数。请通过 Next.js 运行路由来测试其集成。路由目录名中的方括号、圆括号及其他字符无需构成有效的 Go 导入路径：Next.js 会从虚拟目录编译路由包，并针对原始文件报告错误和堆栈信息。同样的原因，用 `go:embed` 嵌入路由目录自身的 `.go` 文件时，会得到其源码并在前面加上 `//line` 指令。如果路由所在目录或项目内其父目录中都没有 `go.mod`，该路由将使用已安装 Go 工具链的语言版本。

`next build` 会把所有路由目录编译成一个可执行文件（无论是否使用适配器），`next start` 会把它作为一个进程运行，服务所有 Go 路由处理器。该可执行文件是一个只有单一主模块的 Go 程序，因此每个路由目录都必须属于同一个 Go 模块，或者它们都不带 `go.mod`。任何一条 Go 路由的编译错误都会导致所有路由构建失败。每个路由目录仍是独立的包，因此不同路由中的包级名称不会冲突，每条路由也都能像在开发时一样导入相同的 `internal` 包，包括 `internal` 目录内的路由。`next dev` 会单独编译每条路由，因此一次编辑只会重新编译该路由。

由于生产环境中所有路由共用一个进程，进程级状态也是共享的。所有路由的包初始化（`init` 函数和包级变量）都会在 Go 服务器进程启动时用其运行时环境执行。共享包每个进程只初始化一次。必须在每个进程中唯一的注册项，例如 `http.DefaultServeMux` 上的模式、`flag` 定义或全局注册表中的指标，会在两条路由注册同一项时发生冲突。请把这类状态放在各路由的处理器内部，或在共享包中只注册一次。初始化失败会在服务器启动时暴露，并影响所有 Go 路由。`next build` 编译可执行文件时不会执行包初始化，因此只在初始化期间使用的配置可以在运行时提供。

Go 路由支持 `app`、`src/app`、[路由组](./route-groups.md)和[动态段](./dynamic-routes.md)。一个 Go 处理器不能与其他路由处理器或页面共享其 URL。

### 开发与错误

Turbopack 会跟踪路由源码、同级文件、本地导入的包、模块元数据和嵌入的资源。编辑会触发重新编译。编译失败会产生错误，而不是继续提供上一次成功的可执行文件。修复源码后，后续请求即可恢复。

未发生变化的请求会复用已编译的进程。重新构建后，新请求会使用替换后的进程，而进行中的请求可以在有限时间内于旧进程上完成。如果进程意外退出，活跃的请求会失败，后续请求会重新启动它。在生产环境中，一个进程服务所有 Go 路由，因此其退出会影响所有路由。在开发环境中，启动失败会一直被缓存，直到源码变化或服务器重启。在生产环境中，后续请求会重试失败的启动。

处理器的 panic 会中止其 HTTP 连接。只有在响应头尚未发送时才能发送错误响应。

## 示例

### Cookie

用 `r.Cookie` 读取 Cookie，并在写入响应之前用 `http.SetCookie` 设置它们：

```go highlight={10,17} title="app/api/cookies/route.go"
package route

import (
  "fmt"
  "net/http"
)

func GET(w http.ResponseWriter, r *http.Request) {
  theme := "light"
  if cookie, err := r.Cookie("theme"); err == nil {
    theme = cookie.Value
  }
  fmt.Fprint(w, theme)
}

func POST(w http.ResponseWriter, r *http.Request) {
  http.SetCookie(w, &http.Cookie{
    Name: "theme",
    Value: "dark",
    Path: "/",
    HttpOnly: true,
    SameSite: http.SameSiteLaxMode,
  })
  w.WriteHeader(http.StatusNoContent)
}
```

要删除 Cookie，请设置一个同名、同路径且 `MaxAge` 为负值的 Cookie。

### 请求头

用 `r.Header.Get` 读取请求头，用 `w.Header().Set` 设置响应头：

```go highlight={10,11} title="app/api/headers/route.go"
package route

import (
  "fmt"
  "net/http"
)

func GET(w http.ResponseWriter, r *http.Request) {
  w.Header().Set("Content-Type", "text/plain; charset=utf-8")
  w.Header().Set("Vary", "Accept-Language")
  fmt.Fprint(w, r.Header.Get("Accept-Language"))
}
```

使用 `w.Header().Add` 追加多个值，包括多个 `Set-Cookie` 头。

### 重定向

使用 `http.Redirect` 并传入目标地址和状态码：

```go highlight={6} title="app/api/redirect/route.go"
package route

import "net/http"

func GET(w http.ResponseWriter, r *http.Request) {
  http.Redirect(w, r, "/login", http.StatusTemporaryRedirect)
}
```

### 动态路由段

使用 `r.PathValue` 读取[动态段](./dynamic-routes.md)：

```go highlight={9} title="app/items/[slug]/route.go"
package route

import (
  "fmt"
  "net/http"
)

func GET(w http.ResponseWriter, r *http.Request) {
  fmt.Fprintf(w, "Item %s", r.PathValue("slug"))
}
```

对于 `/items/a`，`r.PathValue("slug")` 返回 `"a"`。关于通配路由和可选通配路由，请参见 [`ParamValues`](#paramvalues)。

### URL 查询参数

使用 `r.URL.Query()` 读取查询参数。`Get` 返回第一个值；直接索引 map 会返回该键的所有值。

```go highlight={9,12,13} title="app/api/search/route.go"
package route

import (
  "encoding/json"
  "net/http"
)

func GET(w http.ResponseWriter, r *http.Request) {
  query := r.URL.Query()
  w.Header().Set("Content-Type", "application/json")
  json.NewEncoder(w).Encode(map[string]any{
    "query": query.Get("query"),
    "tags": query["tag"],
  })
}
```

对于 `/api/search?query=hello&tag=go&tag=next`，响应包含 `"query": "hello"` 和 `"tags": ["go", "next"]`。

### 流式渲染

使用 `http.Flusher` 写入并刷新每个响应分块。观察请求上下文，以便在客户端断开连接时停止工作：

```go highlight={10,22,28} title="app/api/stream/route.go"
package route

import (
  "fmt"
  "net/http"
  "time"
)

func GET(w http.ResponseWriter, r *http.Request) {
  flusher, ok := w.(http.Flusher)
  if !ok {
    http.Error(w, "Streaming unavailable", http.StatusInternalServerError)
    return
  }

  w.Header().Set("Content-Type", "text/plain; charset=utf-8")
  ticker := time.NewTicker(200 * time.Millisecond)
  defer ticker.Stop()

  for i := 0; i < 3; i++ {
    select {
    case <-r.Context().Done():
      return
    case <-ticker.C:
      if _, err := fmt.Fprintf(w, "Chunk %d\n", i+1); err != nil {
        return
      }
      flusher.Flush()
    }
  }
}
```

部署平台可能会施加它们自己的缓冲和超时限制。

### 请求体

用 `json.NewDecoder` 解码 JSON 请求体：

```go highlight={13} title="app/items/route.go"
package route

import (
  "encoding/json"
  "net/http"
)

func POST(w http.ResponseWriter, r *http.Request) {
  var item struct {
    Name string `json:"name"`
  }
  r.Body = http.MaxBytesReader(w, r.Body, 1<<20)
  if err := json.NewDecoder(r.Body).Decode(&item); err != nil {
    http.Error(w, "Invalid request body", http.StatusBadRequest)
    return
  }
  w.Header().Set("Content-Type", "application/json")
  json.NewEncoder(w).Encode(item)
}
```

`http.MaxBytesReader` 限制处理器读取的请求体字节数。

### 请求体 FormData

使用 `r.ParseMultipartForm` 读取 multipart 表单数据。它的参数限制保存在内存中的文件数据；使用 `http.MaxBytesReader` 限制请求体总大小。

```go highlight={7,12} title="app/api/form/route.go"
package route

import "net/http"

func POST(w http.ResponseWriter, r *http.Request) {
  r.Body = http.MaxBytesReader(w, r.Body, 1<<20)
  if err := r.ParseMultipartForm(1 << 20); err != nil {
    http.Error(w, "Invalid form data", http.StatusBadRequest)
    return
  }
  defer r.MultipartForm.RemoveAll()
  name := r.FormValue("name")
  w.Header().Set("Content-Type", "text/plain; charset=utf-8")
  w.Write([]byte(name))
}
```

对于 URL 编码的表单，请改用 `r.ParseForm`。

### CORS

在响应上设置 CORS 头。当预检响应需要这些头时，请显式定义 `OPTIONS`；自动的 `OPTIONS` 响应只提供 `Allow`。

```go highlight={9,14} title="app/api/cors/route.go"
package route

import (
  "fmt"
  "net/http"
)

func GET(w http.ResponseWriter, r *http.Request) {
  setCORSHeaders(w)
  fmt.Fprint(w, "Hello from Go!")
}

func OPTIONS(w http.ResponseWriter, r *http.Request) {
  setCORSHeaders(w)
  w.WriteHeader(http.StatusNoContent)
}

func setCORSHeaders(w http.ResponseWriter) {
  w.Header().Set("Access-Control-Allow-Origin", "*")
  w.Header().Set("Access-Control-Allow-Methods", "GET, OPTIONS")
  w.Header().Set("Access-Control-Allow-Headers", "Content-Type, Authorization")
}
```

要为多条路由设置 CORS 头，请使用[代理](./proxy.md#cors)或 [`next.config` 的 headers](../config/next-config-js/headers.md#cors)。

### Webhook

在验证 webhook 签名之前读取原始请求体。JSON 解码可能会改变提供方签名的表示形式。

```go highlight={10} title="app/api/webhook/route.go"
package route

import (
  "io"
  "net/http"
)

func POST(w http.ResponseWriter, r *http.Request) {
  r.Body = http.MaxBytesReader(w, r.Body, 1<<20)
  body, err := io.ReadAll(r.Body)
  if err != nil {
    http.Error(w, "Invalid webhook body", http.StatusBadRequest)
    return
  }
  // Verify the provider's signature against body before processing the event.
  _ = body
  w.WriteHeader(http.StatusNoContent)
}
```

Go 处理器直接读取 `r.Body`，不使用 Pages Router 的 `bodyParser` 配置。

### 非 UI 响应

设置内容类型并写入响应体，以返回 XML 或其他非 UI 内容：

```go highlight={9} title="app/rss.xml/route.go"
package route

import (
  "fmt"
  "net/http"
)

func GET(w http.ResponseWriter, r *http.Request) {
  w.Header().Set("Content-Type", "application/rss+xml; charset=utf-8")
  fmt.Fprint(w, `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
  <title>My Blog</title>
  <link>https://example.com</link>
  <description>Latest posts</description>
</channel></rss>`)
}
```

### 共享响应逻辑

方法函数可以调用未导出的辅助函数，同时设置不同的响应状态码：

```go highlight={9,13} title="app/users/[id]/route.go"
package route

import (
  "fmt"
  "net/http"
)

func GET(w http.ResponseWriter, r *http.Request) {
  writeUser(w, r, http.StatusOK)
}

func POST(w http.ResponseWriter, r *http.Request) {
  writeUser(w, r, http.StatusCreated)
}

func writeUser(w http.ResponseWriter, r *http.Request, status int) {
  w.WriteHeader(status)
  fmt.Fprintf(w, "User %s", r.PathValue("id"))
}
```

### 段配置选项

与 `route.ts` 中的 [`maxDuration`](route-segment-config/maxDuration.md) 导出类似，`route.go` 可以声明一个包级的 `MaxDuration`：

```go title="app/api/route.go"
const MaxDuration = 30
```

`MaxDuration` 是以秒为单位的正整数常量字面量，用 `const` 或 `var` 声明，可以是无类型或诸如 `int` 之类的整数类型。`time.Duration` 类型会导致构建错误，因为 Go 在那里会把 `30` 读作 30 纳秒。只静态读取 `route.go` 本身：函数调用、对其他值的引用、算术运算和环境读取都会导致构建错误。不支持已弃用的 `preferredRegion` 选项。

Go 路由处理器始终动态执行。诸如 `dynamic`、`revalidate`、`fetchCache` 和 `runtime` 之类的 JavaScript 导出不会配置 Go 处理器。Go 路由不支持 ISR、`generateStaticParams`、服务器操作和 React 执行。

## 部署

自托管时，请使用 Turbopack 的 `next build` 和 `next start`。在同一操作系统和架构上迁移构建产物时，请复制完整的 `.next` 输出，并保留 `.next/server` 下的可执行权限。每个原生描述符都有一个 `.native.json.nft.json` 跟踪文件，列出共享的可执行文件。

[`output: 'standalone'`](../config/next-config-js/output.md) 会把共享的 Go 可执行文件连同其权限一起复制到 `.next/standalone`，因此 `node .next/standalone/server.js` 无需 Go 工具链即可服务 Go 路由。standalone 输出面向构建机器的操作系统和架构。

Go 路由处理器没有构建时预渲染模式，因此无法为 [`output: 'export'`](../../guides/static-exports.md#route-handlers) 生成静态响应文件。

适配器部署需要支持 `runtime: 'go'` 的适配器。适配器构建会把每个 Go 路由处理器编译进一个可执行文件，所有 Go 路由输出共享它的 `filePath`。平台会通过 `x-matched-path` 头为每个请求选择输出，即使每个输出拥有自己的进程也是如此。请求无法通过其路径名选择另一个已编译的处理器。平台必须设置 `x-matched-path` 并移除客户端发送的任何值；否则客户端可以选择任意 Go 输出。使用 `next start` 时，Next.js 会为每个请求做路由，把客户端发送的 `x-matched-path` 替换为所选路由的精确路径，并对发往 Go 进程的请求进行认证。打包方式和 HTTP 服务器契约参见 [Go 适配器输出](../adapters/output-types.md#app-routes-outputsapproutes) 和[调用 Go 入口点](../adapters/invoking-entrypoints.md#go-runtime-runtime-go)。部署平台负责路由、重写和代理执行。响应完成之后的工作没有完成保证。

## 构建与运行时限制

- 不支持 WebSocket 升级和 HTTP trailers。
- 适配器构建会拒绝那些 `x-matched-path` 头无法选中自身的 Go 路由，例如 `app/index/docs/route.go`（会被读作 `/docs`）、包含 `?` 或 `#` 的路径，或与 `[id]` 路由并列的字面文件夹（如 `%5Bid%5D`）。每次生产构建都会拒绝以空格结尾或包含控制字符的文件夹名。`next dev` 对这两种情况都会给出警告。
- 运行时文件读取不会被跟踪。请使用 `go:embed` 提供随 Go 处理器一起分发的资源。
- Go 处理器读取进程环境。`next.config` 的环境变量内联不适用。
- Go 构建面向构建主机的操作系统和架构，且禁用 CGO。构建环境必须与部署运行时匹配。
- 依赖必须在禁用 CGO 的情况下可构建，并且已下载到所选工具链的模块缓存中。构建不会下载依赖，也不会修改 `go.sum`；Next.js 对 `go.mod` 的唯一修改是 `next/go` 依赖和替换。
- 不支持 Go 工作区、带版本的模块替换、`turbopack.root` 之外的目录替换、vendoring、源码符号链接和交叉编译。支持其中的目录替换，例如 `next/go` 映射。
- 同一实验性功能还会启用 [`proxy.go`](./proxy-go.md)。不支持 Go 的 Pages API 路由、`page.go` 和 `layout.go`。

Go 路由支持 Turbopack 的文件系统缓存和 Go 的构建缓存。未变化的可执行文件可以跨服务器进程或构建进程复用。源文件、依赖、嵌入的资源、生成的包装代码、工具链设置和编译目标都会参与失效判断。
