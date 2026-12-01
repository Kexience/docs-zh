---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/cli.html
source_hash: sha256:ed12f756b3a924621a1a6a472b221e15efe110ee799ba4eb59c8efafa921f2a4
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 命令行界面（CLI）

CLI命令行界面提供了与Odoo相关的多项功能。您可以使用它来[运行服务器](#reference-cmdline-server)、[将Odoo作为Python控制台环境启动](#reference-cmdline-shell)、[搭建Odoo模块](#reference-cmdline-scaffold)、[填充数据库](#reference-cmdline-populate)或[统计代码行数](#reference-cmdline-cloc)。

> **重要**
> 用于调用CLI的命令取决于您安装Odoo的方式。在以下示例中，我们假设您使用`odoo-bin`文件[从源码运行Odoo](https://www.odoo.com/documentation/19.0/administration/on_premise/source.html)。如果您[从发行包安装了Odoo](https://www.odoo.com/documentation/19.0/administration/on_premise/packages.html)或使用[Docker](https://hub.docker.com/_/odoo/)安装了Odoo，则必须调整该命令。
>
> 1. 导航至您下载Odoo社区版源文件所在的目录根目录。
> 2. 使用**./odoo-bin**运行所有CLI命令。
>
> 安装Odoo后，一个名为`odoo`的可执行文件被添加到了您用户的PATH中。在以下示例中，将所有出现的**odoo-bin**替换为**odoo**。
>
> 请参阅[Odoo官方Docker镜像的文档](https://hub.docker.com/_/odoo/)。

<a id="version"></a>

## 版本

`-h, --help`

它可以与任何可用命令结合使用，并显示当前命令的选项。

如果未使用任何命令，其行为将与[下文](#reference-cmdline-help)的`help`命令一致。

`--version`

显示Odoo版本，例如“Odoo Server 19.0”

您可以通过运行以下命令在shell中启用自动补全

```bash
COMMANDS=$(odoo-bin --help | sed -e "s/^    \([^ ]\+\).*$/ \1/gp;d" | xargs)
echo "complete -W '$COMMANDS' odoo-bin" >> ~/.bash_completion
```

<a id="help-show-available-commands"></a>

## `help` - 显示可用命令

此命令显示Odoo的所有可用命令。

它没有选项。

## `server` - 运行服务器

此命令为默认命令：您可以省略它，它仍会被选中。

`-d <database>, --database <database>`

安装或更新模块时使用的数据库。提供逗号分隔的列表可将访问限制为列表中提供的数据库。

有关高级数据库选项，请参阅[下文](#reference-cmdline-server-database)。

`-i <modules>, --init <modules>`

在运行服务器之前要安装的模块的逗号分隔列表（需要[`-d`](#cmdoption-odoo-bin-d)）。

`-u <modules>, --update <modules>`

在运行服务器之前要更新的模块的逗号分隔列表。对所有模块使用`all`。（需要[`-d`](#cmdoption-odoo-bin-d)）。

`--reinit <modules>`

在启动服务器之前要重新初始化的模块的逗号分隔列表。（需要[`-d`](#cmdoption-odoo-bin-d)）。

重新初始化类似于不执行任何升级脚本的简单升级。它以`init`模式而非`update`模式加载数据，主要影响标记为`'noupdate'`的记录。所有直接或间接依赖于指定模块的模块也将被重新初始化。

此选项仅用于调试或开发目的。**请勿将其用于生产数据库。**

`--addons-path <directories>`

存储模块的目录的逗号分隔列表。系统会扫描这些目录以查找模块。

`--upgrade-path <upgrade_path>`

加载额外升级脚本所来源的目录的逗号分隔列表。

`--pre-upgrade-scripts <pre_upgrade_scripts>`

升级脚本路径的逗号分隔列表。当请求升级任何模块时，这些脚本在加载base模块之前运行。这对于在重大升级后升级自定义模块期间执行某些操作非常有用。

`--load <modules>`

要加载的全服务器范围模块的列表。这些模块旨在提供不一定与特定数据库绑定的功能。这与安装时始终绑定到特定数据库的模块形成对比（即大多数Odoo附加模块）。默认值为`base,web`。

`-c <config>, --config <config>`

备用[配置文件](#reference-cmdline-config)的路径。如果未定义，Odoo会检查`ODOO_RC`环境变量和默认位置`$HOME/.odoorc`。请参阅[下文](#reference-cmdline-config)的配置文件部分。

`-D <data-dir-path>, --data-dir <data-dir-path>`

用于存储Odoo数据的目录路径（例如filestore、sessions）。如果未指定，Odoo将回退到预定义路径。在Unix系统上，该路径为`$XDG_DATA_HOME`环境变量中定义的路径，或`~/.local/share/Odoo`，或`/var/lib/Odoo`。

`-s, --save`

将服务器配置保存到当前配置文件（默认为`$HOME/.odoorc`，可使用[`-c`](#cmdoption-odoo-bin-c)覆盖）。

`--with-demo`

在新数据库中安装演示数据。

`--without-demo`

既不在新数据库中安装演示数据，也不在使用演示数据的数据库中安装新模块时安装演示数据，此为默认值。

`--skip-auto-install`

当请求安装新模块时，跳过自动安装模块。此选项对开发非常有用。它用于检查已安装的模块是否未间接依赖于自动安装的模块。

`--pidfile=<pidfile>`

用于存储服务器pid的文件路径

`--stop-after-init`

在初始化后停止服务器。

`--geoip-city-db <path>`

GeoIP City数据库文件的绝对路径。

`--geoip-country-db <path>`

GeoIP Country数据库文件的绝对路径。

<a id="testing"></a>

### 测试

`--test-enable`

在模块安装后运行测试

`--test-file <file>`

运行python测试文件

`--test-tags [-][tag][/module][:class][.method]`

用于筛选要执行的测试的规范的逗号分隔列表。如果设置，则启用单元测试。

示例：`--test-tags :TestClass.test_func,/test_module,external`

- `-`指定我们是要包含还是排除与此规范匹配的测试。
- 该标签将匹配使用`tagged()`装饰器添加到类上的标签（所有[测试类](./backend/testing.md#reference-testing)都具有`standard`和`at_install`标签，直到被明确移除，请参阅装饰器文档）。
- `*`将匹配所有标签。
- 如果在包含模式下省略标签，其值为`standard`。
- 如果在排除模式下省略标签，其值为`*`。
- 模块、类和方法将分别匹配模块名称、测试类名称和测试方法名称。

测试的筛选和执行会发生两次：在每个模块安装／更新之后，以及在模块加载结束时。在每个阶段，测试分别通过`--test-tags`规范以及动态规范`at_install`和`post_install`进行筛选。

`--screenshots`

指定当HttpCase.browser_js测试失败时写入屏幕截图的目录。默认为`/tmp/odoo_tests/db_name/screenshots`

`--screencasts`

启用屏幕录像并指定写入屏幕录像文件的目录。需要安装`ffmpeg`实用程序才能将帧编码为视频文件。否则，将保留帧而不保留视频文件。

<a id="database"></a>

### 数据库

`-r <user>, --db_user <user>`

数据库用户名，用于连接到PostgreSQL。

`-w <password>, --db_password <password>`

数据库密码，如果使用[密码验证](https://www.postgresql.org/docs/12/static/auth-methods.html#AUTH-PASSWORD)。

`--db_host <hostname>`

数据库服务器的主机

- `localhost`在Windows上
- 否则为UNIX套接字

`--db_port <port>`

数据库监听的端口，默认为5432

`--db_replica_host <hostname>`

副本数据库服务器的主机，未设置／为空时禁用

`--db_replica_port <port>`

副本数据库监听的端口，默认为[`--db_port`](#cmdoption-odoo-bin-db_port)

`--db-filter <filter>`

为Web UI隐藏与`<filter>`不匹配的数据库。该过滤器为[正则表达式](https://docs.python.org/3/library/re.html)，另有以下补充：

- `%h`被替换为发出请求所在的完整主机名。
- `%d`被替换为发出请求所在的子域，但`www`除外（因此域`odoo.com`和`www.odoo.com`均匹配数据库`odoo`）。
  这些操作区分大小写。添加选项`(?i)`以匹配所有数据库（因此使用`(?i)%d`的域`odoo.com`匹配数据库`Odoo`）。

自版本11起，还可以通过使用–database参数并指定逗号分隔的数据库列表，来限制对给定数据库列表的访问

当结合使用这两个参数时，db-filter在限制数据库列表方面优先于逗号分隔的数据库列表，而逗号分隔的列表用于执行请求的操作，例如模块的升级。

```bash
$ odoo-bin --db-filter ^11.*$
```

将访问限制为名称以11开头的数据库

```bash
$ odoo-bin --database 11firstdatabase,11seconddatabase
```

将访问仅限制为两个数据库，11firstdatabase和11seconddatabase

```bash
$ odoo-bin --database 11firstdatabase,11seconddatabase -u base
```

将访问仅限制为两个数据库，11firstdatabase和11seconddatabase，并在其中一个数据库上更新base模块：11firstdatabase。如果数据库11seconddatabase不存在，则创建该数据库并安装base模块

```bash
$ odoo-bin --db-filter ^11.*$ --database 11firstdatabase,11seconddatabase -u base
```

将访问限制为名称以11开头的数据库，并在其中一个数据库上更新base模块：11firstdatabase。如果数据库11seconddatabase不存在，则创建该数据库并安装base模块

> **警告**
> 此选项不影响cron工作进程，如果未给出–database，cron工作进程将在每个可用数据库上运行

`--db-template <template>`

当从数据库管理界面创建新数据库时，使用指定的[模板数据库](https://www.postgresql.org/docs/12/static/manage-ag-templatedbs.html)。默认为`template0`。

`--pg_path </path/to/postgresql/binaries>`

数据库管理器用于转储和恢复数据库的PostgreSQL二进制文件的路径。只有当这些二进制文件位于非标准目录中时，才必须指定此选项。

`--no-database-list`

禁止列出系统上可用数据库的功能

`--db_sslmode`

控制Odoo与PostgreSQL之间连接的SSL安全性。值应为‘disable’、‘allow’、‘prefer’、‘require’、‘verify-ca’或‘verify-full’之一，默认值为‘prefer’

`--unaccent`

在创建新数据库时尝试启用unaccent扩展

<a id="emails"></a>

### 电子邮件

`--email-from <address>`

当Odoo需要发送邮件时用作<FROM>的电子邮件地址

`--from-filter <address or domain>`

定义SMTP配置将应用于哪个电子邮件地址。该字段可以是域名或完整的电子邮件地址，也可以保持为空。如果发件人的电子邮件地址与此设置的过滤器不匹配，则将使用两个系统参数的组合来封装电子邮件：`mail.default.from`和`mail.catchall.domain`。例如，“Admin”<admin@example.com>=>“Admin”<notifications@mycompany.com>。

`--smtp <server>`

为发送邮件而要连接的SMTP服务器的地址

`--smtp-port <port>`

`--smtp-ssl`

如果设置，odoo应使用SSL／STARTSSL SMTP连接

`--smtp-user <name>`

用于连接SMTP服务器的用户名

`--smtp-password <password>`

用于连接SMTP服务器的密码

`--smtp-ssl-certificate-filename <path/to/cert.pem>`

要用于验证的SSL证书。如果设置，则需要`smtp-ssl-private-key`。

`--smtp-ssl-private-key-filename <path/to/key.pem>`

用于验证的SSL私钥。如果设置，则需要`smtp-ssl-certificate`。

<a id="internationalisation"></a>

### 国际化

`--load-language <languages>`

指定要加载的翻译的语言（以逗号分隔）

`--i18n-overwrite`

在更新模块或导入CSV或PO文件时覆盖现有翻译条目。

<a id="advanced-options"></a>

### 高级选项

#### 开发者功能

`--dev <feature,feature,...,feature>`

功能的逗号分隔列表。仅用于开发目的。请勿在生产中使用。可能的功能有：

- `all`：xml、reload、qweb、access的别名
- `xml`：直接从xml文件而非数据库读取QWeb模板。一旦模板已在数据库中修改，在下次更新／初始化之前，将不会从xml文件读取该模板。特别地，使用此选项时不会翻译模板。
- `reload`：当python文件更新时重启服务器（根据所使用的文本编辑器，可能无法检测到）
- `qweb`：当节点包含`t-debug='debugger'`时，在QWeb模板的求值中中断
- `werkzeug`：在发生异常时在前端页面上显示完整回溯
- `replica`：模拟[`--db_replica_host`](#cmdoption-odoo-bin-db_replica_host)，但连接到与[`--db_host`](#cmdoption-odoo-bin-db_host)相同的数据库服务器，这使得无需设置复制的数据库即可测试只读功能。
- `access`：当导致403-禁止的HTTP响应时，在AccessError旁记录回溯。

#### HTTP

`--no-http`

不启动HTTP或长轮询工作进程（仍可能启动[cron](./backend/actions.md#reference-actions-cron)工作进程）

> **警告**
> 如果设置了[`--test-enable`](#cmdoption-odoo-bin-test-enable)，则无效，因为测试需要可访问的HTTP服务器

`--http-interface <interface>`

HTTP服务器监听的TCP／IP地址，默认为`0.0.0.0`（所有地址）

`-p <port>`

`--http-port <port>`

HTTP服务器监听的端口，默认为8069。

`--gevent-port <port>`

在多进程或gevent模式下用于websocket连接的TCP端口，默认为8072。在默认（线程）模式下不使用。

`--proxy-mode`

通过[Werkzeug的代理支持](https://werkzeug.palletsprojects.com/en/0.16.x/middleware/proxy_fix/#module-werkzeug.middleware.proxy_fix)启用`X-Forwarded-*`标头的使用。

如果请求中缺少`X-Forwarded-Host`，则忽略所有`X-Forwarded-*`标头。

它始终从`X-Forwarded-For`链的最后一个条目获取真实IP。如果链中存在必须忽略的其他可信代理，请使用诸如nginx的[set_real_ip_from](https://nginx.org/en/docs/http/ngx_http_realip_module.html)等指令相应地配置您的Web服务器。

`X-Forwarded-Proto`和`X-Forwarded-Host`用于更新请求根URL，该URL进而用于在管理员成功验证后更新`web.base.url`系统参数。此系统参数用于生成当前数据库的所有链接；请参阅[数据库的Web基准URL](https://www.odoo.com/documentation/19.0/applications/websites/website/configuration/domain_names.html#domain-name-existing-db-map-web-base-url)。

> **警告**
> 在反向代理场景之外*不得*启用代理模式

`--x-sendfile`

将附件文件的提供委托给静态网络服务器，并在流响应上同时设置`X-Sendfile`（apache）和`X-Accel-*`（nginx）http标头。有关网络服务器配置，请参阅[提供静态文件和附件](https://www.odoo.com/documentation/19.0/administration/on_premise/deploy.html#deploy-streaming)。

#### 日志记录

默认情况下，Odoo显示[级别](https://docs.python.org/3/library/logging.html#logging.Logger.setLevel)为`INFO`、`WARNING`和`ERROR`的所有日志。所有日志，无论级别如何，都会输出到`stderr`。有多种选项可用于将日志重定向到其他目标并自定义详细程度。

`--logfile <file>`

将日志输出发送到指定文件，而不是`stderr`。在Unix上，该文件[可由外部日志轮转程序管理](https://docs.python.org/3/library/logging.handlers.html#watchedfilehandler)，并在被替换时自动重新打开

`--syslog`

记录到系统的事件记录器：[unices上的syslog](https://docs.python.org/3/library/logging.handlers.html#sysloghandler)和[Windows上的Event Log](https://docs.python.org/3/library/logging.handlers.html#nteventloghandler)。

两者均不可配置

`--log-db <dbname>`

记录到指定数据库的`ir.logging`模型（`ir_logging`表）。该数据库可以是“当前”PostgreSQL中的数据库名称，也可以是[PostgreSQL URI](https://www.postgresql.org/docs/12/static/libpq-connect.html#AEN38208)，例如用于日志聚合。

`--log-handler <handler-spec>`

`LOGGER:LEVEL`，在提供的`LEVEL`启用`LOGGER`，例如`odoo.models:DEBUG`将在模型中启用`DEBUG`级别及以上的所有日志消息。

- 冒号`:`是强制性的
- 可省略记录器以配置根（默认）处理器
- 如果省略级别，则将记录器设为`INFO`

该选项可重复使用以配置多个记录器，例如

```bash
$ odoo-bin --log-handler :DEBUG --log-handler werkzeug:CRITICAL --log-handler odoo.fields:WARNING
```

`--log-web`

启用HTTP请求和响应的DEBUG日志记录，等同于`--log-handler=odoo.http:DEBUG`

`--log-sql`

启用SQL查询的DEBUG日志记录，等同于`--log-handler=odoo.sql_db:DEBUG`

`--log-level <level>`

用于更轻松地在特定记录器上设置预定义级别的快捷方式。“真实”级别（`critical`、`error`、`warn`、`debug`）设置在`odoo`和`werkzeug`记录器上（`debug`除外，它仅设置在`odoo`上）。

Odoo还提供适用于不同记录器集合的调试伪级别：

`debug_sql`

将SQL记录器设为`debug`

等同于`--log-sql`

`debug_rpc`

将`odoo`和HTTP请求记录器设为`debug`

等同于`--log-level debug --log-request`

`debug_rpc_answer`

将`odoo`和HTTP请求和响应记录器设为`debug`

等同于`--log-level debug --log-request --log-response`

> **注意**
> 如果[`--log-level`](#cmdoption-odoo-bin-log-level)和[`--log-handler`](#cmdoption-odoo-bin-log-handler)之间存在冲突，则使用后者

#### 多进程

`--workers <count>`

如果`count`不是0（默认值），则启用多进程并设置指定数量的HTTP工作进程（处理HTTP和RPC请求的子进程）。

> **注意**
> 多进程模式仅在基于Unix的系统上可用

许多选项允许限制和回收工作进程：

`--limit-request <limit>`

工作进程在被回收和重启之前将处理的请求数。

默认为*8196*。

`--limit-memory-soft <limit>`

每个工作进程允许的最大虚拟内存（以字节为单位）。如果超出限制，工作进程将在当前请求结束时被终止并回收。

默认为*2048MiB（2048*1024*1024B）*。

`--limit-memory-hard <limit>`

虚拟内存的硬限制（以字节为单位），任何超出限制的工作进程将立即被终止，而无需等待当前请求处理结束。

默认为*2560MiB（2560*1024*1024B）*。

`--limit-time-cpu <limit>`

防止工作进程为每个请求使用超过<limit>的CPU秒数。如果超出限制，工作进程将被终止。

默认为*60*。

`--limit-time-real <limit>`

防止工作进程处理请求的时间超过<limit>秒。如果超出限制，工作进程将被终止。

与[`--limit-time-cpu`](#cmdoption-odoo-bin-limit-time-cpu)的不同之处在于，这是一个“挂钟时间”限制，例如包括SQL查询。

默认为*120*。

`--max-cron-threads <count>`

专用于[定时任务](./backend/actions.md#reference-actions-cron)作业的工作进程数量。默认为*2*。在多线程模式下，这些工作进程是线程，在多进程模式下是进程。

对于多进程模式，这是在HTTP工作进程之外的额外进程。

`--limit-time-worker-cron <limit>`

[定时任务](./backend/actions.md#reference-actions-cron)线程／工作进程在重启之前允许存活时间的软限制，以秒为单位。

设为0可禁用。

默认为*0*。

<a id="configuration-file"></a>

## 配置文件

大多数命令行选项也可以通过配置文件指定。大多数情况下，它们使用类似的名称，去掉前缀`-`并将其他`-`替换为`_`，例如[`--db-template`](#cmdoption-odoo-bin-db-template)变为`db_template`。

某些转换不符合该模式：

- [`--db-filter`](#cmdoption-odoo-bin-db-filter)变为`dbfilter`
- [`--no-http`](#cmdoption-odoo-bin-no-http)对应于`http_enable`布尔值
- 日志预设（所有以`--log-`开头的选项，除了[`--log-handler`](#cmdoption-odoo-bin-log-handler)和[`--log-db`](#cmdoption-odoo-bin-log-db)）只是向`log_handler`添加内容，请在配置文件中直接使用该项
- [`--smtp`](#cmdoption-odoo-bin-smtp)存储为`smtp_server`
- [`--database`](#cmdoption-odoo-bin-d)存储为`db_name`

默认配置文件为`$HOME/.odoorc`，可使用[`--config`](#cmdoption-odoo-bin-c)覆盖。指定[`--save`](#cmdoption-odoo-bin-s)将把当前配置状态保存回该文件。与命令行相关的配置项应在`[options]`部分中指定。

以下是示例文件：

```ini
[options]
db_user=odoo
dbfilter=odoo
```

<a id="shell-open-a-shell"></a>

## `shell`-打开Shell

Odoo命令行还允许将Odoo作为Python控制台环境启动，从而能够与[ORM](./backend/orm.md#reference-orm)及其功能直接交互。由于运行Shell涉及启动服务器，因此配置文件选项适用。

```bash
$ odoo-bin shell
```

> **示例**
> 将感叹号添加到所有联系人的姓名后：
>
> ```python
In [1]: records = env["res.partner"].search([])

In [2]: records
Out[2]: res.partner(14, 26, 33, 21, 10)

In [3]: for partner in records:
   ...:     partner.name = "%s !" % partner.name
   ...:

In [4]: env.cr.commit()
```
>
> > **重要**
> > 默认情况下，Shell在事务模式下运行。这意味着退出Shell时，对数据库所做的任何更改都会回滚。要提交更改，请使用`env.cr.commit()`。

`--shell-file <init_script.py>`

指定在Shell启动后运行的Python脚本。覆盖环境变量`PYTHONSTARTUP`。

`--shell-interface (ipython|ptpython|bpython|python)`

指定在Shell模式下首选使用的`REPL`。启动此Shell时，`env`变量已初始化，能够访问`ORM`和其他Odoo模块。

> **另见**
> [环境](./backend/orm.md#reference-orm-environment)

## `db`-管理数据库

此命令允许您通过命令行界面管理数据库。使用子命令指定操作。

对于所有子命令，可使用以下选项来配置您的环境：

- [`--addons-path`](#cmdoption-odoo-bin-addons-path)
- [`--config`](#cmdoption-odoo-bin-c)
- [`--data-dir`](#cmdoption-odoo-bin-d)
- [`--db_user`](#cmdoption-odoo-bin-r)
- [`--db_password`](#cmdoption-odoo-bin-w)
- [`--db_host`](#cmdoption-odoo-bin-db_host)
- [`--db_port`](#cmdoption-odoo-bin-db_port)
- [`--db_sslmode`](#cmdoption-odoo-bin-db_sslmode)
- [`--pg_path`](#cmdoption-odoo-bin-pg_path)

<a id="db-init-initialize-a-database"></a>

### `db init`-初始化数据库

此命令创建新数据库并安装`base`模块。您可以指定主公司的语言和国家／地区。

```bash
$ odoo-bin db init <database>
```

`database`

要初始化的数据库名称。

`--with-demo`

在初始化的数据库中安装演示数据。

`--force`

如果数据库已存在，则在初始化新数据库之前删除该数据库。

`--country <country_iso_code>`

要在主公司上设置的国家的代码

`--language <language_code>`

实例的默认语言，默认为`en_US`

`--username <password>`

新数据库的用户名，默认为`admin`

`--password <password>`

新数据库的密码，默认为`admin`

<a id="db-dump-save-a-database-dump"></a>

### `db dump`-保存数据库转储

创建转储文件。

```bash
$ odoo-bin db dump <database> <dump_path>
```

`database`

要转储的数据库名称。

`dump_path`

（可选）数据库将转储到指定路径。默认情况下转储到`stdout`。

`--format <zip | dump>`

如果提供，则使用指定格式转储数据库。支持的格式为`zip`（默认）、`dump`（pg_dump格式）。

`--no-filestore`

如果提供，则转储的zip数据库不包含文件存储

<a id="db-load-load-a-database-dump"></a>

### `db load`-加载数据库转储

将转储文件加载到Odoo数据库中，转储文件可以是URL。

```bash
$ odoo-bin db load <database> <dump_file>
```

`database`

（可选）要从转储创建的数据库名称。如果未提供，则使用不带扩展名的转储文件名。

`dump_file`

要加载的`.zip`或`pg_dump`文件。

`-f,--force`

如果数据库已存在，则在加载新数据库之前删除该数据库。

`-n,--neutralize`

恢复数据库后将其脱敏。

<a id="db-duplicate-duplicate-a-database"></a>

### `db duplicate`-复制数据库

复制数据库，包括文件存储。

```bash
$ odoo-bin db duplicate <source> <target>
```

`source`

源数据库的名称。

`target`

目标数据库的名称。

`-n,--neutralize`

恢复数据库后将其脱敏。

`-f,--force`

如果目标数据库已存在，则在初始化新数据库之前删除该目标数据库。

<a id="db-rename-rename-a-database"></a>

### `db rename`-重命名数据库

将数据库从旧名称重命名为新名称。

```bash
$ odoo-bin db rename <source> <target>
```

`source`

数据库的当前名称。

`target`

数据库的新名称。

`-f,--force`

如果目标数据库已存在，则在重命名源数据库之前删除该目标数据库。

<a id="db-drop-delete-a-database"></a>

### `db drop`-删除数据库

```bash
$ odoo-bin db drop <database>
```

`database`

要删除的数据库名称。

## `i18n`-国际化

此命令具有子命令，使您能够导入或导出国际化文件，并在Odoo实例上设置语言。

对于所有子命令，可使用以下选项来配置您的环境：

- [`--addons-path`](#cmdoption-odoo-bin-addons-path)
- [`--config`](#cmdoption-odoo-bin-c)
- [`--database`](#cmdoption-odoo-bin-d)

> **注意**
> 语言代码必须遵循XPG（POSIX）语言环境格式。
>
> 要列出可用代码，您可以通过查询数据库来搜索它们：
>
> ```bash
$ psql -d <dbname> -c "SELECT iso_code FROM res_lang ORDER BY iso_code"
```
>
> > **另见**
> > [GNU libc语言环境名称](https://www.gnu.org/software/libc/manual/html_node/Locale-Names.html)
>
> > **示例**
> > ```bash
$ odoo-bin i18n loadlang -l en         # English (U.S.)
$ odoo-bin i18n loadlang -l es es_AR   # Spanish (Spain, Argentina)
$ odoo-bin i18n loadlang -l sr@latin   # Serbian (Latin)
```

<a id="i18n-import-import-i18n-files"></a>

### `i18n import`-导入i18n文件

此命令导入提供的`.po`或`.csv`格式的翻译文件。默认情况下，仅添加新条目，但您可以选择覆盖现有术语。所有文件必须引用指定的语言。

```bash
$ odoo-bin i18n import <files> --overwrite --language <language_code>
```

`files`

.po

.csv

`-l,--language`

（必需）文件中翻译的语言代码。

`-w,--overwrite`

导入时覆盖现有翻译。

<a id="i18n-export-export-i18n-files"></a>

### `i18n export`-导出i18n文件

此命令将Odoo数据库中模块的现有翻译术语导出为多种格式：`.po`、`.pot`、`.tgz`、`.csv`。对于`.po`和`.pot`文件，它们将在其所属模块的`i18n/`文件夹下创建。如果指定输出参数，则只能选择一种语言，并且所有输出都将引用该语言。`.tgz`输出格式使所有输出归档在单个文件中。

```bash
$ odoo-bin i18n export <modules> --languages <language_codes>
```

`modules`

您要从中导出国际化文件的模块列表。

`-l,--languages <languages>`

您要导出的语言代码列表，`pot`表示模板（默认）。

`-o,--output`

.po

.pot

.tgz

.csv

-

.po

启用此选项时，仅允许一种语言。

<a id="i18n-loadlang-load-language"></a>

### `i18n loadlang`-加载语言

此命令将可用语言之一加载到Odoo数据库中并激活它。

```bash
$ odoo-bin i18n loadlang <languages>
```

`languages`

要安装的语言的语言代码。

## `module`-管理模块

此命令具有子命令，使您能够在Odoo实例上安装、卸载和升级模块。还有一个命令可将演示数据强制安装到数据库中。

对于所有子命令，可使用以下选项：

- [`--addons-path`](#cmdoption-odoo-bin-addons-path)
- [`--config`](#cmdoption-odoo-bin-c)
- [`--database`](#cmdoption-odoo-bin-d)

<a id="module-install-install-modules"></a>

### `module install`-安装模块

此命令立即安装所有选定的模块。

在安装模块之前，需要在PostgreSQL实例上创建并初始化Odoo数据库，例如使用[db init-初始化数据库](#reference-cmdline-db-init)命令。

```bash
$ odoo-bin module install <modules>
```

`modules`

您要安装的模块列表。

<a id="module-uninstall-uninstall-modules"></a>

### `module uninstall`-卸载模块

此命令立即卸载所有选定的模块。

```bash
$ odoo-bin module uninstall <modules>
```

`modules`

您要卸载的模块列表。

<a id="module-upgrade-upgrade-modules"></a>

### `module upgrade`-升级模块

此命令立即升级所有选定的模块。

```bash
$ odoo-bin module upgrade <modules>
```

`modules`

您要升级的模块列表。对所有已安装的模块使用`base`或`all`。

`--outdated`

仅更新磁盘上有更新版本的模块。如果`all`用作`modules`参数，则这适用于所有已安装的模块。

<a id="module-forcedemo-force-demo-data-install"></a>

### `module forcedemo`-强制安装演示数据

此命令强制安装[演示数据](../tutorials/define_module_data.md#tutorials-define-module-data-demo-data)

> **警告**
> 安装后，无法撤消，因此您可能希望先使用[db dump](#reference-cmdline-db-dump)命令保存数据库备份

此命令没有其他选项。

<a id="neutralize-neutralize-a-database"></a>

## `neutralize`-脱敏数据库

Odoo命令行还允许脱敏数据库。必须使用数据库选项运行该命令。

```bash
$ odoo-bin --addons-path <PATH,...> neutralize -d <database>
```

`-d <database>, --database <database>`

指定您要脱敏的数据库名称。

`--stdout`

输出脱敏SQL，而不是应用它

> **另见**
> [中和数据库](https://www.odoo.com/documentation/19.0/administration/neutralized_database.html)

<a id="scaffold-scaffold-a-module"></a>

## `scaffold` - 搭建模块骨架

脚手架搭建是骨架结构的自动化创建，用于简化引导（在Odoo中指新模块的引导）。虽然并非必需，但它避免了设置基本结构的繁琐以及查找所有初始需求的工作。

脚手架搭建可通过**odoo-bin scaffold**子命令使用。

```bash
$ odoo-bin scaffold my_module /addons/
```

`name (required)`

要创建的模块的名称，可能会以多种方式处理以生成程序化名称（例如模块目录名称、模型名称，……）

`destination (default=current directory)`

用于创建新模块的目录，默认为当前目录

`-t <template>`

一个模板目录，文件会经过[jinja2](https://jinja.palletsprojects.com/)处理，然后复制到`destination`目录

这将在目录*/addons/*中创建模块*my_module*。

<a id="populate-populate-a-database"></a>

## `populate` - 填充数据库

Odoo Populate允许在给定数据库中复制现有数据。这可用于在需要大表时进行测试和基准测试。复制过程会为某些字段引入差异，以遵守`UNIQUE`约束等。它还会遵循x2Many关系。

```bash
$ odoo-bin populate -d  my_database --models res.partner,account.move --factors 1000
```

`-d <database>`

要填充的数据库的名称

`--models <models>`

要填充的模型列表。出现两次的模型将仅填充一次。

`--factors <factors>`

填充系数的列表。如果某个模型缺少系数，将使用列表中的最后一个系数。

`--sep <separator>`

用于生成记录名称的分隔符

## `cloc` - 统计代码行数

Odoo Cloc是一种用于统计以Python、Javascript、CSS、SCSS或XML编写的相关代码行数的工具。这可用作额外模块维护定价的粗略指标。

```bash
$ odoo-bin cloc -c config.conf -d my_database
```

`-d <database>, --database <database>`

`--addons-path`

`--path`

```bash
$ odoo-bin cloc --addons-path=addons -d my_database
```

> **另见**
> - [使用--database选项](#reference-cmdline-cloc-database-option)

`-p <path>, --path <path>`

`--database`

```bash
$ odoo-bin cloc -p addons/account
```

可以通过重复该选项来提供多个路径。

```bash
$ odoo-bin cloc -p addons/account -p addons/sale
```

> **另见**
> - [使用--path选项](#reference-cmdline-cloc-path-option)

`--addons-path <directories>`

`--database`

`-c <directories>`

指定要使用的配置文件，以替代[`--addons-path`](#cmdoption-odoo-bin-cloc-addons-path)选项。

`-v, --verbose`

显示每个文件所统计行数的详细信息。

<a id="processed-files"></a>

### 已处理的文件

#### 使用[`--database`](#cmdoption-odoo-bin-cloc-d)选项

Odoo Cloc统计给定数据库中已安装的额外模块的每个文件中的行数。此外，它还统计直接在数据库中创建或导入的服务器动作和自定义计算字段的Python行数。最后，它统计导入的模块中的Javascript、CSS和SCSS文件以及QWeb视图的代码行数。

默认情况下，某些文件会被排除在统计之外：

- 清单文件（`__manifest__.py`或`__openerp__.py`）
- 文件夹`static/lib`的内容
- 文件夹`tests`和`static/tests`中定义的测试
- 文件夹`migrations`和`upgrades`中定义的迁移脚本
- 清单文件的`demo`或`demo_xml`部分中声明的XML文件

对于特殊情况，可以按模块定义应被Odoo Cloc忽略的文件列表。这通过清单文件的`cloc_exclude`条目指定：

```python
"cloc_exclude": [
    "lib/common.py", # exclude a single file
    "data/*.xml",    # exclude all XML files in a specific folder
    "example/**/*",  # exclude all files in a folder hierarchy recursively
    "**/*.scss",     # exclude all scss file from the module
]
```

**/*

glob

#### 使用[`--path`](#cmdoption-odoo-bin-cloc-p)选项

如果给定文件夹中存在清单文件，此方法的工作方式与使用[–database选项](#reference-cmdline-cloc-database-option)时相同。否则，它会统计所有文件。

<a id="identifying-extra-modules"></a>

### 识别额外模块

为了区分标准模块和额外模块，Odoo Cloc使用以下启发式方法：与`base`、`web`或`web_enterprise`标准模块位于同一父目录（跟踪符号链接后的真实文件系统路径）中的模块被视为标准模块。其他模块被视为额外模块。

<a id="error-handling"></a>

### 错误处理

Odoo Cloc无法统计某些文件。这些文件会在输出末尾报告。

#### 超出最大文件大小

Odoo Cloc会拒绝任何大于25MB的文件。通常，源文件小于1MB。如果文件被拒绝，可能是：

- 一个包含大量数据的生成的XML文件。它应在清单文件中排除。
- 一个应放置在`static/lib`文件夹中的JavaScript库。

#### 语法错误

Odoo Cloc无法统计存在语法问题的Python文件的代码行数。如果额外模块包含此类文件，应修复这些文件以允许加载该模块。如果尽管存在这些文件模块仍能正常工作，则这些文件可能未被加载，因此应从模块中删除，或至少通过`cloc_exclude`在清单文件中排除。

<a id="obfuscate-obfuscate-database"></a>

## `obfuscate` - 混淆数据库

此命令提供了一种快速简便的方法来混淆Odoo实例中的某些数据，主要用于教学目的，或为支持团队制作快速视频以帮助技术人员避免泄露敏感信息。

> **警告**
> 此命令必须谨慎使用，因为它**不**被视为在传输给第三方之前完全匿名化数据的安全方法。图像、PDF附件、金额以及许多其他信息可能不会被混淆，从而导致敏感信息泄露。在共享数据之前需要进行彻底检查，以确保不会暴露敏感信息。

混淆是对称的，因此可以使用相同的密码来解混淆内容。

[server](#reference-cmdline-server)命令的所有可用配置在此处也可用。

```bash
$ odoo-bin obfuscate --pwd=<password>
```

`--pwd <password>`

（必需）将用于对称混淆内容的密码。

`--unobfuscate`

如果您希望解混淆而不是混淆。

`--fields <fields>`

要混淆／解混淆的`table.column`条目的逗号分隔列表。

`--file <file>`

包含要混淆／解混淆的`table.column`条目列表的文件。

`--exclude`

不混淆／解混淆的`table.column`条目的逗号分隔列表。

`--allfields`

仅在选择[`--unobfuscate`](#cmdoption-odoo-bin-obfuscate-unobfuscate)时使用。

尝试解混淆所有字段。它比手动指定字段慢。

`--vacuum`

仅在选择[`--unobfuscate`](#cmdoption-odoo-bin-obfuscate-unobfuscate)时使用。

解混淆后，完全清空已混淆的表并回收未使用的磁盘空间。

`--pertablecommit`

混淆后，按表提交一次。

它避免了可能超时或在出错后回滚的大事务。

`-y,--yes`

不要要求手动确认。

仅在您确定未经检查就将数据库共享给第三方不会泄露敏感信息时使用。

<a id="deploy-deploy-module-remotely"></a>

## `deploy` - 远程部署模块

此命令将模块上传到远程Odoo服务器并安装它。它比手动连接到远程服务器更简单，并且不需要对托管Odoo实例的计算机的完全访问权限，只需要Odoo管理凭据。

```bash
$ odoo-bin deploy <path> <url> --db <dbname> --login <login> --password <password>
```

> **注意**
> 前提条件：
>
> - 服务器必须已安装模块`base_import_module`。
> - 使用`--login`选项选择的用户必须具有管理权限。

`path`

要部署的模块的路径

`url`

（可选）必须部署模块的服务器的网址（默认为`http://localhost:8069`）

`db <dbname>`

数据库名称（如果服务器不使用`--db-filter`选项）

`--login <username>`

具有管理权限的用户的名称（默认为`admin`）

`--password <password>`

具有管理权限的用户的密码（默认为`admin`）

`--verify-ssl`

验证服务器的SSL证书，以确保目标实例合法。

`--force`

如果模块已安装，则重新初始化该模块。它将更新`noupdate="1"`记录。

## `upgrade_code` - 重写源代码

此命令使用`odoo/upgrade_code`文件夹中的脚本重写整个源代码。它用于在处理大型代码迁移和向前移植时承担繁重工作。

> **注意**
> 所有脚本都在尽力迁移源代码，但它们并非银弹。

它接受[`--addons-path`](#cmdoption-odoo-bin-addons-path)选项。

```bash
$ odoo-bin upgrade_code --from 18.0 --to 19.0 --dry-run
```

`--script <path>`

运行单个脚本

`--from <version>`

运行从此版本（含）开始的所有脚本

`--to <version>`

与[`--from`](#cmdoption-odoo-bin-upgrade_code-from)结合使用。运行截至此版本（含）的所有脚本。默认为`odoo.release.version`。

`--glob <glob>`

筛选要重写的文件，默认为所有文件（`**/*`）

`--dry-run`

列出将被重写的文件，但不应用更改

<a id="code-upgrade-scripts"></a>

### 代码升级脚本

脚本必须命名为`{version}-{name}.py`，并且必须公开一个接受单个`file_manager`参数且无返回值的`upgrade`函数。

`file_manager`参数是`files`的序列，具有3个属性和一些辅助方法：

- `path`：文件在文件系统上的`pathlib.Path`。
- `addon`：文件所属的附加模块。
- `content`：文件的可重写内容（惰性）。
- `print_progress(current, total)`：输出当前进度。

> **示例**
> ```python
def upgrade(file_manager):
    files = (file for file in file_manager if file.path.suffix == '.py')
    for fileno, file in enumerate(files, start=1):
        file.content = file.content.replace(..., ...)
        file_manager.print_progress(fileno, len(files))
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/cli.html
