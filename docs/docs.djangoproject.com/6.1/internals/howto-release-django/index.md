---
source_url: https://docs.djangoproject.com/en/6.1/internals/howto-release-django/
source_hash: sha256:04684e23f3bbf97d0a833e36511eed966fd4c370dc3afa75c7b67c697faa729c
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 如何发布 Django

本文说明如何发布 Django。

**如果你做了修改，请让这些说明保持最新！** 这里的关键在于描述性而非规定性，因此你可以随意精简或做出其他改动，但**请相应地更新本文档！**

## 概览

你可能需要发布的版本有三种：

- 安全版本：披露并修复某个漏洞。这通常涉及两个或三个同时进行的版本——例如 3.2.x、4.0.x，并根据时间安排，可能还有 4.1.x。
- 常规版本发布：要么是最终版本（例如 4.1），要么是缺陷修复更新（例如 4.1.1）。
- 预发布版本：例如 4.2 alpha、beta 或 rc。

这些步骤的简短版本是：

1. 如果这是安全版本，请在实际发布前一周预先通知安全分发列表。
2. 校对发行说明，查找组织结构和写作上的错误。起草博客文章和邮件公告。
3. 更新版本号并创建发布产物。
4. 在 `djangoproject.com` 的管理后台创建新的 `Release`。

   1. 设置合适的日期，但确保 `is_active` 标志处于禁用状态。
   2. 上传发布产物（tarball、wheel 和校验和）。
5. 验证包的签名，检查它们能否安装，并确保基本功能正常。
6. 把新版本上传到 PyPI。
7. 在 `djangoproject.com` 的管理后台为每个发行版启用 `is_active` 标志。
8. 发布博客文章并发出邮件公告。
9. 发布后在稳定分支中更新版本号。
10. 在 `main` 中为下一个补丁版本添加存根发行说明，并将其回移到稳定分支。

细节很多，所以请继续往下阅读。

> **使用检查清单应用**
>
> 要生成一份检查清单，把下面描述的任务按你所发布的具体版本归集起来，请使用[项目管理后台](https://www.djangoproject.com/admin/checklists/)中的检查清单应用。它会生成大量你需要的模板文字，用于公告、CVE 发布以及提交信息的哈希值。通过使用此应用来准备安全问题的元数据，你的发布同伴可以检查你的条目，并在将来再次查阅它们。参见[示例检查清单](https://www.djangoproject.com/checklists/release/5.2.4/)。

## 前提条件

开始之前你需要一些东西。如果这是你第一次发布，你需要与另一位发布者协调，把所有这些都安排妥当，并写信给运维邮件列表申请所需的访问权限。

- 一个安装了以下工具的 Unix 环境（按字母顺序排列）：

  - bash（4.0+ 版）
  - git
  - GPG
  - make
  - man
  - 哈希工具（Linux 上通常是 `md5sum`、`sha1sum` 和 `sha256sum`，macOS 上是 `md5` 和 `shasum`）
  - python
- 一对 GPG 密钥。安全地保存私钥部分，并用口令保护它。公钥部分需要上传到你的 GitHub 账户。

  > **不止一个 GPG 密钥**
  >
  > 如果你想使用的密钥不是你的默认签名密钥，你需要为下面显示的每条 GPG 签名命令添加 `-u you@example.com`，其中 `you@example.com` 是与你想使用的密钥关联的电子邮件地址。
- 一个干净的 Python 虚拟环境（Python 3.10+、pip 26.1+）用来构建发布产物。
- 对 [Django 在 PyPI 上的项目](https://pypi.org/project/Django/)的访问权限，以便上传二进制文件，最好还带有在必要时[撤回发行版](https://pypi.org/help/#yanked)的额外权限。确保你的 PyPI 账户只使用基于 WebAuthn 的认证因素，而不要使用 TOTP（一次性验证码）。按照[官方文档](https://pypi.org/help/#apitoken)创建 API 令牌，并像这样设置你的 `$HOME/.pypirc` 文件：

  **~/.pypirc**

  ```ini
  [distutils]
    index-servers =
      pypi
      django

  [pypi]
    username = __token__
    password = # User-scoped or project-scoped token, to set as the default.

  [django]
    repository = https://upload.pypi.org/legacy/
    username = __token__
    password = # A project token.
  ```
- 对 [Django 在 Transifex 上的项目](https://app.transifex.com/django/django/)的访问权限，并具有 Manager 角色。在[用户设置部分](https://app.transifex.com/user/settings/api/)生成一个 API 令牌，并像这样设置你的 `$HOME/.transifexrc` 文件：

  **~/.transifexrc**

  ```ini
  [https://www.transifex.com]
    rest_hostname = https://rest.api.transifex.com
    token = # API token
  ```
- 以“站点维护者”身份访问 `djangoproject.com` 上的 Django 管理后台。
- 在 [Django 论坛 - 公告类别](https://forum.djangoproject.com/c/announcements/7)发表帖子的权限，以及向 [django-announce](https://groups.google.com/g/django-announce/) 邮件列表发送邮件的权限。
- 对 GitHub 上 `django-security` 仓库的访问权限。除其他事项外，这提供了对预通知分发列表的访问权限（准备安全版本任务所需）。
- 对 [Read the Docs](https://readthedocs.org/projects/django/) 上 Django 项目的访问权限。

## 发布前任务

甚至在开始发布流程之前，就需要处理一些事项。这些工作大约在发布前一周开始；其中大部分可以在实际发布之前的任何时候完成。

### 安全版本前 10 天（或更早）

1. 按如下方式为每个安全问题预留一个 [CVE ID](https://www.cve.org/About/Overview/)。（或者，如果你没有 CNA 凭据，请发邮件到 `cna@djangoproject.com` 提出请求。）

   - 启用安装了 [cvelib](https://pypi.org/project/cvelib/) 的虚拟环境。
   - 导出用户信息：

     ```bash
     $ export CVE_USER=<user-email>@djangoproject.com CVE_ORG=DSF
     ```
   - 预留：

     ```bash
     $ cve --interactive reserve <quantity>
     ```
2. 使用 `git format-patch` 生成相关的（私有）补丁，`main` 分支一个，每个被打补丁的稳定分支各一个。

### 安全版本前一周

1. 在安全版本**整一周**之前发出预通知。该邮件的模板和收件人列表位于私有的 `django-security` GitHub wiki 中。密送预通知收件人，并确保包含相关的 CVE ID。附上所有相关补丁（针对 `main` 和各稳定分支），并用你发布时将使用的密钥对邮件正文签名，使用的命令类似：

   ```bash
   $ gpg --clearsign --digest-algo SHA256 prenotification-email.txt
   ```
2. 用类似下面这样的通用消息，[通知 django-announce](../security/index.md#security-disclosure) 即将到来的安全版本：

   ```text
   Notice of upcoming Django security releases (3.2.24, 4.2.10 and 5.0.2)

   Django versions 5.0.2, 4.2.10, and 3.2.24 will be released on Tuesday,
   February 6th, 2024 around 1500 UTC. They will fix one security defect
   with severity "moderate".

   For details of severity levels, see:
   https://docs.djangoproject.com/en/dev/internals/security/#how-django-discloses-security-issues
   ```
3. 准备问题元数据：* 严重程度 * 简短描述 * 报告者 * 修复者 * 报告时间 * 确认时间（通常是预留 CVE 的日期） * CWE 问题类型 * CAPEC 影响类型 * CVSS（4.0）评分与向量

### 任何发布前几天

1. 随着发布临近，关注 Trac，确保即将发布的版本没有遗留的发布阻碍项。在特殊情况下，例如为了赶上预先确定的安全版本日期，即使仍有未解决的发布阻碍项也可以继续发布。发布者被信任可以决定在有未解决发布阻碍项的情况下发布，或者在必要时推迟非安全版本的发布日期。
2. 与其他合并者确认，确保他们没有为该版本留着未提交的改动。
3. 校对发行说明，包括查看在线版本以[发现任何失效链接](../contributing/writing-documentation/index.md#documentation-link-check)或 reST 错误，并确保发行说明包含正确的日期。
4. 再次确认发行说明提到了任何被标记为弃用的 API 的弃用时间表，并且提到了 Python 版本支持方面的任何变化。
5. 再次确认发行说明索引中有指向新版本发行说明的链接；这在 `docs/releases/index.txt` 中。
6. 如果这是[功能版本](../release-process/index.md#term-Feature-release)，请确保 Transifex 的译文已经整合。

   除了配置好 Transifex 账户之外，还要确保 [tx CLI](https://developers.transifex.com/docs/cli) 在你的 `PATH` 中可用。然后你可以运行下面这条命令来获取给定日期之后的所有译文：

   ```bash
   $ python scripts/manage_translations.py fetch -v 1 --since=<some date>
   ```

   要确定 `--since` 的合适取值，请查看最近一次措辞类似 `Updated translations from Transifex` 的提交的日期，并使用早几天的日期。

   该命令需要一些时间才能运行完。完成后，请仔细检查输出中是否有潜在的错误和/或警告。如果存在，你需要逐例调试并解决它们。

   刚获取的译文需要一些手工调整。首先，`PO-Revision-Date` 的值必须手工调整为晚于 `POT-Creation-Date`。你可以使用类似下面的命令来批量更新所有 `.po` 文件（把 diff 与相关稳定分支做比较）：

   ```bash
   $ git diff --name-only stable/5.0.x | grep "\.po"  | xargs sed -ri "s/PO-Revision-Date: [0-9\-]+ /PO-Revision-Date: $(date -I) /g"
   ```

   最后，提交更改/新增的文件（`.po` 和 `.mo` 两者），并创建一个针对相应版本的稳定分支的新 PR（示例：[为 4.2 更新译文的 PR](https://github.com/django/django/pull/16715)）。

   合并之后，把这些改动向前移植到 `main`（[示例提交](https://github.com/django/django/commit/cb27e5b9c0703fb0edd70b2138e3e53a78c9551d)）。
7. [更新 django-admin 手册页](../contributing/writing-documentation/index.md#django-admin-manpage)：

   ```bash
   $ cd docs
   $ make man
   $ man _build/man/django-admin.1  # do a quick sanity check
   $ cp _build/man/django-admin.1 man/django-admin.1
   ```

   然后提交更改后的手册页。
8. 如果这是某个新系列的“点零”版本，请在 [django-docs-translations](https://github.com/django/django-docs-translations) 仓库中从当前的稳定分支创建一个新分支。例如，在发布 Django 4.2 时：

   ```bash
   $ git checkout -b stable/4.2.x origin/stable/4.1.x
   $ git push origin stable/4.2.x:stable/4.2.x
   ```
9. 为这次发布撰写公告博客文章。你可以随时在管理后台录入它并标记为未激活。这里有一些示例：[示例安全版本公告](https://www.djangoproject.com/weblog/2013/feb/19/security/)、[示例常规版本公告](https://www.djangoproject.com/weblog/2012/mar/23/14/)、[示例预发布公告](https://www.djangoproject.com/weblog/2012/nov/27/15-beta-1/)。

#### 功能冻结前几天

为准备 alpha 版本，必须在 djangoproject 服务器上创建目录 `/home/www/www/media/releases/A.B`。

在功能冻结之前，必须创建一个针对 `main` 的分支，为下一个功能版本做准备。该分支应在冻结前几天经过审查和批准，以便在稳定分支切割出来之后合并。该分支中应处理以下事项：

1. 更新 `django/__init__.py` 中的 `VERSION` 元组，递增到下一个预期版本（[示例提交](https://github.com/django/django/commit/96700c7b378c592f0b1732302c22af2fd2c87fc6)）。
2. 为下一个功能版本创建一个存根发行说明。使用上一个功能版本的存根，或复制当前版本的内容并删除其中大部分内容，只留下标题（[示例提交](https://github.com/django/django/commit/9b5ad4056ccf9ff7ea548f72d28eb66c1b4f84cc)）。
3. 从文档中移除两个版本之前的 `.. versionadded::` 和 `.. versionchanged::` 标注，以及任何其他残留的更早标注。例如，在 Django 5.1 中，将移除 4.2 的标注（[示例提交](https://github.com/django/django/commit/9edb7833b89e811eefd94974fb987f4605b0c0d7)）。
4. 移除已达到弃用周期终点的功能，包括其文档和 `.. deprecated::` 标注。为清晰起见，每次移除都应在单独的提交中完成。在提交信息中，尽可能添加一个链接到弃用开始时的原始工单的 `Refs #XXXXX --` 前缀。请确保这一点在发行说明的已移除功能章节中被记录下来（[示例提交](https://github.com/django/django/commit/f2d9c76aa7096ef3eed675b9eb824858f9dd81e5)）。
5. 推进弃用警告（[示例提交](https://github.com/django/django/commit/0c0bda7f79a2de89a55cfcc8e60467d6588f406f)）。
6. 把 `django.contrib.auth.hashers.PBKDF2PasswordHasher` 中默认的 PBKDF2 迭代次数提高约 20%（取一个整数）。运行测试，并用新的取值更新 3 个失败的哈希器测试。请确保这一点在发行说明中被记录下来（[示例提交](https://github.com/django/django/commit/7288866da4dddf3705148c703421858ec19cdb78)）。

以往功能版本引导分支的具体示例：[5.2 引导](https://github.com/django/django/pull/18127)、[5.1 引导](https://github.com/django/django/pull/17246)、[5.0 引导](https://github.com/django/django/pull/16432)。

## 功能冻结任务

1. 从发行说明中移除空的章节（[示例提交](https://github.com/django/django/commit/9e6e58bad237a80ddd5e3ab8b834cecdaad8455e)）。
2. 在本地构建发行说明并阅读它们。做任何必要的修改以改善行文流畅度或修正语法（[示例提交](https://github.com/django/django/commit/435bdab93889dae01e71c79598edab10627cc1f9)）。
3. 从 `main` 创建一个新的稳定分支。务必获取并更新 `upstream` 到最新。例如，在功能冻结 Django 5.2 时：

   ```bash
   $ git fetch upstream
   $ git checkout -b stable/5.2.x upstream/main
   $ git push upstream -u stable/5.2.x:stable/5.2.x
   ```

   与此同时，在稳定发布分支上更新 `docs/conf.py` 中的 `django_next_version` 变量，使其指向新的开发版本。例如，在创建 `stable/5.2.x` 时，在新的稳定分支上把 `django_next_version` 设为 `'6.0'`（[示例提交](https://github.com/django/django/commit/1eb62e5b622ef7fd6e0123d8bbf6662d893d5d08)）。
4. 在 `djangoproject.com` 的[管理后台](https://www.djangoproject.com/admin/releases/release/add/)为下一个版本创建 `Release` 条目。为每个里程碑（alpha、beta、rc 和最终版）各添加一个，不勾选 *is active* 以将其标记为未发布。按照商定的时间表设置目标日期，并在适用时设置 LTS 标志。`X.Y` 路线图页面将位于 `/download/X.Y/roadmap/`。

   例如，在创建 `stable/5.2.x` 时，为 `6.0a1`、`6.0b1`、`6.0rc1` 和 `6.0` 添加 `Release` 条目。随后可以在 [https://www.djangoproject.com/download/6.0/roadmap/](https://www.djangoproject.com/download/6.0/roadmap/) 查看 `6.0` 路线图。
5. 前往[管理后台中的添加文档发行版页面](https://www.djangoproject.com/admin/docs/documentrelease/add/)，为新创建的 `Release` 对象创建一个英语语言的 `DocumentRelease` 对象。不要将其标记为默认。
6. 把新分支添加到 [Read the Docs](https://readthedocs.org/projects/django/)。由于自动生成的版本名称（“stable-A.B.x”）与 Read the Docs 中使用的版本名称（“A.B.x”）不同，请更新该版本的 Read the Docs 配置，使其指向 slug `A.B.x` 并将其设为活跃。[查看更多细节](https://github.com/readthedocs/readthedocs.org/issues/12483)。
7. [在 PyPI 上创建 PR，提议新的 Trove 分类器](https://github.com/pypa/trove-classifiers/pulls?q=is%3Apr+django+trove+classifier)。例如 `Framework :: Django :: 5.2`。
8. 更新当前处于活跃开发的分支，并在 Trac 上的 [Django 发布流程](https://code.djangoproject.com/#Djangoreleaseprocess)中添加预发布分支。
9. 为 djangoproject.com 更新 `docs/fixtures/doc_releases.json` JSON fixture，以便没有生产数据库访问权限的人也能运行一份最新的文档站点副本（[示例 PR](https://github.com/django/djangoproject.com/pull/1446)）。这将在最终版本发布之后合并。

## 实际执行发布

好，这就是有趣的部分——我们真正把版本推出去！如果你要发布**多个版本**，请为每个版本重复这些步骤。

1. 检查 [Jenkins](https://djangoci.com) 对你即将发布的版本是否为绿色。在它为绿色之前，你大概不应该发布，并且应确保最近一次绿色构建包含了你正在发布的改动。
2. 清理本次发布的发行说明。请在 `main` 中做这些改动，并回移到各版本发行说明所在的所有分支。

   1. 对于功能版本，移除发行说明顶部的 `UNDER DEVELOPMENT` 标题，移除 `Expected` 前缀，并在必要时更新发布日期（[示例提交](https://github.com/django/django/commit/1994a2643881a9e3f9fa8d3e0794c1a9933a1831)）。
   2. 对于补丁版本，移除 `Expected` 前缀，并在必要时为所有版本更新发布日期（[示例提交](https://github.com/django/django/commit/34a503162fe222033a1cd3249bccad014fcd1d20)）。
3. 使用冷却期（cooldown）为发布工具重新生成一个全新的专用虚拟环境：

   ```bash
   $ python -m pip install build twine --uploaded-prior-to=P7D
   ```
4. 发布总是从发布分支开始，因此你应确保自己位于最新的稳定分支上。例如：

   ```bash
   $ git checkout stable/4.1.x
   $ git pull
   ```
5. 如果这是安全版本，请合并 `django-security` 中相应的补丁。必要时对这些补丁进行变基，使每一个都成为发布分支上的普通提交，而不是合并提交。为确保这一点，请用 `--ff-only` 标志合并它们；例如：

   ```bash
   $ git checkout stable/4.1.x
   $ git merge --ff-only security/4.1.x
   ```

   （这里假定 `security/4.1.x` 是 `django-security` 仓库中的一个分支，包含 4.1 系列下一个版本所需的安全补丁。）

   如果 git 拒绝以 `--ff-only` 合并，请切换到安全补丁分支并在你即将合并到的分支上对它变基（`git
   checkout security/4.1.x; git rebase stable/4.1.x`），然后切回来执行合并。请确保每个安全修复的提交信息都说明该提交是一个安全修复，并且随后会发布公告（[示例安全提交](https://github.com/django/django/commit/bf39978a53f117ca02e9a0c78b76664a41a54745)）。
6. 为本次发布更新 `django/__init__.py` 中的版本号。关于 `VERSION` 的细节，请参阅下面的[设置 VERSION 元组的说明](#notes-on-setting-the-version-tuple)（[示例提交](https://github.com/django/django/commit/2719a7f8c161233f45d34b624a9df9392c86cc1b)）。

   1. 如果这是预发布包，还要更新 `pyproject.toml` 中的“Development Status” trove 分类器以反映这一点。`rc` 预发布版本不应更改 trove 分类器（[alpha 版本的示例提交](https://github.com/django/django/commit/759921c8e9ad151932fc913ab429fef0a6112ef8)、[beta 版本的示例提交](https://github.com/django/django/commit/25fec8940b24107e21314ab6616e18ce8dec1c1c)）。
   2. 否则，请确保分类器设置为 `Development Status :: 5 - Production/Stable`。

### 构建发布产物

> **可以选择使用辅助脚本**
>
> 你可以使用 `scripts` 文件夹中的辅助脚本简化下面的一些步骤：
>
> - 发布脚本的示例运行：
>
> ```bash
> $ PGP_KEY_ID=<key-id> PGP_KEY_URL=<key-url> DEST_FOLDER=~/releases scripts/do_django_release.py
> ```
>
> - 验证发布（在产物上传之后）：
>
> ```bash
> $ VERSION=5.2.1 scripts/verify_release.sh
> ```

1. 使用 `git tag` 为该发布打标签。例如：

   ```bash
   $ git tag --sign --message="Tag 4.1.1" 4.1.1
   ```

   你可以运行 `git tag --verify <tag>` 来检查你的工作。
2. 通过运行 `git clean -dfx` 确保你的工作树绝对干净。
3. 运行 `SOURCE_DATE_EPOCH=$(git log -1 --pretty=%ct) python -m
   build` 来生成发布包。这将在 `dist/` 目录中创建发布产物（tarball 和 wheel）。
4. 生成发布包的哈希值：

   ```bash
   $ cd dist
   $ md5sum *
   $ sha1sum *
   $ sha256sum *
   ```
5. 创建一个“校验和”文件 `Django-<<VERSION>>.checksum.txt`，其中包含哈希值和发布信息。从下面这个模板开始，填入正确的版本、日期、GPG 密钥 ID（来自 `gpg --list-keys --keyid-format LONG`）、发布经理的 GitHub 用户名、发布 URL 以及校验和：

   ```text
   This file contains MD5, SHA1, and SHA256 checksums for the source-code
   tarball and wheel files of Django <<VERSION>>, released <<DATE>>.

   To use this file, you will need a working install of PGP or other
   compatible public-key encryption software. You will also need to have
   the Django release manager's public key in your keyring. This key has
   the ID ``XXXXXXXXXXXXXXXX`` and can be imported from GitHub, for example,
   if using the open-source GNU Privacy Guard implementation of PGP:

       curl https://github.com/<<RELEASE MANAGER GITHUB USERNAME>>.gpg | gpg --import -

   Once the key is imported, verify this file:

       gpg --verify <<THIS FILENAME>>

   Once you have verified this file, you can use normal MD5, SHA1, or SHA256
   checksumming applications to generate the checksums of the Django
   package and compare them to the checksums listed below.

   Release packages
   ================

   https://www.djangoproject.com/download/<<VERSION>>/tarball/
   https://www.djangoproject.com/download/<<VERSION>>/wheel/

   MD5 checksums
   =============

   <<MD5SUM>>  <<RELEASE TAR.GZ FILENAME>>
   <<MD5SUM>>  <<RELEASE WHL FILENAME>>

   SHA1 checksums
   ==============

   <<SHA1SUM>>  <<RELEASE TAR.GZ FILENAME>>
   <<SHA1SUM>>  <<RELEASE WHL FILENAME>>

   SHA256 checksums
   ================

   <<SHA256SUM>>  <<RELEASE TAR.GZ FILENAME>>
   <<SHA256SUM>>  <<RELEASE WHL FILENAME>>
   ```
6. 对校验和文件签名（`gpg --clearsign --digest-algo SHA256
   Django-<version>.checksum.txt`）。这会生成一个已签名的文档 `Django-<version>.checksum.txt.asc`，随后你可以用 `gpg
   --verify Django-<version>.checksum.txt.asc` 验证它。

## 使发布版本对公众可用

现在你准备好真正把版本推出去了。为此：

1. 在 [djangoproject.com 的管理后台](https://www.djangoproject.com/admin/releases/release/add/)中创建一个新的 `Release` 条目。如果这是安全版本，应在宣布的发布时间前 15 分钟完成，不可更早：

   **版本**

   必须与 tarball（`django-<version>.tar.gz`）中定义的版本号一致。例如：“5.2”、“4.1.1”或“4.2rc1”。

   **是否激活**

   在版本完全发布之前（最后一步）设为 False。

   **LTS**

   如果该版本属于某个 LTS 分支，则启用。

   **日期**

   把发布日期设为今天。在启用 `is_active` 之前，该版本不会被发布。

   **产物**

   上传先前创建的 tarball（`django-<version>.tar.gz`）、wheel（`django-<version>-py3-none-any.whl`）和校验和（`django-<version>.checksum.txt.asc`）文件。
2. 用 `pip` 测试发布包能否正确安装。这里有一个简单的方法（它只测试二进制文件是否可用、能否正确安装，以及迁移和开发服务器能否启动，但它能抓住一些愚蠢的错误）：[https://code.djangoproject.com/wiki/ReleaseTestNewVersion](https://code.djangoproject.com/wiki/ReleaseTestNewVersion)。
3. 在 Jenkins 上运行 [confirm-release](https://djangoci.com/job/confirm-release/) 构建以验证校验和文件（例如对 [https://media.djangoproject.com/pgp/Django-4.2rc1.checksum.txt](https://media.djangoproject.com/pgp/Django-4.2rc1.checksum.txt) 使用 `4.2rc1`）。
4. 在 PyPI 上为本次发布生成一个新令牌，并如前所示把它存入 `.pypirc`。
5. 把发布包上传到 PyPI：

   ```bash
   $ twine upload --repository django dist/*
   ```
6. 在 PyPI 上吊销你刚刚创建的令牌。
7. 在 `djangoproject.com` 的管理后台更新新建的 `Release`，并启用 `is_active` 标志。
8. 推送你的工作和新标签：

   ```bash
   $ git push
   $ git push --tags
   ```
9. 让宣布本次发布的博客文章上线。
10. 对于新版本发布（例如 4.1、4.2），通过在 `docs.djangoproject.com` 数据库中相应的 `DocumentRelease` 对象上把 `is_default` 标志翻转为 `True` 来更新文档的默认稳定版本（这会自动把所有其他对象的该标志翻转为 `False`）；你可以使用该站点的管理后台来完成这件事。

    为前一个版本有条目的每种语言创建新的 `DocumentRelease` 对象。更新 djangoproject.com 的 [robots.docs.txt](https://github.com/django/djangoproject.com/blob/main/djangoproject/static/robots.docs.txt) 文件，方法是复制从 [django-docs-translations 仓库](https://github.com/django/django-docs-translations)的当前稳定分支运行 `manage_translations.py robots_txt` 命令所得的输出。例如，在发布 Django 4.2 时：

    ```bash
    $ git checkout stable/4.2.x
    $ git pull
    $ python manage_translations.py robots_txt
    ```
11. 把发布公告发布到 [django-announce](../mailing-lists/index.md#django-announce-mailing-list) 邮件列表和 Django 论坛。其中应包含指向公告博客文章的链接。
12. 如果这是安全版本，请发布 CVE 元数据。（[检查清单应用](#checklist-generator)会为此生成 JSON。）：

    ```bash
    $ cve publish <cve-number> --cve-json-file <path-to-file>
    ```
13. 如果这是安全版本，请另行发送一封邮件到 `oss-security@lists.openwall.com`。在主题行中提供“Django”加上 CVE ID。邮件正文应包含漏洞细节，例如公告博客文章的文本。其中要包含指向公告博客文章的链接。

## 发布之后

你几乎完成了！现在剩下要做的就是：

1. 如果这不是预发布版本，请再次更新 `django/__init__.py` 中的 `VERSION` 元组，递增到下一个预期版本。例如，在发布 4.1.1 之后，把 `VERSION` 更新为 `VERSION = (4, 1, 2, 'alpha', 0)`（[示例提交](https://github.com/django/django/commit/a4d19953d46247ee1992b3427fe652e941524272)）。
2. 如果这是 alpha 版本：

   1. 在 [Trac 的版本列表](https://code.djangoproject.com/admin/ticket/versions)中添加该功能版本。
   2. 从刚切割出来的稳定分支创建一个新的安全分支。务必获取并更新 `upstream` 到最新。例如，在 5.2 alpha 发布之后：

      ```bash
      $ git fetch upstream
      $ git checkout -b security/5.2.x upstream/stable/5.2.x
      $ git push origin -u security/5.2.x:security/5.2.x
      ```
3. 如果这是最终版本：

   1. 更新 code.djangoproject.com 的 `trac.ini` 文件中的 `default_version` 配置（[示例 PR](https://github.com/django/code.djangoproject.com/pull/268)）。
   2. 更新当前的稳定分支，并在 Trac 上的 [Django 发布流程](https://code.djangoproject.com/#Djangoreleaseprocess)中移除预发布分支。
   3. 更新 djangoproject.com 的下载页面（[示例 PR](https://github.com/django/djangoproject.com/pull/1444)）。
   4. 处理那些在该最终版本发布后将达到主流支持结束和/或生命周期结束的较旧版本：

      1. 确保这些已结束生命周期（EOL）的版本在博客文章中被提及。参见[示例公告](https://www.djangoproject.com/weblog/2025/apr/02/django-52-released/)。
      2. 为已结束生命周期的稳定分支创建一个标签，并删除该稳定分支。请查看并使用 `scripts/archive_eol_stable_branches.py` 辅助脚本。
4. 如果这是安全版本，请用所处理问题的细节更新[安全问题存档](https://docs.djangoproject.com/en/6.1/releases/security/)。
5. 如果这是预发布版本，则需要更新翻译目录：

   1. 从最近发布的稳定分支创建一个新分支：

      ```bash
      $ git checkout stable/A.B.x
      $ git checkout -b update-translations-catalog-A.B.x
      ```
   2. 确保该版本专用的虚拟环境已启用，然后运行：

      ```bash
      $ cd django
      $ django-admin makemessages -l en --domain=django
      processing locale en
      $ django-admin makemessages -l en --domain=djangojs
      processing locale en
      ```
   3. 针对相应的稳定分支发起一个拉取请求，并在获批后合并。
   4. 把更新后的源译文向前移植到 `main` 分支（[示例提交](https://github.com/django/django/commit/aed303aff57ac990894b6354af001b0e8ea55f71)）。
6. 如果这是 `alpha` 预发布版本，请与 [asgiref](https://pypi.org/project/asgiref/) 的维护者协调，确定在最终版本之前何时提高最低版本要求。对于回移，请添加下一个主版本的上限（示例提交：[main](https://github.com/django/django/commit/df35cf578f99522dd1ba864d513be95d47bab7a5)、[回移](https://github.com/django/django/commit/e5d2664908164d51d2daa46e375da8b6a93def03)）。
7. 如果这是 `rc` 预发布版本，请在 [Django 论坛 - 国际化类别](https://forum.djangoproject.com/c/internals/i18n/14)征集即将发布的版本的译文。

## 设置 VERSION 元组的说明

Django 的版本报告由 `django/__init__.py` 中的 `VERSION` 元组控制。这是一个五元素元组，其元素为：

1. 主版本号。
2. 次版本号。
3. 微版本号。
4. 状态——可以是“alpha”、“beta”、“rc”或“final”之一。
5. 系列号，用于按顺序发布的 alpha/beta/RC 包（例如允许“beta 1”、“beta 2”等）。

对于最终版本，状态始终为“final”，系列号始终为 0。状态为“alpha”且系列号为 0 时将被报告为“pre-alpha”。

一些示例：

- `(4, 1, 1, "final", 0)` → “4.1.1”
- `(4, 2, 0, "alpha", 0)` → “4.2 pre-alpha”
- `(4, 2, 0, "beta", 1)` → “4.2 beta 1”
