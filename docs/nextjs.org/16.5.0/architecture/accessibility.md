---
source_url: https://nextjs.org/docs/architecture/accessibility
source_hash: sha256:f0cf00a0f222820c800cd53edac3a5f491574fa1b7b00977d85170621d015172
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 无障碍

Next.js 团队致力于让所有开发者（以及他们的终端用户）都能无障碍地使用 Next.js。通过默认在 Next.js 中加入无障碍特性，我们希望让 Web 对每个人都更具包容性。

## 路由播报

在服务器渲染的页面之间切换时（例如使用 `<a href>` 标签），屏幕阅读器和其他辅助技术会在页面加载时播报页面标题，以便用户理解页面已发生变化。

除了传统的页面导航，Next.js 还支持客户端切换以提升性能（使用 `next/link`）。为了确保客户端切换也能被辅助技术播报，Next.js 默认内置了路由播报器。

Next.js 路由播报器按以下顺序查找要播报的页面名称：先检查 `document.title`，然后是 `<h1>` 元素，最后是 URL 路径名。为了获得最佳的无障碍体验，请确保应用中每个页面都有唯一且具描述性的标题。

## Lint 检查

Next.js 开箱即提供[集成的 ESLint 体验](https://nextjs.org/docs/pages/api-reference/config/eslint)，包含针对 Next.js 的自定义规则。默认情况下，Next.js 包含 `eslint-plugin-jsx-a11y`，帮助尽早发现无障碍问题，包括对以下规则的警告：

- [aria-props](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/aria-props.md?rgh-link-date=2021-06-04T02%3A10%3A36Z)
- [aria-proptypes](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/aria-proptypes.md?rgh-link-date=2021-06-04T02%3A10%3A36Z)
- [aria-unsupported-elements](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/aria-unsupported-elements.md?rgh-link-date=2021-06-04T02%3A10%3A36Z)
- [role-has-required-aria-props](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/role-has-required-aria-props.md?rgh-link-date=2021-06-04T02%3A10%3A36Z)
- [role-supports-aria-props](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y/blob/HEAD/docs/rules/role-supports-aria-props.md?rgh-link-date=2021-06-04T02%3A10%3A36Z)

例如，该插件会帮助你确保为 `img` 标签添加替代文本、使用正确的 `aria-*` 属性、使用正确的 `role` 属性等。

## 无障碍资源

- [WebAIM WCAG 检查清单](https://webaim.org/standards/wcag/checklist)
- [WCAG 2.2 指南](https://www.w3.org/TR/WCAG22/)
- [The A11y Project](https://www.a11yproject.com/)
- 检查前景色与背景色元素之间的[颜色对比度](https://developer.mozilla.org/docs/Web/Accessibility/Understanding_WCAG/Perceivable/Color_contrast)
- 处理动画时使用 [`prefers-reduced-motion`](https://web.dev/prefers-reduced-motion/)
