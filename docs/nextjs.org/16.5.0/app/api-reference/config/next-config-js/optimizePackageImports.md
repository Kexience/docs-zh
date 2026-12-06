---
source_url: https://nextjs.org/docs/app/api-reference/config/next-config-js/optimizePackageImports
source_hash: sha256:b68fd906be7ac4a47dc1419037977709b84c1cf3a28f0ea6d51cdd3b4169fbf6
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# optimizePackageImports

> 此功能目前处于实验阶段，可能会发生变化，不建议用于生产环境。你可以试用并到 [GitHub](https://github.com/vercel/next.js/issues) 上分享反馈。

有些包会导出数百甚至数千个模块，这可能在开发和生产环境中造成性能问题。

把某个包加入 `experimental.optimizePackageImports` 后，只会加载你实际使用的模块，同时仍保留用大量具名导出编写导入语句的便利。

```js title="next.config.js"
module.exports = {
  experimental: {
    optimizePackageImports: ['package-name'],
  },
}
```

以下库默认已被优化：

- `lucide-react`
- `date-fns`
- `lodash-es`
- `ramda`
- `antd`
- `react-bootstrap`
- `ahooks`
- `@ant-design/icons`
- `@headlessui/react`
- `@headlessui-float/react`
- `@heroicons/react/20/solid`
- `@heroicons/react/24/solid`
- `@heroicons/react/24/outline`
- `@visx/visx`
- `@tremor/react`
- `rxjs`
- `@mui/material`
- `@mui/icons-material`
- `recharts`
- `react-use`
- `@material-ui/core`
- `@material-ui/icons`
- `@tabler/icons-react`
- `mui-core`
- `react-icons/*`
- `effect`
- `@effect/*`
