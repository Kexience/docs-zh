---
source_url: https://docs.djangoproject.com/en/6.1/intro/tutorial07/
source_hash: sha256:38295738d473a0b6aca11759e8eaeb9d7f5a88855bddbfa3ce845567dd8011b7
translated_at: 2026-12-03T16:06:17+08:00
translation_version: 1
---

# 编写你的第一个 Django 应用，第 7 部分

本教程从[教程 6](../tutorial06/index.md)结束的地方继续。我们继续开发投票应用，这次聚焦于定制 Django 自动生成的管理站点——我们最初在[教程 2](../tutorial02/index.md)中探索过它。

> **在哪里寻求帮助：**
>
> 如果你在学习本教程的过程中遇到困难，请前往 FAQ 的[获取帮助](https://docs.djangoproject.com/en/6.1/faq/help/)一节。

## 定制管理后台表单

通过 `admin.site.register(Question)` 注册 `Question` 模型之后，Django 能够构造出一个默认的表单表示。很多时候，你想定制管理后台表单的外观和行为。为此，你在注册对象时告诉 Django 你想要的选项。

我们通过重新排列编辑表单上的字段来看看它是怎么工作的。把 `admin.site.register(Question)` 这一行替换为：

**polls/admin.py**

```python
from django.contrib import admin

from .models import Question

class QuestionAdmin(admin.ModelAdmin):
    fields = ["pub_date", "question_text"]

admin.site.register(Question, QuestionAdmin)
```

每当你需要修改某个模型的管理后台选项时，都遵循这个模式——创建一个模型管理类，然后把它作为第二个参数传给 `admin.site.register()`。

上面这个改动让“Publication date”排在“Question”字段前面：

![字段已被重新排序](https://docs.djangoproject.com/en/6.1/_images/admin07.png)

只有两个字段的话，这并不稀奇；但对于有几十个字段的管理后台表单来说，选择一个符合直觉的顺序是个重要的可用性细节。

说到有几十个字段的表单，你可能想把表单拆成字段组（fieldset）：

**polls/admin.py**

```python
from django.contrib import admin

from .models import Question

class QuestionAdmin(admin.ModelAdmin):
    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Date information", {"fields": ["pub_date"]}),
    ]

admin.site.register(Question, QuestionAdmin)
```

[`fieldsets`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.fieldsets) 中每个元组的第一个元素是字段组的标题。现在我们的表单长这样：

![表单现在有了字段组](https://docs.djangoproject.com/en/6.1/_images/admin08t.png)

## 添加关联对象

好了，我们的 Question 管理页面已经有了，但一个 `Question` 有多个 `Choice`，而管理页面并不显示选项。

暂时还不显示。

这个问题有两种解决办法。第一种是像注册 `Question` 那样，把 `Choice` 也注册到管理后台：

**polls/admin.py**

```python
from django.contrib import admin

from .models import Choice, Question

# ...
admin.site.register(Choice)
```

现在“Choices”成了 Django 管理后台里的一个可用选项。“Add choice”表单长这样：

![Choice 管理页面](https://docs.djangoproject.com/en/6.1/_images/admin09.png)

在这个表单里，“Question”字段是一个下拉框，包含数据库中的每一个问题。Django 知道 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 在管理后台中应该表示为一个 `<select>` 下拉框。在我们的例子里，目前只有一个问题。

另外注意“Question”字段右边的“Add another question”按钮（显示为加号）。每个 `ForeignKey` 关系都免费享有这个按钮。点击这个按钮，会弹出一个带“Add question”表单的窗口。如果你在那个窗口中添加一个问题并点击“Save”，Django 会把它保存到数据库，并动态地把它添加为你眼前这个“Add choice”表单中已选中的选项。

不过说实话，往系统里添加 `Choice` 对象这样挺低效的。更好的做法是：在创建 `Question` 对象时，直接一并添加一组 Choice。我们就来实现它。

删掉针对 `Choice` 模型的 `register()` 调用。然后，把 `Question` 的注册代码改成：

**polls/admin.py**

```python
from django.contrib import admin

from .models import Choice, Question

class ChoiceInline(admin.StackedInline):
    model = Choice
    extra = 3

class QuestionAdmin(admin.ModelAdmin):
    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Date information", {"fields": ["pub_date"], "classes": ["collapse"]}),
    ]
    inlines = [ChoiceInline]

admin.site.register(Question, QuestionAdmin)
```

这告诉 Django：“`Choice` 对象在 `Question` 管理页面上编辑。默认提供 3 个选项的输入位置。”

加载“Add question”页面看看效果：

![Add question 页面现在带上了选项](https://docs.djangoproject.com/en/6.1/_images/admin10t.png)

它是这样工作的：有 `extra` 个（3 个）关联 Choice 的槽位；而且每次你回到某个已创建对象的“Change”页面时，都会再有三个额外的槽位。

在当前三个槽位的末尾，你会看到一个“Add another Choice”链接。点击它会添加一个新的槽位。如果你想删掉刚添加的槽位，可以点击该槽位右上角的 X。下面的图片显示了一个动态添加的槽位：

![动态添加的额外槽位](https://docs.djangoproject.com/en/6.1/_images/admin14t.png)

不过有个小问题：显示输入关联 `Choice` 对象的所有字段会占用大量屏幕空间。为此，Django 提供了一种表格化的方式来展示内联关联对象。要使用它，把 `ChoiceInline` 的声明改成：

**polls/admin.py**

```python
class ChoiceInline(admin.TabularInline): ...
```

改用 `TabularInline`（而不是 `StackedInline`）之后，关联对象会以更紧凑、基于表格的格式显示：

![Add question 页面现在有更紧凑的选项](https://docs.djangoproject.com/en/6.1/_images/admin11t.png)

注意这里多了一个“Delete?”列，允许删除通过“Add another Choice”按钮添加的行，以及已经保存过的行。

## 定制管理后台的修改列表

现在 Question 管理页面看起来不错了，我们再对“修改列表”页面做点调整——也就是显示系统中所有问题的那个页面。

它目前长这样：

![投票应用修改列表页面](https://docs.djangoproject.com/en/6.1/_images/admin04t.png)

默认情况下，Django 显示每个对象的 `str()`。但有时候如果能显示单独的字段会更有帮助。为此，使用 [`list_display`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.list_display) 管理选项，它是一个字段名列表，这些字段会以列的形式显示在该对象的修改列表页面上：

**polls/admin.py**

```python
class QuestionAdmin(admin.ModelAdmin):
    # ...
    list_display = ["question_text", "pub_date"]
```

保险起见，我们再把[教程 2](../tutorial02/index.md)里的 `was_published_recently()` 方法也加进去：

**polls/admin.py**

```python
class QuestionAdmin(admin.ModelAdmin):
    # ...
    list_display = ["question_text", "pub_date", "was_published_recently"]
```

现在问题修改列表页面长这样：

![更新后的投票应用修改列表页面](https://docs.djangoproject.com/en/6.1/_images/admin12t.png)

你可以点击列标题按这些值排序——但 `was_published_recently` 这个标题除外，因为不支持按任意方法的输出排序。另外注意，`was_published_recently` 的列标题默认就是方法名（下划线替换成空格），而且每行包含输出的字符串表示。

你可以给那个方法加上 [`display()`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.display) 装饰器来改进它（需要扩展[教程 2](../tutorial02/index.md)里创建的 `polls/models.py` 文件），如下所示：

**polls/models.py**

```python
from django.contrib import admin

class Question(models.Model):
    # ...
    @admin.display(
        boolean=True,
        ordering="pub_date",
        description="Published recently?",
    )
    def was_published_recently(self):
        now = timezone.now()
        return now - datetime.timedelta(days=1) <= self.pub_date <= now
```

关于通过装饰器可配置的各项属性，更多信息见 [`list_display`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.list_display)。

再次编辑 `polls/admin.py` 文件，为 `Question` 修改列表页面加一项改进：用 [`list_filter`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.list_filter) 添加过滤器。在 `QuestionAdmin` 中加入下面这行：

```python
list_filter = ["pub_date"]
```

这会添加一个“Filter”侧边栏，让人们按 `pub_date` 字段筛选修改列表：

![更新后的投票应用修改列表页面](https://docs.djangoproject.com/en/6.1/_images/admin13t.png)

显示哪种过滤器取决于你所筛选的字段类型。因为 `pub_date` 是 [`DateTimeField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateTimeField)，Django 知道要给出合适的筛选选项：“Any date”、“Today”、“Past 7 days”、“This month”、“This year”。

一切都很顺利。再加点搜索功能：

```python
search_fields = ["question_text"]
```

这会在修改列表顶部添加一个搜索框。当有人输入搜索词时，Django 会搜索 `question_text` 字段。你想用多少字段都行——不过由于它在背后使用的是 `LIKE` 查询，把搜索字段数量限制在合理范围内会让数据库更容易完成搜索。

顺便说一下，修改列表还免费提供了分页。默认每页显示 100 条。

> **参见**
>
> 下列 [`ModelAdmin`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin) 选项可以进一步定制修改列表：[`list_per_page`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.list_per_page)、[`search_fields`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.search_fields)、[`date_hierarchy`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.date_hierarchy) 和 [`list_display`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.ModelAdmin.list_display)。

## 定制管理后台的外观

显然，每个管理页面顶上写着“Django administration”很可笑。那只是占位文字。

不过你可以用 Django 的模板系统改掉它。Django 管理后台由 Django 自身驱动，它的界面使用 Django 自己的模板系统。

### 定制*项目*的模板

在 `djangotutorial` 目录里创建一个 `templates` 目录。模板可以放在文件系统上 Django 能访问的任何位置。（Django 以你的服务器所使用的用户身份运行。）不过，把模板放在项目里是一个值得遵循的好惯例。

打开你的配置文件（记得是 `mysite/settings.py`），在 [`TEMPLATES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES) 配置里加一个 [`DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-DIRS) 选项：

**mysite/settings.py**

```python
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]
```

[`DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-DIRS) 是一个文件系统目录列表，加载 Django 模板时会检查这些目录；它是一个搜索路径。

> **组织模板**
>
> 和静态文件一样，我们*可以*把所有模板放在一个大模板目录里，那也能正常运作。不过，属于某个特定应用的模板应该放在该应用的模板目录（例如 `polls/templates`）里，而不是项目的（`templates`）里。我们会在[可复用应用教程](../reusable-apps/index.md)中详细讨论*为什么*要这样做。

现在在 `templates` 里创建一个名为 `admin` 的目录，并把 Django 源码中默认管理后台模板目录里的 `admin/base_site.html` 模板（[django/contrib/admin/templates](https://github.com/django/django/blob/main/django/contrib/admin/templates)）复制到那个目录里。

> **Django 的源文件在哪？**
>
> 如果你找不到系统上 Django 源文件的位置，运行下面的命令：
>
> **Linux/macOS**
>
> ```console
> $ python -c "import django; print(django.__path__)"
> ```
>
> **Windows**
>
> ```text
> ...\> py -c "import django; print(django.__path__)"
> ```

然后编辑这个文件，把 `{{ site_header|default:_('Django administration') }}`（包括花括号）替换成你想要的站点名称。最后你会得到类似这样的一段代码：

```html+django
{% block branding %}
<div id="site-name"><a href="{% url 'admin:index' %}">Polls Administration</a></div>
{% if user.is_anonymous %}
  {% include "admin/color_theme_toggle.html" %}
{% endif %}
{% endblock %}
```

我们用这种方式来教你如何覆盖模板。在实际项目中，你多半会用 [`django.contrib.admin.AdminSite.site_header`](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/#django.contrib.admin.AdminSite.site_header) 属性来更轻松地完成这个特定的定制。

这个模板文件里有很多像 `{% block branding %}` 和 `{{ title }}` 这样的文本。`{%` 和 `{{` 标签是 Django 模板语言的一部分。当 Django 渲染 `admin/base_site.html` 时，这个模板语言会被求值，从而生成最终的 HTML 页面，正如我们在[教程 3](../tutorial03/index.md)中看到的那样。

注意，Django 的任何一个默认管理模板都可以被覆盖。要覆盖某个模板，就像你对 `base_site.html` 所做的那样——把它从默认目录复制到你的自定义目录中，然后修改。

### 定制*应用*的模板

细心的读者会问：但如果 [`DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-DIRS) 默认是空的，Django 又是怎么找到默认管理模板的呢？答案是：由于 [`APP_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-APP_DIRS) 被设为 `True`，Django 会自动在每个应用包里查找 `templates/` 子目录，作为后备（别忘了 `django.contrib.admin` 也是一个应用）。

我们的投票应用不是很复杂，不需要自定义管理模板。但如果它变得更复杂，并且为了某些功能需要修改 Django 的标准管理模板，那么修改*应用*的模板，而不是*项目*的模板，会更合理。这样，你就可以把投票应用放进任何新项目，并确信它能找到自己需要的自定义模板。

关于 Django 如何查找模板的更多信息，请参阅[模板加载文档](https://docs.djangoproject.com/en/6.1/topics/templates/#template-loading)。

## 定制管理后台首页

类似地，你可能想定制 Django 管理后台首页的外观。

默认情况下，它会按字母顺序显示 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中所有已在 admin 应用中注册的应用。你可能想对布局做些大的改动。毕竟，首页大概是管理后台中最重要的页面，它应该易于使用。

要定制的模板是 `admin/index.html`。（做法与上一节中的 `admin/base_site.html` 相同——把它从默认目录复制到你的自定义模板目录。）编辑这个文件，你会看到它使用了一个名为 `app_list` 的模板变量。该变量包含每一个已安装的 Django 应用。你可以不用它，而是以你认为最好的方式硬编码指向特定对象管理页面的链接。

当你对管理后台比较熟悉之后，请阅读[本教程的第 8 部分](../tutorial08/index.md)，学习如何使用第三方包。
