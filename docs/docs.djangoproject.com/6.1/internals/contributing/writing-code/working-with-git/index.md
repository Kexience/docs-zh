---
source_url: https://docs.djangoproject.com/en/6.1/internals/contributing/writing-code/working-with-git/
source_hash: sha256:d1cb3ae6dffa1304455019ea920dd85c7d26660b1086e9bd8616e22982dd21cc
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 使用 Git 和 GitHub

本节说明社区如何通过拉取请求向 Django 贡献代码。如果你对[合并者](../../../organization/index.md#mergers-team)如何处理它们感兴趣，参见[处理拉取请求](../../committing-code/index.md#handling-pull-requests)。

下面我们将展示如何创建一个 GitHub 拉取请求，其中包含针对 Trac 工单 #xxxxx 的改动。通过创建一个完全就绪的拉取请求，你可以让审查者的工作更轻松，也就是说你的作品更有可能被合并进 Django。

你也可以把传统的补丁上传到 Trac，但那样审查起来不太方便。

## 安装 Git

Django 使用 [Git](https://git-scm.com/) 进行源代码管理。你可以[下载](https://git-scm.com/download) Git，但通常用操作系统的包管理器安装更简单。

Django 的 [Git 仓库](https://github.com/django/django/)托管在 [GitHub](https://github.com/) 上，建议你也使用 GitHub 来工作。

安装 Git 后，你要做的第一件事是设置你的姓名和邮箱：

```bash
$ git config --global user.name "Your Real Name"
$ git config --global user.email "you@email.com"
```

注意 `user.name` 应是你的真实姓名，而不是你的 GitHub 昵称。GitHub 应认识你在 `user.email` 字段中使用的邮箱，因为它将被用于把你的提交与你的 GitHub 账户关联起来。

## 设置本地仓库

当你创建了 GitHub 账户（昵称为“GitHub_nick”）并[ fork 了 Django 仓库](https://github.com/django/django/fork)之后，创建你的 fork 的本地副本：

```bash
git clone https://github.com/GitHub_nick/django.git
```

这会创建一个新目录“django”，其中包含你的 GitHub 仓库的克隆。本页其余 git 命令都需要在克隆出的目录中运行，所以现在就切换进去：

```bash
cd django
```

你的 GitHub 仓库在 Git 中会被称为“origin”。

你还应把 `django/django` 设置为“upstream”远程仓库（也就是告诉 git，你 fork 的来源是那个参考用的 Django 仓库）：

```bash
git remote add upstream https://github.com/django/django.git
git fetch upstream
```

你可以用类似的方式添加其他远程仓库，例如：

```bash
git remote add akaariai https://github.com/akaariai/django.git
```

## 处理工单

处理工单时，为这项工作创建一个新分支，并让该工作基于 `upstream/main`：

```bash
git checkout -b ticket_xxxxx upstream/main
```

-b 标志会在本地为你创建一个新分支。即使对于最小的事情也不要犹豫去创建新分支——分支就是为此而存在的。

如果你改为在 1.4 分支上做一个修复，你会这样做：

```bash
git checkout -b ticket_xxxxx_1_4 upstream/stable/1.4.x
```

假设这项工作在 ticket_xxxxx 分支上继续。做一些改动并提交：

```bash
git commit
```

编写提交信息时，遵循[提交信息准则](../../committing-code/index.md#committing-guidelines)，以减轻合并者的工作。如果你对英文不太有把握，至少尽量精确描述这次提交做了什么。

如果你需要在分支上做额外的工作，就按需要频繁提交：

```bash
git commit -m 'Added two more tests for edge cases.'
```

### 发布工作

你可以通过运行以下命令在 GitHub 上发布你的工作：

```bash
git push origin ticket_xxxxx
```

当你访问自己的 GitHub 页面时，会注意到已创建了一个新分支。

如果你在处理一个 Trac 工单，应在工单中说明你的工作可以从你的 GitHub 仓库的 ticket_xxxxx 分支获取。附上指向你分支的链接。

注意，上述分支在 Git 术语中被称为“主题分支”。你可以随意重写该分支的历史，例如使用 `git rebase`。其他人不应把他们的工作建立在这种分支之上，因为当你编辑提交时，他们的克隆会损坏。

也有“公共分支”。这些是其他人应当 fork 的分支，因此这些分支的历史永远不应改变。公共分支的好例子是 `django/django` 仓库中的 `main` 和 `stable/A.B.x` 分支。

当你认为工作已准备好被合并进 Django 时，应在 GitHub 上创建拉取请求。一个好的拉取请求意味着：

- 每个提交包含一个逻辑改动，并遵循[编码风格](../coding-style/index.md)，
- 每个提交的信息格式良好：一行摘要，随后的段落按 72 个字符折行——详情参见[提交准则](../../committing-code/index.md#committing-guidelines)，
- 需要时包含文档和测试——实际上除了文档改动之外，测试总是必需的。

测试套件必须通过，文档必须能在没有警告的情况下构建。

创建拉取请求后，你应该在相关 Trac 工单中添加一条评论，说明你做了什么。特别是，你应注明运行测试的环境，例如：“在 SQLite 和 MySQL 下所有测试均通过”。

GitHub 上的拉取请求只有两种状态：打开和关闭。处理你的拉取请求的合并者也只有两种选择：合并它或关闭它。因此，在代码准备好合并之前——或者足够接近、合并者愿意自己完成之前——创建拉取请求是没有用的。

### 编辑提交信息

要修改最近一次提交的信息，请运行：

```bash
git commit --amend
```

这会打开一个编辑器，显示当前的提交信息。编辑它、保存并关闭，即可更新该提交。

要修改更早提交的信息，请在交互式 rebase 中使用“reword”选项。例如，要改写最近三次提交中的某一个：

```bash
git rebase -i HEAD~3
```

这会打开一个编辑器，列出这三个提交，每行前面都有“pick”字样。把你想要修改的提交那一行上的“pick”改成“reword”（或“r”），然后保存并关闭。每个标记为“reword”的提交都会打开一个新的编辑器，让你更新提交信息。

所需的提交信息格式参见[提交准则](../../committing-code/index.md#committing-guidelines)。

重写已推送到 GitHub 的提交之后，你需要强制推送你的分支：

```bash
git push --force-with-lease origin ticket_xxxxx
```

### 变基分支

在上面的示例中，你创建了两个提交：“Fixed #xxxxx – …”提交和“Added two more tests …”提交。

我们不希望你的仓库中保留工作全过程的完整历史。你的提交“Added two more tests”会是无用的噪音。相反，我们宁愿只有一个包含你全部工作的提交。

要改写分支的历史，你可以用交互式 rebase 把提交压缩成一个：

```bash
git rebase -i HEAD~2
```

上面的 HEAD~2 是最近两个提交的简写。上面的命令会打开一个编辑器，显示这两个提交，前面都带有“pick”字样。

把第二行的“pick”改为“squash”。这会保留第一个提交，并把第二个提交压缩进第一个。保存并退出编辑器。应该会打开第二个编辑器窗口，这样你就可以改写该提交的信息，因为它现在包含了你两步的改动。

你也可以在 rebase 中使用“edit”选项。这样你可以修改单个提交，例如修正 docstring 中的拼写错误：

```bash
git rebase -i HEAD~3
# Choose edit, pick, pick for the commits
# Now you are able to rework the commit (use git add normally to add changes)
# When finished, commit work with "--amend" and continue
git commit --amend
# Reword the commit message if needed
git rebase --continue
# The second and third commits should be applied.
```

如果你的主题分支已发布到 GitHub，例如你为了处理审查意见做了一些小改动，你就需要强制推送这些改动：

```bash
git push --force-with-lease origin ticket_xxxxx
```

注意这会重写 ticket_xxxxx 的历史——如果你在 GitHub 上对比操作前后的提交哈希，会注意到这些哈希不再匹配。这是可以接受的，因为该分支是主题分支，不应有人把工作建立在它之上。

### 上游发生变化之后

当上游（`django/django`）发生变化时，你应对你的工作做变基。为此，请使用：

```bash
git fetch upstream
git rebase upstream/main
```

这将使用你 fork 时所用的分支自动变基，在示例情况下使用 `upstream/main`。

rebase 命令会临时移除你所有的本地提交，应用上游的提交，然后把你的本地提交重新应用到工作中。

如果有合并冲突，你需要解决它们，然后使用 `git
rebase --continue`。任何时候你都可以使用 `git rebase --abort` 回到原始状态。

注意你要在上游之上做*变基*，而不是*合并*上游。

原因是，通过变基，你的提交将始终位于上游工作的*顶部*，而不是与上游的改动*混在一起*。这样你的分支只包含与其主题相关的提交，从而使压缩更容易。

### 审查之后

在没有审查者要求改动的情况下就把大量非平凡代码合入核心，是不常见的。在这种情况下，把改动作为一个增量提交加到你的工作中通常是个好主意。这让审查者可以轻松检查你做了哪些改动。

在这种情况下，做审查者要求的改动。按需要频繁提交。发布改动之前，先对你的工作做变基。如果你添加了两个提交，你会运行：

```bash
git rebase -i HEAD~2
```

把第二个提交压缩进第一个。写一条类似这样的提交信息：

```text
Made changes asked in review by <reviewer>.

- Fixed whitespace errors in foobar.
- Reworded the docstring of bar().
```

最后，把你的工作推回你的 GitHub 仓库。由于你在变基期间没有触碰公共提交，应该不需要强制推送：

```bash
git push origin ticket_xxxxx
```

你的拉取请求现在也应包含这个新提交。

注意合并者在提交代码时很可能会把审查提交压缩进前一个提交。

## 处理补丁

开发者可以为 Django 做贡献的方式之一是审查补丁。这些补丁通常以 GitHub 上的拉取请求形式存在，可以很容易地整合进你的本地仓库：

```bash
git checkout -b pull_xxxxx upstream/main
curl -L https://github.com/django/django/pull/xxxxx.patch | git am
```

这会创建一个新分支，然后把拉取请求中的改动应用到该分支上。此时你可以运行测试，或做任何你需要的其他事情，来调查补丁的质量。

关于处理拉取请求的更多细节，参见[合并者准则](../../committing-code/index.md#handling-pull-requests)。

## 小结

- 如果可以，就在 GitHub 上工作。
- 在 Trac 工单上链接你的 GitHub 分支来公布你的工作。
- 当有东西准备好时，创建拉取请求。
- 让你的拉取请求尽可能好。
- 对工作进行修正时，使用 `git rebase -i` 压缩提交。
- 当上游发生变化时，执行 `git fetch upstream; git rebase`。
