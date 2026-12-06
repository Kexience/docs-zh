---
source_url: https://nextjs.org/docs/app/guides/custom-server
source_hash: sha256:4e2fe36314e8f40fd751d292e8eec169e62f992745f087aab283893ffec037b7
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何在 Next.js 中设置自定义服务器

默认情况下，Next.js 通过 `next start` 自带服务器。如果你已有后端，仍然可以在 Next.js 中使用它（这不算自定义服务器）。自定义 Next.js 服务器让你可以用编程方式启动一个满足自定义模式的服务器。大多数情况下并不需要这种做法。不过，如果你需要脱离内置服务器，它是可用的。

> **Good to know:**
>
> - 在决定使用自定义服务器之前，请记住：只有当 Next.js 的集成路由无法满足应用需求时，才应该使用它。
> - 使用独立输出模式（standalone）时，它不会追踪自定义服务器文件。该模式会另外输出一个精简的 `server.js` 文件，二者不能一起使用。

来看看一个自定义服务器的[示例](https://github.com/vercel/next.js/tree/canary/examples/custom-server)：

**TypeScript**

```ts title="server.ts" 
import { createServer } from 'http'
import next from 'next'

const port = parseInt(process.env.PORT || '3000', 10)
const dev = process.env.NODE_ENV !== 'production'
const app = next({ dev })
const handle = app.getRequestHandler()

app.prepare().then(() => {
  createServer((req, res) => {
    handle(req, res)
  }).listen(port)

  console.log(
    `> Server listening at http://localhost:${port} as ${
      dev ? 'development' : process.env.NODE_ENV
    }`
  )
})
```

**JavaScript**

```js title="server.js" 
import { createServer } from 'http'
import next from 'next'

const port = parseInt(process.env.PORT || '3000', 10)
const dev = process.env.NODE_ENV !== 'production'
const app = next({ dev })
const handle = app.getRequestHandler()

app.prepare().then(() => {
  createServer((req, res) => {
    handle(req, res)
  }).listen(port)

  console.log(
    `> Server listening at http://localhost:${port} as ${
      dev ? 'development' : process.env.NODE_ENV
    }`
  )
})
```

> **在调用 `handle` 之前设置你自己的响应头**：Next.js 会在 `handle(req, res)` 内部开始发送响应，因此等到它的 Promise 落定时，`res.headersSent` 已经是 `true`，之后任何 `res.setHeader()` 调用都会被静默丢弃。请在把请求交给 Next.js 之前设置属于你的响应头，例如 `Set-Cookie`：
>
> ```js
> res.setHeader('Set-Cookie', 'sessionId=abc123; Max-Age=2592000')
>
> await handle(req, res)
> ```
>
> 在把 Next.js 包装进其他框架时，顺序也同样适用，例如 Fastify 中的 `reply.raw` 或 Express 中的 `res`。

> `server.js` 不会经过 Next.js 编译器或打包流程。请确保该文件所需的语法和源代码与你当前使用的 Node.js 版本兼容。[查看示例](https://github.com/vercel/next.js/tree/canary/examples/custom-server)。

要运行自定义服务器，你需要像下面这样更新 `package.json` 中的 `scripts`：

```json title="package.json"
{
  "scripts": {
    "dev": "node server.js",
    "build": "next build",
    "start": "NODE_ENV=production node server.js"
  }
}
```

另外，你也可以配置 `nodemon`（[示例](https://github.com/vercel/next.js/tree/canary/examples/custom-server)）。自定义服务器使用下面的导入将服务器与 Next.js 应用连接起来：

```js
import next from 'next'

const app = next({})
```

上面的 `next` 导入是一个函数，它接收一个包含以下选项的对象：

| 选项         | 类型               | 说明                                                                     |
| ------------ | ------------------ | ------------------------------------------------------------------------ |
| `conf`       | `Object`           | 与你在 `next.config.js` 中使用的对象相同。默认为 `{}`                    |
| `dev`        | `Boolean`          | （可选）是否以开发模式启动 Next.js。默认为 `false`                       |
| `dir`        | `String`           | （可选）Next.js 项目的位置。默认为 `'.'`                                 |
| `quiet`      | `Boolean`          | （可选）隐藏包含服务器信息的错误消息。默认为 `false`                     |
| `hostname`   | `String`           | （可选）服务器所运行在的主机名                                           |
| `port`       | `Number`           | （可选）服务器所运行在的端口                                             |
| `httpServer` | `node:http#Server` | （可选）Next.js 所运行在的 HTTP Server                                   |
| `turbopack`  | `Boolean`          | （可选）启用 Turbopack（默认启用）                                       |
| `webpack`    | `Boolean`          | （可选）启用 webpack                                                     |

返回的 `app` 随后可用于让 Next.js 按需处理请求。
