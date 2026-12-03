---
source_url: https://docs.djangoproject.com/en/6.1/intro/reusable-apps/
source_hash: sha256:460b563785c77b71c078c8106a82b1f4f6ca0019cf7339595110217d2194223c
translated_at: 2026-12-03T16:06:17+08:00
translation_version: 1
---

# 进阶教程：如何编写可复用的应用

本进阶教程从[教程 8](../tutorial08/index.md)结束的地方继续。我们要把投票应用变成一个独立的 Python 包，让你可以在新项目中复用它，也可以分享给别人。

如果你最近没有完整做过教程 1–8，建议你先复习一下，好让你手上的示例项目与下面描述的那个一致。

## 可复用性很重要

设计、构建、测试和维护一个 Web 应用是件费力的工作。许多 Python 和 Django 项目都有共同的难题。如果我们能省下一些重复劳动，那该多好？

可复用是 Python 的生存方式。[Python 包索引（PyPI）](https://pypi.org/)上有大量包，可以用在你自己的 Python 程序里。去看看 [Django Packages](https://djangopackages.org)，那里有现成的可复用应用可以集成到你的项目中。Django 本身也是一个普通的 Python 包。

也就是说，你可以拿现成的 Python 包或 Django 应用，组合成你自己的 Web 项目。你只需要编写让项目独一无二的那部分。

假设你要开始一个新项目，需要像我们一直在做的这样的投票应用。怎样才能让这个应用可复用？幸运的是，你已经走在正确的路上了。在[教程 1](../tutorial01/index.md)中，我们看到了如何用 `include` 把 polls 与项目级 URLconf 解耦。在本教程中，我们会进一步让这个应用便于在新项目中使用，并准备好发布给别人安装使用。

> **包？应用？**
>
> Python [包（package）](https://docs.python.org/3/glossary.html#term-package)提供了一种把相关 Python 代码组织起来以便复用的方式。一个包包含一个或多个 Python 代码文件（也叫“模块”）。
>
> 包可以用 `import foo.bar` 或 `from foo import
> bar` 导入。要让一个目录（比如 `polls`）构成包，它必须包含一个特殊文件 `__init__.py`，即使这个文件是空的。
>
> Django *应用*是一个专为在 Django 项目中使用而设计的 Python 包。应用可以使用 Django 的常见约定，比如带有 `models`、`tests`、`urls` 和 `views` 子模块。
>
> 后面我们会用*打包（packaging）*这个词来描述“让一个 Python 包便于他人安装”的过程。我们知道这有点容易混淆。

## 你的项目和你的可复用应用

经过前面几节教程，我们的项目应该长这样：

```text
djangotutorial/
    manage.py
    mysite/
        __init__.py
        settings.py
        urls.py
        asgi.py
        wsgi.py
    polls/
        __init__.py
        admin.py
        apps.py
        migrations/
            __init__.py
            0001_initial.py
        models.py
        static/
            polls/
                images/
                    background.png
                style.css
        templates/
            polls/
                detail.html
                index.html
                results.html
        tests.py
        urls.py
        views.py
    templates/
        admin/
            base_site.html
```

你在[教程 7](../tutorial07/index.md)中创建了 `djangotutorial/templates`，在[教程 3](../tutorial03/index.md)中创建了 `polls/templates`。现在也许更清楚我们为什么为项目和应分别选用不同的模板目录了：属于 polls 应用的一切都在 `polls` 里。这让应用自成一体，更容易直接放进新项目。

现在可以把 `polls` 目录复制到一个新的 Django 项目里，立刻就能复用。不过它还没准备好发布。要发布，我们需要对应用打包，让别人能方便地安装。

## 安装一些前置依赖

Python 打包的现状在各种工具之间有点混乱。本教程中，我们将使用 [setuptools](https://pypi.org/project/setuptools/) 来构建我们的包。它是推荐的打包工具（已与 `distribute` 分支合并）。我们还会用 [pip](https://pypi.org/project/pip/) 来安装和卸载它。你现在就应该把这两个包装好。如果需要帮助，可以参考[如何用 pip 安装 Django](https://docs.djangoproject.com/en/6.1/topics/install/#installing-official-release)。`setuptools` 也可以用同样的方式安装。

## 给你的应用打包

Python 的*打包*指的是以某种特定格式准备好你的应用，以便于安装和使用。Django 本身就是以非常类似的方式打包的。对于 polls 这样的小应用，这个过程并不太难。

1. 首先，在你的 Django 项目之外，为这个包创建一个父目录，就把它叫作 `django-polls`。

   > **为你的应用选名字**
   >
   > 给包起名时，先查一下 PyPI，避免与已有的包重名。我们建议包名使用 `django-` 前缀，以表明这个包是 Django 专用的，同时给模块名用相应的 `django_` 前缀。例如，`django-ratelimit` 包包含 `django_ratelimit` 模块。
   >
   > 应用标签（也就是应用包点分路径的最后一段）在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中*必须*唯一。不要使用与 Django [contrib 包](https://docs.djangoproject.com/en/6.1/ref/contrib/)相同的标签，例如 `auth`、`admin` 或 `messages`。
2. 把 `polls` 目录移动到 `django-polls` 目录中，并把它改名为 `django_polls`。
3. 编辑 `django_polls/apps.py`，让 [`name`](https://docs.djangoproject.com/en/6.1/ref/applications/#django.apps.AppConfig.name) 指向新的模块名，添加 [`label`](https://docs.djangoproject.com/en/6.1/ref/applications/#django.apps.AppConfig.label) 给应用一个短名，并设置 [`default_auto_field`](https://docs.djangoproject.com/en/6.1/ref/applications/#django.apps.AppConfig.default_auto_field)，以确保你的迁移不会受你的可复用应用的使用者修改 [`DEFAULT_AUTO_FIELD`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEFAULT_AUTO_FIELD) 的影响：

   **django-polls/django_polls/apps.py**

   ```python
   from django.apps import AppConfig

   class PollsConfig(AppConfig):
       default_auto_field = "django.db.models.BigAutoField"
       name = "django_polls"
       label = "polls"
   ```
4. 创建一个文件 `django-polls/README.rst`，内容如下：

   **django-polls/README.rst**

   ```rst
   ============
   django-polls
   ============

   django-polls is a Django app to conduct web-based polls. For each
   question, visitors can choose between a fixed number of answers.

   Detailed documentation is in the "docs" directory.

   Quick start
   -----------

   1. Add "polls" to your INSTALLED_APPS setting like this::

       INSTALLED_APPS = [
           ...,
           "django_polls",
       ]

   2. Include the polls URLconf in your project urls.py like this::

       path("polls/", include("django_polls.urls")),

   3. Run ``python manage.py migrate`` to create the models.

   4. Start the development server and visit the admin to create a poll.

   5. Visit the ``/polls/`` URL to participate in the poll.
   ```
5. 创建一个文件 `django-polls/LICENSE`。选择许可证超出了本教程的范围，但可以说，没有许可证就公开发布的代码是*没用的*。Django 和许多与 Django 兼容的应用都在 BSD 许可证下分发；不过你可以自由选择自己的许可证。只是要意识到，你的许可证选择会影响谁能够使用你的代码。
6. 接下来我们创建 `pyproject.toml` 文件，它详细说明如何构建和安装这个应用。对这个文件的完整解释超出了本教程的范围，但 [Python 打包用户指南](https://packaging.python.org/guides/writing-pyproject-toml/)有很好的说明。创建 `django-polls/pyproject.toml` 文件，内容如下：

   **django-polls/pyproject.toml**

   ```toml
   [build-system]
   requires = ["setuptools>83"]
   build-backend = "setuptools.build_meta"

   [project]
   name = "django-polls"
   version = "0.1"
   dependencies = [
       "django>=X.Y",  # Replace "X.Y" as appropriate
   ]
   description = "A Django app to conduct web-based polls."
   readme = "README.rst"
   license = "BSD-3-Clause"
   requires-python = ">= 3.12"
   authors = [
       {name = "Your Name", email = "yourname@example.com"},
   ]
   classifiers = [
       "Environment :: Web Environment",
       "Framework :: Django",
       "Framework :: Django :: X.Y",  # Replace "X.Y" as appropriate
       "Intended Audience :: Developers",
       "Operating System :: OS Independent",
       "Programming Language :: Python",
       "Programming Language :: Python :: 3",
       "Programming Language :: Python :: 3 :: Only",
       "Programming Language :: Python :: 3.12",
       "Programming Language :: Python :: 3.13",
       "Programming Language :: Python :: 3.14",
       "Programming Language :: Python :: 3.15",
       "Topic :: Internet :: WWW/HTTP",
       "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
   ]

   [project.urls]
   Homepage = "https://www.example.com/"
   ```
7. 许多常见的文件以及 Python 模块和包默认都会被打进包里。要包含额外的文件，我们需要创建一个 `MANIFEST.in` 文件。要包含模板和静态文件，请创建文件 `django-polls/MANIFEST.in`，内容如下：

   **django-polls/MANIFEST.in**

   ```text
   recursive-include django_polls/static *
   recursive-include django_polls/templates *
   ```
8. 可选但推荐的做法是，随应用一起提供详细的文档。创建一个空目录 `django-polls/docs` 供日后编写文档使用。

   注意，除非你往 `docs` 目录里添加一些文件，否则它不会被打进包里。许多 Django 应用也通过 [readthedocs.org](https://readthedocs.org) 之类的网站提供在线文档。

   许多 Python 项目（包括 Django 和 Python 本身）都用 [Sphinx](https://www.sphinx-doc.org/en/master/usage/quickstart.html) 构建文档。如果你选择使用 Sphinx，可以通过配置 [Intersphinx](https://www.sphinx-doc.org/en/master/usage/quickstart.html#intersphinx) 并在项目的 `intersphinx_mapping` 值中为 Django 添加一个条目，来链接回 Django 文档：

   ```python
   intersphinx_mapping = {
       # ...
       "django": (
           "https://docs.djangoproject.com/en/stable/",
           None,
       ),
   }
   ```

   配置好之后，你就可以像在 Django 文档中那样交叉链接到具体的条目，例如“`:attr:`django.test.TransactionTestCase.databases``”。

9. 确认已安装 [build](https://pypi.org/project/build/) 包（`python -m pip install
   build`），然后在 `django-polls` 里运行 `python -m build` 试着构建你的包。这会创建一个名为 `dist` 的目录，并把你的新包构建成源码格式和二进制格式：`django_polls-0.1.tar.gz` 和 `django_polls-0.1-py3-none-any.whl`。

关于打包的更多信息，请参阅 Python 的[打包与分发项目教程](https://packaging.python.org/tutorials/packaging-projects/)。

## 使用你自己的包

由于我们把 `polls` 目录移出了项目，它现在不能用了。我们通过安装新的 `django-polls` 包来修复这一点。

> **作为用户库安装**
>
> 下面的步骤把 `django-polls` 安装为一个用户库。按用户安装比在系统范围内安装有许多优势，例如在没有管理员权限的系统上也能用，而且可以避免这个包影响系统服务以及机器上的其他用户。
>
> 注意，按用户安装仍然可能影响以该用户身份运行的系统工具，所以使用虚拟环境是更稳妥的解决方案（见下文）。

1. 要安装这个包，使用 pip（你已经[装好它了吗](#installing-reusable-apps-prerequisites)？）：

   ```bash
   python -m pip install --user django-polls/dist/django_polls-0.1.tar.gz
   ```
2. 更新 `mysite/settings.py`，指向新的模块名：

   ```python
   INSTALLED_APPS = [
       "django_polls.apps.PollsConfig",
       ...,
   ]
   ```
3. 更新 `mysite/urls.py`，指向新的模块名：

   ```python
   urlpatterns = [
       path("polls/", include("django_polls.urls")),
       ...,
   ]
   ```
4. 运行开发服务器，确认项目仍然可以工作。

## 发布你的应用

现在我们已经打包并测试了 `django-polls`，可以分享给全世界了！如果这不仅仅是个示例，你现在可以：

- 把包通过电子邮件发给朋友。
- 把包上传到你的网站。
- 把包发布到公共仓库，例如 [Python 包索引（PyPI）](https://pypi.org/)。有一篇[很好的教程](https://packaging.python.org/tutorials/packaging-projects/#uploading-the-distribution-archives)讲解如何操作。

## 用虚拟环境安装 Python 包

前面我们把 `django-polls` 安装成了用户库。这有一些缺点：

- 修改用户库可能影响系统上的其他 Python 软件。
- 你无法同时运行这个包的多个版本（或其他同名包的多个版本）。

通常，这些问题只在你维护多个 Django 项目后才会出现。一旦出现，最好的解决方案是使用 [venv](https://docs.python.org/3/tutorial/venv.html)。这个工具让你可以维护多个相互隔离的 Python 环境，每个环境都有自己的一份库和包命名空间。
