---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/setup_guide.html
source_hash: sha256:101022a2e4cfb7c22d4a0bf5e273248d55ad04ebc164ef394d534e7b8300df0d
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 安装指南

根据预期用例的不同，有多种安装Odoo的方式。对于Odoo社区的开发者和Odoo员工来说，首选方式是执行源码安装（从源代码运行Odoo）。

> **重要**
> 请按照贡献指南中的[环境设置](https://www.odoo.com/documentation/19.0/contributing/development.html#contributing-development-setup)一节准备您的环境，以便将本地更改推送到Odoo仓库。

<a id="adapt-the-environment-for-the-tutorials"></a>

## 为教程调整环境

到目前为止，您应该已经将源代码下载到两个本地仓库中，一个用于`odoo/odoo`，另一个用于`odoo/enterprise`。这些仓库已设置为将更改推送到GitHub上预定义的复刻。当您开始为代码库做贡献时，这将证明很方便，但在学习教程的范围内，我们希望避免用培训材料污染它们。那么，让我们将您的更改推送到第三个仓库：`odoo/tutorials`。与前两个仓库一样，它将成为引用包含Odoo模块的所有目录的`addons-path`的一部分。

> **注意**
> 根据您正在学习的教程，您可能不需要安装此仓库包含的所有模块。

1. 按照与`odoo/odoo`和`odoo/enterprise`仓库相同的流程，使用以下命令在您的机器上克隆`odoo/tutorials`仓库：
```bash
$ git clone git@github.com:odoo/tutorials.git
```
2. 配置您的复刻和Git，以将更改推送到您的复刻，而不是推送到主代码库。如果您在Odoo工作，请配置Git以将更改推送到在**odoo-dev**账号上创建的共享复刻。
   1. 访问[github.com/odoo/tutorials](https://github.com/odoo/tutorials)并点击Fork按钮，在您的账号上创建该仓库的复刻。
   2. 在下面的命令中，将`<your_github_account>`替换为您在其上创建复刻的GitHub账号的名称。
```bash
$ cd /TutorialsPath
$ git remote add dev git@github.com:<your_github_account>/tutorials.git
```
```bash
$ cd /tutorials
$ git remote add dev git@github.com:odoo-dev/tutorials.git
$ git remote set-url --push origin you_should_not_push_on_this_repository
```

就是这样！您的环境现在已准备好从源代码运行Odoo，并且您已成功创建了一个用作附加模块目录的仓库。这将允许您将工作推送到GitHub。

> **重要**
> **仅限Odoo员工：**
>
> 1. 请务必仔细阅读[首次贡献](https://www.odoo.com/documentation/19.0/contributing/development.html#contributing-development-first-contribution)。特别是，您的分支名称必须遵循我们的约定。
> 2. 一旦您将第一个更改推送到**odoo-dev**上的共享复刻，请创建一个PR。请在PR标题中注明您的四字母缩写（例如，“abcd - Technical Training”）。
>    这将使您能够分享您即将开展的工作并收到教练的反馈。为确保持续的反馈循环，我们建议您在完成教程的每一章后立即推送新的提交。请注意，您推送到**odoo-dev**的提交会自动更新PR，您无需打开多个PR。
> 3. 在Odoo，我们在CI测试中广泛使用[Runbot](https://runbot.odoo.com)。当您将更改推送到**odoo-dev**时，Runbot会创建新的构建并测试您的代码。登录后，您将能够在[教程项目](https://runbot.odoo.com/runbot/tutorials-12)中看到您的分支。

> **注意**
> 仓库在您文件系统上的具体位置并不重要。但是，为简单起见，我们将假设您已将所有仓库克隆在同一目录下。如果不是这种情况，请确保相应地调整以下命令，提供从`odoo/odoo`仓库到`odoo/tutorials`仓库的适当相对路径。

## 运行服务器

<a id="launch-with-odoo-bin"></a>

### 使用`odoo-bin`启动

设置好所有依赖后，可以通过运行服务器的命令行界面`odoo-bin`来启动Odoo。

```bash
$ cd $HOME/src/odoo/
$ ./odoo-bin --addons-path="addons/,../enterprise/,../tutorials" -d rd-demo
```

您可以使用多种[命令行参数](../reference/cli.md#reference-cmdline-server)来运行服务器。在本培训中，您只需要其中一部分。

`-d <database>`

将要使用的数据库。

`--addons-path <directories>`

存储模块的目录的逗号分隔列表。将扫描这些目录以查找模块。

`--limit-time-cpu <limit>`

防止工作进程为每个请求使用超过<limit>秒的CPU时间。

`--limit-time-real <limit>`

防止工作进程处理请求的时间超过<limit>秒。

- [`--limit-time-cpu`](#cmdoption-limit-time-cpu)和[`--limit-time-real`](#cmdoption-limit-time-real)参数可用于防止在调试源代码时工作进程被终止。
- AttributeError：
  module
  '<MODULE_NAME>'
  has
  no
  attribute
  '<$ATTRIBUTE'>
```bash
$ cd $HOME/.local/lib/python3.8/site-packages/
$ find -name '*.pyc' -type f -delete
```
- 其他常用参数包括：
  - [`-i`](../reference/cli.md#cmdoption-odoo-bin-i)：在运行服务器之前安装一些模块（逗号分隔列表）。这相当于在用户界面中进入应用，并从那里安装模块。
  - [`-u`](../reference/cli.md#cmdoption-odoo-bin-u)：在运行服务器之前更新一些模块（逗号分隔列表）。这相当于在用户界面中进入应用，选择一个模块，并从那里升级它。

<a id="log-in-to-odoo"></a>

### 登录Odoo

在浏览器上打开[http://localhost:8069/](http://localhost:8069/)。我们建议使用[Chrome](https://www.google.com/intl/en/chrome/)、[Firefox](https://www.mozilla.org/firefox/new/)或任何其他带有开发工具的浏览器。

要以管理员用户身份登录，请使用以下凭据：

- 电子邮件：`admin`
- 密码：`admin`

<a id="enable-the-developer-mode"></a>

## 启用开发者模式

开发者或调试模式对培训很有用，因为它可以访问额外的（高级）工具。现在[启用开发者模式](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html#developer-mode)。选择您喜欢的方法；它们都是等效的。

## 额外工具

<a id="useful-git-commands"></a>

### 有用的Git命令

以下是一些对您的日常工作有用的Git命令。

-
```bash
$ cd $HOME/src/odoo
$ git switch 19.0

$ cd $HOME/src/enterprise
$ git switch 19.0
```
- 获取并变基：
```bash
$ cd $HOME/src/odoo
$ git fetch --all --prune
$ git rebase --autostash odoo/19.0

$ cd $HOME/src/enterprise
$ git fetch --all --prune
$ git rebase --autostash enterprise/19.0
```

<a id="code-editor"></a>

### 代码编辑器

如果您在Odoo工作，您的许多同事正在使用[VSCode](https://code.visualstudio.com)、[VSCodium](https://vscodium.com)（开源等效版本）、[PyCharm](https://www.jetbrains.com/pycharm/download/#section=linux)或[Sublime Text](https://www.sublimetext.com)。但是，您可以自由选择您喜欢的编辑器。

正确配置您的代码检查工具非常重要。使用代码检查工具可以通过显示语法和语义警告或错误来帮助您。Odoo源代码试图遵守Python和JavaScript的标准，但其中一些可以忽略。

对于Python，我们使用PEP8，并忽略以下选项：

- `E501`：行太长
- `E301`：应为1个空行，实际为0个
- `E302`：应为2个空行，实际为1个

对于JavaScript，我们使用ESLint，您可以在此处找到[配置文件示例](https://github.com/odoo/odoo/wiki/Javascript-coding-guidelines#use-a-linter)。

<a id="administrator-tools-for-postgresql"></a>

### PostgreSQL管理工具

您可以如前所示使用命令行，或使用诸如[pgAdmin](https://www.pgadmin.org/download/pgadmin-4-apt/)或[DBeaver](https://dbeaver.io/)之类的GUI应用来管理您的PostgreSQL数据库。

要将GUI应用连接到您的数据库，我们建议您使用Unix套接字进行连接。

- 主机名／地址：`/var/run/postgresql`
- 端口：`5432`
- 用户名：`$USER`

<a id="python-debugging"></a>

### Python调试

在面对错误或试图理解代码如何工作时，简单地打印内容可能会很有帮助，但一个合适的调试器可以节省大量时间。

您可以使用经典的Python库调试器（[pdb](https://docs.python.org/3/library/pdb.html)、[pudb](https://pypi.org/project/pudb/)或[ipdb](https://pypi.org/project/ipdb/)），也可以使用编辑器的调试器。

在以下示例中，我们使用ipdb，但使用其他库的过程类似。

1. 安装该库：
```bash
pip install ipdb
```
2. 设置触发器（断点）：
```python
import ipdb; ipdb.set_trace()
```
   > **示例**
```python
def copy(self, default=None):
    import ipdb; ipdb.set_trace()
    self.ensure_one()
    chosen_name = default.get('name') if default else ''
    new_name = chosen_name or _('%s (copy)') % self.name
    default = dict(default or {}, name=new_name)
    return super(Partner, self).copy(default)
```

以下是命令列表：

`h(elp) [command]`

如果未提供参数，则打印可用命令列表。如果以命令作为参数，则打印有关该命令的帮助。

`pp expression`

使用`pprint`模块整齐打印`expression`的值。

`w(here)`

打印堆栈跟踪，最近的帧在底部。

`d(own)`

将当前帧在堆栈跟踪中向下移动一级（到更新的帧）。

`u(p)`

将当前帧在堆栈跟踪中向上移动一级（到更旧的帧）。

`n(ext)`

继续执行，直到到达当前函数中的下一行或函数返回。

`c(ontinue)`

继续执行，仅在遇到断点时停止。

`s(tep)`

执行当前行。在第一个可能的时机停止（在被调用的函数中或在当前函数的下一行）。

`q(uit)`

退出调试器。正在执行的程序被中止。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/setup_guide.html
