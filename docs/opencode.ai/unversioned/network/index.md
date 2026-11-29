---
source_url: https://opencode.ai/docs/network/
source_hash: sha256:d768a27a42d716f03caf1f5bc13ed8bbfef8d55afa4bb734cb539a76731f7343
translated_at: 2026-11-29T10:21:28+08:00
translation_version: 1
---

---
source_url: https://opencode.ai/docs/network/
source_hash: sha256:b2e359359258290e5bfab5da70a32996c15ff19f27cdb434cc6b284acb68200e
translated_at: 2026-11-15T10:07:18+08:00
translation_version: 2
---
# 网络

设置标准的代理环境变量即可。OpenCode 在 CLI 与其后台服务之间使用本地 HTTP 连接，CLI 会自动把回环地址排除在代理之外。

```bash
export HTTP_PROXY=http://proxy.example.com:8080
export HTTPS_PROXY=http://proxy.example.com:8080

opencode
```

`HTTP_PROXY` 处理 HTTP 目标，`HTTPS_PROXY` 处理 HTTPS 目标。这两个变量的代理 URL 本身都可以使用 `http://`。CLI 在启动时会把 `127.0.0.1`、`localhost` 和 `::1` 加入 `NO_PROXY` 与 `no_proxy`。对其他必须直连的主机，请用 `NO_PROXY` 提供以逗号分隔的列表。

## 后台服务

只有在 shell 中启动后台服务时，shell 导出的环境变量才会生效。请把这些变量持久化到受管服务的配置中，这样以后启动服务时会使用相同的网络设置。

```bash
opencode service set env HTTP_PROXY http://proxy.example.com:8080
opencode service set env HTTPS_PROXY http://proxy.example.com:8080
opencode service set env NO_PROXY llm.company.example
opencode service start
```

修改受管环境变量会停止正在运行的服务。`service start` 会以新的环境重新启动服务。CLI 所在的 shell 需要自己设置代理变量，因为受管服务的变量只作用于服务器进程，不作用于 CLI 进程。两侧的回环排除都会自动添加。

使用 `service unset env` 移除已持久化的变量：

```bash
opencode service unset env HTTPS_PROXY
```

## 身份认证

如果代理接受 URL 凭据，请在每个需要认证的代理 URL 中包含用户名和密码。凭据中的 `@`、`:`、`/` 等字符需要进行百分号编码。

```bash
export HTTPS_PROXY='http://user:p%40ssword@proxy.example.com:8080'
```

对于后台服务，请持久化完整的 URL。该值保存在私有的服务配置中，并会通过 `opencode service get env` 显示，因此不要把这个输出分享出去。

```bash
opencode service set env HTTPS_PROXY 'http://user:p%40ssword@proxy.example.com:8080'
```

## 证书

当代理或目标使用的证书由私有证书颁发机构签署时，请将 `NODE_EXTRA_CA_CERTS` 设置为一个 PEM 文件。进程启动时，这些额外的证书颁发机构会被加入运行时的信任库。

```bash
export NODE_EXTRA_CA_CERTS=/etc/company/ca.pem
opencode --standalone
```

为后台服务持久化该文件路径，然后重启服务：

```bash
opencode service set env NODE_EXTRA_CA_CERTS /etc/company/ca.pem
opencode service start
```

## 杀毒软件与 HTTPS 检查

杀毒软件的"HTTPS 扫描"或"加密连接扫描"功能（Kaspersky、Avast、ESET 等）以及企业 SSL 检查代理会把服务器的证书替换成自己的证书。OpenCode 会拒绝该证书，请求会失败并报如下错误：

```text
self signed certificate in certificate chain
SELF_SIGNED_CERT_IN_CHAIN
CERT_NOT_YET_VALID
CERT_SIGNATURE_FAILURE
```

可以用以下两种方式之一解决：

- 在杀毒软件设置中将 `opencode.ai` 和 `*.opencode.ai` 排除在 HTTPS 扫描之外。如果你直接连接某个 provider，也请把它的 API 主机加进去，例如 `api.anthropic.com`。
- 将检查用的证书颁发机构导出为 PEM 文件，并通过 `NODE_EXTRA_CA_CERTS` 信任它，方法见[证书](#证书)。

## 客户端证书

在网关要求双向 TLS 的 provider 上设置 `settings.tls`。该 provider 的模型请求会出示该证书，而 TLS 握手只在服务器主动索要证书时才发送它。

```jsonc title="opencode.jsonc"
{
  "providers": {
    "company": {
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        "baseURL": "https://llm.company.example/v1",
        "tls": {
          "cert": "{file:/etc/company/client.pem}",
          "key": "{file:/etc/company/client.key}",
          "passphrase": "{env:CLIENT_KEY_PASSPHRASE}",
        },
      },
    },
  },
}
```

- `cert` 和 `key` 是 PEM 文本。用 `{file:...}` 从文件读取；文件读不到时 `tls` 会保持未设置状态。
- 只有加密的私钥才需要 `passphrase`。
- 在 Bun 和 Node 构建版本上可用。运行在 Cloudflare Workers 上的服务器无法通过 `fetch` 出示客户端证书。
- 携带客户端证书的请求不跟随重定向，因此证书不会被出示给其他主机。

该 provider 的每次模型请求都会出示这张证书：对话、压缩、图像和决策模型。配置了 `tls` 的 provider 改用 HTTP 而不是 WebSockets。webfetch、远程 MCP 服务器和插件安装这类工具不会出示它。

## 前台运行

`--standalone` 和 `serve` 使用各自进程的环境变量，`opencode service set env` 不会作用于这些进程。

```bash
HTTP_PROXY=http://proxy.example.com:8080 \
HTTPS_PROXY=http://proxy.example.com:8080 \
opencode --standalone
```

对前台运行的服务器也采用同样的方式：

```bash
HTTPS_PROXY=http://proxy.example.com:8080 \
opencode serve
```

## 验证

应用设置后，检查 CLI 能否连接到后台服务：

```bash
opencode api get /api/info
```

健康检查响应成功即证明本地客户端到服务的连接正常。再发起一次正常的 provider 请求，以验证服务的出站代理和证书链路。
