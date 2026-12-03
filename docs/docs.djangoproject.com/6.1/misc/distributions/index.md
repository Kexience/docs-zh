---
source_url: https://docs.djangoproject.com/en/6.1/misc/distributions/
source_hash: sha256:a21a568648deda7c38f491b80c06e06474a3978b6df9cc567de94f3259e5a360
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# Django 的第三方发行版

现在许多第三方发行者都在提供与其包管理系统集成的 Django 版本。这些版本可以让 Django 用户的安装与升级变得更加轻松，因为这种集成包含了自动安装 Django 所需依赖项（如数据库适配器）的能力。

通常，这些包基于 Django 最新的稳定版，所以如果你想使用 Django 的开发版，就需要按照说明从我们的 Git 仓库[安装开发版](../../topics/install/index.md#installing-development-version)。

如果你使用的是 Linux 或某个 Unix 系统（例如 OpenSolaris），请向你的发行者咨询他们是否已经打包了 Django。如果你使用的是某个 Linux 发行版，却不知道如何查明某个包是否可用，那么现在正是学习的好时机。Django Wiki 上有一份[第三方发行版](https://code.djangoproject.com/wiki/Distributions)列表可以帮到你。

## 面向发行者

如果你想把 Django 打包发行，我们很乐意提供帮助！请在 [Django 论坛](https://forum.djangoproject.com/)上做个自我介绍。

我们也鼓励所有发行者订阅 [django-announce](../../internals/mailing-lists/index.md#django-announce-mailing-list) 邮件列表，这是一个（流量非常）低的列表，用于发布 Django 新版本和重要缺陷修复的公告。
