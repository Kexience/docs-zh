---
source_url: https://docs.djangoproject.com/en/6.1/howto/delete-app/
source_hash: sha256:fac5dee6364ed35e7190d77164175e2f41178573cc93e874f6258b3f5db50cf5
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何删除 Django 应用

Django 提供了把一组功能组织成 Python 包的能力，这些包称为[应用](../../ref/applications/index.md)。当需求变化时，应用可能变得过时或不再需要。以下步骤有助于安全地删除一个应用。

1. 移除对该应用的所有引用（导入、外键等）。
2. 从对应的 `models.py` 文件中删除所有模型。
3. 通过运行 [`makemigrations`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-makemigrations) 创建相关的迁移。这一步会生成一个删除被移除模型所对应表的迁移，以及任何其他用于更新与这些模型相连关系的必要迁移。
4. 在其它应用的迁移中[压缩（squash）](../../topics/migrations/index.md#migration-squashing)掉对该应用的引用。
5. 在本地应用迁移，运行测试，并验证项目的正确性。
6. 部署／发布更新后的 Django 项目。
7. 从 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中移除该应用。
8. 最后，删除该应用的目录。
