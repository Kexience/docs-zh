---
source_url: https://docs.djangoproject.com/en/6.1/internals/contributing/sprint-quickstart/
source_hash: sha256:ff6d5519052c5f1077d68c9ff50876b2c8ca9a44080401cf85a1b592ef28fd26
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 冲刺快速入门指南

本文档说明如何为向 Django 做贡献做好准备。它的用途是在冲刺（sprint）期间使用，或者供已经熟悉向 Python 开源项目做贡献的人使用。

本指南假定你熟悉：

- Git（见[使用 Git 和 GitHub](../writing-code/working-with-git/index.md)）
- 管理多个 Python 版本
- Python 依赖管理，包括虚拟环境
- 运行测试和构建文档的概念

如果其中任何一项你不熟悉，请见[为 Django 编写你的第一个贡献](../../../intro/contributing/index.md)，那是一份更长的、逐步的教程。

## 环境设置

1. 在 GitHub 上 fork 仓库，把你的 fork 克隆到本机，并配置一个指向 Django 上游仓库的远程引用：

   **Linux/macOS**

   ```console
   $ git clone https://github.com/YourGitHubName/django.git
   $ cd django
   $ git remote add upstream https://github.com/django/django.git
   ```

   **Windows**

   ```text
   ...\> git clone https://github.com/YourGitHubName/django.git
   ...\> cd django
   ...\> git remote add upstream https://github.com/django/django.git
   ```
2. 确认你使用的是[兼容的 Python 版本](../../../faq/install/index.md#faq-python-version-support)，然后创建虚拟环境：

   ```bash
   $ # This needs to be >= 3.12
   $ python -V
   $ python -m venv ~/.virtualenvs/djangodev
   $ source ~/.virtualenvs/djangodev/bin/activate
   ```

   如果你使用的不是类 Unix 系统，请见[平台特定的说明](../../../intro/contributing/index.md#intro-contributing-install-local-copy)。
3. 安装依赖，以便运行测试和构建文档：

   **Linux/macOS**

   ```console
   $ python -m pip install -U pip
   $ python -m pip install -e . -r tests/requirements/py3.txt -r docs/requirements.txt
   ```

   **Windows**

   ```text
   ...\> py -m pip install -U pip
   ...\> py -m pip install -e . -r tests\requirements\py3.txt -r docs\requirements.txt
   ```
4. 安装 pre-commit 钩子，这样每次提交之前都会自动运行格式化和代码检查：

   **Linux/macOS**

   ```console
   $ python -m pip install pre-commit
   $ pre-commit install
   ```

   **Windows**

   ```text
   ...\> py -m pip install pre-commit
   ...\> pre-commit install
   ```

   更多细节见[Pre-commit 检查](../writing-code/coding-style/index.md#coding-style-pre-commit)。
5. 运行测试：

   **Linux/macOS**

   ```console
   $ ./tests/runtests.py
   ```

   **Windows**

   ```text
   ...\> tests\runtests.py
   ```

   更多信息见[运行单元测试](../writing-code/unit-tests/index.md#running-unit-tests)。虽然测试在 CI 中都会通过，但在每个人的本地环境中未必都能通过。例如，测试套件只保证在每个受支持 Python 版本的最新补丁版本上通过。使用较早的补丁版本时，你可能会遇到错误。

   如果你只有少量失败，可能值得调查一下它们是不是已知问题，或者使用 [django-docker-box](../writing-code/unit-tests/index.md#running-tests-docker-box) 项目来运行测试。既然这是冲刺，把精力放在手头的议题上可能比调查古怪的机器配置问题更有价值。在开始之前把失败的测试记录下来，这样你就能判断之后的失败是不是由你的改动造成的。
6. 构建文档：

   **Linux/macOS**

   ```console
   $ cd docs && make html && cd ..
   ```

   **Windows**

   ```text
   ...\> cd docs && make.bat html && cd ..
   ```

## 找一个可做的工单

找到一个可做的工单是一项有挑战性的任务。在尝试这样做之前，重要的是先读一读本节。

### 评估工单

查看工单时，最好把搜索范围限制在[过去五年内创建的已接受工单](https://code.djangoproject.com/query?stage=Accepted&status=assigned&status=new&time=5+years+ago..today&order=id&desc=1&col=id&col=summary&col=owner&col=type&col=component&col=time&col=changetime)内。较老的工单之所以老是有原因的：它们通常仍然开着，是因为它们很难、有争议，或者两者兼有。欢迎你尝试一个，但要预期这需要很高程度的毅力。

考虑使用 Trac 中的组件过滤选项，把你的搜索限制在你以前用过的领域。如果你在几个 Django 应用里用过表单，可以考虑筛选到 forms 组件。同样，如果你从未做过地理空间项目，那么避开 `django.contrib.gis` 大概是明智的。例如，这里列出了[文档组件的工单](https://code.djangoproject.com/query?component=Documentation&stage=Accepted&status=assigned&status=new&time=5+years+ago..today&order=id&desc=1&col=id&col=summary&col=owner&col=type&col=component&col=time&col=changetime)。

### 找工单的方法

有两种推荐的找工单方式：

- 看看[容易上手的任务](https://code.djangoproject.com/query?easy=1&stage=Accepted&status=assigned&status=new&time=5+years+ago..today&order=id&desc=1&col=id&col=summary&col=owner&col=type&col=component&col=time&col=changetime)。
- 使用[秃鹫方法](https://youtube.com/shorts/D6QHet5U82U?si=j5M6sy0ufpeGy_iZ)。

秃鹫方法就是寻找六个月或更久没人碰过的已接受工单的过程。理想工单关联着一个 PR，该 PR 有过包含明确修改要求的代码审查，而作者至少在六个月里既没有在 PR 上回应，也没有在工单上回应。接手之前，请在工单和 PR 上都留一条评论，让作者知道你要继续他们的工作。

你可以在这里查看[可能适合秃鹫方法的工单列表](https://code.djangoproject.com/query?stage=Accepted&changetime=5+years+ago..6+months+ago&needs_better_patch=1&status=assigned&status=new&time=5+years+ago..today&order=id&desc=1&col=id&col=summary&col=time&col=changetime&col=needs_better_patch&col=owner&col=type&col=component)。所应用的过滤条件是：

- 分诊阶段 = Accepted（已接受）
- 补丁需要改进 = Yes（是）
- 创建时间 = 介于 `5 years ago` 和 `today` 之间
- 修改时间 = 介于 `5 years ago` 和 `6 months ago` 之间

### 认领工单

当你找到一个工单后，点击页面靠下位置的“Modify Ticket”按钮，在“Action”区域选择“assign to”单选按钮，然后点击“Submit changes”，把自己设为负责人。你的用户名会默认填在文本框中。完整文档见[“认领”工单](../writing-code/submitting-patches/index.md#claiming-tickets)。

## 为工单创建一个分支

你如何创建分支取决于该工单是否已经附有工作成果。

### 从头开始

认领工单之后，为你的工作创建一个分支，把 `TicketNumber` 换成实际的 Trac 工单编号：

**Linux/macOS**

```console
$ git fetch upstream
$ git checkout -b ticket_TicketNumber upstream/main
```

**Windows**

```text
...\> git fetch upstream
...\> git checkout -b ticket_TicketNumber upstream/main
```

当你的工作准备好后，把分支推送到你的 fork 并打开一个拉取请求。完整流程见[提交贡献](../writing-code/submitting-patches/index.md)。

### 继续别人的工作

如果你要继续 GitHub 上别人拉取请求中的工作，情况可能有点棘手。你需要拉取他们的分支，然后把它推送到你 GitHub 仓库的 fork。

运行下面的命令，把 `PRNumber` 和 `TicketNumber` 换成实际的拉取请求编号和 Trac 工单编号：

**Linux/macOS**

```console
$ git fetch upstream pull/PRNumber/head:ticket_TicketNumber
$ git checkout ticket_TicketNumber
$ git push origin ticket_TicketNumber
```

**Windows**

```text
...\> git fetch upstream pull/PRNumber/head:ticket_TicketNumber
...\> git checkout ticket_TicketNumber
...\> git push origin ticket_TicketNumber
```

例如，要接着做工单 123 的 PR 8000，就运行：

**Linux/macOS**

```console
$ git fetch upstream pull/8000/head:ticket_123
$ git checkout ticket_123
$ git push origin ticket_123
```

**Windows**

```text
...\> git fetch upstream pull/8000/head:ticket_123
...\> git checkout ticket_123
...\> git push origin ticket_123
```

在准备你的提交时，请阅读我们的[提交指南](../committing-code/index.md#committing-guidelines)，特别是关于如何致谢共同作者的部分。
