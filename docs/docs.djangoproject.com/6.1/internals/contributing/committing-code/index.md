---
source_url: https://docs.djangoproject.com/en/6.1/internals/contributing/committing-code/
source_hash: sha256:aa20f541affacea9a34b159a3f45dd2922454829cd32572e72c34aa4b8dd8388
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 提交代码

本节面向合并者，以及任何有兴趣了解代码是如何提交进 Django 的人。[提交指南](#committing-guidelines)适用于所有贡献者，无论是否拥有提交权限。

如果你是一位想向 Django 贡献代码的社区成员，请改看[使用 Git 和 GitHub](../writing-code/working-with-git/index.md)。

## 处理拉取请求

由于 Django 托管在 GitHub 上，补丁以拉取请求的形式提供。

在提交一个拉取请求时，请确保每个单独的提交都符合下面描述的提交指南。贡献者应当提供尽可能好的拉取请求。实践中，合并者——他们可能更熟悉提交指南——可以决定亲自把某个提交提升到标准。

你可能希望让 Jenkins 或 GitHub actions 用某个不会自动运行的拉取请求构建器（例如 Oracle 或 Selenium）来测试该拉取请求。说明见 [CI 维基页面](https://code.djangoproject.com/wiki/CI)。

如果你经常需要在本地检出拉取请求，这个 git 别名会很有帮助：

```ini
[alias]
    pr = !sh -c \"git fetch upstream pull/${1}/head:pr/${1} && git checkout pr/${1}\"
```

把它加到你的 `~/.gitconfig` 中，并把 `upstream` 设为 `django/django`。然后你就可以运行 `git pr ####` 来检出相应的拉取请求。

到这一步，你就可以在代码上工作了。使用 `git rebase -i` 和 `git
commit --amend` 来确保提交达到期望的质量水平。准备好之后：

**Linux/macOS**

```console
$ # Pull in the latest changes from main.
$ git checkout main
$ git pull upstream main
$ # Rebase the pull request on main.
$ git checkout pr/####
$ git rebase main
$ git checkout main
$ # Merge the work as "fast-forward" to main to avoid a merge commit.
$ # (in practice, you can omit "--ff-only" since you just rebased)
$ git merge --ff-only pr/XXXX
$ # If you're not sure if you did things correctly, check that only the
$ # changes you expect will be pushed to upstream.
$ git push --dry-run upstream main
$ # Push!
$ git push upstream main
$ # Delete the pull request branch.
$ git branch -d pr/xxxx
```

**Windows**

```text
...\> REM Pull in the latest changes from main.
...\> git checkout main
...\> git pull upstream main
...\> REM Rebase the pull request on main.
...\> git checkout pr/####
...\> git rebase main
...\> git checkout main
...\> REM Merge the work as "fast-forward" to main to avoid a merge commit.
...\> REM (in practice, you can omit "--ff-only" since you just rebased)
...\> git merge --ff-only pr/XXXX
...\> REM If you're not sure if you did things correctly, check that only the
...\> REM changes you expect will be pushed to upstream.
...\> git push --dry-run upstream main
...\> REM Push!
...\> git push upstream main
...\> REM Delete the pull request branch.
...\> git branch -d pr/xxxx
```

在基于 main 变基之后、合并并推送到上游之前，强制推送到该分支。这样 main 和该分支上的提交哈希就能一致，从而自动关闭该拉取请求。

如果某个拉取请求不需要以多个提交的形式合并，你可以使用 GitHub 网站上的“Squash and merge”按钮。按需要编辑提交信息以符合[这些指南](#committing-guidelines)，并删除自动附加到信息第一行末尾的拉取请求编号。

在重写某个拉取请求的提交历史时，目标是让 Django 的提交历史尽可能可用：

- 如果补丁中含有来回反复的提交，就把它们重写成一个。例如，如果某个提交添加了一些代码，而第二个提交修复了第一个提交引入的风格问题，那么在合并之前应当把这些提交压缩掉。
- 通过逻辑分组把改动分到不同的提交中：如果你在修改一个文件里其他内容的同时做了一次风格清理，把这些改动分成两个不同的提交会让审查历史更容易。
- 注意拉取请求中上游分支的合并。
- 每个提交之后，测试都应当通过，文档都应当能构建。测试和文档都不应产生警告。
- 琐碎的小补丁通常最好用一个提交完成。中大型工作如果合理，可以拆成多个提交。

实用性优先于纯粹性，所以每个合并者可以自行决定对一个拉取请求做多少历史整理。要点在于让社区参与、把工作完成，并保有一个可用的提交历史。

## 提交指南

这些指南适用于对 Django Git 仓库的所有提交，无论是贡献者通过拉取请求提交的，还是合并者直接落地的：

- 绝不要通过强制推送改变 `django/django` 各分支已公开的历史。如果绝对必须这么做（例如出于安全原因），请先与团队讨论情况。
- 对于任何中大型改动——“中大型”按你的判断——请在做出改动之前在 [Django 论坛](https://forum.djangoproject.com/)上提出。

  如果你提出了某件事而没有人回应，请不要把它理解成你的想法很棒、应当立即实现，因为没有人反对它。每个人并不总是有大量时间立刻阅读讨论，所以你可能要等上几天才能得到回应。
- 用过去时而不是现在时写详细的提交信息，并在主题行末尾加句号。

  - 正确：“Fixed Unicode bug in RSS API.”
  - 错误：“Fixes Unicode bug in RSS API.”（现在时）
  - 错误：“Fixing Unicode bug in RSS API.”（“-ing”形式）
  - 错误：“Fixed Unicode bug in RSS API”（缺少末尾句号）

  提交信息每行最多 72 个字符。应当有一个主题行，用一个空行分隔，然后是每行 72 字符的若干段落。这些限制是软性的。对于主题行，越短越好。

  在提交信息的正文中，细节越多越好，并且应当解释改动*为什么*做出，而不是*改了什么*或*怎么改的*。代码本身展示了改了什么；提交信息应当提供代码无法提供的上下文和推理。

  在提交信息中致谢贡献者：“Thanks A for the report and B for review.” 适当时使用 git 的 [Co-Authored-By](https://docs.github.com/en/pull-requests/committing-changes-to-your-project/creating-and-editing-commits/creating-a-commit-with-multiple-authors)，包括改动所基于的先前工作的作者。

  例如：

  ```text
  Fixed #18307 -- Added git workflow guidelines.

  Refactored the Django's documentation to remove mentions of SVN
  specific tasks. Added guidelines of how to use Git, GitHub, and
  how to use pull request together with Trac instead.

  Thanks to Full Name for the report, and to Reviewer for reviews.
  ```
- 把提交限制在尽可能细的有意义改动上。这意味着要多用小提交而不是少用大提交。例如，如果实现特性 X 需要对库 Y 做一个小改动，就先提交对库 Y 的改动，然后用单独的提交来提交特性 X。这对帮助每个人跟上你的改动有*很大*帮助。
- 把 bug 修复与特性改动分开。bug 修复可能需要[向后移植](#backports)。
- 如果你的提交关闭了 Django [工单跟踪器](https://code.djangoproject.com/)中的某个工单，就用“Fixed #xxxxx”文本开头，其中“xxxxx”是你的提交所修复的工单编号。例如：“Fixed #123 – Added whizbang feature.”。我们已经在 Trac 上做了配置，任何这种格式的提交信息都会自动关闭所引用的工单，并附上完整的提交信息作为评论发布到该工单。

  出于好奇说明一下，我们使用了 [Trac 插件](https://github.com/trac-hacks/trac-github)来实现这一点。

> **注意**
>
> 请注意，Trac 集成对拉取请求一无所知。所以如果你试图用提交信息中的“closes #400”这句话关闭某个拉取请求，GitHub 会关闭该拉取请求，但 Trac 插件不会关闭 Trac 中同编号的工单。

- 如果你的提交引用了 Django [工单跟踪器](https://code.djangoproject.com/)中的某个工单，但*不*关闭该工单，就包含“Refs #xxxxx”这句话，其中“xxxxx”是你的提交所引用的工单编号。这会自动向相应的工单发布一条评论。

## 向后移植

把 bug 修复向后移植到稳定分支完全由合并者完成，并遵循[受支持的版本](../../release-process/index.md#supported-versions-policy)。一次向后移植就是把 `main` 上的某个提交拣选（cherry-pick）到目标 `stable/A.B.x` 分支上。

向后移植的提交除原始提交信息之外必须包含两项内容：

- 主题行上的前缀 `[A.B.x]`，其中 `A.B.x` 是目标 `stable/A.B.x` 分支的名称。
- 提交正文中的后缀行 `Backport of <sha> from main.`，指向原始提交哈希。

例如：

```text
[1.3.x] Fixed #17028 -- Changed diveintopython.org -> diveintopython.net.

Backport of 80c0cbf1c97047daed2c5b41b296bbc56fe1d7e3 from main.
```

如果这次向后移植还修复了一个回归，就添加一行指明引入该回归的提交：

```text
Regression in 6ecccad711b52f9273b1acb07a57d3f806e93928.
```

有三种方式可以做向后移植，取决于你的工作流：

**选项 1：完全手动**

把提交拣选到稳定分支上，然后修改提交信息，添加所需的前缀和向后移植说明：

```bash
git cherry-pick <sha>
git commit --amend
```

如果拣选产生了冲突，先解决冲突、暂存改动，然后在修改提交前运行 `git cherry-pick --continue`。这个选项不需要任何设置，但完全依赖于你记得正确格式化信息。

**选项 2：使用仓库中的辅助脚本**

`scripts/backport.sh` Bash 脚本会自动完成拣选，并用正确的前缀和向后移植说明重写提交信息。在目标稳定分支上运行它：

```bash
bash scripts/backport.sh <sha>
```

对于干净的拣选，这很简单；但如果产生了冲突，你就需要手动解决冲突，并亲自把前缀和向后移植说明加到提交信息中。

**选项 3：使用** `prepare-commit-msg` **git 钩子**

`scripts/prepare_commit_msg.py` Python 脚本可以安装为 `prepare-commit-msg` git 钩子。它会自动在主题行添加 `[A.B.x]` 前缀，把 `Backport of <sha> from main.` 追加到提交正文，并确保主题行以句号结尾，即使拣选产生了冲突也是如此。要安装它，创建一个可执行文件 `.git/hooks/prepare-commit-msg`，内容为：

```sh
#!/bin/sh
exec python scripts/prepare_commit_msg.py "$@"
```

安装之后，在稳定分支上直接运行 `git cherry-pick <sha>` 就够了；该钩子在任何情况下都会处理好信息格式。

## 回退提交

没有人是完美的；错误总会被提交进去。

但要非常努力地确保错误不发生。我们有一条回退政策，并不会减轻你追求尽可能高质量的责任。真的：在你第一次提交**之前**，请仔细复核你的工作，或者让别人（另一位合并者）复核！

当发现一个错误的提交时，请遵循以下指南：

- 如果可能，让原作者回退他们自己的提交。
- 未经原作者许可，不要回退其他作者的改动。
- 使用 git revert——这会生成一个反向提交，但原提交仍会留在提交历史中。
- 如果联系不上原作者（在合理的时间内——一天左右），并且问题很严重——会导致崩溃的 bug、大面积的测试失败等——那么在 [Django 论坛](https://forum.djangoproject.com/)上征求反对意见，如果没有反对就回退。
- 如果问题很小（比如功能冻结之后的一个功能提交），就等它过去。
- 如果合并者与将要回退的人之间存在分歧，就试着在 [Django 论坛](https://forum.djangoproject.com/)上解决。如果无法达成一致，就应当付诸投票。
- 如果该提交引入了一个已确认、已披露的安全漏洞，那么可以不经过任何人许可立即回退该提交。
- 如果提交破坏了发布分支，发布分支维护者可以未经许可撤销对发布分支的提交。
- 如果你误把一个主题分支推送到了 `django/django`，就删除它。例如，如果你执行了：`git push upstream feature_antigravity`，就做一次反向推送：`git push upstream :feature_antigravity`。
