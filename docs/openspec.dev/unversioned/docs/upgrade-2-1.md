---
source_url: https://openspec.dev/docs/upgrade-2-1
source_hash: sha256:29d6ee72e3054537c57ef2af67fb700177874a72658baf161e511ce97cf800d6
translated_at: 2026-11-29T10:26:37+08:00
translation_version: 1
---

# 升级到 2.1

**简而言之：** OpenSpec 现在可以把技能安装到全局，因此你机器上的每个项目都使用同一套技能。要升级，先更新 CLI，再在每个仓库中运行 `openspec update`。它只问一个问题，在你回答之前什么都不会改变。

## 有哪些变化 [#whats-changing]

随着越来越多团队采用 Vercel 的 `skills` 安装器，它正成为跨多种编程工具安装技能的常见方式。OpenSpec 也采用了它，这样我们就能少花时间维护安装器代码，多花时间改进技能本身。

改用 Vercel 的安装器后，OpenSpec 原生支持**全局安装技能**。你的编程 agent 可以在各个项目中使用同一套 OpenSpec 技能。

## 你会看到什么 [#what-youll-see]

下次你在自带 OpenSpec 技能的仓库中运行 `openspec update` 时，会看到这个选择：

```text
Where should OpenSpec keep this project’s skills?

❯ Keep in this project   Keep the skills in this repo.
  Switch to global       Install the skills globally, for every project on this machine.
```

在你选择之前什么都不会改变。在 CI 中或从 agent 运行时不会提问：update 会在技能现有位置刷新它们。

## 保留在本项目 [#keep-in-this-project]

按回车。技能留在你的仓库中。

1. 提交 `openspec/config.yaml`。它记录了你的选择，因此不会再去问你的队友。

如果 GitHub 托管的 Copilot agent 从仓库读取技能，请选择这一项。以后可以用 `openspec init --scope global` 切换。

## 切换到全局 [#switch-to-global]

对大多数团队我们推荐这一项。技能会安装到你机器上的全局位置，仓库中的副本会被移除。

1. 提交被删除的文件。
2. 每位队友拉取后运行 `openspec update`，在它提出在本机安装技能时回答 **Yes**。

在脚本中，用 `openspec init --tools <ids>` 代替第 2 步。在把仓库切换之前，请先升级所有人的 CLI：较早的版本只认识项目技能。

## 如果你的脚本负责配置仓库 [#if-a-script-sets-up-your-repos]

在 2.0 中，在新仓库里运行 `openspec init --tools claude` 会把技能写入该仓库。现在它会全局安装。要把技能保留在项目仓库中，请加上 `--scope project`：

```bash
openspec init --scope project --tools claude
```

## 更新之前 [#before-you-update]

- **编辑过内置技能？** update 会替换内置技能文件夹。请先保存你的修改，以及你添加在其中的任何文件。`openspec update --dry-run` 会显示将有哪些变化。
- **已经运行过 `npx skills add`？** 保留那份安装并运行 `openspec update`。

从 1.x 过来？[升级到 2.0](./upgrade-to-2.md)涵盖了其余内容。
