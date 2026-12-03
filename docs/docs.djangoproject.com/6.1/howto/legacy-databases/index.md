---
source_url: https://docs.djangoproject.com/en/6.1/howto/legacy-databases/
source_hash: sha256:214fcd1139b981fefbe9282b10db0793dc3d96eab687f48d68c0b5b04ea9afe9
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何把 Django 与旧有数据库集成

虽然 Django 最适合开发新应用，但把它集成到旧有数据库中也完全可行。Django 包含一些实用工具，可以尽可能自动化这个过程。

本文档假定你了解 Django 的基础知识，如[教程](../../intro/tutorial01/index.md)中所述。

设置好 Django 之后，你将按照以下大致流程与现有数据库集成。

## 把数据库参数告诉 Django

你需要告诉 Django 你的数据库连接参数是什么，以及数据库的名称是什么。做法是编辑 [`DATABASES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASES) 配置，并为 `'default'` 连接的以下键赋值：

- [`NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-NAME)
- [`ENGINE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DATABASE-ENGINE)
- [`USER`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-USER)
- [`PASSWORD`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PASSWORD)
- [`HOST`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-HOST)
- [`PORT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-PORT)

## 自动生成模型

Django 自带一个名为 [`inspectdb`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-inspectdb) 的工具，它可以通过内省现有数据库来创建模型。你可以运行以下命令查看输出：

```bash
$ python manage.py inspectdb
```

使用标准的 Unix 输出重定向把它保存为文件：

```bash
$ python manage.py inspectdb > models.py
```

这个特性是一种快捷方式，而非确定性的模型生成。更多信息参见 [`inspectdb` 的文档](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-inspectdb)。

清理完模型后，把文件命名为 `models.py` 并放到存放应用的 Python 包中。然后把该应用添加到你的 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置中。

默认情况下，[`inspectdb`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-inspectdb) 创建的是不受管理的模型。也就是说，模型 `Meta` 类中的 `managed = False` 告诉 Django 不要管理每个表的创建、修改和删除：

```python
class Person(models.Model):
    id = models.IntegerField(primary_key=True)
    first_name = models.CharField(max_length=70)

    class Meta:
        managed = False
        db_table = "CENSUS_PERSONS"
```

如果你确实想让 Django 管理表的生命周期，你需要把上面的 [`managed`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.managed) 选项改为 `True`（或者删掉它，因为 `True` 是它的默认值）。

## 安装 Django 的核心表

接下来，运行 [`migrate`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-migrate) 命令，安装任何额外需要的数据库记录，例如 admin 权限和内容类型：

```bash
$ python manage.py migrate
```

## 测试并调整

这些就是基本步骤——从这里开始，你会想调整 Django 生成的模型，直到它们按你希望的方式工作。试着通过 Django 数据库 API 访问你的数据，试着通过 Django 管理站点编辑对象，并相应地编辑模型文件。
