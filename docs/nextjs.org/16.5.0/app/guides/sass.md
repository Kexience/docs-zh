---
source_url: https://nextjs.org/docs/app/guides/sass
source_hash: sha256:decfe4e7d2df062a187aa1f8892a823e5a1e9ab8b66d8cf99d0b9f48ef250e89
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# 如何使用 Sass

安装包之后，Next.js 内置支持集成 Sass，可同时使用 `.scss` 和 `.sass` 扩展名。你可以通过 CSS Modules 和 `.module.scss` 或 `.module.sass` 扩展名来使用组件级 Sass。

首先安装 [`sass`](https://github.com/sass/sass)：

**pnpm**

```bash
pnpm add -D sass
```

**npm**

```bash
npm install --save-dev sass
```

**yarn**

```bash
yarn add -D sass
```

**bun**

```bash
bun add -D sass
```

> **Good to know:**
>
> Sass 支持[两种不同的语法](https://sass-lang.com/documentation/syntax)，各有自己的扩展名。
> `.scss` 扩展名要求使用 [SCSS 语法](https://sass-lang.com/documentation/syntax#scss)，
> 而 `.sass` 扩展名要求使用[缩进语法（"Sass"）](https://sass-lang.com/documentation/syntax#the-indented-syntax)。
>
> 如果不确定该选哪个，请从 `.scss` 扩展名开始，它是 CSS 的超集，而且不需要你学习
> 缩进语法（"Sass"）。

### 自定义 Sass 选项

如果想配置 Sass 选项，请使用 `next.config` 中的 `sassOptions`。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  sassOptions: {
    additionalData: `$var: red;`,
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */

const nextConfig = {
  sassOptions: {
    additionalData: `$var: red;`,
  },
}

module.exports = nextConfig
```

#### 实现

你可以用 `implementation` 属性指定要使用的 Sass 实现。默认情况下，Next.js 使用 [`sass`](https://www.npmjs.com/package/sass) 包。

**TypeScript**

```ts title="next.config.ts" 
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  sassOptions: {
    implementation: 'sass-embedded',
  },
}

export default nextConfig
```

**JavaScript**

```js title="next.config.js" 
/** @type {import('next').NextConfig} */

const nextConfig = {
  sassOptions: {
    implementation: 'sass-embedded',
  },
}

module.exports = nextConfig
```

### Sass 变量

Next.js 支持从 CSS Module 文件导出的 Sass 变量。

例如，使用导出的 `primaryColor` Sass 变量：

```scss title="app/variables.module.scss"
$primary-color: #64ff00;

:export {
  primaryColor: $primary-color;
}
```

```jsx title="app/page.js"
// maps to root `/` URL

import variables from './variables.module.scss'

export default function Page() {
  return <h1 style={{ color: variables.primaryColor }}>Hello, Next.js!</h1>
}
```
