---
source_url: https://nextjs.org/docs/app/api-reference/file-conventions/src-folder
source_hash: sha256:427124fb50904111f4ff16d171ad73aff2993e8e9f6e77c0d99e8d71d762a641
translated_at: 2026-12-05T13:08:38+08:00
translation_version: 1
---

# src 文件夹

除了把 Next.js 的特殊 `app` 或 `pages` 目录放在项目根目录之外，Next.js 也支持将应用代码放在 `src` 文件夹下的常见做法。

这样可以把应用代码与大多位于项目根目录的配置文件分开，一些人和团队更偏好这种方式。

要使用 `src` 文件夹，请把 `app` Router 文件夹或 `pages` Router 文件夹分别移动到 `src/app` 或 `src/pages`。

![包含 `src` 文件夹的示例文件夹结构](https://h8DxKfmAPhn8O0p3.public.blob.vercel-storage.com/docs/light/project-organization-src-directory.png)

> **Good to know:**
>
> - `/public` 目录应保留在项目根目录。
> - 诸如 `package.json`、`next.config.js` 和 `tsconfig.json` 之类的配置文件应保留在项目根目录。
> - `.env.*` 文件应保留在项目根目录。
> - 如果根目录中已存在 `app` 或 `pages`，则 `src/app` 或 `src/pages` 会被忽略。
> - 如果你使用 `src`，通常还需要把其他应用文件夹（如 `/components` 或 `/lib`）一并移入。
> - 如果你使用代理，请确保它放在 `src` 文件夹内。
> - 如果你使用 Tailwind CSS，需要在 `tailwind.config.js` 文件的 [content 部分](https://tailwindcss.com/docs/content-configuration)添加 `/src` 前缀。
> - 如果你使用 TypeScript 路径导入（如 `@/*`），应将 `tsconfig.json` 中的 `paths` 对象更新为包含 `src/`。

- [项目结构](../../getting-started/project-structure.md)：了解 Next.js 中的文件夹和文件约定，以及如何组织你的项目。
