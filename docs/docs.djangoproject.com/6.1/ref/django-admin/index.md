---
source_url: https://docs.djangoproject.com/en/6.1/ref/django-admin/
source_hash: sha256:9bbd698231036fd7794716e8e92d0be3ace291cfc639920c79b3a1bd35434132
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# `django-admin` 和 `manage.py`

`django-admin` 是 Django 用于管理任务的命令行工具。本文列出它能做的所有事情。

此外，每个 Django 项目都会自动创建 `manage.py`。它与 `django-admin` 做的事情相同，但还会设置 [`DJANGO_SETTINGS_MODULE`](../../topics/settings/index.md#envvar-DJANGO_SETTINGS_MODULE) 环境变量，使其指向你项目的 `settings.py` 文件。

如果你是使用 `pip` 安装 Django 的，那么 `django-admin` 脚本应该已经在你的系统路径中。如果它不在路径中，请确认你的虚拟环境已激活。

一般来说，在开发单个 Django 项目时，使用 `manage.py` 比使用 `django-admin` 更方便。如果你需要在多个 Django 配置文件之间切换，请使用 `django-admin` 搭配 [`DJANGO_SETTINGS_MODULE`](../../topics/settings/index.md#envvar-DJANGO_SETTINGS_MODULE) 或 [`--settings`](#cmdoption-settings) 命令行选项。

为保持一致，本文中的命令行示例都使用 `django-admin`，但任何示例同样可以使用 `manage.py` 或 `python -m django`。

## 用法

**Linux/macOS**

```console
$ django-admin <command> [options]
$ manage.py <command> [options]
$ python -m django <command> [options]
```

**Windows**

```text
...\> django-admin <command> [options]
...\> manage.py <command> [options]
...\> py -m django <command> [options]
```

`command` 应该是本文列出的命令之一。`options` 是可选的，应为给定命令可用的零个或多个选项。

### 获取运行时帮助

**django-admin help**

运行 `django-admin help` 可显示用法信息以及每个应用提供的命令列表。

运行 `django-admin help --commands` 可显示所有可用命令的列表。

运行 `django-admin help <command>` 可显示给定命令的说明及其可用选项列表。

### 应用名称

许多命令接受一个“应用名称”列表。“应用名称”是包含你的模型的包的基名。例如，如果你的 [`INSTALLED_APPS`](../settings/index.md#std-setting-INSTALLED_APPS) 包含字符串 `'mysite.blog'`，那么应用名称就是 `blog`。

### 确定版本

**django-admin version**

运行 `django-admin version` 可显示当前的 Django 版本。

输出遵循 [**PEP 440**](https://peps.python.org/pep-0440/) 中描述的格式：

```text
1.4.dev17026
1.4a1
1.4
```

### 显示调试输出

在支持的地方使用 [`--verbosity`](#cmdoption-verbosity)，以指定 `django-admin` 向控制台打印的通知和调试信息的数量。

## 可用的命令

> **有社区维护的解决方案！**
>
> Django 拥有活跃的生态系统。[社区生态](https://www.djangoproject.com/community/ecosystem/#debugging-development-tools)页面上重点介绍了若干开发者工具包。Django Packages 的[开发者工具列表](https://djangopackages.org/grids/g/developer-tools/)还有更多选择！

### `check`

**django-admin check [app_label [app_label ...]]**

使用[系统检查框架](../checks/index.md)检查整个 Django 项目是否存在常见问题。

默认情况下会检查所有应用。你可以通过把应用标签列表作为参数传入来只检查其中的一部分应用：

```console
django-admin check auth admin myapp
```

**--tag TAGS, -t TAGS**

系统检查框架执行许多不同类型的检查，它们[按标签分类](../checks/index.md#system-check-builtin-tags)。你可以使用这些标签把所执行的检查限制在特定类别之内。例如，只执行模型检查和兼容性检查，可运行：

```console
django-admin check --tag models --tag compatibility
```

**--database DATABASE**

指定用于运行需要访问数据库的检查的数据库：

```console
django-admin check --database default --database other
```

默认情况下不会运行这些检查。

**--list-tags**

列出所有可用标签。

**--deploy**

激活一些仅在部署环境下才有意义的额外检查。

你可以在本地开发环境中使用这个选项，但由于你的本地开发配置模块可能不包含许多生产配置，你很可能想用另一个配置模块来运行 `check` 命令，方法是设置 [`DJANGO_SETTINGS_MODULE`](../../topics/settings/index.md#envvar-DJANGO_SETTINGS_MODULE) 环境变量，或者传入 `--settings` 选项：

```console
django-admin check --deploy --settings=production_settings
```

或者你也可以直接在生产或预发布部署上运行它（省略 `--settings`），以验证当前使用的是正确的配置。你甚至可以把它纳入集成测试套件。

**--fail-level {CRITICAL,ERROR,WARNING,INFO,DEBUG}**

指定会使命令以非零状态退出的消息级别。默认为 `ERROR`。

### `compilemessages`

**django-admin compilemessages**

把 [`makemessages`](#django-admin-makemessages) 创建的 `.po` 文件编译为 `.mo` 文件，以供内置的 gettext 支持使用。参见[国际化和本地化](../../topics/i18n/index.md)。

**--locale LOCALE, -l LOCALE**

指定要处理的语言区域。如果未提供，则处理所有语言区域。

**--exclude EXCLUDE, -x EXCLUDE**

指定要从处理中排除的语言区域。如果未提供，则不排除任何语言区域。

**--use-fuzzy, -f**

把[模糊翻译](https://www.gnu.org/software/gettext/manual/html_node/Fuzzy-Entries.html)包含进编译后的文件。

用法示例：

```console
django-admin compilemessages --locale=pt_BR
django-admin compilemessages --locale=pt_BR --locale=fr -f
django-admin compilemessages -l pt_BR
django-admin compilemessages -l pt_BR -l fr --use-fuzzy
django-admin compilemessages --exclude=pt_BR
django-admin compilemessages --exclude=pt_BR --exclude=fr
django-admin compilemessages -x pt_BR
django-admin compilemessages -x pt_BR -x fr
```

**--ignore PATTERN, -i PATTERN**

忽略匹配给定 [`glob`](https://docs.python.org/3/library/glob.html#module-glob) 风格模式的目录。多次使用可忽略更多内容。

用法示例：

```console
django-admin compilemessages --ignore=node_modules --ignore=outdated/*/locale
```

### `createcachetable`

**django-admin createcachetable**

根据你的配置文件中的信息，创建与数据库缓存后端配合使用的缓存表。更多信息请参阅 [Django 的缓存框架](../../topics/cache/index.md)。

**--database DATABASE**

指定将在其中创建缓存表的数据库。默认为 `default`。

**--dry-run**

打印将要运行的 SQL 而不实际运行它，以便你可以自定义它或使用迁移框架。

### `dbshell`

**django-admin dbshell**

用你在 [`USER`](../settings/index.md#std-setting-USER)、[`PASSWORD`](../settings/index.md#std-setting-PASSWORD) 等设置中指定的连接参数，为 [`ENGINE`](../settings/index.md#std-setting-DATABASE-ENGINE) 设置所指定的数据库引擎运行命令行客户端。

- 对于 PostgreSQL，这会运行 `psql` 命令行客户端。
- 对于 MySQL，这会运行 `mysql` 命令行客户端。
- 对于 SQLite，这会运行 `sqlite3` 命令行客户端。
- 对于 Oracle，这会运行 `sqlplus` 命令行客户端。

该命令假定这些程序位于你的 `PATH` 中，这样调用程序名（`psql`、`mysql`、`sqlite3`、`sqlplus`）时就能在正确的位置找到该程序。没有办法手动指定程序的位置。

**--database DATABASE**

指定要为其打开 shell 的数据库。默认为 `default`。

**-- ARGUMENTS**

`--` 分隔符之后的任何参数都会被传递给底层的命令行客户端。例如，使用 PostgreSQL 时，你可以用 `psql` 命令的 `-c` 标志直接执行一条原始 SQL 查询：

**Linux/macOS**

```console
$ django-admin dbshell -- -c 'select current_user'
 current_user
--------------
 postgres
(1 row)
```

**Windows**

```text
...\> django-admin dbshell -- -c 'select current_user'
 current_user
--------------
 postgres
(1 row)
```

在 MySQL/MariaDB 上，你可以用 `mysql` 命令的 `-e` 标志做到这一点：

**Linux/macOS**

```console
$ django-admin dbshell -- -e "select user()"
+----------------------+
| user()               |
+----------------------+
| djangonaut@localhost |
+----------------------+
```

**Windows**

```text
...\> django-admin dbshell -- -e "select user()"
+----------------------+
| user()               |
+----------------------+
| djangonaut@localhost |
+----------------------+
```

> **注意**
>
> 请注意，[`DATABASES`](../settings/index.md#std-setting-DATABASES) 中数据库配置的 [`OPTIONS`](../settings/index.md#std-setting-OPTIONS) 部分所设置的选项并非都会传递给命令行客户端，例如 `'isolation_level'`。

### `diffsettings`

**django-admin diffsettings**

显示当前配置文件与 Django 默认配置（或由 [`--default`](#cmdoption-diffsettings-default) 指定的另一个配置文件）之间的差异。

不出现在默认值中的配置项后面会跟上 `"###"`。例如，默认配置没有定义 [`ROOT_URLCONF`](../settings/index.md#std-setting-ROOT_URLCONF)，因此在 `diffsettings` 的输出中 [`ROOT_URLCONF`](../settings/index.md#std-setting-ROOT_URLCONF) 后面会跟上 `"###"`。

**--all**

显示所有配置项，即使它们具有 Django 的默认值。这类配置项会加上 `"###"` 前缀。

**--default MODULE**

用于与当前配置进行比较的配置模块。留空则与 Django 的默认配置比较。

**--output {hash,unified}**

指定输出格式。可用值为 `hash` 和 `unified`。`hash` 是默认模式，显示上文所述的输出。`unified` 显示的输出类似 `diff -u`。默认配置会加上减号前缀，随后更改过的配置项会加上加号前缀。

### `dumpdata`

**django-admin dumpdata [app_label[.ModelName] [app_label[.ModelName] ...]]**

把指定应用相关的数据库中的所有数据输出到标准输出。

如果未提供应用名称，则导出所有已安装的应用。

`dumpdata` 的输出可以用作 [`loaddata`](#django-admin-loaddata) 的输入。

当 `dumpdata` 的结果保存为文件时，它可作为 [测试](../../topics/testing/tools/index.md#topics-testing-fixtures)的[夹具](../../topics/db/fixtures/index.md#fixtures-explanation)，或作为[初始数据](../../howto/initial-data/index.md#initial-data-via-fixtures)。

注意 `dumpdata` 使用模型上的默认管理器来选择要导出的记录。如果你把[自定义管理器](../../topics/db/managers/index.md#custom-managers)用作默认管理器，而它过滤掉了部分可用记录，那么并非所有对象都会被导出。

**--all, -a**

使用 Django 的基础管理器，导出那些原本可能被自定义管理器过滤或修改的记录。

**--format FORMAT**

指定输出的序列化格式。默认为 JSON。支持的格式列在[序列化格式](../../topics/serialization/index.md#serialization-formats)中。

**--indent INDENT**

指定输出中使用的缩进空格数。默认为 `None`，即把所有数据显示在一行中。

**--exclude EXCLUDE, -e EXCLUDE**

阻止导出特定的应用或模型（以 `app_label.ModelName` 形式指定）。如果你指定了模型名，则只排除该模型，而不会排除整个应用。你也可以混用应用名和模型名。

如果你想排除多个应用，请多次传入 `--exclude`：

```console
django-admin dumpdata --exclude=auth --exclude=contenttypes
```

**--database DATABASE**

指定将从中导出数据的数据库。默认为 `default`。

**--natural-foreign**

使用 `natural_key()` 模型方法，把任何外键和多对多关系序列化为定义该方法的类型的对象。如果你要导出 `contrib.auth` 的 `Permission` 对象或 `contrib.contenttypes` 的 `ContentType` 对象，你大概应该使用这个标志。关于这个选项和下一个选项的更多细节，请参阅[自然键](../../topics/serialization/index.md#topics-serialization-natural-keys)文档。

**--natural-primary**

在序列化数据中省略该对象的主键，因为主键可以在反序列化期间计算出来。

**--pks PRIMARY_KEYS**

只输出由逗号分隔的主键列表所指定的对象。这仅在导出单个模型时可用。默认情况下会输出该模型的所有记录。

**--output OUTPUT, -o OUTPUT**

指定要把序列化数据写入的文件。默认情况下数据会输出到标准输出。

当设置了这个选项且 `--verbosity` 大于 0（默认值）时，终端中会显示进度条。

#### 夹具压缩

通过让文件名以相应的扩展名结尾，可以用 `bz2`、`gz`、`lzma` 或 `xz` 格式之一压缩输出文件。例如，要把数据输出为压缩的 JSON 文件：

```console
django-admin dumpdata -o mydata.json.gz
```

### `flush`

**django-admin flush**

从数据库中删除所有数据，并重新执行任何同步后的处理器。已应用哪些迁移的记录表不会被清除。

如果你更愿意从空数据库开始并重新运行所有迁移，你应该删除并重建数据库，然后运行 [`migrate`](#django-admin-migrate)。

**--noinput, --no-input**

抑制所有用户提示。

**--database DATABASE**

指定要清空的数据库。默认为 `default`。

### `inspectdb`

**django-admin inspectdb [table [table ...]]**

内省 [`NAME`](../settings/index.md#std-setting-NAME) 设置所指向的数据库中的数据表，并把一个 Django 模型模块（`models.py` 文件）输出到标准输出。

你可以通过把表名或视图名作为参数传入来选择要内省哪些表或视图。如果未提供参数，则只有在使用 [`--include-views`](#cmdoption-inspectdb-include-views) 选项时才会为视图创建模型。在 PostgreSQL 上，如果使用 [`--include-partitions`](#cmdoption-inspectdb-include-partitions) 选项，也会为分区表创建模型。

如果你有一个想与 Django 配合使用的遗留数据库，请使用这个命令。该脚本会内省数据库，并为其内的每张表创建一个模型。

正如你所料，创建的模型会为表中的每个字段提供一个属性。请注意 `inspectdb` 的输出有几个特殊情况与限制：

- 如果 `inspectdb` 无法把列的类型映射为模型字段类型，它会使用 `TextField`，并在生成的模型中该字段旁插入 Python 注释 `'This field type is a guess.'`。可识别的字段可能取决于 [`INSTALLED_APPS`](../settings/index.md#std-setting-INSTALLED_APPS) 中列出的应用。例如，[`django.contrib.postgres`](../contrib/postgres/index.md#module-django.contrib.postgres) 增加了对若干 PostgreSQL 特有字段类型的识别。
- 如果数据库列名是 Python 保留字（例如 `'pass'`、`'class'` 或 `'for'`），`inspectdb` 会在属性名后附加 `'_field'`。例如，如果某张表有一个列 `'for'`，生成的模型会有一个字段 `'for_field'`，其 `db_column` 属性被设为 `'for'`。`inspectdb` 会在该字段旁插入 Python 注释 `'Field renamed because it was a Python reserved word.'`。
- 数据库默认值不会被内省，因此不会出现在生成的输出中。
- 生成的字段会映射为其对应的输出字段类型。
- 相互引用的模型可能顺序不正确。
- 如果模型由 Django 的迁移框架管理，那么没有数据库层面表示的 Python 级字段选项不会被包含。特别是 `Field.default` 不会被包含，而 `on_delete` 的 Python 变体始终输出为 `DO_NOTHING`。

因此，运行它之后，你会想要亲自查看生成的模型以进行自定义。这个功能只是一个快捷方式，而不是确定性的模型生成。

默认情况下，`inspectdb` 创建的是非托管模型。也就是说，模型 `Meta` 类中的 `managed =
False` 告诉 Django 不要管理每张表的创建、修改和删除。如果你确实想让 Django 管理表的生命周期，你需要把 [`managed`](../models/options/index.md#django.db.models.Options.managed) 选项改为 `True`（或者删除它，因为 `True` 是其默认值）。

#### 数据库特定说明

##### Oracle

- 如果使用 [`--include-views`](#cmdoption-inspectdb-include-views)，也会为物化视图创建模型。

##### PostgreSQL

- 会为外部表创建模型。
- 如果使用 [`--include-views`](#cmdoption-inspectdb-include-views)，也会为物化视图创建模型。
- 如果使用 [`--include-partitions`](#cmdoption-inspectdb-include-partitions)，也会为分区表创建模型。

**--database DATABASE**

指定要内省的数据库。默认为 `default`。

**--include-partitions**

如果提供了这个选项，也会为分区创建模型。

目前只实现了对 PostgreSQL 的支持。

**--include-views**

如果提供了这个选项，也会为数据库视图创建模型。

### `loaddata`

**django-admin loaddata fixture [fixture ...]**

搜索指定[夹具](../../topics/db/fixtures/index.md#fixtures-explanation)的内容，并将其加载到数据库中。

**--database DATABASE**

指定要把数据加载到哪个数据库。默认为 `default`。

**--ignorenonexistent, -i**

忽略自夹具最初生成以来可能已被移除的字段和模型。

**--app APP_LABEL**

指定只在某个应用中查找夹具，而不是在所有应用中查找。

**--format FORMAT**

指定[从标准输入读取](#loading-fixtures-stdin)的夹具的[序列化格式](../../topics/serialization/index.md#serialization-formats)（例如 `json` 或 `xml`）。

**--exclude EXCLUDE, -e EXCLUDE**

排除从给定应用和/或模型（以 `app_label` 或 `app_label.ModelName` 形式）加载夹具。多次使用该选项可排除多个应用或模型。

#### 从 `stdin` 加载夹具

你可以把夹具名用短横线表示，从而从 `sys.stdin` 加载输入。例如：

```console
django-admin loaddata --format=json -
```

从 `stdin` 读取时，必须使用 [`--format`](#cmdoption-loaddata-format) 选项来指定输入的[序列化格式](../../topics/serialization/index.md#serialization-formats)（例如 `json` 或 `xml`）。

从 `stdin` 加载在配合标准输入输出重定向时很有用。例如：

```console
django-admin dumpdata --format=json --database=test app_label.ModelName | django-admin loaddata --format=json --database=prod -
```

可以用 [`dumpdata`](#django-admin-dumpdata) 命令为 `loaddata` 生成输入。

> **另请参阅**
>
> 关于夹具的更多细节，请参阅[夹具](../../topics/db/fixtures/index.md#fixtures-explanation)主题。

### `makemessages`

**django-admin makemessages**

遍历当前目录的整个源码树，提取出所有标记为需要翻译的字符串。它会在 conf/locale（Django 树中）或 locale（项目和应用）目录中创建（或更新）一个消息文件。在更改消息文件之后，你需要用 [`compilemessages`](#django-admin-compilemessages) 编译它们，以供内置的 gettext 支持使用。细节请参阅 [i18n 文档](../../topics/i18n/translation/index.md#how-to-create-language-files)。

这个命令不需要已配置的 settings。不过，当 settings 未配置时，命令无法忽略 [`MEDIA_ROOT`](../settings/index.md#std-setting-MEDIA_ROOT) 和 [`STATIC_ROOT`](../settings/index.md#std-setting-STATIC_ROOT) 目录，也无法包含 [`LOCALE_PATHS`](../settings/index.md#std-setting-LOCALE_PATHS)。

**--all, -a**

更新所有可用语言的消息文件。

**--extension EXTENSIONS, -e EXTENSIONS**

指定要检查的文件扩展名列表（默认：`html`、`txt`、`py`，如果 [`--domain`](#cmdoption-makemessages-domain) 为 `djangojs` 则为 `js`）。

用法示例：

```console
django-admin makemessages --locale=de --extension xhtml
```

多个扩展名之间用逗号分隔，或多次使用 `-e` 或 `--extension`：

```console
django-admin makemessages --locale=de --extension=html,txt --extension xml
```

**--locale LOCALE, -l LOCALE**

指定要处理的语言区域。

**--exclude EXCLUDE, -x EXCLUDE**

指定要从处理中排除的语言区域。如果未提供，则不排除任何语言区域。

用法示例：

```console
django-admin makemessages --locale=pt_BR
django-admin makemessages --locale=pt_BR --locale=fr
django-admin makemessages -l pt_BR
django-admin makemessages -l pt_BR -l fr
django-admin makemessages --exclude=pt_BR
django-admin makemessages --exclude=pt_BR --exclude=fr
django-admin makemessages -x pt_BR
django-admin makemessages -x pt_BR -x fr
```

**--domain DOMAIN, -d DOMAIN**

指定消息文件的域。支持的选项有：

- `django`，用于所有 `*.py`、`*.html` 和 `*.txt` 文件（默认）
- `djangojs`，用于 `*.js` 文件

**--symlinks, -s**

在查找新的翻译字符串时跟随指向目录的符号链接。

用法示例：

```console
django-admin makemessages --locale=de --symlinks
```

**--ignore PATTERN, -i PATTERN**

忽略匹配给定 [`glob`](https://docs.python.org/3/library/glob.html#module-glob) 风格模式的文件或目录。多次使用可忽略更多内容。

默认使用这些模式：`'CVS'`、`'.*'`、`'*~'`、`'*.pyc'`。

用法示例：

```console
django-admin makemessages --locale=en_US --ignore=apps/* --ignore=secret/*.html
```

**--no-default-ignore**

禁用 `--ignore` 的默认值。

**--no-wrap**

禁止在语言文件中把过长的消息行拆分为多行。

**--no-location**

抑制在语言文件中写入‘`#: filename:line`’注释行。使用这个选项会使技术熟练的译者更难理解每条消息的上下文。

**--add-location [{full,file,never}]**

控制语言文件中的 `#: filename:line` 注释行。如果选项为：

- `full`（未给出时的默认值）：这些行同时包含文件名和行号。
- `file`：省略行号。
- `never`：抑制这些行（与 [`--no-location`](#cmdoption-makemessages-no-location) 相同）。

需要 `gettext` 0.19 或更新版本。

**--no-obsolete**

从 `.po` 文件中移除过时的消息字符串。

**--keep-pot**

防止删除创建 `.po` 文件之前生成的临时 `.pot` 文件。这对调试可能阻止最终语言文件被创建的错误很有用。

> **另请参阅**
>
> 关于如何自定义 [`makemessages`](#django-admin-makemessages) 传给 `xgettext` 的关键字，请参阅[自定义 makemessages 命令](../../topics/i18n/translation/index.md#customizing-makemessages)。

### `makemigrations`

**django-admin makemigrations [app_label [app_label ...]]**

根据检测到的模型变更创建新的迁移。迁移、它们与应用的关系等更多内容在[迁移文档](../../topics/migrations/index.md)中有深入介绍。

把一个或多个应用名作为参数传入，会把创建的迁移限制在指定的应用及其所需的任何依赖上（例如 `ForeignKey` 另一端的表）。

要给一个没有 `migrations` 目录的应用添加迁移，请用该应用的 `app_label` 运行 `makemigrations`。

**--noinput, --no-input**

抑制所有用户提示。如果被抑制的提示无法自动解决，命令将以错误码 3 退出。

**--empty**

为指定应用输出一个空迁移，供手动编辑。这面向高级用户，除非你熟悉迁移格式、迁移操作以及你各迁移之间的依赖关系，否则不应使用。

**--dry-run**

显示将会创建哪些迁移，而不实际把任何迁移文件写入磁盘。把这个选项与 `--verbosity 3` 一起使用还会显示将要写入的完整迁移文件。

**--merge**

启用修复迁移冲突的功能。

**--name NAME, -n NAME**

允许为生成的迁移命名，而不是使用生成的名字。名称必须是有效的 Python [标识符](https://docs.python.org/3/reference/lexical_analysis.html#identifiers)。

**--no-header**

生成不带 Django 版本和时间戳头部的迁移文件。

**--check**

当检测到模型有变更却没有相应迁移时，使 `makemigrations` 以非零状态退出。隐含 `--dry-run`。

**--scriptable**

把日志输出和输入提示转到 `stderr`，只把生成的迁移文件路径写入 `stdout`。

**--update**

把模型变更合并到最新的迁移中，并优化由此产生的操作。

更新后的迁移会有一个生成的名字。要保留原来的名字，请用 `--name` 设置它。

### `migrate`

**django-admin migrate [app_label] [migration_name]**

把数据库状态与当前的模型和迁移集合同步。迁移、它们与应用的关系等更多内容在[迁移文档](../../topics/migrations/index.md)中有深入介绍。

该命令的行为取决于所提供的参数：

- 无参数：所有应用的所有迁移都会运行。
- `<app_label>`：运行指定应用的迁移，直到最新的迁移。由于依赖关系，这可能也会运行其它应用的迁移。
- `<app_label> <migrationname>`：把数据库模式带到已应用命名迁移的状态，但同一应用中更后面的迁移不会被应用。如果你之前已经迁移到命名迁移之后，这可能涉及撤销迁移。只要对给定应用名唯一，你可以使用迁移名的前缀，例如 `0001`。使用名称 `zero` 可以一路回退，即撤销某个应用已应用的所有迁移。

> **警告**
>
> 撤销迁移时，无论 `<app_label>` 是什么，所有依赖的迁移也会被撤销。你可以使用 `--plan` 检查哪些迁移将被撤销。

**--database DATABASE**

指定要迁移的数据库。默认为 `default`。

**--fake**

把到目标迁移为止（遵循上面的规则）的迁移标记为已应用，但不实际运行改变数据库模式的 SQL。

这面向高级用户，用于在他们手动应用更改时直接操纵当前的迁移状态；请注意，使用 `--fake` 有风险，可能使迁移状态表进入需要手动恢复才能让迁移正确运行的状态。

**--fake-initial**

如果该迁移中所有 [`CreateModel`](../migration-operations/index.md#django.db.migrations.operations.CreateModel) 操作所创建的所有模型对应的数据库表都已存在，则允许 Django 跳过应用的初始迁移。这个选项适用于首次对在引入迁移之前就已存在的数据库运行迁移。不过，这个选项除了匹配表名之外并不检查数据库模式是否匹配，因此只有在你有把握现有模式与初始迁移中记录的内容一致时使用它才是安全的。

**--plan**

显示将针对给定 `migrate` 命令执行的迁移操作。

**--run-syncdb**

允许为没有迁移的应用创建表。虽然这不被推荐，但在有数百个模型的大型项目中迁移框架有时太慢。

**--noinput, --no-input**

抑制所有用户提示。一个典型的提示是询问是否移除过时的 content type。

**--check**

当检测到未应用的迁移时，使 `migrate` 以非零状态退出。

**--prune**

从 `django_migrations` 表中删除不存在的迁移。当被压缩迁移取代的迁移文件已被移除时，这很有用。更多细节请参阅[压缩迁移](../../topics/migrations/index.md#migration-squashing)。

### `optimizemigration`

**django-admin optimizemigration app_label migration_name**

优化命名迁移的操作并覆盖现有文件。如果该迁移包含必须手动复制的函数，命令会创建一个新迁移文件，其后缀为 `_optimized`，意在取代命名迁移。

**--check**

当某个迁移可以被优化时，使 `optimizemigration` 以非零状态退出。

### `runserver`

**django-admin runserver [addrport]**

在本地机器上启动一个轻量级的开发用 Web 服务器。默认情况下，服务器运行在 IP 地址 `127.0.0.1` 的 8000 端口上。你可以显式传入 IP 地址和端口号。

如果你以拥有普通权限的用户运行这个脚本（推荐这样做），你可能无权在低位端口号上启动端口。低位端口号保留给超级用户（root）。

这个服务器使用 [`WSGI_APPLICATION`](../settings/index.md#std-setting-WSGI_APPLICATION) 设置所指定的 WSGI 应用对象。

> **警告**
>
> 不要在生产环境中使用这个服务器。
>
> 这个轻量级开发服务器没有经过安全审计或性能测试，因此不适合用于生产环境。让这个服务器能够处理生产环境超出了 Django 的范围。

开发服务器会按需在每个请求时自动重新加载 Python 代码。你不需要为了代码更改生效而重启服务器。不过，像添加文件这样的某些操作不会触发重启，因此在这些情况下你必须重启服务器。

如果你使用 Linux 或 MacOS，并且同时安装了 [pywatchman](https://pypi.org/project/pywatchman/) 和 [Watchman](https://facebook.github.io/watchman/) 服务，就会使用内核信号来自动重新加载服务器（而不是每秒轮询文件修改时间戳）。这在大型项目上提供了更好的性能、代码更改后更短的响应时间、更稳健的变更检测，以及更低的功耗。Django 支持 `pywatchman` 1.2.0 及更高版本。

> **包含许多文件的大型目录可能导致性能问题**
>
> 在包含 `node_modules` 之类大型非 Python 目录的项目中使用 Watchman 时，建议忽略该目录以获得最佳性能。关于如何做到这一点，请参阅 [watchman 文档](https://facebook.github.io/watchman/docs/config#ignore_dirs)。

> **Watchman 超时**
>
> **DJANGO_WATCHMAN_TIMEOUT**
>
> `Watchman` 客户端的默认超时为 5 秒。你可以通过设置 [`DJANGO_WATCHMAN_TIMEOUT`](#envvar-DJANGO_WATCHMAN_TIMEOUT) 环境变量来更改它。

当你启动服务器时，以及服务器运行期间每次更改 Python 代码时，系统检查框架都会检查整个 Django 项目是否存在一些常见错误（参见 [`check`](#django-admin-check) 命令）。如果发现任何错误，它们会被打印到标准输出。你可以使用 `--skip-checks` 选项跳过运行系统检查。

只要位于不同的端口上，你可以通过多次执行 `django-admin runserver` 来运行任意多个并发服务器。

注意，默认的 IP 地址 `127.0.0.1` 无法从你网络中的其它机器访问。要让你网络中的其它机器可以查看你的开发服务器，请使用它自己的 IP 地址（例如 `192.168.2.1`）、`0`（`0.0.0.0` 的简写）、`0.0.0.0` 或 `::`（在启用 IPv6 的情况下）。

你可以提供用方括号括起来的 IPv6 地址（例如 `[200a::1]:8000`）。这会自动启用 IPv6 支持。

也可以使用仅包含 ASCII 字符的主机名。

如果启用了 [staticfiles](../contrib/staticfiles/index.md) contrib 应用（新项目中的默认情况），[`runserver`](#django-admin-runserver) 命令会被它自己的 [runserver](../contrib/staticfiles/index.md#staticfiles-runserver) 命令覆盖。

服务器每个请求和响应的日志都会发送给 [django.server](../logging/index.md#django-server-logger) 记录器。

**--noreload**

禁用自动重新加载器。这意味着服务器运行期间你做的任何 Python 代码更改，如果相应的 Python 模块已经被加载到内存中，就*不会*生效。

**--nothreading**

禁用开发服务器中的线程。默认情况下服务器是多线程的。

**--ipv6, -6**

为开发服务器使用 IPv6。这会把默认 IP 地址从 `127.0.0.1` 改为 `::1`。

**DJANGO_RUNSERVER_HIDE_WARNING**

默认情况下，控制台会打印一条警告，说明 `runserver` 不适合生产环境：

```text
WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/|version|/howto/deployment/
```

把这个环境变量设为 `"true"` 可以隐藏这条警告。

#### 使用不同端口和地址的示例

IP 地址 `127.0.0.1` 上的 8000 端口：

```console
django-admin runserver
```

IP 地址 `1.2.3.4` 上的 8000 端口：

```console
django-admin runserver 1.2.3.4:8000
```

IP 地址 `127.0.0.1` 上的 7000 端口：

```console
django-admin runserver 7000
```

IP 地址 `1.2.3.4` 上的 7000 端口：

```console
django-admin runserver 1.2.3.4:7000
```

IPv6 地址 `::1` 上的 8000 端口：

```console
django-admin runserver -6
```

IPv6 地址 `::1` 上的 7000 端口：

```console
django-admin runserver -6 7000
```

IPv6 地址 `2001:0db8:1234:5678::9` 上的 7000 端口：

```console
django-admin runserver [2001:0db8:1234:5678::9]:7000
```

主机 `localhost` 的 IPv4 地址上的 8000 端口：

```console
django-admin runserver localhost:8000
```

主机 `localhost` 的 IPv6 地址上的 8000 端口：

```console
django-admin runserver -6 localhost:8000
```

#### 用开发服务器提供静态文件

默认情况下，开发服务器不为你站点的任何静态文件提供服务（例如 CSS 文件、图片、[`MEDIA_URL`](../settings/index.md#std-setting-MEDIA_URL) 下的内容等等）。如果你想让 Django 提供静态媒体，请阅读[如何管理静态文件（例如图片、JavaScript、CSS）](../../howto/static-files/index.md)。

#### 在开发中使用 ASGI 提供服务

Django 的 `runserver` 命令提供的是 WSGI 服务器。要在 ASGI 下运行，你需要使用 [ASGI 服务器](../../howto/deployment/asgi/index.md)。Django Daphne 项目提供了[与 runserver 的集成](../../howto/deployment/asgi/daphne/index.md#daphne-runserver)，你可以使用它。

### `sendtestemail`

**django-admin sendtestemail [email [email ...]]**

向指定的接收者发送一封测试邮件（用以确认通过 Django 发送邮件是正常工作的）。例如：

```console
django-admin sendtestemail foo@example.com bar@example.com
```

以下选项可以相互任意组合，也可以与接收者邮件地址参数组合使用。

**--using ALIAS**

Django 6.1 新增。

指定用于向作为参数给出的接收者发送测试邮件的 [`MAILERS`](../settings/index.md#std-setting-MAILERS) 别名。默认为 `"default"` 邮件发送器。

**--managers**

使用 [`mail_managers()`](../../topics/email/index.md#django.core.mail.mail_managers) 向 [`MANAGERS`](../settings/index.md#std-setting-MANAGERS) 中指定的邮件地址发送邮件。

**--admins**

使用 [`mail_admins()`](../../topics/email/index.md#django.core.mail.mail_admins) 向 [`ADMINS`](../settings/index.md#std-setting-ADMINS) 中指定的邮件地址发送邮件。

### `shell`

**django-admin shell**

启动 Python 交互式解释器。

已安装应用的所有模型都会被自动导入到 shell 环境中。在 [`INSTALLED_APPS`](../settings/index.md#std-setting-INSTALLED_APPS) 中列在更前面的应用中的模型优先。以下常用工具也会被导入：

```python
from django.db import connection, reset_queries, models
from django.conf import settings
from django.utils import timezone
```

当 `--verbosity` 为 2 或更高时，会自动导入的对象会被列出。要完全禁用自动导入，请使用 `--no-imports` 标志。

关于如何添加或移除自动导入，请参阅[自定义这一行为](../../howto/custom-shell/index.md#customizing-shell-auto-imports)的指南。

Django 6.0 中的变更：

新增了常用工具（例如 `django.conf.settings`）的自动导入。

**--interface {ipython,bpython,python}, -i {ipython,bpython,python}**

指定要使用的 shell。默认情况下，如果安装了 [IPython](https://ipython.org/) 或 [bpython](https://bpython-interpreter.org/)，Django 会使用其中之一。如果两者都已安装，请像这样指定你要用哪一个：

IPython：

```console
django-admin shell -i ipython
```

bpython：

```console
django-admin shell -i bpython
```

如果你安装了“增强型”shell 但想强制使用“普通”的 Python 解释器，请用 `python` 作为接口名，像这样：

```console
django-admin shell -i python
```

**--no-startup**

禁止读取“普通”Python 解释器的启动脚本。默认情况下，会读取 [`PYTHONSTARTUP`](https://docs.python.org/3/using/cmdline.html#envvar-PYTHONSTARTUP) 环境变量所指向的脚本或 `~/.pythonrc.py` 脚本。

**--no-imports**

禁止自动导入 [`INSTALLED_APPS`](../settings/index.md#std-setting-INSTALLED_APPS) 中的模型。

**--command COMMAND, -c COMMAND**

允许你把命令作为字符串传入，以便像 Django 那样执行它，像这样：

```console
django-admin shell --command="import django; print(django.__version__)"
```

你也可以通过标准输入传入代码来执行它。例如：

```console
$ django-admin shell <<EOF
> import django
> print(django.__version__)
> EOF
```

在 Windows 上，由于该平台上 [`select.select()`](https://docs.python.org/3/library/select.html#select.select) 的实现限制，REPL 会被输出。

### `showmigrations`

**django-admin showmigrations [app_label [app_label ...]]**

显示项目中的所有迁移。你可以从两种格式中选择一种：

**--list, -l**

列出 Django 所知道的所有应用、每个应用可用的迁移，以及每个迁移是否已被应用（在迁移名称旁用 `[X]` 标记）。当 `--verbosity` 为 2 及以上时，还会显示应用的日期时间。

没有迁移的应用也会被列出，但它们下面会打印 `(no migrations)`。

这是默认的输出格式。

**--plan, -p**

显示 Django 为应用迁移将遵循的迁移计划。与 `--list` 一样，已应用的迁移用 `[X]` 标记。当 `--verbosity` 为 2 及以上时，还会显示某个迁移的所有依赖。

`app_label` 参数会限制输出，不过所提供应用的依赖也可能被包含进来。

**--database DATABASE**

指定要检查的数据库。默认为 `default`。

### `sqlflush`

**django-admin sqlflush**

打印 [`flush`](#django-admin-flush) 命令将要执行的 SQL 语句。

**--database DATABASE**

指定要为其打印 SQL 的数据库。默认为 `default`。

### `sqlmigrate`

**django-admin sqlmigrate app_label migration_name**

打印命名迁移的 SQL。这需要一个活动的数据库连接，它会用该连接来解析约束名；这意味着你必须针对你希望稍后应用该 SQL 的数据库的一个副本生成它。

注意 `sqlmigrate` 不会给它的输出加颜色。

**--backwards**

生成用于撤销该迁移的 SQL。默认情况下，创建的 SQL 用于正向运行该迁移。

**--database DATABASE**

指定要为其生成 SQL 的数据库。默认为 `default`。

### `sqlsequencereset`

**django-admin sqlsequencereset app_label [app_label ...]**

打印用于为给定应用名重置序列的 SQL 语句。

序列是一些数据库引擎用来追踪自动递增字段的下一个可用编号的索引。

使用这个命令可以生成 SQL，用以修复序列与其自动递增字段数据不同步的情况。

**--database DATABASE**

指定要为其打印 SQL 的数据库。默认为 `default`。

### `squashmigrations`

**django-admin squashmigrations app_label [start_migration_name] migration_name**

尽可能把 `app_label` 中到 `migration_name`（含）为止的迁移压缩为更少的迁移。产生的压缩迁移可以安全地与未压缩的迁移并存。更多信息请阅读[压缩迁移](../../topics/migrations/index.md#migration-squashing)。

当给出 `start_migration_name` 时，Django 只会包含从该迁移开始（含该迁移）的迁移。这有助于缓解 [`RunPython`](../migration-operations/index.md#django.db.migrations.operations.RunPython) 和 [`django.db.migrations.operations.RunSQL`](../migration-operations/index.md#django.db.migrations.operations.RunSQL) 迁移操作所带来的压缩限制。

**--no-optimize**

在生成压缩迁移时禁用优化器。默认情况下，Django 会试图优化你迁移中的操作，以减小生成文件的体积。如果这个过程失败或产生错误的迁移，请使用这个选项，但也请就这一行为提交 Django 缺陷报告，因为优化本应是安全的。

**--noinput, --no-input**

抑制所有用户提示。

**--squashed-name SQUASHED_NAME**

设置压缩迁移的名称。省略时，名称基于第一个和最后一个迁移，中间用 `_squashed_` 连接。

**--no-header**

生成不带 Django 版本和时间戳头部的压缩迁移文件。

### `startapp`

**django-admin startapp name [directory]**

在当前目录或给定目标目录中，为给定的应用名创建 Django 应用目录结构。

默认情况下，[新目录](https://github.com/django/django/blob/main/django/conf/app_template)包含一个 `models.py` 文件和其它应用模板文件。如果只提供应用名，应用目录会在当前工作目录中创建。

如果提供了可选的目标目录，Django 会改用那个名字。如果具有给定名称的目录不存在，它会被创建。你可以用“.”表示当前工作目录。

Django 6.0 中的变更：

新增了自动创建目标目录的功能。

例如：

```console
django-admin startapp myapp /Users/jezdez/Code/myapp
```

**--template TEMPLATE**

提供包含自定义应用模板文件的目录路径，或包含应用模板文件的未压缩归档（`.tar`）或压缩归档（`.tar.gz`、`.tar.bz2`、`.tar.xz`、`.tar.lzma`、`.tgz`、`.tbz2`、`.txz`、`.tlz`、`.zip`）的路径。

例如，在创建 `myapp` 应用时，这会到给定目录中查找应用模板：

```console
django-admin startapp --template=/Users/jezdez/Code/my_app_template myapp
```

Django 也接受指向包含应用模板文件的压缩归档的 URL（`http`、`https`、`ftp`），并会即时下载并解压它们。

例如，利用 GitHub 把仓库暴露为 zip 文件的功能，你可以使用这样的 URL：

```console
django-admin startapp --template=https://github.com/githubuser/django-app-template/archive/main.zip myapp
```

> **警告**
>
> 通过 `--template` 提供的模板会按原样使用。恶意或构造不良的模板可能引入安全弱点或非预期行为。压缩归档在解压时也可能消耗过多资源，可能导致崩溃或卡死。
>
> 使用之前应仔细检查模板的内容。

**--extension EXTENSIONS, -e EXTENSIONS**

指定应用模板中哪些文件扩展名应使用模板引擎渲染。默认为 `py`。

**--name FILES, -n FILES**

指定应用模板中哪些文件（除匹配 `--extension` 的那些之外）应使用模板引擎渲染。默认为空列表。

**--exclude DIRECTORIES, -x DIRECTORIES**

指定应用模板中除 `.git` 和 `__pycache__` 之外还应排除哪些目录。如果未提供这个选项，则名为 `__pycache__` 或以 `.` 开头的目录会被排除。

用于所有匹配文件的模板上下文（见 [`Context`](../templates/api/index.md#django.template.Context)）为：

- 传给 `startapp` 命令的任何选项（在该命令支持的选项之中）
- `app_name` —— 传给命令的应用名
- `app_directory` —— 新建应用的完整路径
- `camel_case_app_name` —— 采用驼峰格式的应用名
- `docs_version` —— 文档的版本：`'dev'` 或 `'1.x'`
- `django_version` —— Django 的版本，例如 `'2.0.3'`

> **警告**
>
> 当应用模板文件（默认是所有 `*.py` 文件）用 Django 模板引擎渲染时，Django 还会替换其中包含的所有零散的模板变量。例如，如果某个 Python 文件包含一段解释与模板渲染有关的某个特性的文档字符串，它可能导致示例不正确。
>
> 要绕过这个问题，你可以使用 [`templatetag`](../templates/builtins/index.md#std-templatetag-templatetag) 模板标签来“转义”模板语法的各个部分。
>
> 此外，为了允许包含 Django 模板语言语法的 Python 模板文件，同时防止打包系统试图对无效的 `*.py` 文件进行字节编译，以 `.py-tpl` 结尾的模板文件会被重命名为 `.py`。

> **警告**
>
> 使用自定义应用（或项目）模板之前，应始终审计其内容：这类模板定义了将成为你项目一部分的代码，这意味着这些代码会和你安装的任何应用、或你自己编写的代码一样被信任。此外，即使只是渲染这些模板，实际上也是在执行作为管理命令输入提供的代码。Django 模板语言可能提供对系统的广泛访问，因此请确保你使用的任何自定义模板值得你信任。

### `startproject`

**django-admin startproject name [directory]**

在当前目录或给定目标目录中，为给定的项目名创建 Django 项目目录结构。

默认情况下，[新目录](https://github.com/django/django/blob/main/django/conf/project_template)包含 `manage.py` 和一个项目包（其中包含 `settings.py` 及其它文件）。

如果只提供项目名，项目目录和项目包都会被命名为 `<projectname>`，并且项目目录会在当前工作目录中创建。

如果提供了可选的目标目录，Django 会把那个名字用作项目目录，并在其中创建 `manage.py` 和项目包。如果具有给定名称的目录不存在，它会被创建。用“.”表示当前工作目录。

Django 6.0 中的变更：

新增了自动创建目标目录的功能。

例如：

```console
django-admin startproject myproject /Users/jezdez/Code/myproject_repo
```

**--template TEMPLATE**

指定自定义项目模板的目录、文件路径或 URL。关于示例和用法，请参阅 [`startapp --template`](#cmdoption-startapp-template) 文档。为 `startapp` 模板描述的同样的**安全考虑**在这里同样适用：恶意或构造不良的模板可能引入弱点或消耗过多资源，使用前应仔细检查模板。

**--extension EXTENSIONS, -e EXTENSIONS**

指定项目模板中哪些文件扩展名应使用模板引擎渲染。默认为 `py`。

**--name FILES, -n FILES**

指定项目模板中哪些文件（除匹配 `--extension` 的那些之外）应使用模板引擎渲染。默认为空列表。

**--exclude DIRECTORIES, -x DIRECTORIES**

指定项目模板中除 `.git` 和 `__pycache__` 之外还应排除哪些目录。如果未提供这个选项，则名为 `__pycache__` 或以 `.` 开头的目录会被排除。

所使用的模板上下文（见 [`Context`](../templates/api/index.md#django.template.Context)）为：

- 传给 `startproject` 命令的任何选项（在该命令支持的选项之中）
- `project_name` —— 传给命令的项目名
- `project_directory` —— 新建项目的完整路径
- `secret_key` —— 用于 [`SECRET_KEY`](../settings/index.md#std-setting-SECRET_KEY) 设置的一个随机密钥
- `docs_version` —— 文档的版本：`'dev'` 或 `'1.x'`
- `django_version` —— Django 的版本，例如 `'2.0.3'`

另请参阅前述为 [`startapp`](#django-admin-startapp) 提及的[渲染警告](#render-warning)和[受信任代码警告](#trusted-code-warning)。

### `test`

**django-admin test [test_label [test_label ...]]**

为所有已安装的应用运行测试。更多信息请参阅[在 Django 中测试](../../topics/testing/index.md)。

**--failfast**

在测试失败时立即停止运行测试并报告失败。

**--testrunner TESTRUNNER**

控制用于执行测试的测试运行器类。该值会覆盖 [`TEST_RUNNER`](../settings/index.md#std-setting-TEST_RUNNER) 设置提供的值。

**--noinput, --no-input**

抑制所有用户提示。一个典型的提示是关于删除已有测试数据库的警告。

#### 测试运行器选项

`test` 命令代表指定的 [`--testrunner`](#cmdoption-test-testrunner) 接收选项。以下是默认测试运行器 [`DiscoverRunner`](../../topics/testing/advanced/index.md#django.test.runner.DiscoverRunner) 的选项。

**--keepdb**

在多次测试运行之间保留测试数据库。这有跳过创建和销毁两个动作的优点，可大幅缩短运行测试的时间，尤其是大型测试套件中的测试。如果测试数据库不存在，它会在第一次运行时被创建，然后在后续每次运行时被保留。除非 [`MIGRATE`](../settings/index.md#std-setting-TEST_MIGRATE) 测试设置为 `False`，否则在运行测试套件之前，任何未应用的迁移也会被应用到测试数据库。

**--shuffle [SEED]**

在运行测试之前随机化测试的顺序。这有助于发现未被正确隔离的测试。该选项生成的测试顺序是给定整数种子的确定性函数。未传入种子时，会随机选择一个种子并打印到控制台。要重复某个特定测试顺序，请传入种子。该选项生成的测试顺序保留了 Django [对测试顺序的保证](../../topics/testing/overview/index.md#order-of-tests)。它们还保持测试按测试用例类分组。

打乱后的顺序还有一个特殊的一致性属性，在缩小隔离问题范围时很有用。也就是说，对于给定的种子，在运行一部分测试时，新顺序会是原打乱顺序限制到较小集合上的结果。同样，在保持种子不变的前提下添加测试时，原有测试在新顺序中的顺序也会相同。

**--reverse, -r**

以相反的执行顺序排列测试用例。这可能有助于调试未被正确隔离的测试的副作用。使用这个选项时会保留[按测试类分组](../../topics/testing/overview/index.md#order-of-tests)。它可以与 `--shuffle` 结合使用，以反转特定种子的顺序。

**--debug-mode**

在运行测试之前把 [`DEBUG`](../settings/index.md#std-setting-DEBUG) 设置设为 `True`。这可能有助于排查测试失败。

**--debug-sql, -d**

为失败的测试启用 [SQL 日志](../logging/index.md#django-db-logger)。如果 `--verbosity` 为 `2`，那么通过的测试中的查询也会被输出。

**--parallel [N]**

**DJANGO_TEST_PROCESSES**

在独立的并行进程中运行测试。由于现代处理器有多个核心，这可以让测试运行得快得多。

不带值使用 `--parallel`，或使用值 `auto`，会按 [`multiprocessing.cpu_count()`](https://docs.python.org/3/library/multiprocessing.html#multiprocessing.cpu_count) 为每个核心运行一个测试进程。你可以通过传入所需的进程数（例如 `--parallel 4`）或设置 [`DJANGO_TEST_PROCESSES`](#envvar-DJANGO_TEST_PROCESSES) 环境变量来覆盖它。

Django 把测试用例——[`unittest.TestCase`](https://docs.python.org/3/library/unittest.html#unittest.TestCase) 的子类——分配给子进程。如果测试用例类比配置的进程数少，Django 会相应减少进程数。

每个进程有自己的数据库。你必须确保不同的测试用例类不会访问相同的资源。例如，涉及文件系统的测试用例类应创建自己使用的临时目录。

> **注意**
>
> 如果你有无法并行运行的测试类，可以使用 `SerializeMixin` 让它们顺序运行。参见[强制测试类顺序运行](../../topics/testing/advanced/index.md#topics-testing-enforce-run-sequentially)。

这个选项需要第三方 `tblib` 包才能正确显示回溯：

```console
$ python -m pip install tblib
```

这个功能在 Windows 上不可用。它也不能与 Oracle 数据库后端一起工作。

如果你在调试测试时想使用 [`pdb`](https://docs.python.org/3/library/pdb.html#module-pdb)，你必须禁用并行执行（`--parallel=1`）。否则你会看到类似 `bdb.BdbQuit` 的内容。

> **警告**
>
> 启用测试并行化时，如果某个测试失败，Django 可能无法显示异常回溯。这会让调试变得困难。如果你遇到这个问题，请在不启用并行化的情况下运行受影响的测试以查看失败的回溯。
>
> 这是一个已知限制。它源于在进程之间交换对象时需要序列化对象。细节请参阅[什么可以被 pickle 和 unpickle？](https://docs.python.org/3/library/pickle.html#pickle-picklable)。

**--tag TAGS**

只运行[标记了指定标签的测试](../../topics/testing/tools/index.md#topics-tagging-tests)。可以多次指定，并与 [`test --exclude-tag`](#cmdoption-test-exclude-tag) 组合使用。

加载失败的测试始终被视为匹配。

**--exclude-tag EXCLUDE_TAGS**

排除[标记了指定标签的测试](../../topics/testing/tools/index.md#topics-tagging-tests)。可以多次指定，并与 [`test --tag`](#cmdoption-test-tag) 组合使用。

**-k TEST_NAME_PATTERNS**

运行与测试名模式匹配的测试方法和测试类，方式与 [`unittest 的 -k 选项`](https://docs.python.org/3/library/unittest.html#cmdoption-unittest-k)相同。可以多次指定。

**--pdb**

在每个测试出错或失败处启动一个 `pdb` 调试器。如果你安装了 `ipdb`，则会改用 `ipdb`。

**--buffer, -b**

丢弃通过测试的输出（`stdout` 和 `stderr`），方式与 [`unittest 的 --buffer 选项`](https://docs.python.org/3/library/unittest.html#cmdoption-unittest-b)相同。

**--no-faulthandler**

Django 在启动测试时会自动调用 [`faulthandler.enable()`](https://docs.python.org/3/library/faulthandler.html#faulthandler.enable)，从而可以在解释器崩溃时打印回溯。传入 `--no-faulthandler` 可禁用这一行为。

**--timing**

输出耗时，包括数据库设置和总运行时间。

**--durations N**

显示最慢的 N 个测试用例（N=0 表示全部）。

### `testserver`

**django-admin testserver [fixture [fixture ...]]**

使用给定夹具中的数据运行一个 Django 开发服务器（与 [`runserver`](#django-admin-runserver) 中相同）。

例如，这个命令：

```console
django-admin testserver mydata.json
```

……将执行以下步骤：

1. 创建一个测试数据库，如[测试数据库](../../topics/testing/overview/index.md#the-test-database)中所述。
2. 用给定夹具中的夹具数据填充该测试数据库。（关于夹具的更多内容，请参阅上文 [`loaddata`](#django-admin-loaddata) 的文档。）
3. 运行 Django 开发服务器（与 [`runserver`](#django-admin-runserver) 中相同），指向这个新建的测试数据库，而不是你的生产数据库。

这在多方面都很有用：

- 当你编写关于视图在特定夹具数据下如何表现的[单元测试](../../topics/testing/overview/index.md)时，你可以用 `testserver` 在 Web 浏览器中手动与这些视图交互。
- 假设你正在开发 Django 应用，并且有一份“干净的”数据库副本想与之交互。你可以把数据库导出为[夹具](../../topics/db/fixtures/index.md#fixtures-explanation)（使用上文说明的 [`dumpdata`](#django-admin-dumpdata) 命令），然后用 `testserver` 带着这些数据运行你的 Web 应用。在这种安排下，你可以灵活地以任何方式弄乱你的数据，因为你知道你所做的任何数据更改都只发生在测试数据库上。

注意，这个服务器*不会*自动检测你对 Python 源代码的更改（如 [`runserver`](#django-admin-runserver) 所做的那样）。不过，它会检测模板的更改。

**--addrport ADDRPORT**

指定不同于默认值 `127.0.0.1:8000` 的端口，或 IP 地址和端口。该值遵循与 [`runserver`](#django-admin-runserver) 命令的参数完全相同的格式，并发挥完全相同的功能。

示例：

要使用 `fixture1` 和 `fixture2` 在 7000 端口上运行测试服务器：

```console
django-admin testserver --addrport 7000 fixture1 fixture2
django-admin testserver fixture1 fixture2 --addrport 7000
```

（上述语句是等价的。我们同时列出它们，以演示选项放在夹具参数之前还是之后都没有关系。）

要使用 `test` 夹具在 1.2.3.4:7000 上运行：

```console
django-admin testserver --addrport 1.2.3.4:7000 test
```

**--noinput, --no-input**

抑制所有用户提示。一个典型的提示是关于删除已有测试数据库的警告。

## 由应用提供的命令

有些命令只有在[实现](../../howto/custom-management-commands/index.md)它们的 `django.contrib` 应用被[启用](../settings/index.md#std-setting-INSTALLED_APPS)时才可用。本节按应用分组介绍这些命令。

### `django.contrib.auth`

#### `changepassword`

**django-admin changepassword [<username>]**

只有当 Django 的[认证系统](../../topics/auth/index.md)（`django.contrib.auth`）已安装时，这个命令才可用。

允许更改用户的 password。它会提示你为给定用户输入两次新的 password。如果两次输入相同，它会立即成为新的 password。如果你不提供用户，命令会试图更改用户名与当前用户匹配的那个 password。

**--database DATABASE**

指定要在其中查询该用户的数据库。默认为 `default`。

用法示例：

```console
django-admin changepassword ringo
```

#### `createsuperuser`

**django-admin createsuperuser**

**DJANGO_SUPERUSER_PASSWORD**

只有当 Django 的[认证系统](../../topics/auth/index.md)（`django.contrib.auth`）已安装时，这个命令才可用。

创建一个超级用户账户（拥有所有权限的用户）。如果你需要创建初始的超级用户账户，或者需要以编程方式为你的站点生成超级用户账户，这会很有用。

以交互方式运行时，这个命令会提示为新超级用户账户输入 password。以非交互方式运行时，你可以通过设置 [`DJANGO_SUPERUSER_PASSWORD`](#envvar-DJANGO_SUPERUSER_PASSWORD) 环境变量来提供 password。否则不会设置任何 password，该超级用户账户在手动为其设置 password 之前将无法登录。

在非交互模式下，[`USERNAME_FIELD`](../../topics/auth/customizing/index.md#django.contrib.auth.models.CustomUser.USERNAME_FIELD) 和必需字段（列在 [`REQUIRED_FIELDS`](../../topics/auth/customizing/index.md#django.contrib.auth.models.CustomUser.REQUIRED_FIELDS) 中）会回退到 `DJANGO_SUPERUSER_<uppercase_field_name>` 环境变量，除非它们被命令行参数覆盖。例如，要提供 `email` 字段，你可以使用 `DJANGO_SUPERUSER_EMAIL` 环境变量。

**--noinput, --no-input**

抑制所有用户提示。如果被抑制的提示无法自动解决，命令将以错误码 1 退出。

**--username USERNAME**

**--email EMAIL**

新账户的用户名和邮件地址可以通过在命令行上使用 `--username` 和 `--email` 参数提供。如果其中任何一个未提供，以交互方式运行 `createsuperuser` 时会提示输入它。

**--database DATABASE**

指定要把超级用户对象保存到哪个数据库。

如果你想自定义数据输入和验证，可以子类化管理命令并覆盖 `get_input_data()`。关于现有实现和该方法参数的细节，请查阅源码。例如，如果你的 [`REQUIRED_FIELDS`](../../topics/auth/customizing/index.md#django.contrib.auth.models.CustomUser.REQUIRED_FIELDS) 中有一个 `ForeignKey`，而你想允许创建一个实例而不是输入现有实例的主键，这会很有用。

### `django.contrib.contenttypes`

#### `remove_stale_contenttypes`

**django-admin remove_stale_contenttypes**

只有当 Django 的 [contenttypes 应用](../contrib/contenttypes/index.md)（[`django.contrib.contenttypes`](../contrib/contenttypes/index.md#module-django.contrib.contenttypes)）已安装时，这个命令才可用。

删除你数据库中过时的 content type（来自已删除的模型）。任何依赖这些已删除 content type 的对象也会被删除。在你确认可以继续删除之前，会显示将被删除的对象的列表。

**--database DATABASE**

指定要使用的数据库。默认为 `default`。

**--include-stale-apps**

删除过时的 content type，包括来自先前安装过、但已从 [`INSTALLED_APPS`](../settings/index.md#std-setting-INSTALLED_APPS) 中移除的应用的那些。默认为 `False`。

### `django.contrib.gis`

#### `ogrinspect`

只有当 [GeoDjango](../contrib/gis/index.md)（`django.contrib.gis`）已安装时，这个命令才可用。

请参阅 GeoDjango 文档中它的[说明](../contrib/gis/commands/index.md#django-admin-ogrinspect)。

### `django.contrib.sessions`

#### `clearsessions`

**django-admin clearsessions**

可以作为定时任务运行，也可以直接运行，以清理过期的会话。

### `django.contrib.staticfiles`

#### `collectstatic`

只有当[静态文件应用](../../howto/static-files/index.md)（`django.contrib.staticfiles`）已安装时，这个命令才可用。

请参阅 [staticfiles](../contrib/staticfiles/index.md) 文档中它的[说明](../contrib/staticfiles/index.md#django-admin-collectstatic)。

#### `findstatic`

只有当[静态文件应用](../../howto/static-files/index.md)（`django.contrib.staticfiles`）已安装时，这个命令才可用。

请参阅 [staticfiles](../contrib/staticfiles/index.md) 文档中它的[说明](../contrib/staticfiles/index.md#django-admin-findstatic)。

## 默认选项

虽然有些命令可能允许自己的自定义选项，但默认情况下每个命令都允许以下选项：

**--pythonpath PYTHONPATH**

把给定的文件系统路径添加到 Python 的 [`sys.path`](https://docs.python.org/3/library/sys.html#sys.path) 模块属性中。如果未提供，`django-admin` 会使用 [`PYTHONPATH`](https://docs.python.org/3/using/cmdline.html#envvar-PYTHONPATH) 环境变量。

这个选项在 `manage.py` 中是多余的，因为它会为你处理 Python 路径的设置。

用法示例：

```console
django-admin migrate --pythonpath='/home/djangoprojects/myproject'
```

**--settings SETTINGS**

指定要使用的配置模块。配置模块应采用 Python 包语法，例如 `mysite.settings`。如果未提供，`django-admin` 会使用 [`DJANGO_SETTINGS_MODULE`](../../topics/settings/index.md#envvar-DJANGO_SETTINGS_MODULE) 环境变量。

这个选项在 `manage.py` 中是多余的，因为它默认使用当前项目的 `settings.py`。

用法示例：

```console
django-admin migrate --settings=mysite.settings
```

**--traceback**

在抛出 [`CommandError`](../../howto/custom-management-commands/index.md#django.core.management.CommandError) 时显示完整的堆栈回溯。默认情况下，`django-admin` 在发生 `CommandError` 时会显示错误消息，对于任何其它异常则显示完整的堆栈回溯。

[`runserver`](#django-admin-runserver) 会忽略这个选项。

用法示例：

```console
django-admin migrate --traceback
```

**--verbosity {0,1,2,3}, -v {0,1,2,3}**

指定命令应向控制台打印的通知和调试信息的数量。

- `0` 表示无输出。
- `1` 表示正常输出（默认）。
- `2` 表示详细输出。
- `3` 表示*非常*详细的输出。

[`runserver`](#django-admin-runserver) 会忽略这个选项。

用法示例：

```console
django-admin migrate --verbosity 2
```

**--no-color**

禁用带颜色的命令输出。有些命令会把它们的输出格式化为带颜色的形式。例如，错误会以红色打印到控制台，SQL 语句会有语法高亮。

用法示例：

```console
django-admin runserver --no-color
```

**--force-color**

如果命令输出本来会如[语法着色](#syntax-coloring)中所述被禁用，则强制为其着色。例如，你可能想通过管道把彩色输出传给另一个命令。

**--skip-checks**

在运行命令之前跳过运行系统检查。只有当 [`requires_system_checks`](../../howto/custom-management-commands/index.md#django.core.management.BaseCommand.requires_system_checks) 命令属性不是空列表或空元组时，这个选项才可用。

用法示例：

```console
django-admin migrate --skip-checks
```

## 附加便利功能

### 语法着色

**DJANGO_COLORS**

如果你的终端支持 ANSI 彩色输出，`django-admin` / `manage.py` 命令会使用漂亮的彩色输出。如果你把命令的输出通过管道传给另一个程序，它就不会使用颜色代码，除非使用了 [`--force-color`](#cmdoption-force-color) 选项。

#### Windows 支持

在 Windows 10 上，[Windows Terminal](https://www.microsoft.com/en-us/p/windows-terminal-preview/9n0dx20hk701) 应用、[VS Code](https://code.visualstudio.com) 以及 PowerShell（在启用虚拟终端处理的情况下）允许彩色输出，默认受支持。

在 Windows 下，传统的 `cmd.exe` 原生控制台不支持 ANSI 转义序列，因此默认没有彩色输出。这种情况下需要两个第三方库之一：

- 安装 [colorama](https://pypi.org/project/colorama/)，这是一个把 ANSI 颜色代码转换为 Windows API 调用的 Python 包。Django 命令会检测到它的存在，并利用它的服务为输出着色，就像在类 Unix 平台上一样。`colorama` 可以通过 pip 安装：

  ```doscon
  ...\> py -m pip install "colorama >= 0.4.6"
  ```
- 安装 [ANSICON](http://adoxa.altervista.org/ansicon/)，这是一个允许 `cmd.exe` 处理 ANSI 颜色代码的第三方工具。Django 命令会检测到它的存在，并利用它的服务为输出着色，就像在类 Unix 平台上一样。

Windows 上其它支持终端颜色、但未被 Django 自动检测为受支持的现代终端环境，可以通过设置适当的环境变量 `ANSICON="on"` 来“伪造” `ANSICON` 的安装。

#### 自定义颜色

用于语法高亮的颜色可以自定义。Django 自带三套调色板：

- `dark`，适合在黑色背景上显示白色文本的终端。这是默认调色板。
- `light`，适合在白色背景上显示黑色文本的终端。
- `nocolor`，禁用语法高亮。

你通过设置 [`DJANGO_COLORS`](#envvar-DJANGO_COLORS) 环境变量来指定想使用的调色板，从而选择一套调色板。例如，要在 Unix 或 OS/X 的 BASH shell 下指定 `light` 调色板，你可以在命令提示符下运行以下命令：

```bash
export DJANGO_COLORS="light"
```

你也可以自定义所使用的颜色。Django 规定了一些使用颜色的角色：

- `error` —— 重大错误。
- `notice` —— 次要错误。
- `success` —— 成功。
- `warning` —— 警告。
- `sql_field` —— SQL 中模型字段的名称。
- `sql_coltype` —— SQL 中模型字段的类型。
- `sql_keyword` —— 一个 SQL 关键字。
- `sql_table` —— SQL 中模型的名称。
- `http_info` —— 1XX HTTP 信息类服务器响应。
- `http_success` —— 2XX HTTP 成功类服务器响应。
- `http_not_modified` —— 304 HTTP 未修改类服务器响应。
- `http_redirect` —— 304 之外的 3XX HTTP 重定向类服务器响应。
- `http_not_found` —— 404 HTTP 未找到类服务器响应。
- `http_bad_request` —— 404 之外的 4XX HTTP 错误请求类服务器响应。
- `http_server_error` —— 5XX HTTP 服务器错误类响应。
- `migrate_heading` —— 迁移管理命令中的标题。
- `migrate_label` —— 迁移名称。

这些角色中的每一个都可以从以下列表中分配特定的前景色和背景色：

- `black`
- `red`
- `green`
- `yellow`
- `blue`
- `magenta`
- `cyan`
- `white`

然后这些颜色中的每一个都可以通过使用以下显示选项进行修改：

- `bold`
- `underscore`
- `blink`
- `reverse`
- `conceal`

颜色规格遵循以下模式之一：

- `role=fg`
- `role=fg/bg`
- `role=fg,option,option`
- `role=fg/bg,option,option`

其中 `role` 是有效颜色角色的名称，`fg` 是前景色，`bg` 是背景色，每个 `option` 是颜色修改选项之一。多个颜色规格之间用分号分隔。例如：

```bash
export DJANGO_COLORS="error=yellow/blue,blink;notice=magenta"
```

会指定错误以闪烁的蓝色背景上的黄色显示，通知以洋红色显示。所有其它颜色角色将保持无色。

颜色也可以通过扩展基础调色板来指定。如果你在颜色规格中放入一个调色板名称，该调色板所隐含的所有颜色都会被加载。所以：

```bash
export DJANGO_COLORS="light;error=yellow/blue,blink;notice=magenta"
```

会指定使用 light 调色板中的所有颜色，*除了*错误和通知的颜色，它们会按所指定的方式被覆盖。

### Bash 补全

如果你使用 Bash shell，可以考虑安装 Django 的 bash 补全脚本，它位于 Django 源码分发包的 [extras/django_bash_completion](https://github.com/django/django/blob/main/extras/django_bash_completion) 中。它能对 `django-admin` 和 `manage.py` 命令进行制表符补全，因此你可以，例如……

- 输入 `django-admin`。
- 按 [TAB] 查看所有可用选项。
- 输入 `sql`，然后按 [TAB]，查看名称以 `sql` 开头的所有可用选项。

关于如何添加自定义操作，请参阅[如何创建自定义 django-admin 命令](../../howto/custom-management-commands/index.md)。

### Black 格式化

如果 `black` 命令在你的 `PATH` 中，[`startproject`](#django-admin-startproject)、[`startapp`](#django-admin-startapp)、[`optimizemigration`](#django-admin-optimizemigration)、[`makemigrations`](#django-admin-makemigrations) 和 [`squashmigrations`](#django-admin-squashmigrations) 创建的 Python 文件会使用该命令格式化。

如果你全局安装了 `black`，但不想在当前项目中使用它，可以显式设置 `PATH`：

```bash
PATH=path/to/venv/bin django-admin makemigrations
```

对于使用 `stdout` 的命令，如果需要，你可以把输出通过管道传给 `black`：

```bash
django-admin inspectdb | black -
```

# 从代码中运行管理命令

**django.core.management.call_command(*name*, **args*, ***options*)**

要从代码中调用管理命令，请使用 `call_command()`。

**`name`**

要调用的命令的名称，或一个命令对象。除非测试需要该对象，否则优先传入名称。

**`*args`**

命令接受的参数列表。参数会被传给参数解析器，因此你可以使用与在命令行上相同的风格。例如 `call_command('flush', '--verbosity=0')`。

**`**options`**

命令行上接受的有名选项。选项会绕过参数解析器直接传给命令，这意味着你需要传入正确的类型。例如 `call_command('flush', verbosity=0)`（零必须是整数而不是字符串）。

示例：

```python
from django.core import management
from django.core.management.commands import loaddata

management.call_command("flush", verbosity=0, interactive=False)
management.call_command("loaddata", "test_data", verbosity=0)
management.call_command(loaddata.Command(), "test_data", verbosity=0)
```

注意，不接受参数的命令选项会以 `True` 或 `False` 作为关键字传入，正如你在上面的 `interactive` 选项中所看到的。

可以通过使用以下任一种语法传入有名参数：

```python
# Similar to the command line
management.call_command("dumpdata", "--natural-foreign")

# Named argument similar to the command line minus the initial dashes and
# with internal dashes replaced by underscores
management.call_command("dumpdata", natural_foreign=True)

# `use_natural_foreign_keys` is the option destination variable
management.call_command("dumpdata", use_natural_foreign_keys=True)
```

有些命令选项在使用 `call_command()` 而不是 `django-admin` 或 `manage.py` 时名称不同。例如 `django-admin
createsuperuser --no-input` 对应 `call_command('createsuperuser',
interactive=False)`。要弄清 `call_command()` 应使用哪个关键字参数名，请查看该命令源码中传给 `parser.add_argument()` 的 `dest` 参数。

接受多个值的命令选项会以列表形式传入：

```python
management.call_command("dumpdata", exclude=["contenttypes", "auth"])
```

`call_command()` 函数的返回值与该命令 `handle()` 方法的返回值相同。

## 输出重定向

注意，你可以重定向标准输出和错误流，因为所有命令都支持 `stdout` 和 `stderr` 选项。例如，你可以这样写：

```python
with open("/path/to/command_output", "w") as f:
    management.call_command("dumpdata", stdout=f)
```
