---
source_url: https://docs.djangoproject.com/en/6.1/howto/initial-data/
source_hash: sha256:bce4d0b4277f3477b1436e0b94f41b096be1bb1916a6c230145cd80326ea781d
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何为模型提供初始数据

在你初次设置应用时，有时用硬编码的数据预填充数据库是很有用的。你可以通过迁移或夹具（fixture）提供初始数据。

## 用迁移提供初始数据

要为应用自动加载初始数据，请创建一个[数据迁移](../../topics/migrations/index.md#data-migrations)。迁移在设置测试数据库时会运行，因此数据在那里也可用，但受[一些限制](../../topics/testing/overview/index.md#test-case-serialized-rollback)的约束。

## 用夹具提供数据

你也可以用[夹具](../../topics/db/fixtures/index.md#fixtures-explanation)提供数据，不过这些数据不会自动加载，除非你使用 [`TransactionTestCase.fixtures`](../../topics/testing/tools/index.md#django.test.TransactionTestCase.fixtures)。

夹具是一组数据，Django 知道如何把它们导入数据库。如果你已经有一些数据，创建夹具最直接的方式是使用 [`manage.py dumpdata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-dumpdata) 命令。或者，你也可以手工编写夹具；夹具可以写成 JSON、XML 或 YAML（需安装 [PyYAML](https://pyyaml.org/)）文档。[序列化文档](../../topics/serialization/index.md)对每种受支持的[序列化格式](../../topics/serialization/index.md#serialization-formats)有更多细节。

作为示例，下面是一个 `Person` 模型的夹具在 JSON 中可能的样子：

```javascript
[
  {
    "model": "myapp.person",
    "pk": 1,
    "fields": {
      "first_name": "John",
      "last_name": "Lennon"
    }
  },
  {
    "model": "myapp.person",
    "pk": 2,
    "fields": {
      "first_name": "Paul",
      "last_name": "McCartney"
    }
  }
]
```

下面是同一个夹具的 YAML 形式：

```yaml
- model: myapp.person
  pk: 1
  fields:
    first_name: John
    last_name: Lennon
- model: myapp.person
  pk: 2
  fields:
    first_name: Paul
    last_name: McCartney
```

你会把这些数据存放在应用内的 `fixtures` 目录中。

你可以通过调用 [`manage.py loaddata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-loaddata) `<fixturename>` 来加载数据，其中 `<fixturename>` 是你创建的夹具文件名。每次运行 [`loaddata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-loaddata) 时，数据都会从夹具中读出并重新加载到数据库。注意这意味着，如果你修改了某个夹具创建的某一行，然后再次运行 [`loaddata`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-loaddata)，你做的修改就会被抹掉。

### 告诉 Django 去哪里查找夹具文件

默认情况下，Django 在每个应用内部的 `fixtures` 目录中查找夹具，因此命令 `loaddata sample` 会找到文件 `my_app/fixtures/sample.json`。这对相对路径同样有效，因此 `loaddata my_app/sample` 会找到文件 `my_app/fixtures/my_app/sample.json`。

Django 还会在 [`FIXTURE_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-FIXTURE_DIRS) 配置中提供的目录列表里查找夹具。

要完全阻止默认的搜索行为，请用绝对路径指定夹具文件的位置，例如 `loaddata /path/to/sample`。

> **为夹具文件加命名空间**
>
> Django 会使用它找到的第一个名称匹配的夹具文件，因此如果你在不同应用中有同名的夹具文件，你就无法在 `loaddata` 命令中区分它们。避免这个问题最简单的方法是为夹具文件*加命名空间*。也就是把它们放在以所属应用命名的目录内，如上面的相对路径示例所示。

> **参见**
>
> [测试框架](../../topics/testing/tools/index.md#topics-testing-fixtures)也会使用夹具来帮助建立一个一致的测试环境。
