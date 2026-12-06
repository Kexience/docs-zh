---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/outputHashSalt
source_hash: sha256:b827f1f9325e65aa3d78ecb08ca60a65df73db1597b32b78c54b70ac0bd4a338
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# outputHashSalt

`outputHashSalt` 选项会把一个可配置的盐字符串混入每个按内容寻址的输出文件名（chunk、资源）中。更改该值会强制所有输出哈希发生变化，这在对跨部署的缓存资源做失效处理、而又不想修改源文件时很有用。

要配置输出哈希盐，请在 `next.config.js` 中设置 `outputHashSalt`：

```js title="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  outputHashSalt: 'my-deployment-salt',
}

module.exports = nextConfig
```

它对 Webpack 和 Turbopack 打包器都有效。

`NEXT_HASH_SALT` 环境变量也可以用于同样的目的。当两者都设置时，值会被**拼接**（`outputHashSalt + NEXT_HASH_SALT`）形成实际生效的盐。这样你可以把写入配置的按项目盐与在构建时通过环境变量注入的按部署盐组合起来。

```bash title="Terminal"
NEXT_HASH_SALT=my-deployment-salt next build
```

## 版本历史

| 版本  | 变更                     |
| -------- | --------------------------- |
| `16.3.0` | 新增 `outputHashSalt`。 |
