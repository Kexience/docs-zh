---
source_url: https://docs.djangoproject.com/en/6.1/topics/auth/
source_hash: sha256:d7d689376284cd97b94b71b867c3616b560d8fead08f017ba2c0944f0a5bf664
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# Django 中的用户认证

Django 自带用户认证系统。它处理用户账户、组、权限以及基于 cookie 的用户会话。本节的文档说明默认实现开箱即用的工作方式，以及如何[扩展和定制](customizing/index.md)它以满足项目需求。

## 概览

Django 认证系统同时处理认证与授权。简而言之，认证验证用户确实是他们所声称的那个人，授权则决定已认证的用户可以做什么。这里的“认证”一词同时指代这两项任务。

认证系统由以下部分组成：

- 用户
- 权限：二元（是/否）标志，用于指定某个用户是否可以执行某项任务。
- 组：一种通用的方式，把标签和权限应用到多个用户上。
- 可配置的 password 散列系统
- 用于让用户登录或限制内容的表单与视图工具
- 可插拔的后端系统

Django 中的认证系统力求非常通用，因此并不提供 Web 认证系统中常见的某些功能。其中一些常见问题的解决方案已在第三方包中实现：

- 密码强度检查
- 限制登录尝试频率
- 针对第三方进行认证（例如 OAuth）
- 对象级权限

## 安装

认证支持作为 Django contrib 模块打包在 `django.contrib.auth` 中。默认情况下，[`django-admin
startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 生成的 `settings.py` 已包含所需配置，其中包括 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置里的两项：

1. `'django.contrib.auth'` 包含认证框架的核心及其默认模型。
2. `'django.contrib.contenttypes'` 是 Django 的[内容类型系统](https://docs.djangoproject.com/en/6.1/ref/contrib/contenttypes/)，它让权限能够与你创建的模型关联。

以及 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 配置里的这些项：

1. [`SessionMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.sessions.middleware.SessionMiddleware) 跨请求管理[会话](../http/sessions/index.md)。
2. [`AuthenticationMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.AuthenticationMiddleware) 使用会话把用户与请求关联起来。

有了这些配置，运行 `manage.py migrate` 命令就会为认证相关模型创建必要的数据库表，并为已安装应用中的任何模型创建权限。

## 用法

[使用 Django 的默认实现](default/index.md)

- [使用 User 对象](default/index.md#user-objects)
- [权限与授权](default/index.md#topic-authorization)
- [Web 请求中的认证](default/index.md#auth-web-requests)
- [在管理后台中管理用户](default/index.md#auth-admin)

[默认实现的 API 参考](https://docs.djangoproject.com/en/6.1/ref/contrib/auth/)

[定制用户与认证](customizing/index.md)

[Django 中的密码管理](passwords/index.md)
