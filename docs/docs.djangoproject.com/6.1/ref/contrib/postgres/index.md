---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/
source_hash: sha256:ff638874a3153242d1096381437f7f45f3380fe5349e3269a880fac26c7cc643
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# `django.contrib.postgres`

PostgreSQL 有许多 Django 支持的其他数据库所不具备的特性。这个可选模块包含针对多种 PostgreSQL 特有数据类型的模型字段和表单字段。

> **注意**
>
> Django 现在是、将来也仍是一个与数据库无关的 Web 框架。我们鼓励为 Django 社区编写可复用应用的人尽可能编写与数据库无关的代码。不过我们也认识到，用 Django 编写的真实项目不必与数据库无关。事实上，一个项目一旦达到一定规模，更换底层数据存储就已经是一个重大挑战，且很可能需要在某些方面修改代码库，以处理不同数据存储之间的差异。
>
> Django 提供了对若干只在 PostgreSQL 上可用的数据类型的支持。并不存在什么根本性的原因阻止（例如）`contrib.mysql` 模块的出现，只不过 PostgreSQL 在所支持的数据库中特性最为丰富，因此它的用户受益最多。

- PostgreSQL 特有的聚合函数

  - 通用聚合函数
  - 用于统计的聚合函数
  - 用法示例
- PostgreSQL 特有的数据库约束

  - `ExclusionConstraint`
- PostgreSQL 特有的查询表达式

  - `ArraySubquery()` 表达式
- PostgreSQL 特有的模型字段

  - 为这些字段建立索引
  - `ArrayField`
  - `HStoreField`
  - 范围字段
- PostgreSQL 特有的表单字段和部件

  - 字段
  - 部件
- PostgreSQL 特有的数据库函数

  - `RandomUUID`
  - `TransactionNow`
- PostgreSQL 特有的模型索引

  - `BloomIndex`
  - `BrinIndex`
  - `BTreeIndex`
  - `GinIndex`
  - `GistIndex`
  - `HashIndex`
  - `SpGistIndex`
  - `OpClass()` 表达式
- PostgreSQL 特有的查找

  - 三元组相似度
  - `Unaccent`
- 数据库迁移操作

  - 使用迁移创建扩展
  - `CreateExtension`
  - `BloomExtension`
  - `BtreeGinExtension`
  - `BtreeGistExtension`
  - `CITextExtension`
  - `CryptoExtension`
  - `HStoreExtension`
  - `TrigramExtension`
  - `UnaccentExtension`
  - 使用迁移管理排序规则
  - 并发索引操作
  - 添加约束但不强制验证
- 全文搜索

  - `search` 查找
  - `SearchVector`
  - `SearchQuery`
  - `SearchRank`
  - `SearchHeadline`
  - 改变搜索配置
  - 为查询加权
  - `Lexeme`
  - 性能
  - 三元组相似度
- 验证器

  - `KeysValidator`
  - 范围验证器
