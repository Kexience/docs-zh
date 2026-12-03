---
source_url: https://docs.djangoproject.com/en/6.1/faq/usage/
source_hash: sha256:ba273013247e0d202dffae554f8d0c998013d44d7a4f2ed9420f1e57f427a674
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 常见问题：使用 Django

## 为什么我会遇到导入 [`DJANGO_SETTINGS_MODULE`](../../topics/settings/index.md#envvar-DJANGO_SETTINGS_MODULE) 的错误？

请确认：

- 环境变量 [`DJANGO_SETTINGS_MODULE`](../../topics/settings/index.md#envvar-DJANGO_SETTINGS_MODULE) 被设置成一个完全限定的 Python 模块（即 `mysite.settings`）。
- 该模块在 `sys.path` 上（`import mysite.settings` 应该能成功）。
- 该模块不包含语法错误。

## 我受不了你们的模板语言。我非得用它吗？

我们恰好认为我们的模板引擎是有史以来最棒的东西，但我们也承认，选择模板语言近乎宗教信仰。Django 并没有任何地方要求你必须使用这套模板语言，所以如果你钟情于 Jinja2、Mako 或者其他什么，尽管用它们。

## 我非得用你们的模型/数据库层吗？

不用。就像模板系统一样，模型/数据库层与框架的其余部分是解耦的。

唯一的例外是：如果你使用别的数据库库，你就用不上 Django 自动生成的管理站点。那个应用与 Django 数据库层是耦合的。

## 我如何使用图片字段和文件字段？

在模型中使用 [`FileField`](../../ref/models/fields/index.md#django.db.models.FileField) 或 [`ImageField`](../../ref/models/fields/index.md#django.db.models.ImageField) 需要几个步骤：

1. 在你的配置文件中，你需要把 [`MEDIA_ROOT`](../../ref/settings/index.md#std-setting-MEDIA_ROOT) 定义为一个目录的完整路径，你希望 Django 把上传的文件存放在那里。（出于性能考虑，这些文件不存放在数据库中。）把 [`MEDIA_URL`](../../ref/settings/index.md#std-setting-MEDIA_URL) 定义为该目录的公开基础 URL。确保这个目录对 Web 服务器的用户账号可写。
2. 把 [`FileField`](../../ref/models/fields/index.md#django.db.models.FileField) 或 [`ImageField`](../../ref/models/fields/index.md#django.db.models.ImageField) 添加到你的模型中，定义 [`upload_to`](../../ref/models/fields/index.md#django.db.models.FileField.upload_to) 选项来指定 [`MEDIA_ROOT`](../../ref/settings/index.md#std-setting-MEDIA_ROOT) 中用于存放上传文件的子目录。
3. 数据库中只会存储指向文件的路径（相对于 [`MEDIA_ROOT`](../../ref/settings/index.md#std-setting-MEDIA_ROOT)）。你很可能想使用 Django 提供的方便的 [`url`](../../ref/models/fields/index.md#django.db.models.fields.files.FieldFile.url) 属性。例如，如果你的 [`ImageField`](../../ref/models/fields/index.md#django.db.models.ImageField) 叫作 `mug_shot`，你就可以在模板中用 `{{ object.mug_shot.url }}` 取得图片的绝对路径。

## 我如何让某个变量在所有模板中都可用？

有时候你的模板都需要同样的东西。一个常见的例子是动态生成的菜单。乍看之下，把一份公共字典加入模板上下文似乎很合乎逻辑。

在 Django 中做到这一点的最好办法是使用 `RequestContext`。具体做法的细节见这里：[使用 RequestContext](../../ref/templates/api/index.md#subclassing-context-requestcontext)。
