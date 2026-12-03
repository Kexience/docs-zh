---
source_url: https://docs.djangoproject.com/en/6.1/intro/tutorial06/
source_hash: sha256:ae4ac8178c58f924dd7cd39536cda4230143b76f43968f872f60436853d3f1cf
translated_at: 2026-12-03T16:06:17+08:00
translation_version: 1
---

# 编写你的第一个 Django 应用，第 6 部分

本教程从[教程 5](../tutorial05/index.md)结束的地方继续。我们已经构建了一个经过测试的投票应用，现在要给它加上样式表和一张图片。

除了服务器生成的 HTML 之外，Web 应用通常还需要提供一些渲染完整网页所必需的额外文件——例如图片、JavaScript 或 CSS。在 Django 中，我们把这些文件称为“静态文件”。

对于小项目来说这不是什么大问题，因为你可以把静态文件放在 Web 服务器能找到的某个地方。但在更大的项目里——尤其是由多个应用组成的项目——处理每个应用提供的多套静态文件就会开始变得棘手。

`django.contrib.staticfiles` 就是为此而生的：它把你每个应用（以及你指定的任何其他位置）中的静态文件收集到一个便于在生产环境中提供的位置。

> **在哪里寻求帮助：**
>
> 如果你在学习本教程的过程中遇到困难，请前往 FAQ 的[获取帮助](https://docs.djangoproject.com/en/6.1/faq/help/)一节。

## 定制*应用*的外观

首先，在你的 `polls` 目录下创建一个名为 `static` 的目录。Django 会在那里查找静态文件，就像 Django 在 `polls/templates/` 里查找模板一样。

Django 的 [`STATICFILES_FINDERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATICFILES_FINDERS) 配置包含一个查找器列表，它们知道如何从各种来源发现静态文件。其中一个默认项是 `AppDirectoriesFinder`，它会在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中每个应用里查找“static”子目录，就像我们刚在 `polls` 中创建的那个。管理站点也为其静态文件使用相同的目录结构。

在你刚创建的 `static` 目录里，再创建一个名为 `polls` 的目录，并在其中创建一个名为 `style.css` 的文件。也就是说，你的样式表应该位于 `polls/static/polls/style.css`。由于 `AppDirectoriesFinder` 静态文件查找器的工作方式，你可以在 Django 中用 `polls/style.css` 引用这个静态文件，这与引用模板路径的方式类似。

> **静态文件命名空间**
>
> 和模板一样，我们*或许*可以直接把静态文件放在 `polls/static` 里（而不另建一个 `polls` 子目录），但那其实是个坏主意。Django 会选择它找到的第一个名字匹配的静态文件，如果你在*另一个*应用里有一个同名静态文件，Django 就无法区分它们。我们需要能够把 Django 指向正确的那个，而确保这一点最好的办法就是给它们加上*命名空间*：也就是把这些静态文件放到以应用自身命名的*另一个*目录里。

把下面的代码放进那个样式表（`polls/static/polls/style.css`）：

**polls/static/polls/style.css**

```css
li a {
    color: green;
}
```

接下来，在 `polls/templates/polls/index.html` 的顶部加上：

**polls/templates/polls/index.html**

```html+django
{% load static %}

<link rel="stylesheet" href="{% static 'polls/style.css' %}">
```

`{% static %}` 模板标签会生成静态文件的绝对 URL。

开发阶段你需要做的就这些。

启动服务器（如果已经在运行就重启它）：

**Linux/macOS**

```console
$ python manage.py runserver
```

**Windows**

```text
...\> py manage.py runserver
```

重新加载 `http://localhost:8000/polls/`，你应该会看到问题链接变成了绿色（Django 风格！），这说明你的样式表被正确加载了。

## 添加背景图

接下来，我们为图片创建一个子目录。在 `polls/static/polls/` 目录下创建一个 `images` 子目录。在这个目录里，放入任何你想用作背景的图片文件。就本教程而言，我们使用一个名为 `background.png` 的文件，它的完整路径是 `polls/static/polls/images/background.png`。

然后，在样式表（`polls/static/polls/style.css`）中添加对这张图片的引用：

**polls/static/polls/style.css**

```css
body {
    background: white url("images/background.png") no-repeat;
}
```

重新加载 `http://localhost:8000/polls/`，你应该会看到背景图加载在屏幕左上角。

> **警告**
>
> `{% static %}` 模板标签不能用于那些并非由 Django 生成的静态文件，比如你的样式表。你应当始终使用**相对路径**来在静态文件之间相互链接，因为这样你就可以修改 [`STATIC_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_URL)（[`static`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-static) 模板标签用它来生成 URL），而不必同时修改静态文件里的一堆路径。

这些就是**基础**。关于配置以及框架附带的其他内容，更多细节见[静态文件操作指南](https://docs.djangoproject.com/en/6.1/howto/static-files/)和 [staticfiles 参考](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/)。[部署静态文件](https://docs.djangoproject.com/en/6.1/howto/static-files/deployment/)讨论了如何在真实服务器上使用静态文件。

当你对静态文件比较熟悉之后，请阅读[本教程的第 7 部分](../tutorial07/index.md)，学习如何定制 Django 自动生成的管理站点。
