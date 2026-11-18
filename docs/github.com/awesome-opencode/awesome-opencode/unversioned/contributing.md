---
source_url: https://github.com/awesome-opencode/awesome-opencode/blob/main/contributing.md
source_hash: sha256:0ff8594d5c87efcdcd6679def5f6b42cc673eace287041b9df8d5455f72b237a
translated_at: 2026-11-18T14:23:00+08:00
translation_version: 1
---

# 贡献指南

感谢你为 `awesome-opencode` 做贡献！请通过 YAML 文件添加条目 —— 无需直接编辑 README.md。

## 如何添加条目

### 第 1 步：Fork 并 Clone

```bash
git clone https://github.com/YOUR-USERNAME/awesome-opencode.git
cd awesome-opencode
```

### 第 2 步：创建 YAML 文件

在 `data/` 下对应类别的文件夹中创建一个 YAML 文件：

- `data/plugins/` —— OpenCode 插件与扩展
- `data/themes/` —— 配色方案与视觉主题
- `data/agents/` —— AI 智能体与子智能体
- `data/projects/` —— 工具、图形界面、集成与实用程序
- `data/resources/` —— 指南、模板与配置

**文件名：** kebab-case（例如 `my-plugin.yaml`）

### 第 3 步：填写 YAML 内容

```yaml
name: Your Plugin Name
repo: https://github.com/owner/repo-name
tagline: Short punchy summary (max 120 chars, shown in collapsed view)
description: Longer description explaining what it does and why it's useful.
min_version: "1.0.0"  # optional
```

**版本支持：** OpenCode V1 与 V2 的插件互不通用。请在描述中说明你的项目支持哪些主版本（例如 "OpenCode V1 和 V2" 或 "仅 OpenCode V2"）。如果需要某个特定版本或更新的版本，请把 `min_version` 设为可用的最低版本。欢迎以 V2 为优先的项目。

### 第 4 步：提交 PR

```bash
git checkout -b add-my-plugin
git add data/plugins/my-plugin.yaml
git commit -m "docs: add my-plugin to plugins"
git push origin add-my-plugin
```

在 GitHub 上发起一个 Pull Request。

## 条目要求

每个 PR 都会按以下规则检查。任何一条不通过的 PR 都会被关闭。

1. **格式** —— 在正确的 `data/` 目录中提供一个合法的 YAML 文件。不要编辑 README.md，README 是自动生成的。
2. **相关** —— OpenCode 是真实且已有文档记录的目标。对于那些只是"也能配合 OpenCode 使用"、却没有 OpenCode 配置文档的工具，我们会拒绝。
3. **公开** —— 仓库公开可访问且能正常工作，没有失效链接。
4. **在维护** —— 仓库未被归档，且最近 90 天内有提交。
5. **人气** —— 至少 25 个 star，且仓库存在至少 30 天。
6. **唯一** —— 尚未收录在清单中，也不与其他已提交的 PR 重复。
7. **完整** —— 所有必填字段齐全，简介不超过 120 个字符。

## 清单维护

我们会定期审查整个清单。当仓库被删除、归档或 90 天内没有提交时，条目会被移除。

这样做是为了让清单保持实用，并不是对该项目的评价。如果你的项目重新活跃起来，欢迎再次提交。

## PR 之后会发生什么？

1. **运行校验** —— 自动检查 YAML 格式
2. **维护者评审** —— 核实内容与相关性
3. **合并** —— 通过评审后合并
4. **README 自动生成** —— 清单自动更新

无需编辑 README.md —— 它会从 YAML 文件重新生成。
