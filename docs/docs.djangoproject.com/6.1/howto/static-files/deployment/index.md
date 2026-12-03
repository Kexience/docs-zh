---
source_url: https://docs.djangoproject.com/en/6.1/howto/static-files/deployment/
source_hash: sha256:69828a67af445d9107750dabe2e3a4b83f9a411813251b465ddd48b14402cdd7
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何部署静态文件

> **另见**
>
> 关于 [`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles) 的入门介绍，参见[如何管理静态文件（例如图片、JavaScript、CSS）](../index.md)。

## 在生产环境中提供静态文件

把静态文件投入生产的基本流程分为两步：在静态文件发生变化时运行 [`collectstatic`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django-admin-collectstatic) 命令，然后设法把收集好的静态文件目录（[`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT)）移动到静态文件服务器上并提供出去。视 `staticfiles` 的 [`STORAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STORAGES) 别名而定，文件可能需要手动移动到新位置，或者由 `Storage` 类的 [`post_process`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django.contrib.staticfiles.storage.StaticFilesStorage.post_process) 方法负责处理。

与所有部署任务一样，细节才是难点所在。每个生产环境的搭建都会略有不同，因此你需要调整基本流程以符合自己的需求。下面列出几种常见模式，或许会有帮助。

### 让 Django 应用自己提供静态文件

虽然 Web 服务器在提供静态文件方面要好得多、也快得多，但仍可以用社区维护的包让 Django 来提供它们。[社区生态](https://www.djangoproject.com/community/ecosystem/#storage-static-files) 页面上重点列出了若干静态文件包。Django Packages 的[静态文件构建器清单](https://djangopackages.org/grids/g/static-builders/)中还有更多选择！

### 从同一台服务器提供站点和静态文件

如果你希望从已经在提供站点的同一台服务器上提供静态文件，流程大致如下：

- 把代码推送到部署服务器。
- 在服务器上运行 [`collectstatic`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django-admin-collectstatic)，把所有静态文件复制到 [`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT)。
- 配置你的 Web 服务器，在 [`STATIC_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_URL) 这个 URL 下提供 [`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT) 中的文件。例如，这里是[用 Apache 和 mod_wsgi 实现的方法](../../deployment/wsgi/modwsgi/index.md#serving-files)。

你很可能想把这个过程自动化，尤其是在有多台 Web 服务器的情况下。

### 从专用服务器提供静态文件

多数较大的 Django 站点会使用一台单独的 Web 服务器——也就是不运行 Django 的那台——来提供静态文件。这台服务器常常运行另一种类型的 Web 服务器——更快但功能不那么齐全。常见的选择有：

- [Nginx](https://nginx.org/en/)
- 精简版的 [Apache](https://httpd.apache.org/)

配置这些服务器超出了本文档的范围；请查阅各自服务器的文档以获取说明。

由于你的静态文件服务器不会运行 Django，你需要修改部署策略，使其大致如下：

- 静态文件发生变化时，在本地运行 [`collectstatic`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django-admin-collectstatic)。
- 把本地的 [`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT) 推送到静态文件服务器上正在被提供服务的目录中。[rsync](https://rsync.samba.org/) 是这一步的常见选择，因为它只需要传输静态文件中发生变化的部分。

### 从云服务或 CDN 提供静态文件

另一种常见做法是从云存储服务商（例如亚马逊的 S3）和/或 CDN（内容分发网络）提供静态文件。这样你就可以不去操心提供静态文件的问题，而且往往能让网页加载更快（尤其是在使用 CDN 时）。

使用这些服务时，基本工作流程与上面类似，只是不再用 `rsync` 把静态文件传输到服务器，而是需要把静态文件传输到存储服务商或 CDN。

实现方式有无数种，但如果该服务商提供了 API，你可以使用[自定义文件存储后端](../../custom-file-storage/index.md) 把 CDN 集成到你的 Django 项目中。如果你自己编写了或正在使用第三方的自定义存储后端，可以在 [`STORAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STORAGES) 中设置 `staticfiles`，告诉 [`collectstatic`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django-admin-collectstatic) 使用它。

例如，如果你在 `myproject.storage.S3Storage` 中编写了一个 S3 存储后端，可以这样使用它：

```python
STORAGES = {
    # ...
    "staticfiles": {"BACKEND": "myproject.storage.S3Storage"}
}
```

配置完成后，你只需要运行 [`collectstatic`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django-admin-collectstatic)，静态文件就会通过你的存储包推送到 S3。如果以后需要换成别的存储服务商，你可能只需改动 [`STORAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STORAGES) 配置中的 `staticfiles`。

关于如何编写这类后端的细节，参见[如何编写自定义存储类](../../custom-file-storage/index.md)。已有一些第三方应用为许多常见的文件存储 API 提供了存储后端。一个不错的起点是 [djangopackages.org 上的概览](https://djangopackages.org/grids/g/storage-backends/)。

## 了解更多

关于 [`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles) 中所有配置、命令、模板标签及其他组成部分的完整细节，参见 [staticfiles 参考文档](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/)。
