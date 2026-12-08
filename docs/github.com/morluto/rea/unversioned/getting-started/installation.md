---
source_url: https://github.com/morluto/rea/blob/main/docs/getting-started/installation.md
source_hash: sha256:2c1725d125972c7b451fcb29768b57cdd62c16b44657d90083c3062e46f5b3c8
translated_at: 2026-12-06T11:06:20+08:00
translation_version: 1
---

# 安装与设置

运行 REA，连接你选定的智能体，并检查任务所需的工具。Setup 会先预览配置变更，在你批准后再应用。初次接触 REA？[rea.tools 上的分步指南](https://rea.tools/get-started/)会针对你的电脑和智能体讲解整个设置流程；本页是完整参考。

| 任务 | 章节 |
| --- | --- |
| 连接一个智能体 | 先[开始设置](#start-setup)，再[审阅变更](#review-setup-changes) |
| 不注册 MCP 直接运行 REA | [一次性 CLI 用法](#one-off-cli-use) |
| 安装 Claude Code/Codex 插件 | [智能体插件与市场](#agent-plugins-and-marketplaces) |
| 安装 Cursor Marketplace 插件 | [Cursor Marketplace](#cursor-marketplace) |
| 运行未发布代码 | [从检出目录运行 REA](#run-rea-from-a-checkout) |
| 诊断单个任务 | [按任务检查就绪状态](#check-readiness-for-your-task) |
| 配置分析引擎 | [Hopper](#hopper)、[Ghidra](#ghidra)、[IDA 指南](https://github.com/morluto/rea/blob/main/docs/providers/ida-provider.md)或 [Kuna](https://github.com/morluto/rea/blob/main/docs/kuna-provider.md) |
| 更新或移除 REA | [维护](#diagnose-update-and-remove) |
| 解决特定客户端的问题 | [客户端配置](https://github.com/morluto/rea/blob/main/docs/getting-started/client-configuration.md) |

## 一次性 CLI 用法

如果只是做一次性的检查，请在目标项目之外、也不在任何 REA 源码检出目录之内的可信工作目录中运行 CLI。包运行器可能在 REA 启动前选中项目本地安装的可执行文件；参见[包运行器与全局安装](#package-runners-and-global-installation)。这样做不会改动智能体注册项：

```bash
npx rea-agents@latest inspect-artifact /absolute/path/to/archive.zip --json
```

这条命令会读取指定的产物，但不会配置 MCP 客户端。npm 可能会要求为这条命令安装 REA 包；包安装与 MCP 注册是两回事。其他单命令检查见 [CLI 与 Evidence](https://github.com/morluto/rea/blob/main/docs/getting-started/cli.md)。

当任务需要保留 Evidence 页面、需要实时提供程序会话，或需要多次相关的工具调用时，请使用 MCP。由 setup 创建的 MCP 注册项在客户端会话结束后仍然存在；结束会话不会移除该注册项。若只想在 Claude Code 中按需启用，请按[项目/配置文件说明](#limit-rea-to-one-project-or-agent-profile)操作，并在之后显式移除该作用域内的条目。其他客户端有各自的注册与移除步骤；REA 不承诺在各客户端间自动临时挂载并还原配置。

## 开始设置

```bash
npx rea-agents setup
```

选择要配置的智能体，审阅建议的路径与变更，然后批准该计划。npm 的包下载批准与 REA 的 setup 批准是两个独立的步骤。在修改智能体配置或安装 Hopper 之前，setup 会先征求同意。按完成消息中列出的智能体重启它们。批准前请完全退出 Claude Desktop，因为运行中的应用可能覆盖注册项；在 Windows 上，参见 [Claude Desktop 从哪里读取配置](https://github.com/morluto/rea/blob/main/docs/getting-started/client-configuration.md#claude-desktop)。

在解析包的过程中，npm 可能会针对来自传递性原生依赖（例如 Frida）的 `prebuild-install` 输出弃用警告。该警告源自上游依赖树，不影响 REA，也不表示 setup 失败。

若要使用最新发布的版本，请运行 `npx rea-agents@latest setup`。[包运行器与全局安装选项](#package-runners-and-global-installation)涵盖显式指定版本、Bun、运行时要求以及 curl 包装脚本。

## 审阅 setup 变更

`rea setup` 首先会用多选列表列出受支持的智能体。本机上已有的 REA 注册项和被检测到的客户端默认处于选中状态；在你批准审阅过的计划之前，不会写入任何内容。配置位置无法解析的客户端会保持未选中。未检测到配置的客户端仍可被选中。如果未选中任何客户端仍要继续，setup 会要求你确认，因为这样没有任何智能体能使用 REA。显式指定 `--client` 标志会跳过这个问题。

Setup 会为选中的客户端添加 MCP 访问。默认情况下，它连同这些集成一起安装 REA 自带的工作流；使用 `--skill=false` 可省略。如果没有选中任何智能体，setup 会单独为那些从终端运行 REA 的智能体提供该工作流，安装到 `~/.agents/skills`，默认选项为“否”。Hopper 是另一项可选选择：setup 会显示建议的安装或连接方式，并且需要单独明确批准。它还可以为已有的 Ghidra 安装保存已验证的路径。

完成选择后，请审阅计划并在 REA 写入文件或安装 Hopper 之前批准。终端中的审阅会列出每一项变更、涉及的文件或文件夹、保留的任何备份、需要先做的事（例如退出 Claude Desktop），以及将要安装的软件的下载来源和命令。使用相同选择的 `rea setup --dry-run --json` 会报告每个动作的完整细节，包括注册命令、检测到的提供程序环境以及包完整性。批准视图还会显示所选客户端已知的手动完成步骤，例如 Grok Bot 的托管连接器。批准本地的变并不能完成这些手动步骤。你可以在任何提示处取消。

在应用变更之前，REA 会检查你当前的配置。计划会列出：

- 已有的 Hopper 安装、已验证的现有 Ghidra 安装，或它建议安装的官方 Hopper 包；
- 每个检测到的智能体配置路径；
- 每个选中的 REA 技能目标位置；
- 外部软件、网络来源、完整性证据以及包管理器命令。

已有配置若格式错误或不安全，会在安装 Hopper 或写入任何文件之前阻止整个事务。拒绝或按 Ctrl-C 不会产生任何变更。客户端配置文件与自带技能文件有各自的发布与恢复路径；本段的保证适用于客户端配置。技能的回滚限制见[技能目标位置](#skill-destinations)。智能体配置写入会保留无关条目和注释，创建备份，在私有目录中暂存变更，并验证结果。在发布之前，如果检测到所选配置已被改动，它们会拒绝执行。替换使用的是选中规范父目录下的显式目标；它不会跟随新插入的目标符号链接。首次运行 setup 使用独占硬链接，如果目标已被新建则失败，不会覆盖。不支持硬链接的文件系统无法发布首次运行的配置。Setup 和卸载会保留已有的 `.rea.backup`，而不是替换掉第一次的快照。
如果该快照与当前配置不同，setup 和卸载会在编辑前保留当前字节的已验证副本 `.rea.backup.<sha256>.recovery`；setup 还会预览它。两个快照都会保留。
当某次编辑创建了备份、卸载更新或还原失败、setup 回读或回滚失败时，请指出保存着该次编辑之前字节的备份路径。
如果 setup 无法验证新建的配置，它会保留该文件并报告需要手动恢复，而不会删除可能已经变化的路径名。对于已有配置，setup 和卸载恢复会拒绝检测到的替换或编辑，并指出恢复备份。编辑配置前请退出客户端；这些检查并不能阻止另一个写入者就地修改同一文件，也不能排除最后一次检查与发布之间的路径名变化。
仅当启动器能证明该 `rea` 注册项归 REA 所有时，setup 才会刷新它。启动器身份属于外部或无法解析时，setup 会在任何备份或写入之前阻止执行，包括迁移本会移除的 OpenCode 旧条目。请检查现有启动器，手动重命名或移除该注册项，然后批准替换。另一个已安装的 `rea-agents` 包或运行时提供的启动器仍被视为归 REA 所有但状态过期，setup 会将其迁移到选中的安装；无法解析的路径则保持为未知。Cordis 使用其稳定的 REA 条目 ID，而不是启动器身份。
Setup 还会在 REA 的现有服务器条目中保留有效的环境覆盖，例如 `REA_MCP_OUTPUT_SCHEMA_PROFILE`、`REA_MCP_MAX_RESPONSE_BYTES` 和 `REA_MCP_TOOL_FAMILIES`。检测到的提供程序设置只会替换匹配的环境键。
Setup 管理 REA 的启动器、选中的提供程序设置以及推荐的超时默认值。Codex 的批准策略、工具选择以及其他调用方拥有的服务器设置都会被保留。已知格式错误的策略值会在 setup 写入配置或备份之前阻止执行；参见 [Codex 设置保留](https://github.com/morluto/rea/blob/main/docs/getting-started/client-configuration.md#codex-and-devin)。
Setup 和 doctor 会在 setup 写入文件之前报告格式错误的 REA 环境映射或无效的运行时设置。请在客户端配置中修复被指出的设置；setup 不会悄悄丢弃映射中的其余内容。这包括格式错误的加载器/排除 JSON 数组，以及缺少必需语言标识符的 Ghidra 编译器规格。有效的覆盖会保留其原始字符串，包括空的 Hopper 参数。DeepSeek Harness 的 `!!js` 环境表达式保持不求值并被保留；注册对齐不会验证这些表达式将产生的运行时值。对于分层的 OpenCode 文件，每个文件的值在合并前分别检查，而设置依赖则针对合并后的实际环境进行检查。Setup 会保留每一层的覆盖，而不会把继承来的设置复制到它更新的文件中。

setup 完成后，REA 会报告哪些智能体可以使用它、哪些分析工具已就绪，然后说明下一步：重启它改动过的智能体、打开一个已经连接的智能体，或再次运行 setup 以选择智能体。当没有可用于编译程序的工具就绪时，它会额外输出一行，指出应为你的操作系统添加的工具（Windows 上为 Ghidra；其他平台为 Hopper 或 Ghidra）及其指南章节；`--json` 会以 `nextStep.addAnalysisTool` 提供同一行内容。失败的步骤和诊断信息会保留在终端历史中。

在脚本中用可重复的 `--client` 标志精确选择客户端。每个显式指定的客户端都会跳过交互式选择。只有在你确实想配置所有检测到的受支持客户端时，才使用 `--all-detected`。将 `--client` 与 `--all-detected` 组合使用时，会同时配置显式选中的客户端和检测到的客户端，即使某个显式客户端未被检测到。每个客户端只配置一次。`--skill=false` 省略工作流，`--dry-run` 返回只读计划，状态为 `planned`，退出码为 0：

```bash
rea setup --client codex --client cursor --skill=false --dry-run
```

提示 UI 和进度写入 stderr，以便 stdout 留给结构化结果和管道使用。`NO_COLOR=1` 禁用颜色。使用 `--accessible` 获得顺序、垂直渲染的是/否提示。隐式交互式 setup 要求 stdin、stdout 和 stderr 都是终端；只要任一数据流被重定向，setup 就保持非交互模式。拒绝或取消会返回状态 `cancelled`，退出码为 0。

用于自动化时，`rea setup --json` 会报告计划以及紧凑的 `.doctor` 就绪状态投影，但不会应用它。若需要完整的健康诊断和规范工具目录详情，请使用 `rea doctor --json`。将 `--yes` 与明确的范围（例如 `--client codex`）搭配使用，或者在确实需要大范围时使用 `--all-detected`。没有范围标志时，`--yes` 仅限于已有的 REA 所有注册项；它不会选中所有检测到的客户端。未经批准的实际应用会报告 `needs_confirmation` 并以 1 退出。以非交互方式安装缺失的 Hopper 还需要 `--install-hopper`：

```bash
rea setup --yes --all-detected --install-hopper --json
```

客户端配置写入会检测 setup 所读文件是否发生变化，包括已存在匹配恢复备份的情况。检测到冲突时会报告 `reason: "conflict"` 并保留较新的文件；请审阅后重新运行 setup。回滚同样要求文件身份和内容与该事务安装时一致。对同一解析路径的请求会在单个 REA 进程内串行处理。这些检查不提供操作系统级的比较并交换，也不协调任意外部写入者，因此在 setup 应用期间请避免编辑客户端配置。

### 技能目标位置

自带的技能会安装到每个选中客户端的个人技能目录中。客户端特定的根目录、配置文件和环境覆盖见[客户端配置](https://github.com/morluto/rea/blob/main/docs/getting-started/client-configuration.md)。混合选择时，每个不同的目标位置都会列入计划。只选择技能而不选客户端时，使用 `~/.agents/skills`。Setup 不会改动其他位置已有的技能副本。
Setup 会拒绝所选技能目录或其受管理的 `references` 目录处的符号链接，这与卸载和更新的所有权规则一致。请使用常规技能目录，或选择 `--skill=false` 以仅配置客户端注册而不安装自带技能。祖先路径不是目录时会报告 `ENOTDIR`；请保留该阻塞文件，修正目录路径后重新运行 setup。
最终选定的目录会在批准前检查一次，并在 setup 改动任何客户端或 Hopper 安装之前再检查一次。未选中的客户端目标位置不会阻止其他 setup 选项。Doctor 会把符号链接或非目录的技能路径报告为 `unmanaged`，指出受影响的路径并提供替代方案；无法读取的技能身份保持为 `unknown`。卸载会保留并报告它无法安全移除的文件，包括其所有权清单。

技能安装器会为被改动的现有文件保留逐字节精确的备份，包括无效 UTF-8、BOM 和权限模式，并通过其拥有的描述符验证每个已发布的文件。发布前它会检查所选文件的身份；首次安装使用独占硬链接，并拒绝并发创建的目标。不支持硬链接的文件系统无法发布首次安装的技能文件。

回滚只有在已发布文件的身份、状态和字节仍与该次安装尝试一致时，才会还原现有文件。恢复备份保留原始字节；它并不授权覆盖之后用户所做的编辑或替换。冲突会报告受影响的路径和恢复备份。如果无法验证新创建的技能文件，setup 会保留它并报告需要手动恢复，而不是按路径名删除。暂存清理失败仍由 REA 负责且可重试，在清理未解决之前，setup 不会报告安装成功。

这些检查并不能阻止另一个写入者修改同一 inode，也不能排除最后一次检查与发布之间的路径名变化。在 setup 应用受管理的技能文件期间，请避免编辑这些文件或运行另一个安装器。

`rea setup --skill-client claude_code --yes --json` 会独立于 MCP 注册选择，刷新并验证所选的技能目标位置。最终的 `doctor.scope.skill_clients` 记录检查了哪些技能目标位置；`doctor.scope.clients` 仍然描述必需的注册项。未被选中的共享技能不会影响仅针对客户端的刷新。

`doctor --skill --json` 会对照自带的说明和参考来验证选中的副本。使用方应依据 `identity.skill.state`、`installed_version` 和 `installed_tool_count` 判断技能就绪状态。目录身份信息可在 `identity.catalog` 获取。

Setup 会记录那些直接启动执行 setup 的安装的 MCP 注册项：其绝对 JavaScript 运行时和入口脚本，后面跟着 `mcp`（参见 [MCP Registry](#mcp-registry)）。因此客户端启动时会运行该安装，而不是去解析包。在同一计划中，setup 会安装匹配的技能和按需参考，并在 Codex 和 Grok Build 尚未配置正超时时添加 `startup_timeout_sec = 30`。Codex 还会获得一个由已知提供程序启动时间加上操作余量推导出的 `tool_timeout_sec`。

## 将 REA 限制在一个项目或智能体配置文件内

Setup 会为整个客户端注册 REA。对于 Claude Code，它会在 `~/.claude.json` 中写入 `mcpServers.rea`，并将自带技能安装到 `~/.claude/skills`，因此 Claude Code 打开的每个项目都能调用 REA。若只想在需要的地方提供 REA 的工具，请使用下面任一路径。

两条路径都只控制哪些会话能发现 REA 的 MCP 服务器和技能。它们不会限制 shell 命令、文件系统访问和网络访问。同一操作系统账户下的智能体可以从 `PATH` 或通过 `npx` 运行 `rea`，并读取其他配置文件及 REA 输出。若需要隔离环境，请使用带有文件和网络限制的实现环境，阻止读取或获取 REA、目标及分析输出，包括通过共享安装和包注册表进行的访问。独立账户或容器必须强制执行这些限制。

对于 Claude Code，在选择任一路径之前，请先检查默认配置文件的现有状态。Setup 是增量式的：先前在用户级创建的 REA 注册项和个人技能在其他项目中仍然有效。请先备份默认配置和 REA 技能，然后在未设置 `CLAUDE_CONFIG_DIR` 的情况下，用 `claude mcp remove --scope user rea` 移除 REA 用户级注册项，并移除已知由 REA 安装的 `~/.claude/skills/reverse-engineer-anything` 目录。请保留无关的注册项和技能。`rea uninstall` 同样适用于其他客户端，因此它比这个仅针对 Claude 的迁移范围更广。

**独立的 Claude Code 配置文件。** Claude Code 将设置、技能和会话历史保存在 `CLAUDE_CONFIG_DIR` 下。Setup 遵循同一变量：它把注册项写入 `$CLAUDE_CONFIG_DIR/.claude.json`，把技能写入 `$CLAUDE_CONFIG_DIR/skills`。对于 REA setup，空的 `CLAUDE_CONFIG_DIR` 被视为未设置：注册项写入 `~/.claude.json`，技能写入 `~/.claude/skills`。

```bash
CLAUDE_CONFIG_DIR=~/.claude-rea npx rea-agents setup --client claude_code
CLAUDE_CONFIG_DIR=~/.claude-rea claude
```

新配置文件可能需要身份验证。不带 API 密钥的控制台登录信息保存在 `CLAUDE_CONFIG_DIR` 之外；参见 [Claude Code 身份验证](https://code.claude.com/docs/en/authentication#log-in-with-multiple-accounts)。不带该变量启动的会话会使用默认配置文件的注册项、技能和历史。

行内赋值只对该条命令生效。每次检查配置文件、重新运行 setup、更新或移除时都要保留相同的前缀；不带前缀的命令使用当前环境，否则可能检查或重建默认配置文件的状态：

```bash
CLAUDE_CONFIG_DIR=~/.claude-rea claude mcp list
CLAUDE_CONFIG_DIR=~/.claude-rea npx rea-agents doctor --client claude_code --skill --json
CLAUDE_CONFIG_DIR=~/.claude-rea npx -y rea-agents@latest setup --client claude_code --dry-run
```

审阅更新计划后，在不带 `--dry-run` 的情况下重新运行同一条带前缀的 setup 命令，并批准其确切变更。移除配置文件时，同样需要在 `claude mcp remove --scope user rea` 以及任何 `rea uninstall` 命令上添加前缀；请留意卸载涉及的更广客户端范围。改动所选配置文件的注册项后，请重启该配置文件。

`claude mcp remove` 只会移除注册项。若要在不运行范围更广的卸载流程的情况下从此配置文件中移除 REA，请先备份该配置文件中由 REA 管理的技能目录，然后一并移除 `$CLAUDE_CONFIG_DIR/skills/reverse-engineer-anything`。配置文件中的其他技能请保持不变。

上述命令使用 POSIX shell 的赋值语法。在原生 Windows PowerShell 中，请为整个 setup/启动/检查会话选择配置文件，并在之后恢复先前的选择：

```powershell
$previousClaudeConfigDir = $env:CLAUDE_CONFIG_DIR
try {
  $env:CLAUDE_CONFIG_DIR = Join-Path $HOME ".claude-rea"
  npx rea-agents setup --client claude_code
  claude mcp list
  npx rea-agents doctor --client claude_code --skill --json
  npx -y rea-agents@latest setup --client claude_code --dry-run
  # After reviewing the plan, repeat setup without --dry-run and approve it.
  claude
  # Profile removal, when intended, also belongs inside this selected scope:
  # claude mcp remove --scope user rea
} finally {
  if ($null -eq $previousClaudeConfigDir) {
    Remove-Item Env:CLAUDE_CONFIG_DIR -ErrorAction SilentlyContinue
  } else {
    $env:CLAUDE_CONFIG_DIR = $previousClaudeConfigDir
  }
}
```

在 Windows 上请使用 PowerShell 运行这些示例，不要把 POSIX 赋值粘贴到 cmd.exe 中。请在同一选定环境内进行配置文件更新、就绪检查和移除；`finally` 块会恢复先前的配置文件，若原先没有该变量则将其取消设置。

**单个项目。** 不配置 Claude Code 直接安装：使用 curl 安装器的 `--no-setup`，或仅对其他客户端运行 setup。然后在项目目录中以 Claude Code 的本地作用域注册 REA。

这条路径使用默认 Claude 配置文件。整个本地生命周期内都要保持 `CLAUDE_CONFIG_DIR` 未设置：注册、备份、列出、版本替换和移除。在 POSIX shell 中运行 `unset CLAUDE_CONFIG_DIR`；在 PowerShell 中于这些命令之前运行 `Remove-Item Env:CLAUDE_CONFIG_DIR -ErrorAction SilentlyContinue`。如果你打算在完成后恢复现有选择，请先记录下来。下面的配置路径是默认配置文件的 `~/.claude.json`；若当前使用的是其他配置文件，则使用其自己的配置根目录。

在变量未设置的情况下注册，并替换为你现有安装或 setup dry-run 中给出的绝对运行时和入口脚本：

```bash
claude mcp add --scope local rea -- "/absolute/path/to/node" "/absolute/path/to/rea/scripts/rea.mjs" mcp
```

在原生 Windows 上，使用相同的项目目录和绝对路径：

```powershell
claude mcp add --scope local rea -- "C:\Program Files\nodejs\node.exe" "C:\tools\rea\scripts\rea.mjs" mcp
```

本地作用域会把条目按该目录的路径存储在 `~/.claude.json` 中，因此其他项目不会加载它。这条路径不会安装自带技能。避免使用 `--scope project`，因为它会把 `.mcp.json` 写入仓库，可能被提交或复制。`rea doctor` 和 `rea uninstall` 只读取用户级条目，因此不会报告或移除本地作用域的注册项；请在同一目录中用 `claude mcp remove --scope local rea` 移除它。`rea update` 也不会刷新它，因此它会继续使用所选的安装。要将其迁移到较新版本，请先备份 `~/.claude.json` 中的项目条目，并记录其环境和其他元数据。尤其要保留调用方选择的覆盖项，例如 `REA_MCP_OUTPUT_SCHEMA_PROFILE`、`REA_MCP_MAX_RESPONSE_BYTES` 和 `REA_MCP_TOOL_FAMILIES`。在同一目录中运行 `claude mcp remove --scope local rea`，然后用上面适合平台的命令和新版本重新创建它。使用 Claude Code 的 `mcp add --env NAME=value` 选项重新应用每一个记录的环境值，并在重启项目会话之前恢复任何其他保留的条目元数据。移除并重新添加不会自动保留这些值。若改为对 Claude Code 运行 setup，则会为每个项目添加一个用户级条目。

用上面带前缀的 `claude mcp list` 检查独立配置文件，并在 `CLAUDE_CONFIG_DIR` 未设置时与默认配置文件对比。对于本地作用域，请在所选项目及另一个项目中分别运行 `claude mcp list`。

## 为你的任务检查就绪状态

需要诊断时运行 `rea doctor`。它会读取主机前提条件和智能体配置，但不会改动它们。不带选项时，它会审计每个检测到的注册项、已安装的技能以及可选的分析引擎；即使你选定的工作流可用，其整体 `healthy` 值也可能是 false。审计范围的报告会在 `checks` 中一次性列出所有检查，且没有 `scope_checks`。`providerInspections[].checks` 中通过的提供程序检查带有 `classification: "healthy"` 和 `code: null`；只有失败的检查才带有失败类别。顶层检查可能以 `classification: "unknown"` 通过，例如 `registration_environment:<client>`，这种情况是 doctor 无法确定客户端实际传入了什么。`--filter-output` 对不健康报告与健康报告的应用方式相同，包括在 `--full-output` 包装内（其中仍为 `ok: false`），退出状态仍为 1：`rea doctor --filter-output healthy --json` 会输出 `false`。JSON Lines 输出会把不健康报告整体作为一条错误记录封装。

Doctor 的 `providerInspections` 是主机层面的引擎与注册检查，而不是为每个对外公布的 MCP 适配器接口列出的就绪行。`tools/list` 仍是完整且稳定的目录。选择操作之前先以 `{}` 调用 `binary_session`；它在打开目标之前即可使用，`result.tool_availability` 会针对当前会话状态报告每个操作的可用性、原因和客户端要求。它并不保证某个由调用方提供的具体输入一定有效。参见 [MCP 发现](https://github.com/morluto/rea/blob/main/docs/reference/mcp-contracts.md#identity-and-discovery)。

选择你想检查的部分：

| 任务 | 就绪检查 |
| --- | --- |
| 静态 JavaScript/Electron 分析 | 直接运行 `rea analyze-javascript-application PATH --json`。 |
| 单个分析引擎 | `rea doctor --provider ghidra --json`（或 `hopper`、`ida`、`jadx`、`kuna`） |
| 单个智能体注册项 | `rea doctor --client codex --json`（参见[客户端 ID](#supported-agents)） |
| 已安装的工作流说明 | `rea doctor --skill --json` |
| 桌面应用环境构建 | `rea doctor --provider desktop_build --client claude_code --json` |

带作用域的报告具有 `scope.mode: "explicit"`。其 `scope_checks` 决定 `healthy` 和退出状态。其他检查出现在 `informational_checks` 中；`environment_healthy` 汇总完整审计。`--target` 会增加一个目标检查，但除非同时提供作用域选项，否则报告仍为审计范围。

只选中一个客户端时，Hopper、ilspycmd、Ghidra、IDA、JADX 和 Kuna 检查会使用该注册项记录的环境，而不是它继承的终端环境。如果 Doctor 无法读取注册项，或无法解析提供程序所需的某项设置，受影响的检查会报告 `unknown`。对于 Ghidra、IDA、JADX 和 Kuna，提供程序的可用值同样为 `null`；当配置设置本身未知时，其配置值为 `null`。缺少注册项时，setup 仍使用终端设置。Doctor 会独立于启动器发现来校验 `REA_HOPPER_STARTUP_TIMEOUT_MS`，并把所选注册项中无法解析的值报告为 `unknown`。由客户端启动的服务器可能收到不同的环境，doctor 无法观察到这一点。当某个可用提供程序依赖的设置未记录在注册项文件中，或记录为其他文本时，doctor 会增加一条非阻塞的 `registration_environment:<client>` 检查，其 `classification: "unknown"`。这些设置名称会出现在该注册项的 `provider_settings` 中。选中该客户端或受影响的提供程序会把该检查放入 `scope_checks`；它从不改变 `healthy`，因为客户端仍可能把该设置传下去。请在该终端中预览 `rea setup --client <client-id> --skill=false --dry-run` 并批准，以记录这些设置，然后重启客户端。要查看正在运行的服务器能使用什么，请在客户端中调用 `binary_session` 并读取 `result.tool_availability`。对于 Hopper，只会比较显式的 `HOPPER_LAUNCHER_PATH`。

无效的 `REA_LOG_LEVEL` 会让所有作用域失败，包括单个客户端或已安装技能，因为可执行文件会在任何命令之前拒绝它。选中的客户端还会因 MCP 启动时拒绝的其他设置而失败，包括 `REA_GHIDRA_STARTUP_TIMEOUT_MS` 和 `REA_HOPPER_STARTUP_TIMEOUT_MS`。这些设置在选中的提供程序和审计范围结果中同样会导致失败。仅技能报告则把它们视为信息性内容。

按失败检查给出的修复建议操作。如果原生目标有多个可用提供程序，请在 CLI 上用 `--provider` 或在 `open_binary` 上用 `provider_id` 选择其一。`capability_unavailable` 失败会带有 `details.selection_reason`：`ambiguous` 要求你从 `details.candidate_ids` 中选择，`provider_unavailable` 则要求你修复所选引擎。参见[提供程序选择](https://github.com/morluto/rea/blob/main/docs/getting-started/cli.md#choose-a-provider)。

### Linux 下自有进程的前提条件

在 Linux 上，REA 共享的进程监管器在启动子进程之前需要一个与 procps 兼容的 `ps` 来做所有权检查。Ghidra、JADX、固件工具以及静态 JavaScript/Electron 分析都会用到这些检查。REA 会依次运行 `/bin/ps`、`/usr/bin/ps` 和 `/run/current-system/sw/bin/ps`（NixOS）中第一个可执行文件，只有在这些都不存在时才搜索自己的 `PATH`，因此包装脚本或智能体的 `PATH` 无法替换系统 `ps`。在 macOS 上，REA 始终运行 `/bin/ps`。在运行这些工作流之前，请安装发行版的 `procps` 或 `procps-ng` 包。命令缺失或不兼容会导致在被监管的子进程启动之前就被拒绝；其消息以及 `ps_command` 和 `ps_source` 诊断信息会指出 REA 运行的是哪个 `ps`。

对外错误码随调用方而异：`capability_unavailable`、`provider_unavailable` 或 `execution_failure`。有些提供程序适配器只报告通用的启动错误。在遵循提供程序特定的恢复建议之前，请先检查这一前提条件。

在此类主机上，`binary_session` 仍会返回状态。就绪检查会走到自有子进程启动阶段的提供程序（例如 Ghidra 的 Java 探测、JADX 和 Apktool）会把自己报告为不可用，并在原因中指出缺失的 `ps`。在更早的配置检查就失败的提供程序（例如未设置 `REA_JADX_MCP_JAR` 的 JADX）会保留该原因。其他提供程序保留各自状态。`open_binary` 仍会返回上述拒绝结果。

## 诊断、更新与移除

`rea doctor --json` 严格只读。`rea update` 只更新拥有当前运行 CLI 的 npm 或 Bun 全局安装。源码检出和包运行器副本必须通过拥有它们的机制来更新；重新调用包运行器可以使用 `npx rea-agents@latest` 或 `bunx rea-agents@latest`。`rea uninstall` 只移除 REA 所有的智能体注册项和技能文件；`--purge-data` 还会移除 REA 的缓存和状态路径。

```bash
rea update
rea uninstall
rea uninstall --purge-data
```

卸载会保留 Hopper、Node.js、Evidence 文件、捕获内容、无关技能以及其他 MCP 服务器。卸载和 `--purge-data` 都会保留已保存的提供程序设置文件 `rea.json`，且即使它格式错误也能运行。清除操作会移除 REA 在 `~/.rea` 下的旧版缓存与状态、默认的 Kuna 缓存（macOS 上为 `~/Library/Caches/rea/kuna`，Linux 上为 `${XDG_CACHE_HOME:-~/.cache}/rea/kuna`），以及 Linux 下 `${XDG_CACHE_HOME:-~/.cache}/rea/hopper-releases` 中的 Hopper 发行归档。其他缓存命名空间保持原样。调用方选择的 `REA_KUNA_CACHE_DIR` 会被保留并报告，因为 REA 无法确定其全部内容的所有权。该默认目录的词法等价写法（包括末尾分隔符、`.` 段或重复分隔符）共享同一清除结果。比较过程会保留 POSIX 的 `..` 遍历和字面反斜杠。

当某客户端的产品适用性已确定或无法确定时，若其配置格式错误、不可读或位于不安全的路径，操作会在移除任何内容之前停止。共享注册存储（例如 `~/.agents/mcp.json`）若无法确定其产品（例如 FreeBuff 和 ZCode 的发现目录都不存在），会原样保留，且不阻止其他 REA 移除操作，包括用 `--purge-data` 删除缓存和状态。某个客户端在更新过程中失败会停止后续的移除。卸载会报告每个候选 `configuration_path` 及其结果。拥有多个文件的客户端会在其聚合状态和详情旁保留各自的 `actions`，包括后续文件失败时先前的移除记录。这些路径指明的是发现的配置候选，而不是解析后的物理文件身份。

如果资源清理仍未完成，卸载会在已完成的移除之外报告一个失败的 `uninstall_cleanup` 项，并附带结构化的 `cleanup` 观察信息，指出尚未释放的资源。嵌入宿主会保留确切的清理所有者：当释放得到确认时，重试该宿主的 `close()` 会更新先前返回的清理观察信息。新的 CLI 调用不会继承这些所有者；请先检查报告的资源再继续操作。

对于 JSON 客户端，只有当每个注册项都归 REA 所有时，卸载才会移除有效服务器表中所有重复的 `rea` 成员。先前存在的非 REA 所有成员，或移除 V2 后会暴露出来的非 REA 所有的 OpenCode V1 条目，会在任何移除之前中止预检。服务器表先前非活动副本内部的重复项保持不变。若清除路径是符号链接，则保留并报告，而不会跟随。卸载会检查 REA 管理的共享技能位置和 Claude Code 个人技能位置。退出状态见 [CLI 指南](https://github.com/morluto/rea/blob/main/docs/getting-started/cli.md#output-and-exit-status)。

### npx 安装中缺少依赖

如果 REA 在 `doctor` 能生成报告之前就以 `ERR_MODULE_NOT_FOUND` 退出，请检查错误中缺失的路径。位于 npm 的 `_npx/<key>/node_modules` 之下的路径表明这是包运行器安装。在 [#5259](https://github.com/morluto/rea/issues/5259) 中，缺失的文件是 `@modelcontextprotocol/client/dist/index.mjs`。该文件在 REA 6.7.0 的干净 Windows 安装中存在；仅凭它缺失并不能断定依赖版本不兼容，也无法解释该文件为何丢失。

`npm cache verify` 检查的是 npm 已下载内容的缓存；它不会恢复已解压的 npx 安装中缺失的文件。重复执行同一条 npx 命令可能会复用该不完整的安装。若只想重装受影响的条目：

1. 停止使用该条目的 REA 进程和智能体客户端。在与失败命令相同的 shell 环境中，找出缓存及其条目：

   ```powershell
   npm.cmd config get cache
   npm.cmd cache npx ls
   npm.cmd cache npx info REA_CACHE_KEY
   ```

   把 `REA_CACHE_KEY` 替换为失败 `_npx` 路径中的键。确认 `info` 报告的是该位置以及预期的 `rea-agents` 版本。它的 `valid` 标签描述的是缓存条目的元数据，而不是每个已安装文件是否存在。这些子命令要求 npm 支持 `cache npx`。

2. 移除该特定条目，并在有注册表访问权限的情况下重新运行受影响的版本。对于 #5259 中报告的版本：

   ```powershell
   npm.cmd cache npx rm REA_CACHE_KEY
   npx.cmd --yes rea-agents@6.7.0 doctor --json
   ```

   请保留键参数：此恢复过程不需要清空所有 npm 缓存，也不需要删除 REA 的配置、技能或 Evidence。在 Linux/macOS 上，使用不带 `.cmd` 的 `npm` 和 `npx`。JSON 格式的 doctor 报告确认启动已恢复；但若缺少分析引擎或注册项，它仍可能以非零码退出。修复缓存条目后，请重启受影响的智能体。

如果全新安装后该文件仍然丢失，请在该问题中保留错误信息、REA/Node/npm 版本以及安装详情。在归因之前，请检查安装日志，并在 Windows 上检查安全软件的保护历史记录。不要为了让启动通过而把 `index.cjs` 重命名为 `index.mjs`，也不要禁用保护。

### 更新拥有该安装的安装

只读的元数据与版本检查会在 10 秒后超时。这不会中断已经在进行的包安装。如果某个探测无法停止，更新器会报告清理失败。

如果终端的进度流意外关闭，更新器会继续排空输出，以便包管理器能够完成。如果看到进度错误，请在重试前检查 `rea --version`。安装可能已经完成。

`rea update` 会把解析出的确切发行版安装到拥有当前运行包的 npm prefix 或 Bun 全局目录，然后在报告成功之前检查新可执行文件的版本。该验证覆盖 CLI 版本。另外，`optionalProviderReadiness` 会在人类可读和结构化输出中，报告已安装的 Frida 模块能否在新的 Node 进程中加载。模块加载成功并不代表设备访问或插桩就绪。可选提供程序不可用不会影响已验证的更新成功（状态为 `updated`，退出码 0）。已是当前版本的已有安装会再次检查而不会重装；无法识别的安装没有就绪结果。

更新会保持依赖生命周期脚本处于禁用状态。如果 Frida 无法加载，请检查返回的诊断、恢复参数和工作目录。手动恢复命令只会运行解析出的 Frida 包的安装脚本，依赖被提升时也是如此；它可能会下载或构建原生绑定。更新器自身从不运行该命令。修复后重新运行 `rea update` 以检查就绪状态。可选依赖缺失时，需要连同可选依赖一起重新安装 REA。探测失败或无法解析时保持为 `unknown`，并不表示绑定缺失。

更新器不会重新打开入门引导。对于 npm 安装，发行版查找和安装都使用 npm 配置的注册表。Bun 全局更新要求 Bun 1.2.17 或更高版本，因为该版本引入了 `bun info`。更新器会先检查 `bun --version`，如果版本较旧或无法解析，就会停下并提示你手动升级 Bun；它本身不会升级 Bun。对于受支持的 Bun 全局安装，`bun info` 和 `bun add --global --ignore-scripts` 会使用 Bun 配置的注册表，并在拥有该安装的 Bun 全局目录内运行（依次为 `BUN_INSTALL_GLOBAL_DIR`、`$BUN_INSTALL/install/global`、`$XDG_CACHE_HOME/.bun/install/global`、`~/.bun/install/global`），绝不在调用方当前的项目中运行。缺少 `package.json` 的 Bun 全局目录不会被视为已有安装，因为 Bun 会转而安装到最近的祖先项目。

其维护计划只会选择已有的 REA 注册项和已安装的 REA 技能。配置位置或注册项无法解析的客户端会被列为不维护，并给出各自的恢复方式；其他客户端仍会得到维护。运行返回的带作用域 setup 命令以审阅并批准这些变更，然后重启受影响的智能体。该计划会在终端、非 TTY 和 JSON 模式下返回，且不会应用配置变更。

## 已发布包与 main

仓库的 main 分支记录其当前代码与生成的目录。`@latest` 选择 npm 发行版，而受管理的 MCP 注册项绑定执行 setup 的那个安装。安装更新的说明并不会更新正在运行的服务器或其注册项。

要使用安装版本之后加入 main 的功能，需要源码构建或更新的发行版。仅凭包启动并不能验证提供程序在真实平台上的工作流。

要检查已发布版本，请运行 `npm view rea-agents dist-tags.latest`。选择功能时，请以已连接服务器实际提供的工具列表和公布的输入模式为准。开发检出中相同的包版本字符串并不能证明其字节与 npm tarball 一致。请通过经过审阅的带作用域 setup 计划来更新注册项，然后重启/重新连接智能体。

### 从检出目录运行 REA

要运行尚未发布的代码，请使用 `.nvmrc` 中的 Node.js 版本构建检出目录：

```bash
git clone https://github.com/morluto/rea.git
cd rea
npm ci
npm run build:cached
```

这些命令不会构建 Windows x64 原生插件或其清单。需要原生控制的 Windows 工作流还需执行[Windows 源码检出](https://github.com/morluto/rea/blob/main/CONTRIBUTING.md#windows-source-checkouts)中的额外步骤。

在 Turborepo 不提供二进制文件的宿主上（例如 FreeBSD），请改用 `npm run build:direct`，而不是 `npm run build:cached`（`git pull` 之后也是如此）。关于生成的产物和可用的检查，参见 [FreeBSD 及其他非 Turborepo 源码检出](https://github.com/morluto/rea/blob/main/CONTRIBUTING.md#freebsd-and-other-non-turborepo-source-checkouts)。

然后在该检出目录中运行一次 `npm link`，把其中的 `rea` 放入你的 `PATH`；或者，凡本文档中写作 `rea …` 的地方，改用 `node /absolute/path/to/rea/scripts/rea.mjs …`。以这种方式运行的 setup 会把该检出目录的 `scripts/rea.mjs` 注册到你的智能体。

避免在此检出目录内部运行 `npx rea-agents`。它的包名是 `rea-agents`，因此 npm 可能选中该检出目录，请求的版本与之匹配时同样如此。如果该检出目录的 `rea` 命令不可用，启动就会失败。请使用上面链接后的 `rea` 或 `node /absolute/path/to/rea/scripts/rea.mjs` 形式。通过该入口运行 setup，才能把该检出目录注册到你的智能体。

`git pull` 之后，请再次运行 `npm ci` 和 `npm run build:cached`。如果检出目录中的技能发生变化，请在重启智能体之前刷新每个已安装的副本。例如，预览并审阅 Claude Code 技能的变更：

```bash
rea setup --skill-client claude_code --dry-run --json
```

然后用 `rea setup --skill-client claude_code --yes --json` 应用审阅过的变更。请替换为相应的技能客户端；如果 `rea` 未链接，请使用检出目录的 `node /absolute/path/to/rea/scripts/rea.mjs` 形式。对于桌面构建，还需重新打包[构建电脑的运行时归档](https://github.com/morluto/rea/blob/main/docs/desktop-build-computer.md#requirements)。

## 仅安装技能

```bash
npx skills add morluto/rea --skill reverse-engineer-anything
```

这样只会安装智能体说明和自带参考，不安装 REA MCP 注册项或分析引擎。请遵循该技能的[按条件连接指南](https://github.com/morluto/rea/blob/main/.agents/skills/reverse-engineer-anything/SKILL.md#connect-only-when-needed)。可用的工具可以立即使用。如果工具缺失，请用 `doctor --client codex --json` 检查当前客户端的注册项（替换为其客户端ID），然后用 `setup --client codex --dry-run --json` 规划修复。在应用该作用域之前，请展示并批准确切的变更。注册项已对齐但工具在活动会话中不可见时，需要重启/重新连接；`doctor` 检查的是文件和前提条件，而不是智能体的实时连接。

引导式 setup 默认会安装与该包匹配的技能。skills.sh 路径可以选择更新的仓库说明，因此请以实际服务器的模式和上面的发行版边界为准。即使 MCP 不可用，静态 JavaScript CLI 检查仍可继续：

```bash
npx -y rea-agents@latest analyze-javascript-application /absolute/path/to/app --json
```

它直接返回完整的 Evidence 记录，且不需要原生引擎。doctor 中的提供程序失败不会阻止无关的、不依赖目标的工具。如果只想检查单个任务的就绪状态，而不是审计所有集成，请参见[为你的任务检查就绪状态](#check-readiness-for-your-task)。

## 受支持的智能体

Setup 可以为这些客户端配置 REA 的本地 MCP 服务器。Grok Bot 使用手动配置的托管连接器；参见[其配置](https://github.com/morluto/rea/blob/main/docs/getting-started/client-configuration.md#other-client-settings)。

| 客户端 | `--client` 值 |
| --- | --- |
| Claude Code | `claude_code` |
| Claude Desktop | `claude_desktop` |
| Codex | `codex` |
| Cursor | `cursor` |
| CodeBuddy | `codebuddy` |
| Cline CLI | `cline` |
| Gemini CLI | `gemini_cli` |
| Windsurf | `windsurf` |
| Devin | `devin` |
| OpenCode | `opencode` |
| Antigravity | `antigravity` |
| GitHub Copilot | `copilot_cli` |
| Command Code | `commandcode` |
| Qwen Code | `qwen_code` |
| Kimi Code | `kimi` |
| VS Code (Local harness) | `vscode` |
| Grok Build | `grok_build` |
| OMP | `omp` |
| Pi | `pi` |
| Hermes | `hermes` |
| Qoder | `qoder` |
| Factory Droid | `droid` |
| Trae | `trae` |
| WorkBuddy | `workbuddy` |
| LM Studio | `lm_studio` |
| ZCode | `zcode` |
| DeepSeek Harness | `dsh` |
| FreeBuff | `freebuff` |
| Cline VS Code extension | `cline_vscode` |
| Cline in VS Code Insiders | `cline_vscode_insiders` |
| Cline in VSCodium | `cline_vscodium` |
| Cline in Cursor | `cline_cursor` |
| Cline in Windsurf | `cline_windsurf` |
| Kiro | `kiro` |
| Mastra Code | `mastracode` |
| Zed | `zed` |
| Amp | `amp` |
| MCPorter | `mcporter` |
| fx | `fx` |
| Junie | `junie` |
| Goose | `goose` |
| Kilo Code | `kilo` |
| Mistral Vibe CLI | `vibe` |

有些客户端要求最低发行版。`droid`、`dsh`、`kimi`、`qoder`、`trae`、`workbuddy` 和 `zcode` 要求 `rea-agents@6.5.0` 或更高版本。`freebuff` 要求 6.8.0 或更高版本；更早的发行版会把 `rea setup --client freebuff` 视为不支持的客户端而拒绝。`lm_studio` 要求 6.8.0 之后的发行版。`cline_vscode`、`cline_vscode_insiders`、`cline_vscodium`、`cline_cursor`、`cline_windsurf`、`kiro`、`mastracode`、`zed`、`amp`、`mcporter`、`fx`、`junie`、`goose` 和 `kilo` 要求 6.9.0 之后的发行版。`vibe` 要求 7.0.0 之后的发行版。Setup 从不通过检测自动选择 `mcporter`，因为 MCPorter 本身就会导入 setup 为其他客户端写入的注册项；请用 `--client mcporter` 选择它。

配置路径、配置文件、信任策略以及模式限制的变通方法见[客户端配置与故障排查](https://github.com/morluto/rea/blob/main/docs/getting-started/client-configuration.md)。

### Mistral Vibe CLI

`rea setup --client vibe` 会管理 `~/.vibe/config.toml`（或 `$VIBE_HOME/config.toml`）中一个具名的 `[[mcp_servers]]` stdio 条目。当 `rea` 在 `PATH` 中时，若要手动注册 REA：

```bash
vibe mcp add rea --transport stdio --command rea --arg mcp
```

Setup 只写入用户级配置（不写项目 `.vibe/config.toml`，也不写远程管理配置）。当 `config.toml` 中设置了 `enable_mcp = false`（或 `VIBE_ENABLE_MCP` 禁用了 MCP）时，Vibe 会阻止 MCP 工具和原生注册命令；setup 会拒绝报告可用的注册项，`rea doctor` 会解释其不可用的原因。详情与限制见 [Mistral Vibe CLI 配置](https://github.com/morluto/rea/blob/main/docs/getting-started/client-configuration.md#mistral-vibe-cli)。

### DeepSeek Harness

参见 [Cordis 补丁与启动器设置](https://github.com/morluto/rea/blob/main/docs/getting-started/client-configuration.md#deepseek-harness)。

### llama.cpp

llama-server 可以通过其原生 stdio MCP 配置启动 REA。这是手动连接，不是自动 setup 的客户端 ID。参见[本地模型设置](https://github.com/morluto/rea/blob/main/docs/getting-started/client-configuration.md#llamacpp)。

### 其他客户端设置

参见 [OpenCode、Grok Build 和 Grok Bot 设置](https://github.com/morluto/rea/blob/main/docs/getting-started/client-configuration.md#other-client-settings)。

## Hopper

Hopper 是独立的商业软件，有自己的许可证。其免费演示版有厂商设定的限制，付费许可证是可选的。REA 会复用任何检测到的安装，并在卸载期间保留 Hopper。

自动化的 Hopper 安装器支持 macOS 12+（受当前 Hopper 发行版的最低 macOS 版本约束），以及运行 Ubuntu 24.04+、Fedora 41+、Nobara 44+、Arch Linux、CachyOS 或 Omarchy 的 x86_64 主机。官方 Linux 包仅为 x86_64，因此 setup 不会在其他 Linux 架构上提供 Hopper；请在那里配置 [Ghidra](#ghidra)。REA 本身可运行在任何具有可识别 apt、dnf 或 pacman 包族的 Linux 发行版上；在这些发行版上，已有的 Hopper 启动器通过 `HOPPER_LAUNCHER_PATH` 选择。Ghidra 和 IDA 各有其提供程序特定的宿主要求；Windows 上的 Ghidra 使用

的[实验性 P0 边界](https://github.com/morluto/rea/blob/main/docs/providers/windows-ghidra-p0.md)。

Bazzite 使用 RPM 包，但 REA 不会在它上面自动安装 Hopper。因为 Bazzite 不在受支持的宿主列表中，setup 会跳过 Hopper 提议，无论是否安装了 Xvfb。Bazzite 记录了[用于安装 Linux 包的容器](https://docs.bazzite.gg/Installing_and_Managing_Software/Containers/)。如果使用容器，请对照上面的列表检查其发行版和架构。在该容器中安装 REA 和 Hopper，让它能访问你想分析的文件，并配置你的智能体在那里启动 REA。在依赖该工作流之前，请先验证安装和分析。

`rea doctor` 只检查健康状况；它不会提议安装 Hopper。安装请运行 `rea setup`。当输出被重定向或在容器镜像构建期间，setup 无法进行提示。要以无提示方式批准 Hopper 安装，请运行 `rea setup --yes --install-hopper`。

如果 Hopper 请求在 macOS 或 Linux 上失败，setup 结果的 `download` 字段会指出请求（`release_feed`、`package` 或 `public_key`）、其 `url` 以及观察到的结果 `kind`：带 `httpStatus` 的 `http_status`、`timeout`、`network`、`response_too_large` 或 `url_refused`。修复建议会指出相同的 URL 和结果。HTTP 404 或 410 表示文件缺失，立即重试不太可能有帮助；5xx、408 和 429 表示临时服务故障。状态码并不确立根本原因，也不保证重试一定成功。当发布者验证无法下载当前包时，doctor 和 Linux 启动会报告相同的请求和状态。

Hopper 元数据和包下载要求整条重定向链都使用 HTTPS；若重定向到 HTTP 或携带凭据的 URL，会在请求该目标之前被拒绝，且不会报告那些凭据。包下载在 30 秒内没有收到任何字节，或在 15 分钟内未完成时会失败，因此只要持续传输字节，慢速连接也能完成。发行元数据和发布者密钥保持 10 秒限制。`timeout` 失败会报告它触及的 `limit`（`stalled` 或 `deadline`）、其 `timeoutMs` 以及停止前收到的 `receivedBytes`。

在 macOS 上，获批的 setup 会下载官方 DMG，检查其公布的大小和摘要，验证应用包，然后原子性地安装到 `~/Applications/Hopper Disassembler.app`。随后 REA 会打开 Hopper，以便操作者选择演示模式或激活现有许可证。不会使用 Homebrew，也不需要管理员权限。

每个 Hopper 发行版各自声明最低 macOS 版本，因此 setup 计划在批准之前无法确认支持情况。Setup 会在下载 DMG 之前把本机 macOS 版本与发行元数据中的 `deployment_target` 比较，并在复制之前与签名应用的 `LSMinimumSystemVersion` 比较。如果本机较旧，setup 会以 `incompatible_host_version` 失败，给出两个版本，并且不安装任何内容。请更新 macOS，或自行安装支持该 macOS 版本的 Hopper 发行版并设置 `HOPPER_LAUNCHER_PATH`。已有的 Hopper 安装不会与当前发行版的最低版本要求进行核对。

REA 使用的 Hopper 启动器动作会从可执行文件创建文档；其支持的命令行接口不会附加到已打开的文档。当另一个活动的 REA 会话拥有相同的目标和加载器配置文件时，第二个会话会报告拥有者的运行 ID，而不会打开重复的文档。在 macOS 上，关闭拥有该文档的 REA 会话会释放此保护；Hopper 会让其文档保持打开。因此后续的 REA 会话可以为同一目标打开另一个文档。REA 目前不会识别、聚焦或复用该已有的 GUI 文档，受支持的启动器也未提供针对它的附加或复用动作。

REA 目前在 macOS 上拒绝已保存的 Hopper 数据库（`.hop`）目标，因为原生 `open database` 启动路径不会运行 REA 的桥接脚本。要用 REA 分析该程序，请选择其原始可执行文件作为目标并通过 Hopper 打开它；这会启动受支持的桥接路径。这不会恢复仅存在于数据库中的注释或分析变更。Linux 上的已保存数据库分析继续使用其受支持的演示启动路径。

Hopper 租约目录必须可读且归当前用户所有。REA 会在预留租约之前验证并保护已打开的目录。如果打开该目录因权限错误失败，诊断信息会指出路径和恢复步骤，同时保持其权限不变。请检查所有权和父目录访问权限，然后在你拥有的目录上恢复仅所有者可读写和搜索的权限（`0700`），再重试。

在受支持的 Linux 发行版上，获批的 setup 会在调用原生包管理器之前验证 Hopper 官方的 `.deb`、`.rpm` 或 Arch 包。在 apt 系统上，Hopper 的运行时依赖会以其自己的事务并使用 `--no-upgrade` 安装，因此 setup 不会把已安装的依赖列为升级目标。但如果 Hopper 包或 Python 库修复需要更新版本的包，apt 仍可能升级它。Arch 的 `pacman -S --needed` 仍会更新过时的依赖。
官方发行源会选择当前公开演示版，不固定版本。REA 会对照 Hopper 的稳定主指纹 `7C2D73BAFAF5B9A710A69DA1A26DF815099B1BCD` 验证包的分离 PGP 签名，然后检查签名包和已安装启动器与 `main_exe_hash` 一致。轮换的签名子密钥仍绑定到该主身份。发行源行本身没有 PGP 签名；doctor 将其显示版本标记为 `reported_release_version`，与经过身份验证的启动器身份分开。

即使包签名正确，其中的启动器哈希也可能与发行源不一致。REA 会在安装该包之前停止。报告此错误时，请包含发行版本、包格式以及诊断中的两个哈希。每种格式都需要各自的检查：Ubuntu DEB 匹配并不能证明 Fedora RPM 也匹配。

批准计划会包含调用方选择的缓存位置。获批的 setup 会把签名归档、公钥和发行元数据保留在 `${XDG_CACHE_HOME:-$HOME/.cache}/rea/hopper-releases/<launcher-sha256>` 下。空的 `XDG_CACHE_HOME` 会使用 `$HOME/.cache`。在验证新包的认证之后，获批的 setup 可以修复调用方拥有的损坏条目；先前的条目会作为 `<launcher-sha256>.backup-<id>` 保留在其旁边。普通的 doctor 和启动会拒绝损坏的证据，绝不隐式修复。对同一规范缓存条目的获批发布会共享一个由进程支持的租约。并发的 setup 会等待，而不移动另一个写入者的证据；替换失败时会尽可能恢复先前的目录，并报告任何保留的备份路径。读取或原生检查工具不可用，并不授权替换已有证据。
Doctor 和启动会为此证据进行离线使用认证；仅凭可编辑的摘要回执不能授权启动器。验证过程每个进程最多复用八个不可变的包证明，键为完整包、密钥、签名、包格式和预期启动器摘要。缓存文件的读取仍会检查身份和内容。在未保留证据的情况下，检查已有安装需要匹配的当前官方包和网络访问。成功的实时检查可以在重新计算启动器哈希后于该进程内复用；它不会写入持久缓存，也不声称先前观察到的发行版仍是最新版本。较旧的未缓存构建需要在发行源仅公开当前发行版时执行获批的更新。

REA 会在私有的 Xvfb 显示上运行受支持的演示构建，并为每个分析会话选择 Hopper 提供的演示模式；它不需要用户的桌面显示。无人值守的包管理器访问需要 `--yes --install-hopper`。如果宿主把 `/tmp/.X11-unix` 暴露为不可变挂载，REA 会先验证该冲突，然后使用非特权用户和挂载命名空间，仅在该目录上覆盖一个私有的 mode-1777 tmpfs。宿主的挂载和 `/tmp` 的其余部分保持不变；此回退方案绝不调用 `sudo`。`rea doctor --provider hopper --json` 会报告所选策略以及宿主和实际挂载的事实。

你不需要单独启动 `Xvfb :99` 服务器。REA 会启动并管理自己的显示。安装后，运行 `rea doctor --provider hopper --json` 并检查 `hopper-demo-runtime` 中的显示和 Python 问题。Setup 也会运行这些健康检查：安装包只是让提供程序可用的一步。

如果镜像构建以 `exit status 1` 结束，请立即阅读该摘要之前的 setup 输出，找出失败的步骤。在精简的 Ubuntu 镜像上，如果较早的层删除了包索引，请在 setup 之前运行 `apt-get update`。REA 的包安装命令不会刷新这些索引。

Hopper 还内嵌了 Python；仅靠 Python 可执行文件和标准库在 Ubuntu 上是不够的。获批的 setup 会检查 `/usr/bin/python3` 处的系统解释器，必要时安装与之匹配的 `libpython3.X` 包，然后验证其共享库可以加载。APT 会解析出具体的包（例如 Ubuntu 24.04 上的 `libpython3.12t64`）。Doctor 会在其 `hopper-demo-runtime` 检查的 `embedded_python` 详情中，把这些最新观察结果与私有显示诊断一并包含。检查失败保持为未知，而不会证明库缺失。请运行 `rea setup --yes --install-hopper` 来修复受支持的安装。此前提条件检查不会启动桥接，也不会验证在 Hopper 内配置的自定义 Python 解释器；该解释器需要自己匹配的共享运行时。自定义安装前缀或共享库 ABI 需要手动修复依赖。

当包管理器步骤失败时，setup 会报告失败的命令及其捕获的输出，从而可以区分包冲突和授权失败。Hopper 是可选的，因此 setup 仍会应用获批的客户端注册和技能，然后以 Hopper 失败报告 `needs_human`。在 Arch Linux 和 CachyOS 上，无版本号的兼容包 `zlib-ng-compat` 可能与 Hopper 带版本号的 `zlib` 依赖冲突。请自行解决包冲突、手动安装 Hopper 的官方包，或改用 Ghidra 等其他提供程序；安装 Hopper 后重新运行 `rea setup`。

如果 setup 无法完成资源释放，正常返回的结构化结果会报告 `needs_human`，并在 `cleanup.resources` 中包含由 `cleanup.reason` 指出的路径。抛出的类型化失败会在 `details.resources` 中报告相同的保留路径，并单独保留主要失败。无法指出资源的 reason 会保持明确，而不会从文本中猜测路径。对于保留 REA setup 宿主的进程内调用方，成功重试其 close 会更新原始失败的清理状态，并移除已释放资源的标签。自定义 `SetupHost` 实现必须把返回或抛出的清理错误绑定到其资源所有者，才能提供同样的实时恢复。无所有者的错误仍是未确认的快照：`runSetup` 不会观察之后对调用方端口的直接调用，也不会替换该端口的方法。

受支持的 Linux 演示版会把后续启动转发到其现有应用中，即使跨私有显示也是如此。因此，REA 会在协作的 REA 进程之间，为每个用户保留一个 Linux Hopper 应用。竞争的 CLI 或 MCP 会话会在 Hopper 启动之前收到拥有者的会话 ID，无论目标是相同还是不同。请通过该 MCP 会话切换目标，或在启动另一个会话之前关闭它。关闭拥有者会释放预留，并停止 REA 拥有的演示应用和私有显示；无头 Linux 演示版在 MCP 关闭后不会保留文档。其辅助进程会监视一个私有生命周期管道，因此拥有者崩溃或收到 SIGKILL 时也会停止这些子进程，而不依赖可复用的 PID 或进程名扫描。后续会话会在子进程清理后恢复已死拥有者的过期租约；如果 REA 本身被杀掉，私有运行时文件可能会残留。这不会附加到或接管手动打开的 Hopper 应用。由较旧 REA 版本遗留仍在运行的应用，仍必须在启动新会话之前关闭。

过期租约恢复是串行化的。如果恢复中断后留下了预留目录，诊断信息会指出该确切路径。请先停止 REA 会话，再移除该恢复目录并重试。

### 启动器路径与故障排查

在 macOS 上，REA 按以下顺序检查可执行的 Hopper 启动器：规范的系统应用、`rea setup` 安装在 `~/Applications` 下的规范应用，然后是 `/Applications` 和 `~/Applications` 中的其他 `Hopper*.app` 包。Homebrew cask 位置属于可选的 `rea doctor` 诊断；若要为 CLI/MCP 启动使用 Homebrew 安装的启动器，请把 `HOPPER_LAUNCHER_PATH` 设为 doctor 报告的路径。REA 在加载运行时配置时不会运行 Homebrew。
自动发现接受可执行的常规文件（包括文件符号链接），并跳过目录。
在 Linux 上，它优先使用可执行的 `/opt/hopper/bin/Hopper`，其次是可执行的 `~/.local/share/rea/hopper/bin/Hopper`，然后是 `/opt/hopper-v4/bin/hopper` 和 `/usr/bin/hopper`；若都不存在，`/opt/hopper/bin/Hopper` 仍作为诊断回退项。`rea doctor` 只按相同顺序检查当前平台的候选；其他平台没有自动候选。
`HOPPER_LAUNCHER_PATH` 会覆盖这些选择：

```bash
export HOPPER_LAUNCHER_PATH=/absolute/path/to/Hopper
rea doctor --provider hopper --json
```

Hopper 启动允许 120,000 毫秒用于启动、初始分析和经身份验证的桥接就绪。对于大型目标，请在启动 REA 的环境中把 `REA_HOPPER_STARTUP_TIMEOUT_MS` 设为 1 到 2,147,483,647 毫秒之间的十进制整数。CLI 和 MCP 使用同一设置；无效值会导致配置校验失败。在 MCP 中，`update_analysis_settings` 可以为下一次启动尝试设置 `hopper.startup_timeout_ms`，而无需重启 REA；已接受的工作会保留其预算，保留的清理仍必须完成。MCP 客户端自身的请求超时也必须留出足够时间。
`open_binary` 会在不等待原生提供程序就绪的情况下校验并选择目标。在 Hopper 启动期间，`binary_session.provider_operation_health` 会在 `launch` 阶段报告 `busy`；`analysis_activity` 描述桥接请求，在套接字就绪之前可能保持空闲。清理工作会在 `connection` 阶段报告 `busy`。

如果 macOS 拒绝 Apple Events，REA 会报告 `details.launch_rejection.boundary: "apple_events_authorization"`，并带有 `reason: "not_authorized"`、`responsibility: "client_or_disclaimed_runtime"`、`settings_pane: "privacy_security_automation"`、`entitlement_id: "com.apple.security.automation.apple-events"`，类别为 `unavailable`，且 `retryable: false`。辅助程序不会指出负责的进程，因此 `responsibility` 同时涵盖可授权的客户端和声明不承担 TCC 责任的客户端。
请在 **系统设置 → 隐私与安全性 → 自动化** 中允许 macOS 认定为 REA 负责的应用。有些 MCP 客户端（包括 Claude Desktop）声明不承担责任，因此 macOS 会把请求归因于 REA 运行时，例如 `node`；更改客户端的自动化设置无法授权该运行时。这种情况下，请从 macOS 可授权的客户端（例如 Claude Code 或终端）启动 REA。强化运行时应用需要 `com.apple.security.automation.apple-events` 权限，macOS 才会弹出提示；如果负责的客户端缺少该权限，请向其开发者请求添加。在授权改变之前，从同一个未授权客户端重试不会成功。当原生辅助程序在按字面接受参数之后报告完整的授权拒绝时，REA 会释放目标预留。在交接给应用之前，REA 会拒绝最终启动器路径或参数中的双引号、反斜杠或换行，并给出 `details.launch_rejection.boundary: "argument_encoding"` 以及受影响的来源/索引。请选择字面安全的启动器/运行时路径和加载器参数，或改用其他兼容的提供程序。REA 会保留原始文件名和证据：当准备好的镜像路径字面安全时，带引号的可执行文件名仍然可用；数据库路径本身必须可表示。其他失败的交接会保留所有权，直到确认文档关闭。如果超时的桥接稍后就绪，`close_binary` 会连接到该次运行，验证其身份，并请求关闭文档。一旦其监听器就绪，桥接会为首次连接和能力校验留出 30 秒。连接断开后，它会在同一宽限期内允许经身份验证的清理重连，然后释放 Hopper 的 Python 执行线程。初始分析不在此监听器宽限期内，经过身份验证的原生工作也不受其限制。超时并不确立文档已关闭，因此 REA 会保留未确认的所有权。请在桥接仍可用时重试关闭。

如果 Linux 启动器存在但无法启动，请检查其共享库：

```bash
ldd /absolute/path/to/Hopper | grep 'not found'
```

安装缺失的包，然后重新运行该作用域检查。Linux 演示会话需要 Xvfb、Python 3、X11 和 XTEST；获批的 setup 会在受支持的发行版上安装这些依赖。如有需要，请把 curl 安装器报告的可执行文件目录（通常是 `~/.local/bin`）添加到 shell 的 `PATH` 中。

REA 在需要时启动 Hopper。在 macOS 上，请在首次 CLI/MCP 操作或无人值守作业之前，在同一用户会话中完成其演示或许可证提示。如有需要，请手动打开 Hopper；其启动器也可以把该对话框带到前台。如果启动报告 `Cannot launch Hopper! Connection is invalid.` 或一直等待桥接就绪，请检查 Hopper 是否有待处理的演示、许可证或加载器对话框。完成该对话框后重试。如果 REA 报告 `cleanup_incomplete`，请在重新打开目标之前遵循下面关于保留资源的指导。

在 macOS 上，当 REA 桥接为活动的 MCP 连接提供服务时，Hopper 可能显示 `Executing Python Script...` 覆盖层。长期存活的 MCP 客户端可以在多个智能体回合之间保持该连接打开，因此分析调用结束后该覆盖层可能仍然可见；仅凭这一点并不能说明启动已停滞。REA 不会自动空闲关闭仍然连接的目标。调查完成后，若需要保留会话台账，请先导出 Evidence 包，然后调用 `close_binary`；设置 `snapshot_path` 可在关闭过程中保存与提供程序无关的分析快照。成功关闭会关停 REA 桥接并清除其覆盖层；REA 不控制 macOS Hopper 应用的生命周期。Hopper GUI 的 Cancel 按钮对此桥接的行为尚未验证；`close_binary` 是受支持的清理路径。

Hopper 会串行化分析请求。取消等待可能让提供程序的工作继续运行，会话会报告这一点。成功的反编译会被缓存，直到相关的重命名或注释使其失效。

分析和注释调用会绑定到活动目标的原生 Hopper 文档，即使 GUI 焦点改变或有其他文档使用相同的显示名称。请使用 `open_binary` 切换目标。字节读取会在段边界停止，并返回可读前缀以及 `complete: false`。文件偏移映射会检查反向查找和原始可执行文件边界；合成的外部符号内存没有原始文件偏移。对于 FAT Mach-O，偏移量指的是原始容器文件。结果会保留 Hopper 的镜像相对偏移、观察到的切片基址以及源可执行文件路径。
加载器选择会读取 Mach-O 容器头，包括单架构的 FAT 文件。对于 FAT32 和 FAT64 容器，REA 会校验架构表和选中的 Mach-O 头，准备一个私有的瘦镜像，并使用 Hopper 的原生 Mach-O 加载器加载它，而不是让 Hopper 隐式选择 FAT 切片。Hopper 读取的是 `open_binary` 为该会话接纳的切片，也就是其他工具和该会话 Evidence 所命名的同一切片；它不会重新对切片排序。对于 arm64 目标，接纳时优先选择基础子类型 0（普通 arm64），然后是 2（arm64e），再是 1（arm64v8），排序时忽略能力位，但保留原始子类型作为切片身份。这些切片的函数入口编码按 `--aarch64` 解码，优先于 Apple 的 arm64e.x1 变体（基础子类型 12）；后者仅在不存在首选子类型时才会被选中。REA 在复制切片时会检查整个源的 SHA-256；源身份和报告的偏移仍指向原始容器。当接纳无法选定一个切片时，请打开显式提取的瘦镜像；REA 不会猜测。
在 REA 的启动环境中把 `HOPPER_LOADER_ARGS_JSON` 设为字符串 JSON 数组，可覆盖推导出的 Hopper 加载器参数，例如 `["-l","Mach-O"]`。空字符串元素会被保留；不接受 NUL 字节。省略该设置或使用空数组时，使用推导出的参数。`rea setup` 会把显式选择的设置转发给受支持的注册项；请重启 MCP 服务器以应用变更。这些参数是 Hopper 特有的。FAT64 与 CPU 架构不同：FAT32 容器可以包含 64 位可执行镜像。此准备工作避免了在 Hopper 6.1.0-demo 上原生加载 FAT64 时观察到的 Raw Binary 加载器对话框。
准备好的镜像及其拥有的文档会一起关闭，包括在 MCP 退出时；如果文档关闭未得到确认，REA 会保留后备镜像并报告 `cleanup_incomplete` 及其路径。普通文档保留其现有的 MCP 退出行为。
启动截止时间会报告缺失的桥接就绪状态，并保留启动器的结果；辅助程序成功退出并不能证明加载器对话框已经完成。如果拥有的提供程序进程退出，请求失败会在 `details.launcher` 中保留观察到的退出码或信号以及有界输出。退出可能先于输出流关闭；`output_closed: false` 会明确保留这种不确定性。后续请求会保留已知的退出状态，而不是将其简化为套接字丢失。外部 GUI 的辅助程序退出并不能证明 GUI 本身已退出。
关于光标导航、字符串解码、符号名限制和正则匹配，参见 [Hopper 分析行为](https://github.com/morluto/rea/blob/main/docs/guides/native/native-investigation.md#hopper-analysis-behavior)。

关闭或切换目标会关闭其绑定的 Hopper 文档，关停 REA 的桥接并移除其临时套接字目录。macOS 的 Hopper 应用和无关文档保持打开；拥有的 Linux 演示应用会停止。`cleanup_incomplete` 结果会指出无法验证清理的资源。REA 会保留未解决的清理所有权以及任何已确认的关闭阶段。处理报告的失败后，请在同一连接上重试 `close_binary`。未确认的文档或进程清理会保留目标/应用租约，并阻止另一个客户端针对该拥有资源启动。一旦文档和进程关闭得到确认，即使临时文件清理失败，租约也可以释放。此时另一个客户端可以启动，但拥有该资源的客户端在再次启动之前必须完成其保留的清理。在经身份验证的桥接仍可用时，可以重试未确认的外部文档。启动超时后、清理期间首次成功握手时，同样会应用相同的身份验证和进程身份捕获。如果那个确切经过身份验证的进程退出（包括关闭请求正在进行时），REA 可以确认关闭。仅辅助程序退出是不够的，从未通过身份验证的应用没有经过验证的进程身份。如果没有匹配的桥接变得可用，请在结束拥有的 REA 连接之前，在 Hopper 中检查并关闭报告的文档。`close_binary` 会在同一连接的内存中保留 Evidence 和完整的 Unknown 历史。若要稍后继续，请在结束 REA 进程之前导出包；`reset_investigation(save_path)` 会创建检查点并显式清除这些记录。在保留提供程序清理期间，`binary_session.cleanup_pending` 保持为 true，且即使 `open: false`，提供程序健康状况仍然可见；仅凭该标志并不能确立清理成功。

### CI 中的 Hopper

REA 的无人值守 Linux 路径已针对 Hopper 提供的演示模式进行验证。该路径不需要付费许可证，REA 也不会读取、安装或自动化许可证凭据。已获许可的 Hopper 安装仍受支持，但许可证激活属于操作者自行负责的前提条件，而不是 REA setup 的一部分。

macOS 要求 Hopper 的首次运行 UI 在同一用户会话中

运行：在启动无人值守作业之前选择演示模式或激活现有许可证。因此，临时的 macOS 运行器需要预先配置好的用户会话，或有意的交互式引导步骤。

当 Hopper 在 CI 中无法启动时，请在失败的运行器中运行 `rea doctor --provider hopper --json`。结构化失败会区分私有显示依赖、不支持的演示对话框或构建、进程所有权冲突以及早期生命周期退出。一旦启动器身份验证成功，缺少首次运行对话框会被报告为 `demo_dialog_absent`，而不是构建或发布者拒绝。监视器默认等待 10 秒。当较慢的宿主需要更长的窗口时，请在启动 REA 的环境中把 `REA_HOPPER_DEMO_DIALOG_TIMEOUT_MS` 设为 1 到 2147483647 之间的正十进制毫秒整数。无效值会报告 `invalid_dialog_timeout`：错误会指出该设置、显示被拒绝的值及其来源、列出允许范围，并要求你修正该设置后重启 REA。
如果私有显示探测超时或被取消且其进程清理失败，REA 会保留该确切探测的所有者并报告 `cleanup_incomplete`。会话关闭会在释放其清理标记之前重试该探测；doctor 使用自己保留的资源作用域进行同样的重试。若探测超时但其进程已被释放，则仍属于普通启动诊断。请应用报告的修复建议，而不是暴露运行器的桌面、把许可证机密复制到日志中，或杀掉无关的 Hopper 进程。

## Ghidra

REA 会连接 Linux x64/arm64、macOS x64/arm64 或实验性 Windows x64 P0 上已有的 Ghidra 安装。它接受 Ghidra 12.x（>=12.2）以及该安装的 `application.java.min` 和 `application.java.max` 所声明的 64 位完整 JDK。JDK 报告的平台还必须映射到与宿主相同的原生反编译器目录：在模拟环境下运行的 JDK（例如 Apple 芯片上通过 Rosetta 运行 x86_64），或报告非宿主 `os.name` 的 JDK，即使它本身是可接受的 64 位完整 JDK，也会让 doctor 失败。请通过 `JAVA_HOME` 选择匹配的 JDK；在 JVM 选择的目录中添加另一个反编译器并不能满足这条经宿主校验的接纳规则。Ghidra 12.2 声明 JDK 25 或更高版本，且未设置上限。该桥接已用 Ghidra 12.2 和 JDK 25 验证。不接受 Ghidra 12.1：桥接会以 12.2 新增的四参数形式调用 `PrototypeModel.getStorageLocations`，而 12.1 只有三参数方法。若会话解析出的 `application.version` 为 12.2 且补丁号为 0，会记录已知提供程序缺陷 `ghidra-9996`：当 case 标签从大于零的偏移开始时，Clang `-O0` x86-64 的 switch 可能丢失跳转表流引用，导致反编译器输出错误。`12.2`、`12.2.0` 以及带后缀的 `12.2.0` 都会带有该缺陷。[Ghidra #9996](https://github.com/NationalSecurityAgency/ghidra/issues/9996) 已由提交 `c93917a622211349998f641de54cfdbe0e0e5bee` 关闭，并列入 12.2.1 里程碑，但 12.2.1 尚未发布。该限制在解析出的 `12.2.1` 上会解除，后续补丁版和后续次版本中也不存在。REA 的 switch 验证器使用 `-O2` 编译，因此不会检测到这种形态。每个被接纳的构建还都带有 `ghidra-10154`。[Ghidra #10154](https://github.com/NationalSecurityAgency/ghidra/issues/10154) 仍未关闭：仅由 `and #0xff` 限制范围的 AArch64 字节偏移 switch 会丢失跳转表，函数体在间接分支处停止。该报告的例子是一个优化后的 Swift 枚举 switch。REA 在 12.2 上用其表包含 256 个可读字节的 AArch64 ELF 对象复现了该指令形态。同一对象中由比较限制的字节 switch 仍可恢复。该问题没有修复提交，也没有

里程碑，因此该记录会保留在 `12.2.1` 以及所有其他被接纳的构建上，直到已知某个发行版清除了它。

每条记录只会附加到其声明范围适用的地方。`ghidra-9996` 适用于 x86-64 目标，`ghidra-10154` 适用于 arm64 和 arm64_32 目标；架构未知的目标会同时保留两者。编译器很少可被观察，因此它从不排除记录。输出不可能依赖跳转表或函数体恢复的操作（`read_bytes`、`search_strings`、`list_strings`、`list_names`、`list_segments`、`inspect_native_load_image`、`inspect_native_data_type`、地址查找、重命名和 `health`）不带有任何记录。

在 MCP 会话中，Ghidra 会话跨调用共享的限制只陈述一次。这些限制包括分析和检查点的注意事项、地址约定、PDB 状态、构建与缺陷记录以及类似的会话事实。每个结果都会用一条限制替换它们，该限制指出保留的会话上下文 Evidence，并在 `evidence_links` 中链接该记录。可用 `get_evidence_bundle`（`detail: "records"`、`filters.evidence_id`）读取它；导出的包会包含它。具有相同会话事实的结果会链接同一条记录。一次性 CLI 调用属于单次调用会话，会直接内联这些限制。

每个安装都必须包含宿主架构对应的原生反编译器，位于 `Ghidra/Features/Decompiler/os/<platform>/` 或对应的 `build/os/<platform>/` 目录中。Linux ARM64 使用 `linux_arm_64`。官方发行归档只为 Windows 和 Linux x64 提供原生二进制文件，因此在 Linux ARM64 上需按该发行版的[原生组件说明](https://github.com/NationalSecurityAgency/ghidra/blob/Ghidra_12.2_build/GhidraDocs/GettingStarted.md#building-native-components)进行构建。REA 通过检查文件自身的可执行头来验证可执行文件前提条件，因此为其他平台或架构构建的原生组件会因不兼容而被报告，而不会仅凭目录名被接纳；无法读取或无法识别的头则报告为未知。REA 不会构建或安装原生工具，也不会更改 Gatekeeper 的隔离设置。

该适配器提供 27 个只读操作：15 个清单/名称/搜索操作和 12 个函数分析操作。它们涵盖元数据、反编译、汇编、已解析调用、带类型的引用、交叉引用、函数档案、指令、恢复的数据类型、实测加载映射、已加载内存字节以及观察到的文件偏移。独立的加载镜像证明支持 DOS MZ、显式选择的 COM 以及显式原始二进制导入；PE 会返回测量结果，但证明状态为不支持。
打开 ELF 目标时，会在选择提供程序之前检查声明的程序头和节头表及其文件后备范围。超出 EOF 的声明会被拒绝，并给出其范围和实际文件大小，包括仅少一个字节的文件。这也会拒绝保留文件外声明的雕刻或故意损坏的副本；它们不会被当作完整的小程序呈现。声明无表的文件仍是有效输入，但受提供程序通道的约束。非活动头、零长度范围和 `SHT_NOBITS` 仅内存节不需要存储的负载字节。扩展计数来自第零节。该检查以不超过 64 KiB 的块流式读取头记录；它不会解码节名、复制负载，也不会施加元数据解码器的结构预算。通过该检查只确立物理范围一致性，不代表完整的函数发现、加载器有效性或运行时行为。现有的 ISA/ABI 检查仍然独立，包括有界无记录 MIPS 通道。
目标接纳会把可识别的 PE/NE/LE/LX 签名与读取器布局支持分开保留。与 DOS 头前 64 字节重叠的 Windows 头在本发行版中仍属于不支持的布局；它不会被报告为无效偏移。带有短可选头的 Tiny PE 文件还有额外的未验证加载器要求。非零的 Windows 头指针若没有可识别的签名，仍是未解析的候选，目标错误诊断中会附带独立验证的 DOS 事实；这些事实不能证明 Windows 头不存在。当非空重定位表在完整的 DOS 头内结束时，剩余的头字节属于 DOS 填充，因此那里的非零 dword 不是 Windows 声明。当前探测范围之外无法读取的签名会在应用该填充规则之前被请求读取。
在 Linux 和 macOS 上，`annotate_native_function` 还会原子性地编辑函数名称和/或入口注释并返回刷新后的分析；`set_address_name` 和 `set_addresses_names` 可为函数入口或任何其他已映射地址命名（创建或重命名其主标签），并返回逐地址的成功结果。这些会话元数据编辑不会改变可执行字节，并会在关闭时丢弃。GUI 控件需要 Hopper；Windows P0 保持只读。

Windows P0 在固定的本地 NTFS/ReFS 卷上接纳原生 x86、x86-64、ARMNT（Thumb-2）和 ARM64 PE 应用与 DLL、[DOS MZ 可执行文件](https://github.com/morluto/rea/blob/main/docs/providers/ghidra-dos.md)，以及显式选择的[原始 NMOS 6502 镜像](https://github.com/morluto/rea/blob/main/docs/providers/raw-binary.md#nmos-6502)（入口由调用方提供，位于文件偏移 0）。其他原始 CPU 系列在 Windows 上仍不受支持。npm 包自带原生 Job Object 所有权、受保护的私有运行时 DACL 以及基于句柄的路径接纳；无需单独安装附加组件。已验证的范围和限制见 [Windows Ghidra P0 指南](https://github.com/morluto/rea/blob/main/docs/providers/windows-ghidra-p0.md)。

在 REA 之外解压 Ghidra 并安装 JDK，然后导出绝对路径：

```bash
export GHIDRA_INSTALL_DIR=/absolute/path/to/ghidra_12.2_PUBLIC
export JAVA_HOME=/absolute/path/to/jdk-25 # optional if java/javac are on PATH
rea doctor --json
rea setup
```

在 macOS 上，[Homebrew 的 OpenJDK 是 keg-only](https://formulae.brew.sh/formula/openjdk)，系统 `java` 包装脚本可能无法使用它。请把 `JAVA_HOME` 设为所选 formula 的 `libexec/openjdk.jdk/Contents/Home`，例如 `/opt/homebrew/opt/openjdk/libexec/openjdk.jdk/Contents/Home` 或 `/usr/local/opt/openjdk/libexec/openjdk.jdk/Contents/Home`。请使用位于你的 Ghidra 安装所声明 Java 版本边界内的 JDK；当 `JAVA_HOME` 显式设置或 PATH 中的 JVM 正在运行时，REA 不会另选 JDK。在 macOS 上，当 PATH 启动器无法启动 JVM 时，它会尝试可执行的 Homebrew `opt/openjdk` 和已安装的 `opt/openjdk@<major>` 候选，优先选择宿主架构前缀以及每个前缀内无版本号的 formula。带版本号的别名会在 Ghidra 声明的 Java 边界内按主版本升序考虑；选中的可执行文件仍要经过常规的 Java 探测和接纳检查。REA 不会调用 Homebrew，也不会安装 JDK。失败的发现探测仍可在安装诊断中查看。Doctor 会区分 Java 命令缺失与命令运行后失败，并在所选运行时无法被接纳时保留有界的探测输出和任何已解析的属性。当配置通过但 Java 检查失败时，doctor 会探测其他已安装的 JDK（PATH 启动器，以及在 macOS 上的 `/Library/Java/JavaVirtualMachines`、`~/Library/Java/JavaVirtualMachines` 和 Homebrew，或在 Linux 上的 `/usr/lib/jvm`）。它会在修复建议和该检查的 `details.compatible_jdks` 中列出所有通过 Java 接纳检查的 JDK。它不会更改 `JAVA_HOME`。

在 Windows 上，请在 PowerShell 中配置现有安装：

```powershell
$env:GHIDRA_INSTALL_DIR = "C:\tools\ghidra_12.2_PUBLIC"
$env:JAVA_HOME = "C:\Program Files\Java\jdk-25"
rea doctor --json
rea providers --json
```

获批后，`rea setup` 可以配置受支持的 Windows 智能体并安装自带的 REA 技能。受管理的注册项使用选定的绝对 Node 或 Bun 运行时和 REA 入口脚本，即使 setup 是通过包运行器执行的也是如此。Hopper 安装在 Windows 上仍不可用。Setup 从不安装 Ghidra、Java 或 Python。它会保留智能体注册项中检测到的有效 Ghidra/JDK 设置。提供程序诊断见 [Windows Ghidra P0](https://github.com/morluto/rea/blob/main/docs/providers/windows-ghidra-p0.md)。

`rea mcp add` 会把选定的服务器启动器直接注册到客户端设置中。它不会获取包，也不会启动服务器。省略 `--command` 时，它会注册当前执行 CLI 的运行时和 REA 入口点。使用 `--agent` 选择客户端；混合选择时请重复该标志。未做任何选择时，REA 使用检测到的用户级客户端和 Amp；如果其他受支持的客户端都未被检测到，则选择它们完整的注册目录和 Amp。

REA 会保留已有的环境覆盖、客户端策略、对等服务器和无关设置。注册会在写入之前检查有效的客户端环境；若无效，会报告需要修复的字段。被改动的现有文件会获得私有备份。重复相同注册会保留该文件，不创建新备份。结果会报告确切的 `command` 和 `args`、每个选中客户端的有效作用域，以及已配置、未变、失败或未启动的结果。部分失败会返回非零状态，同时保留成功的客户端结果和恢复路径。

对 `rea setup` 同样支持的客户端进行用户级注册时，会使用该客户端的 setup 定义，因此适用同样的原生读取规则，doctor、更新和卸载会检查、刷新并移除它写入的内容。对于 Kilo Code，这指的是 Kilo 加载的最后一个用户作用域文件（依次为其配置根目录、`KILO_CONFIG`、`~/.kilocode`、`~/.kilo`，然后是 `KILO_CONFIG_DIR`）；相对路径的 Kilo 路径会因工作目录未知而报告为未解析。`KILO_CONFIG_CONTENT` 会作为 Kilo 的最高层读取，且从不编辑：当该值改变 `rea` 条目时，setup 会把 Kilo 报告为需要手动修复，而 doctor 会报告 Kilo 实际加载的注册项。当移除后另一层或该值仍会使某个 `rea` 条目生效，或暴露出不同的条目时，卸载不会改动任何 Kilo 文件。Gemini CLI 注册在以下情况下会失败且不写入：Gemini 的系统、默认或受信任工作区设置排除了 `rea`、使其不在非空允许列表中，或定义了优先级更高的不同 `rea` 条目。在 Windows 上，注册会拒绝写入运行中的应用可能覆盖的 Claude Desktop MSIX 配置，以及此进程的 MSIX AppData 重定向会改道的任何文件。
由于 `rea mcp add` 写入时没有批准步骤，它在更改 Claude Desktop 配置后会在 stderr 打印一条通知：正在运行的 Claude Desktop 可能从内存重写该文件并丢掉注册项，因此请完全退出它，重新运行 `rea mcp add`，然后再次启动它。JSON 报告不变。
fx 注册遵循 `FX_HOME`，当 fx 会拒绝该值，或其中包含 `.` 或 `..` 段（可能指向主目录）时，会失败且不写入。

`--no-global` 只写入项目级设置。包含 Amp 或其他没有项目存储的客户端的选择会在任何写入之前失败；请在单独的全局注册中选择这些客户端。受管理的 `rea setup` 仍可用于其受支持的客户端和其他 setup 任务。注册会把 Windows 启动器路径和参数作为数据保留。Windows ACL 隐私无法通过 POSIX 模式位验证；Fx 结果会区分请求的 Windows 模式与已验证的 POSIX 模式。受控的源码测试不能确立真实 Windows 客户端的行为。

当 `GHIDRA_INSTALL_DIR` 未设置时，doctor 和 Ghidra 提供程序还会在 `PATH` 中搜索 `ghidra` 或 `ghidraRun`，通过其真实路径解析选中的启动器，并且仅当该位置属于具有应用元数据和无头启动器的 Ghidra 树时才接受它。显式提供的 `GHIDRA_INSTALL_DIR` 始终优先，即使它无效；REA 会报告该错误，而不会悄悄选择另一个安装。此发现过程是只读的，不会执行 Ghidra 启动器。

Doctor 会校验平台、架构、Ghidra 12.x（>=12.2）应用版本、`support/analyzeHeadless` 或 `support/analyzeHeadless.bat`、安装的 Java 主版本范围、64 位 JDK 位数以及 `javac`/`javac.exe` 是否存在。它还会检查报告的 JVM `os.arch` 和 `os.name` 是否映射到为宿主验证过的同一原生反编译器目录；无法识别的报告架构或非宿主操作系统会被拒绝。通过辅助环境 JVM 选项变量等方式对这两个属性所做的 LaunchSupport 覆盖，会在启动时被拒绝。`JDK_JAVA_OPTIONS` 参数文件（`@file`）会按 Java 启动器的 argfile 引号、注释和续行规则展开，并用同样的检查进行审查。读取器接受常规 UTF-8 文件，保留失败的描述符清理，并把每次启动接纳的所有文件内容和准备好的环境限制在 64 KiB。无法读取、超大或嵌套的 `@` 引用会在分析 JVM 启动之前被拒绝。验证过的字节会快照到拥有的运行时根目录下，因此后续辅助程序和该分析 JVM 不会重新打开可变动的调用方文件。重复引用共享该次启动的快照；不会跨启动缓存任何实时状态。`JAVA_TOOL_OPTIONS` 和 `_JAVA_OPTIONS` 不会展开 `@file` 记号，因此对它们仍做字面记号检查。
当 Java 是通过 `PATH` 找到的，setup 会记录观察到的 JDK 主目录，以便 GUI MCP 客户端不依赖偶然的 shell 路径。调用方选择的 `JAVA_HOME` 写法在解析到该观察到的 JDK 时会保留。在 macOS 上，发现的 Homebrew Cellar 主目录只有在两者解析到同一 JDK 时才会使用 formula 的稳定 `opt` 别名。Java 检查会把 JVM 报告的主目录保留为证据。Setup 会在其计划中显示每个确切的环境条目，仅在批准后写入，并且从不下载、安装、升级或修改 Ghidra 或 Java。

安装检查会从 `Ghidra/application.properties` 中的 `application.version` 和 `application.release.name` 推导私有配置目录的身份。该目录的版本写法遵循 Ghidra 的规则（例如 `12.1.0` 变为 `12.1`），而报告的提供程序版本保留原始值。启动器使用该检查得到的坐标；它不会重新读取属性，也不会根据解压文件夹的名称猜测。如果该身份缺失、格式错误或作为单个路径组件不安全，启动器会在准备其 home/cache/config/temp 目录或启动 Java 之前失败。客户端可能已经分配了私有运行时/端点资源和目标快照；现有的启动失败清理仍然适用。请恢复所选发行版的属性文件，而不是重命名其安装文件夹。检查会跟随所选属性的符号链接，只接受常规文件，并在 REA 的资源预算下把元数据负载限制为 1 MiB。最后一次单字节探测会检查文件是否增长。这不是 Java Properties 格式的限制。读取会保留 Ghidra 的 Latin-1 字节映射，并检查描述符和所选名称是否发生变化。权限失败和资源拒绝会保持明确；在该所有者接纳另一次检查之前，失败的描述符清理必须成功。
原生反编译器兼容性检查会跟随选中的可执行文件符号链接，并通过同一描述符所有者最多读取前 4096 字节。它会检查完整范围和所选名称是否发生变化，而不读取其余内容。无法读取或无法识别的头会使兼容性保持未知；诊断会保留读取失败信息。取消和不完整的清理会作为失败传播，失败的清理会保留确切描述符以供重试。该坐标只选择 REA 的会话私有配置目录，而不是安装目录或现有的用户配置目录。

每个已验证的会话都使用临时项目和隔离的 home/cache/config/temp 路径。默认情况下，REA 传入 `-readOnly`、`-deleteProject`，使用 Ghidra 的默认分析设置，并通过 `-scriptPath` 将其打包的 Java 桥接加载到新的临时项目中；可选的[现有项目复用](#reuse-an-existing-ghidra-project)只会打开一个拥有的副本。Linux 和 macOS 使用仅限当前用户的本地桥接套接字和描述符。项目保留在选定的临时目录下。如果其 Unix 套接字路径名会超过宿主的字节限制，REA 会在 `/tmp` 下分配一个单独的仅所有者可访问的套接字目录，并在关闭、取消或失败时移除它。诊断信息会保留实际端点和这两个拥有的目录。
在 Linux 和 macOS 上，REA 使用 Ghidra 自带的 LaunchSupport 配置直接启动检查过的 JVM。Apple 平台的 shell 包装脚本会向所有权检查隐藏其环境，因此保留这些包装脚本会妨碍启动期间经身份验证的进程组取消。如果所有权仍无法验证，REA 会报告原因并保留进程监管器和私有运行时，而不会移除活动提供程序下的文件。当回滚期间收到取消时，启动过程会保留观察到的启动失败。生产者取消会把调用方的确切原因与 LaunchSupport 警告和清理失败分开保留。失败的回合会保留原始进程所有者，以便之后重试清理。实验性的 Windows 传输使用经过身份验证的 IPv4 回环，带有私有的原生所有 bearer 描述符和 Job Object 进程所有权。

在默认的全新导入模式下，操作只有在默认自动分析完成后才开始。`open_binary` 会选择并校验目标/提供程序绑定；它不会等待 Ghidra 导入和自动分析。第一个由 Ghidra 支持的查询会惰性启动该工作。提供程序启动截止时间默认是 330,000 毫秒，用于导入、分析、桥接和健康就绪。大型二进制文件可能需要更多：请在服务器环境中把 `REA_GHIDRA_STARTUP_TIMEOUT_MS` 设为 1 到 2,147,483,647 毫秒之间的整数。未设置时使用默认值；提供空值、无效值或超出范围的值会导致配置校验失败。当截止时间过去时，`provider_timeout` 错误会指出 `REA_GHIDRA_STARTUP_TIMEOUT_MS` 以及实际应用的截止时间。在全新导入模式下，它还会建议对占用大部分时间的分析器使用 `REA_GHIDRA_DISABLED_ANALYZERS`，并建议下面提到的 Program 复用选择；在现有项目模式下，它会省略这些导入和分析器建议。REA 会解析提供的配置环境，并把截止时间传给每个提供程序客户端；启动失败由触发它的查询返回，而不会暴露部分分析结果。启动超过截止时间后，同一会话中的后续查询会立即返回该失败，而不会再次导入，直到有效截止时间改变，或 `close_binary` 和 `open_binary` 启动新会话。该截止时间与 MCP 传输初始化以及客户端对单次工具调用的截止时间相互独立。即使 Ghidra 能在其启动截止时间内完成，客户端也可能更早超时。客户端选项和关闭/重开恢复流程见 [Ghidra 首次查询截止时间与恢复](https://github.com/morluto/rea/blob/main/docs/reference/mcp-contracts.md#ghidra-first-query-deadlines-and-recovery)。

330 秒的默认值可以在正在运行的 MCP 服务器上通过 `update_analysis_settings` 设置 `ghidra.startup_timeout_ms` 来更改。下一个启动提供程序的可接受操作会使用该值；已接受的启动会保留其原始预算。在另一个 shell 中更改环境变量，或关闭并重新打开二进制文件，都不会改变该服务器已经读取的启动配置。
若要通过 CLI 重试并给出 30 分钟允许时间，例如：

```sh
REA_GHIDRA_STARTUP_TIMEOUT_MS=1800000 rea analyze /absolute/path/to/app.exe --provider ghidra --json
```

对于 MCP，请更新运行时设置，并在下一次启动尝试之前解决任何保留的清理。必要时遵循错误中的关闭/重开指导；设置更新不会清除清理阻塞项。若改为更改启动环境，请先导出有用的 Evidence，关闭二进制文件并解决任何清理失败，更新客户端的 REA 服务器启动配置，然后重启 REA 并重新连接。请让启动加上查询的时间落在客户端自身的工具调用截止时间内；运行时更新不会改变该截止时间。在默认的全新导入模式下，每次新的启动尝试都会重复导入和分析；更小的结果请求不会减少这一前提条件。更大的时间允许量并不会提高 JVM 堆上限，也不保证完成。请为机器保留适当的[堆与宿主 CPU 控制](#ghidra-heap-and-cpu-controls)。

对于针对大型二进制文件重复执行的 CLI 命令，请显式选择分析后的 Program 保留在何处：

- [自有 Program 检查点](#automatically-checkpoint-an-owned-ghidra-program)（`REA_GHIDRA_CHECKPOINT_DIR`）会在 Linux/macOS 上为受支持的 Stock 原生 ELF、PE 和 Mach-O 导入自动保存已完成的分析。初始分析必须完整完成一次；后续调用会在不进行自动分析的情况下恢复已保存的 Program。此模式排除分析覆盖设置。若需要自定义分析，请复用已按所需设置分析过的项目，而不是为了启用检查点而丢弃那些选择。
- [现有 Ghidra 项目](#reuse-an-existing-ghidra-project)（`REA_GHIDRA_PROJECT_PATH`，需要时配合 `REA_GHIDRA_PROGRAM_NAME`）会复用已在 Ghidra 中分析并保存的 Program。REA 会在不进行自动分析的情况下打开一个私有副本，并保持调用方的项目不变。

请在每次 CLI 调用的环境或 MCP 服务器注册项中配置该选择，然后重启该服务器。正在运行的 MCP 会话已经在多次查询之间复用其 Program。`--snapshot` 缓存的是 REA 查询结果，而不是分析后的 Ghidra Program：某个查询若不在该快照中，仍然需要提供程序启动。两种复用模式都不会继续未完成的初始自动分析，也不会消除其首次运行的时间与内存需求。

一个会话恰好包含一个导入的 Program；当 Hopper 和 Ghidra 都支持该目标时，请使用 `provider_id: "ghidra"`、`--provider ghidra` 或 `REA_ANALYSIS_PROVIDER=ghidra`。一个持久反编译器归该 Program 所有，串行队列会把 Ghidra API 调用保持在拥有该 Program 的线程上，且队列长度不固定。操作会一直运行到产生结果、调用方取消或提供程序关闭；没有固定的单操作或响应大小上限。取消已经在运行的操作会停止 Ghidra 会话，因此某个函数的反编译若超过 MCP 客户端的截止时间，整个导入都会作废。`REA_GHIDRA_DECOMPILE_TIMEOUT_SECONDS`（1 到 2,147,483 的整数；默认缺省，即反编译不受限制）则会限制每次原生反编译。该上限可避免 Ghidra 的带符号 32 位秒到毫秒转换发生溢出。客户端仍必须支持覆盖启动、该限制和操作余量的截止时间。Ghidra 会停止那一次反编译，并为下一个请求启动新的反编译器进程。`analyze_function` 仍会返回该函数的汇编、引用和基本块，但伪代码、`native_api` 和 `native_value_flow` 不可用，原因为“超过了 N 秒限制”，且该档案不会保存到分析快照中。`procedure_pseudo_code` 会以 `provider_timeout` 和该消息失败；其他 Ghidra 工具仍然可用。如果调用方在超时处理期间也取消，会话仍会关闭，消息会说明这一点。会话复用针对的是活动的 MCP 或库会话；独立的 CLI 命令在完成时仍会关闭自己的会话，因此其超时会在新调用中指明 `REA_GHIDRA_DECOMPILE_TIMEOUT_SECONDS`。在 MCP 中，`ghidra.decompile_timeout_seconds` 可以为现有 Program 上新接受的操作覆盖启动值；显式的 `null` 会移除该截止时间。瞬时超时不会被缓存，因此同一函数可以在更新后重试。参见[分析设置与恢复](https://github.com/morluto/rea/blob/main/docs/reference/limits-and-recovery.md#runtime-settings-through-mcp)。
由 `rea setup` 推导的 Codex/Kimi 注册项会把选定的启动值作为单次反编译估计加入工具截止时间；运行时更新不会改变该注册项。批量调用可能需要为每个尝试的函数加上列表和文件工作留出该限制；请为工作负载选择客户端截止时间、拆分批次、使用 `decompile_all` 的 limit/resume，或减少 `trace_native_values` 的 `max_functions` 以选择更少的串行反编译。Ghidra 自身的交互式默认值是 30 秒。未解析的计算调用保持未知，引用类别来源会被保留，提供程序特定的伪代码绝不会被当作原始源码或与 Hopper 等价的文本。

### macOS 原生反编译器缺失

如果 `rea doctor --json` 在 macOS x64 或 arm64 上报告 `native_decompiler` 缺失，说明官方发行归档没有附带 macOS 反编译器。Ghidra 12.2 的 `ghidra_12.2_PUBLIC_20261016.zip` 只包含 `os/linux_x86_64` 和 `os/win_x86_64`，这与 [#7018](https://github.com/morluto/rea/issues/7018) 和 [#7019](https://github.com/morluto/rea/issues/7019) 中跟踪的缺口相同。该归档包含反编译器源码。对于 Ghidra 12.2，你可以使用现有的 Xcode Command Line Tools、`make` 和 `bison` 手动构建该可执行文件：

```bash
cd "$GHIDRA_INSTALL_DIR/Ghidra/Features/Decompiler/src/decompile/cpp"
make ghidra_opt
decompiler_dir="$GHIDRA_INSTALL_DIR/Ghidra/Features/Decompiler/os/mac_x86_64"
mkdir -p "$decompiler_dir"
test ! -e "$decompiler_dir/decompile" && test ! -L "$decompiler_dir/decompile" &&
  install -m 755 ghidra_opt "$decompiler_dir/decompile"
rea doctor --json
```

复制步骤要求目标不存在，并会保留已有的反编译器。此方法专用于 macOS x64：[Ghidra 12.2 的 Makefile](https://github.com/NationalSecurityAgency/ghidra/blob/Ghidra_12.2_build/Ghidra/Features/Decompiler/src/decompile/cpp/Makefile) 在 Darwin 上会显式选择 `-arch x86_64`。若使用 Gradle 构建，请遵循对应发行版的[原生组件说明](https://github.com/NationalSecurityAgency/ghidra/blob/Ghidra_12.2_build/GhidraDocs/GettingStarted.md#building-native-components)。REA 接受 `os/<platform>/` 或 `build/os/<platform>/` 下匹配的可执行文件；它不会在 setup 或诊断期间构建该组件。

### macOS arm64 原生反编译器

在 Apple Silicon 上，同样的源码构建可通过显式覆盖完成；无需修改 Makefile，也不需要 Rosetta。[Ghidra 12.2 的 Makefile](https://github.com/NationalSecurityAgency/ghidra/blob/Ghidra_12.2_build/Ghidra/Features/Decompiler/src/decompile/cpp/Makefile) 中的 Darwin 块仍固定为 `-arch x86_64` 和 `OSDIR=mac_x86_64`，但 `ARCH_TYPE` 和 `OSDIR` 是普通的 make 变量，命令行赋值会为每条编译和链接规则替换它们：

```bash
cd "$GHIDRA_INSTALL_DIR/Ghidra/Features/Decompiler/src/decompile/cpp"
make ghidra_opt ARCH_TYPE="-arch arm64" OSDIR=mac_arm_64
decompiler_dir="$GHIDRA_INSTALL_DIR/Ghidra/Features/Decompiler/os/mac_arm_64"
mkdir -p "$decompiler_dir"
test ! -e "$decompiler_dir/decompile" && test ! -L "$decompiler_dir/decompile" &&
  install -m 755 ghidra_opt "$decompiler_dir/decompile"
rea doctor --json
```

已在 macOS 26.3 arm64 上的 Ghidra 12.2 配合 Apple clang 21 验证：构建产出了 Mach-O arm64 的 `ghidra_opt`，doctor 检查 `ghidra-native_decompiler` 转为健康，并报告“reports mach-o arm64, which matches darwin/arm64”，且对 arm64 Mach-O 运行 `rea decompile` 时通过无头提供程序返回了反编译的 C 代码。make 步骤不需要 JDK，只有 Ghidra 提供程序才需要。Darwin 块还会设置 `ADDITIONAL_FLAGS=-mmacosx-version-min=10.6 -w`，Apple clang 21 接受该设置。如果你的工具链拒绝该部署目标标志，请用 `ADDITIONAL_FLAGS="-w"` 重试 make。

### 自动为拥有的 Ghidra Program 建立检查点

在 Linux/macOS 上，请通过绝对存储目录启用：

```bash
export REA_GHIDRA_CHECKPOINT_DIR=/absolute/rea-checkpoints
rea decompile /absolute/target/app --procedure entry --provider ghidra --json
```

请在 MCP 服务器环境中使用同一设置。CLI 和 MCP 共享提供程序拥有的实现。首次成功分析会把完整的 Program 保存为打包的 `.gzf`。后续进程会在使用 `-noanalysis` 的私有临时项目中恢复其名称、注释、类型和分析。正常关闭会保存元数据变更；未发生变化的查询不会重写检查点。该工作流绝不会执行目标可执行文件。

对于智能体，`open_binary` 会公布此启动设置。选择 Ghidra 后，默认的 `binary_session` 摘要会在提供程序的 `capabilities[].shared_limitations` 中报告已启用或临时模式。成功的原生结果会说明初始分析是新建的，还是恢复了经过验证的打包 Program。不需要单独的保存/恢复工具，也不需要运行时更新分析设置；启用检查点模式需要启动环境并重启 MCP。

存储按目标 SHA-256 和分析配置文件身份（包括受支持的 Ghidra 版本）分隔。同一路径下字节完全相同的可执行文件可以复用该 Program。只有 REA 拥有的 Program 才会建立检查点。调用方选择的现有项目保留其下面单独的只读工作流。

多个会话和并行 CLI 命令可以同时使用同一个已建立检查点的目标。每个会话都会把打包的 Program 恢复到自己的私有项目中，因此查询从不必等待另一个会话。两个会话若都打开尚无检查点的目标，会各自分析它；先完成的会话发布初始检查点，另一个会话保留自己的分析，不会发布第二份副本。

保存不会合并。会话只会保存到自己启动时所用的检查点上，并且仅在其发布期间持有该检查点的套接字租约。当另一个会话先保存时，较晚会话的 `close_binary` 会以 `cleanup_incomplete` 失败，其修复说明会指出编辑未保存，且当前检查点保持不变。该拒绝对该会话是永久性的：再次调用 `close_binary` 可丢弃其编辑并释放会话，然后重新打开目标并重新应用这些编辑。该次关闭会成功，并把 `result.checkpoint` 设为 `{"status": "discarded", "reason": "superseded", "directory": ...}`；若提供了 `snapshot_path`，还会同时给出快照回执，因此丢弃会被记录，而不是悄无声息。只有释放这些编辑的那次关闭才会报告它。如果该次关闭的后续清理步骤失败，关闭会报告 `cleanup_incomplete`，并在 `details.partial_observation.checkpoint` 中给出同一对象，其重试不会返回第二次报告。在该次关闭之前，对另一目标执行 `open_binary`、打开应用资源、`reset_investigation` 以及外部变更都会以 `capability_unavailable` 拒绝，而不会在未报告的情况下释放这些编辑；请先调用 `close_binary`。若要避免该拒绝，请一次只由一个会话对一个目标进行编辑。

两个相关的拒绝并非配置故障，且会保持检查点完好。如果会话选定的检查点在其 Ghidra 进程恢复它之前已被替换，或其初始分析被另一个会话保存的编辑抢先，会报告 `capability_unavailable` 并带有 `retryable: false`；请重新打开目标。某次保存若在整个保存等待期内都在等待另一个会话的发布，会指出该会话。启动期间会报告可重试的 `capability_unavailable`；在 `close_binary` 期间则会报告 `cleanup_incomplete`，并带有 `recovery.kind=retry_cleanup`，同时保留会话及其编辑。请重复该调用。

保存等待默认是 30,000 毫秒。请在启动 REA 的环境中把 `REA_GHIDRA_CHECKPOINT_SAVE_WAIT_MS` 设为 50 到 600,000 毫秒之间的整数，以更改 `close_binary` 或启动时首次保存等待另一个会话发布的时间。下限是对租约进行一次 50 毫秒轮询；上限是十分钟，超过该时间仍持有的租约属于停滞的发布者，而不是正在进行的保存。REA 在启动时读取该值，每个会话保留其打开时所用的边界，因此更改需要重启；`update_analysis_settings` 不会更改它，`inspect_analysis_settings` 也不会列出它。忙碌拒绝会指出该控制项、应用的值、该值来自默认值还是启动环境，以及允许范围，并把它们作为环境的 `details.limit` 报告。空值、格式错误或超出范围的值不会回退到默认值：`rea doctor` 和注册验证会报告它，REA 仍会启动，而带检查点的 Ghidra 会话会以 `configuration_invalid` 拒绝打开，直到该值被修正。没有检查点的会话从不应用该等待。该控制项只会延长本会话的等待；它不会缩短另一个会话的保存。它也无法让 MCP 客户端等待更久：客户端自身的请求截止时间是独立且 REA 未知的，因此请让等待时间低于它，否则客户端会在关闭仍在继续时放弃。强制停止（例如取消请求而使关闭升级）会结束等待且不发布。

该目录保留当前清单和打包的 Program。发布会先写入并同步新的打包文件，然后原子性地替换清单；被取代的文件会在发布后移除。保存失败会保留先前的检查点和活动会话以便重试。请修正报告的存储问题，然后再次调用 `close_binary`；上面描述的保存被拒绝的情况例外，那种情况下重试会丢弃。不完整的清理会保留其所有者。损坏、格式错误或被改动的检查点会明确失败，而不会回退到全新导入。请保留该目录并修复它，或显式选择新目录以从头开始。

恢复只能到达**最后一次成功保存的检查点**。取消、进程失败或被终止的 CLI 可能丢失后续编辑；未完成的首次自动分析无法中途继续。这不会恢复整个 REA 调查，也不承诺宿主崩溃后的持久性。工作项目仍然是临时的。打包 Program 的导入、校验和与保存会消耗与 Program 大小成正比的磁盘空间和时间；保存会在首次分析之后运行一次，之后仅在 Program 发生变化时再次运行。

此初始模式在 POSIX 上支持 Stock 原生 ELF、PE 和 Mach-O 导入。Windows、特殊的固定加载器配置文件、已提交的 ELF 镜像基址（MIPS32 共享镜像通道）、调用方选择的 `.gpr` 项目、语言/分析器覆盖、分析种子以及额外分析扩展在此设置下不被接纳；请取消该设置以使用其现有工作流。检查点目录必须仅当前用户可访问。

REA 分析快照仍是独立的不可变查询结果。初始分析具有绑定到目标和分析配置文件的稳定代次：发布其首个检查点既不会替换活动的 MCP 会话，也不会使其初始快照失效。后续保存的状态会绑定其内容摘要，因此被编辑的检查点可能要求重新打开，而不依赖较旧的 `--snapshot`。在实时元数据变更之后导入和保存快照仍与以前一样不可用。完整的 Evidence 会在其分析配置文件中保留检查点目录和代次；恢复读取还会报告打包文件的路径和已验证的摘要。返回的注意事项会区分恢复的数据库状态与全新分析。

请用现有的 Ghidra/JDK 安装运行 `npm run verify:ghidra:checkpoints`，以验证全新的 CLI/MCP 进程、名称/注释/类型保留、竞争会话、损坏拒绝以及显式恢复。`npm run verify:ghidra:type-edits` 会验证调用方定义的类型和函数签名、其拒绝情况以及在新进程中从检查点恢复的情况。生命周期测试夹具分别覆盖保存失败/重试以及检查点最终确定期间的取消。

### 复用现有 Ghidra 项目

对于重复调查，请通过 `REA_GHIDRA_PROJECT_PATH=/absolute/projects/app-analysis.gpr` 选择一个已展开的本地项目标记。CLI 和 MCP 都使用这个共享选择。`REA_GHIDRA_PROGRAM_NAME` 会在项目根目录中选择一个确切的程序；省略时默认使用所选目标的文件名。路径、glob 和命令标志都不是程序名。匹配的 `.rep` 目录必须存在；请先用 Ghidra 还原 `.grez` 归档。

对于 `.gzf` 打包程序，请先将其导入到调用方选择的现有目录中的新 Ghidra 项目。打包程序不是 `.grez` 项目归档：

```bash
"$GHIDRA_INSTALL_DIR/support/analyzeHeadless" "/absolute/new-project-directory" "new-project" \
  -import "/absolute/program.gzf" -noanalysis
```

用 `REA_GHIDRA_PROJECT_PATH` 选择生成的 `new-project.gpr`。如果导入的程序名与所选目标的文件名不同，请把 `REA_GHIDRA_PROGRAM_NAME` 设为 Ghidra 导入时报告的名称。随后 REA 会打开自己的只读项目副本；它不会导入该打包程序。

```bash
export REA_ANALYSIS_PROVIDER=ghidra
export REA_GHIDRA_PROJECT_PATH=/absolute/projects/app-analysis.gpr
export REA_GHIDRA_PROGRAM_NAME=app
rea decompile /absolute/target/app --procedure entry --provider ghidra --json
```

请在 MCP 服务器环境中设置相同变量并重启/重新连接；`open_binary` 仍会选择原始目标文件。`rea setup` 会在保存的注册项中保留这些显式设置。项目设置缺省时，全新导入仍是默认方式。此路径在 POSIX 上支持原生 ELF、PE 和 Mach-O 程序，无需提供程序固定的导入准备；Windows、raw/DOS/DOL 以及特殊的固定语言导入配置文件仍需全新导入。

REA 只会为选中的 `.gpr`/`.rep` 对生成指纹，将其复制到拥有的运行时中，对照已提交的分析配置文件验证复制的内容，并运行 `-process <program> -noanalysis -readOnly`。Ghidra 永远不会打开或保存原始数据库；REA 只会为生成指纹和复制而读取选中的文件。此模式不会复制无关的兄弟项目、重新运行修复脚本，也不接纳桥接数据库编辑。清理会移除拥有的副本。
桥接会检查程序记录的导入 SHA-256 是否与被接纳的目标摘要一致。记录摘要不可用或格式错误会报告为未验证身份，与已知不匹配不同；两者都不会接纳该程序或触发全新导入。请选择匹配的目标，或显式配置不同的项目或程序。源项目的变更也会导致接纳失败；在有意更改后，请重新打开目标以解析新的配置文件。

配置文件会记录调用方路径、解析后的项目/名称、程序以及内容指纹。原始分析设置和完整性仍为**未知**；先前的注释或编辑属于调用方项目状态，而不是 REA 的新发现。对于受支持的头选择 MIPS ELF 目标，配置文件还会绑定所选目标的 ELF 元数据；它并不声称已保存的项目使用了全新导入的 MIPS 通道。记录匹配的导入摘要并不表示数据库未被编辑。因此，调用方和被调用方的覆盖情况仍为未知。存在已知遗漏的单向查询仍为部分结果，并会报告未知的项目历史。观察到的调用边仍然可用：可以到达观察到的调用方或被调用方的路径，但当项目先前的分析无法确立完整性时，缺失的路径即为未知。
保存的 REA 种子/分析器报告在保留的源 Evidence 中仍是历史事实；它们不会被解释为本会话应用过的覆盖。项目内容参与快照身份，因此不同的项目状态无法复用同一配置文件的缓存观察结果。

如果缺少函数选择器，请使用 `list_procedures` 或 `search_procedures` 检查所选项目中观察到的清单。缺少条目并不能证明可执行文件中不存在该函数。若要显式与全新导入比较，请在不设置 `REA_GHIDRA_PROJECT_PATH` 和 `REA_GHIDRA_PROGRAM_NAME` 的情况下启动另一个 REA 进程；全新分析不会包含所选项目的注释。

若要显式准备一个新项目，请在你拥有的新目录中使用现有的 Ghidra 安装（这会写入该项目；REA 不会替你保存）：

```bash
mkdir /absolute/new-projects
GHIDRA_HEADLESS_MAXMEM=1536M JAVA_TOOL_OPTIONS=-XX:ActiveProcessorCount=2 \
  "$GHIDRA_INSTALL_DIR/support/analyzeHeadless" /absolute/new-projects app-analysis \
  -import /absolute/target/app -analysisTimeoutPerFile 600 -max-cpu 2
```

在选择项目之前，请确认准备工作已成功完成。准备时间、磁盘复制/指纹生成、引擎启动和客户端截止时间是彼此独立的开销；复用项目可避免导入/分析，但不能避免所有启动开销。请使用适合目标的[堆/CPU 控制](#ghidra-heap-and-cpu-controls)。

### Ghidra 导入语言与分析种子

Ghidra 会从可执行文件头检测语言。若要设置语言（例如 Borland C++ PE 镜像）：

```bash
export REA_GHIDRA_LANGUAGE_ID="x86:LE:32:default"
export REA_GHIDRA_COMPILER_SPEC_ID="borlandcpp"   # optional; requires a language
```

REA 会传入 `-processor`/`-cspec`，对照安装的 `.ldefs` 检查两者，并将它们记录到分析配置文件。DOS 导入会拒绝覆盖。

语言定义必须是格式良好的 XML，编码为 UTF-8 或带 BOM 的 UTF-16，且任何编码声明都必须与字节一致。字面的 Unicode 替换字符（U+FFFD）会被接受；格式错误的源字节会被拒绝。

Ghidra 会把小端 ARM ELF 文件（包括 Cortex-M（`arm-none-eabi`）固件）导入为 `ARM:LE:32:v8`。该语言默认使用 ARM 状态，其 ELF 加载器只有在 `$t` 映射符号或奇数函数符号地址表明如此时，才会把代码标记为 Thumb。Cortex-M 核心只运行 Thumb 代码，因此该缺口主要影响没有这些标记的代码，例如剥离后的镜像以及仅通过向量表到达的处理程序。REA 没有 M-profile ARM 通道。作为未经验证的临时方案，可选择 M-profile 语言，它默认按 Thumb 状态解码。对于 ARMv6-M、ARMv7-M 和 ARMv7E-M 核心：

```bash
export REA_GHIDRA_LANGUAGE_ID="ARM:LE:32:Cortex"
```

对于 ARMv8-M 核心，请改用 `ARM:LE:32:v8-m`。REA 尚未验证这两种语言用于 Cortex-M 分析。设置该变量期间，它会应用于 REA 服务器中的每一次 Ghidra 导入：

- 原始二进制、DOS、GameCube DOL 和 PSP 打开会被拒绝；在不接受不同语言的通道中打开也会被拒绝，例如 RISC-V；
- REA 会让 Ghidra 以选定的 ARM 语言导入其他所有内容，包括 x86、x86-64、arm64、PowerPC 和 Hexagon ELF 文件以及 PE 和 Mach-O 文件，因为它不会检查覆盖设置的处理器是否与目标匹配。

在分析其他目标之前，请在不带该变量的情况下重启 REA。未来可能有 M-profile 通道会拒绝它；那时请移除该设置。

若要为自动分析无法到达的代码播种（计算跳转、数据中的指针）：

```bash
export REA_GHIDRA_SEED_FILE=/absolute/path/to/seeds.tsv
```

每行格式为 `address<TAB>kind[<TAB>name]`，其中 kind 为 `function`、`code` 或 `label`（label 需要名称）。地址是默认空间中的 `0x` 十六进制；`#` 开头的行是注释。预脚本会在自动分析之前应用种子：先按从高到低的地址处理函数，然后是代码，最后是标签。种子摘要属于分析配置文件的一部分，如果实际应用的种子不同，会话会失败。结果限制会报告结果计数；当种子与 Ghidra 已解码的指令重叠时，该种子会失败。

Label 种子可以为已映射的未初始化存储（例如 `.bss`）命名；function 和 code 种子要求有已初始化的字节。

当 Ghidra 没有所请求过程的函数时，错误的修复建议会指出这种种子恢复方式。`resolve_containing_procedure` 结果为 `not_in_procedure` 时会将此作为限制携带，而状态为 `not-in-listing` 的 `inspect_native_instruction` 结果会携带 `code` 种子变体。这些都不能证明该地址包含代码。种子仅适用于全新导入，因此设置了 `REA_GHIDRA_PROJECT_PATH` 或 `REA_GHIDRA_CHECKPOINT_DIR` 的会话会指出需要先取消的设置。

若要跳过某个具名的 Ghidra 自动分析器（例如，当默认自动分析在某个分析器中对 Swift/Objective-C arm64 Mach-O 停滞时）：

```bash
export REA_GHIDRA_DISABLED_ANALYZERS="Objective-C Message Analyzer"
```

该值是以逗号分隔的精确 Ghidra 分析器名称列表。预脚本会在自动分析之前禁用每个名称，分析配置文件会在 `analyzer_preset` 中记录该覆盖（例如 `ghidra-default+disabled:Objective-C Message Analyzer`），当已提交的配置文件与该设置不一致时，会话会拒绝打开。名称以字母或数字开头，且只能包含字母、数字、空格、句点、下划线和连字符；最多接纳 32 个名称，每个名称最多 120 个字符。

该设置会应用于 REA 服务器中的每次导入，但 Ghidra 只会为其能够分析的程序注册特定格式的分析器，例如 `Objective-C Message Analyzer` 或 `Demangler Swift`。Ghidra 安装提供了某个名称但未为所选程序注册它时，该名称不适用：导入会继续，配置文件仍会提交配置的名称，结果限制会报告应用的预设并将该名称标记出来，例如 `ghidra-default+disabled:Objective-C Message Analyzer(n/a)`。如果没有任何已安装分析器提供某个名称，或某个选项仍处于启用状态，无头导入会在自动分析和桥接之前中止，并给出指出 `REA_GHIDRA_DISABLED_ANALYZERS` 和该分析器的错误，因此拼写错误的覆盖无法产生声称已禁用该分析器的会话。更改环境需要重启服务器；仅重新打开目标会保留当前设置。对于 Windows PE 资源分析，确切名称是 `WindowsResourceReference`。禁用分析器会跳过它原本会产生的事实。

当 Mach-O 链接 Objective-C 运行时符号但未定义任何类元数据时（C++ 二进制中的少量 Cocoa 胶水代码是常见情形），Ghidra 的 Objective-C Message Analyzer 可能记录 `Required Objective-C data type not found in data type manager` / `Try adding libobjc.dylib`。该文本是非致命的 Ghidra 分析器输出：自动分析会继续，该分析器只是跳过 `objc_msgSend` 调用目标恢复。REA 的无头导入不接受“添加此库”选项，而在现代 macOS 上 `/usr/lib/libobjc.A.dylib` 仅存在于 dyld 共享缓存中，因此没有可添加的磁盘库。请把该行视为覆盖限制，而不是 REA 失败；检查会话的 `failure_kind`（以及相关的提供程序错误）以确定是否有真正的中止。若要静默该分析器，请设置 `REA_GHIDRA_DISABLED_ANALYZERS="Objective-C Message Analyzer"`。对于错过启动截止时间的大型可执行文件，请提高 `REA_GHIDRA_STARTUP_TIMEOUT_MS` 和 [Ghidra 堆](#ghidra-heap-and-cpu-controls)。

### Ghidra 堆与 CPU 控制

请在启动 CLI 或 MCP 服务器的环境中、打开新的 Ghidra 会话之前设置资源控制。在 Linux 和 macOS 上，REA 按以下顺序选择第一个非空设置：`GHIDRA_HEADLESS_MAXMEM`、`GHIDRA_MAXMEM`，然后是 `2G`。选中的值会成为 JVM 的 `-Xmx` 参数。请使用 JVM 堆大小值，例如 `512M` 或 `2G`；无效值会导致 Java 启动失败。受支持的 Ghidra 12.2 Windows 无头脚本以相同的优先级使用这些设置。

对于受限主机上的小目标：

```bash
export GHIDRA_HEADLESS_MAXMEM=512M
```

在 PowerShell 中：

```powershell
$env:GHIDRA_HEADLESS_MAXMEM = "512M"
```

MCP 客户端必须把该设置传给其 REA 服务器进程；更改无关终端的环境不会重新配置现有服务器或 JVM。512 MiB 堆已用小体积原生测试夹具验证，但更大的目标可能需要更多内存。Java 堆上限不会限制 JVM 的 RSS、Node 的堆或该进程族使用的总内存。启动截止时间独立于这些内存设置来控制等待时间。

REA 会清除从调用方继承的 `_JAVA_OPTIONS`、`JAVA_TOOL_OPTIONS`、`JDK_JAVA_OPTIONS` 和 `GHIDRA_JAVA_OPTIONS`，并拥有 `GHIDRA_HEADLESS_JAVA_OPTIONS`。通过这些变量注入的自定义标志不是受支持的配置。在 Windows 上，REA 会用自己隔离的 home/temp 设置和 `-XX:-UsePerfData` 替换 `JDK_JAVA_OPTIONS`；在 Linux 和 macOS 上，它直接把隔离路径提供给 Java。请使用上面受支持的堆设置，而不是通过注入变量添加第二个 `-Xmx`。

Linux/macOS 启动会设置 `-XX:ParallelGCThreads=2` 和 `-XX:CICompilerCount=2`；受支持的 Windows 无头脚本也会设置这些计数。它们限制的是特定的 JVM 线程池，而不是所有分析线程或 CPU 使用。REA 不会传入 Ghidra 的 `-max-cpu` 选项，也不会暴露通用的 Ghidra CPU 限制。如有需要，请对 REA 进程应用宿主 CPU 亲和性与调度控制，并验证所得 JVM 的亲和性。请选择宿主允许的 CPU；不要假定另一台机器上的 CPU 编号仍然有效。

在第一个由 Ghidra 支持的查询启动 JVM 之后，请在其使用方处验证这些控制：检查该拥有 JVM 的实际 `-Xmx` 和 GC/编译器标志、CPU 亲和性以及观察到的内存使用。不要从父 shell 的环境或“没有错误”推断这些信息。在 Linux 上，`/proc/<jvm-pid>/cmdline` 包含启动参数，`/proc/<jvm-pid>/status` 报告 `Cpus_allowed_list` 和 `VmRSS`。只检查属于本会话的进程，并仅保留测量所需的资源标志，不要把完整命令行或环境复制到报告中。堆和亲和性设置会影响开销与延迟；它们不属于 REA 语义分析配置文件身份的一部分。有界的验证工作流见[真实提供程序测试](https://github.com/morluto/rea/blob/main/docs/development/testing.md)。

### Ghidra 诊断与验证

意外的请求失败会保留其原始内部原因。CLI 和 MCP 错误会在 `details.diagnostics.failure_cause` 中暴露 Error 名称、消息和可用代码，包括有界的嵌套原因和明确的截断标记。Darwin 所有权辅助程序的编译失败还会保留编译器结果、退出码或信号以及有界的 stderr；超时的编译器仍可与以错误退出的编译器区分。辅助程序编译截止时间默认是 120,000 毫秒；当繁忙宿主需要更长时间时，请在启动 REA 的环境中把 `REA_SWIFTC_COMPILE_TIMEOUT_MS` 设为 1 到 2,147,483,647 之间的整数。请重启 REA 以应用变更；下一次所有权辅助程序编译会使用新值。超时会指出该有效截止时间。
在 macOS 上，Java 前提条件探测会在启动其五秒命令截止时间之前，等待这个独立限界的准备过程。调用方取消仍会中断准备，失败的辅助程序清理仍由 REA 负责并可重试。Linux 进程表准备仍在命令截止时间内进行。
其他拒绝值会保留其原始值或明确的类型。关机警告会包含失败类别、消息和诊断信息，同时进程和临时项目清理继续进行。这些消息会隐去已知的桥接身份验证令牌，并保留本地路径和其他分析上下文。

请在源码检出中运行 `GHIDRA_INSTALL_DIR=... npm run verify:ghidra`，以编译并分析 debug 和 stripped 的宿主原生测试夹具（Linux x64/arm64 上的 ELF 或 macOS 上的 Mach-O），以及一个原生 DWARF 4 类型布局对象。该通道除 Ghidra 及其 JDK 外，还需要宿主 C 编译器和宿主的 GNU demangler 原生组件；参见[已接纳的函数分析语义](https://github.com/morluto/rea/blob/main/docs/providers/ghidra-provider.md#admitted-function-analysis-semantics)。

运行 `GHIDRA_INSTALL_DIR=... npm run verify:ghidra:cross-format` 可增加 AArch64 ELF、x86-64 PE 和 x86-64 Mach-O 测试夹具覆盖。这个单独的通道需要 `PATH` 中有 `clang`、LLD 和 `lld-link`；`REA_CLANG` 和 `REA_LLD_LINK` 可选择替代的命令路径。缺少交叉目标工具链不会阻塞宿主原生 Ghidra 验收通道。

在受控的 Windows x64 运行器上，请使用 `npm run verify:ghidra:windows`。验证器会从源码字节生成确定性的原生 PE 测试夹具，并在打开提供程序之前要求 Windows 原生授权。这些控制已在 main 上实现；参见[发行版边界](#released-package-and-main)。该通道会验证全部 27 个已接纳的只读操作、摘要身份以及运行时清理。单独的 `verify:ghidra:windows:package` 通道会以普通用户检查打包的 CLI/MCP 边界。它需要构建好的 Windows 原生包和现有的 Ghidra/JDK 安装；两者都不能仅从启动推断。

## 智能体插件与市场

REA 的 npm 包是 Claude Code 和 Codex 共用的插件产物。它包含 `.claude-plugin/plugin.json`、`.codex-plugin/plugin.json` 以及规范生成的 `skills/` 树。两个清单都选择 `./skills`，并运行一个固定到该确切包版本的普通 Node 引导程序。客户端的 PATH 中必须有受支持的独立 `node`。Claude 会在脚本参数中展开其文档所述的 `CLAUDE_PLUGIN_ROOT`；Codex 会在启动相对脚本之前，从已安装的插件根目录解析 `cwd: "."`。引导程序会验证包版本，并在同一进程中运行其自带运行时，从而保留 stdio 以及 REA 的提供程序/工作线程清理。它不会启动另一个包运行器，也不会下载不同的运行时。现有的发行技能生成器也会把 CLI 恢复命令固定到同一版本。

仓库中的单插件市场声明在 `.claude-plugin/marketplace.json` 和 `.agents/plugins/marketplace.json` 中。两者都选择确切的 `rea-agents` npm 版本，而不是可变的源码检出内容。Release Please 会随插件清单一起更新它们的选择器。Claude Code 和 Codex 不需要仅用于插件的发布，也不需要把生成的技能文件提交到 Git。Cursor Marketplace 插件是例外，见 [Cursor Marketplace](#cursor-marketplace)：它的技能副本需要提交，因为该安装是 Git 检出。
合格发行归档包含仅运行时的清单和 `npm-shrinkwrap.json`，以及打包的运行时依赖，包括面向各受支持操作系统和 CPU 的 PTY 包；开发依赖和仅开发用的覆盖保留在源码清单与锁文件中。两个客户端都会收到同一归档。

在包含这些插件清单的首个合格 npm 发行版发布之后，此分发才可安装。先前的已发布包不会因这份源码提案而改变。对于本地源码开发，请运行 `npm ci && npm run build:cached` 生成运行时和打包技能，然后再把仓库作为插件加载。源码插件使用本地构建的运行时和生成的技能；源码变更后请重新构建。缺少构建或版本固定不匹配会以可操作的错误失败。编写的 `.agents/skills/` 树不是插件发布的技能布局。需要原生控制的 Windows 源码工作流仍需执行 [Windows 源码检出构建](https://github.com/morluto/rea/blob/main/native/windows/README.md#build)。

在 Claude Code 中：

```text
/plugin marketplace add morluto/rea
/plugin install rea@rea
```

在 Codex CLI 中，添加市场并安装 REA：

```bash
codex plugin marketplace add morluto/rea
codex plugin add rea@rea
```

每个发行版会同时更新两个清单版本及其固定的服务器版本，此时已安装的副本会刷新自带技能并迁移到新服务器。插件不会运行 `rea setup`，因此提供程序配置仍遵循上文各节。对某个客户端请使用插件或 `rea setup` 注册，而不要同时使用两者，以免出现两个 `rea` 服务器。

`rea doctor` 看不到插件拥有的状态。它的客户端和技能检查只读取 `rea setup` 管理的注册项与技能位置，因此对于仅插件安装，`rea doctor --client <id>` 和 `rea doctor --skill` 会报告 `missing` 并建议运行 `rea setup`。请不要遵循该修复建议。请改用客户端检查插件（Claude Code 中的 `claude plugin list` 和 `/mcp`、Codex 中的 `codex plugin list`、Marketplace 安装时使用 Cursor 的插件设置）。

对于分析引擎，请询问已连接的服务器：让智能体调用 `binary_session` 并读取 `result.tool_availability`，它会报告插件启动的服务器能使用什么，以及原因和修复建议。参见 [MCP 契约](https://github.com/morluto/rea/blob/main/docs/reference/mcp-contracts.md)。

插件不会把 `rea` 加入你的 `PATH`。若要从终端检查引擎，请使用插件所固定版本的包运行器：

<!-- x-release-please-start-version -->

```bash
npx -y rea-agents@7.0.0 doctor --provider ghidra --json
```

<!-- x-release-please-end -->

如果你安装的插件较旧，请改用其清单中的版本。该报告描述的是终端的环境，而不是插件服务器的环境。服务器继承客户端的环境，因此仅存在于你终端中的 `GHIDRA_INSTALL_DIR` 之类的设置不会传给它。

### Cursor Marketplace

Cursor 的 Marketplace 会把该公共仓库作为一个插件安装。安装内容包括 `reverse-engineer-anything` 技能和 `rea` MCP 服务器。REA 不发布仅含 MCP 的“Add to Cursor”安装链接，因为那样会在没有技能的情况下注册服务器。

清单是 `.cursor-plugin/plugin.json`。Cursor 会发现仓库根目录的 `mcp.json` 以及 `skills` 指定的技能目录。提交的技能位于 `.cursor-plugin/skills/reverse-engineer-anything`，是编写技能 `.agents/skills/reverse-engineer-anything` 的副本。当该副本出现偏差时，`node scripts/generate-cursor-plugin-skill.mjs --check` 会失败，包括在 `npm run docs:check` 和包 prepack 中。Marketplace 安装是 Git 检出，不包含 `dist/`。因此服务器条目会运行已发布的包，而不是本地构建：

<!-- x-release-please-start-version -->

```json
{
  "mcpServers": {
    "rea": {
      "command": "npx",
      "args": ["-y", "rea-agents@7.0.0", "mcp"]
    }
  }
}
```

<!-- x-release-please-end -->

Release Please 会随 `.cursor-plugin/plugin.json` 和 `package.json` 一起更新该固定值。在下一次发布之前，技能文本可能描述比固定服务器更新的能力；请以已连接服务器的工具列表为准。当你从终端检查引擎时，`rea doctor --provider <id>` 也应使用同一个固定值，如上所示。

Marketplace 安装会为你提供：

- `reverse-engineer-anything` 技能及其参考
- 通过 `npx -y rea-agents@<pinned version> mcp` 启动的 `rea` MCP 服务器（Cursor 会将其显示为 `plugin-rea-rea`）
- `assets/rea-plugin.png` 处的共享插件徽标

它不会安装分析引擎、把 `rea` 加入 `PATH`，也不会写入 `~/.cursor/mcp.json`。`rea setup --client cursor` 仍是直接的注册路径，仍会写入该文件以及 setup 拥有的技能。请使用 Marketplace 插件或该注册，而不要同时使用两者，以免 Cursor 启动两个 `rea` 服务器。

Cursor 必须能够使用 Node.js 和 npm。插件不会安装它们。插件出现在列表中后，请重启 Cursor。如果工具仍然缺失，请阅读插件服务器的启动错误。`rea doctor --client cursor` 看不到 Marketplace 状态，可能报告 `missing`；不要为了修复仅插件安装而运行 setup。

发布列表是维护者在 [cursor.com/marketplace/publish](https://cursor.com/marketplace/publish) 执行的单独步骤。本仓库的变更不会提交该插件。

## MCP Registry

REA 以 `io.github.morluto/rea` 发布在官方 MCP Registry 中。Registry 客户端可以发现该服务器并安装现有的公共 `rea-agents` npm 包；Registry 条目不会引入第二个分发产物。

对于支持 Registry 发现的客户端，请搜索 `io.github.morluto/rea` 并选择 npm 包。已发布的元数据会通过 `npx` 以 `mcp` 命令启动现有的 stdio 服务器。

对于受支持的客户端，请优先使用 `rea setup`：它会记录执行 setup 的 REA 安装的绝对 JavaScript 运行时和入口脚本。客户端启动时会直接使用该安装，保留客户端的工作目录，且不在其中运行 npm 或 Bun 包解析。Registry 客户端自行控制包获取；Registry 元数据无法指定本地绝对路径。

若要手动配置 stdio，请替换为现有安装的绝对路径（使用 setup dry-run 中显示的命令）：

```json
{
  "mcpServers": {
    "rea": {
      "command": "/absolute/path/to/node",
      "args": ["/absolute/path/to/rea/scripts/rea.mjs", "mcp"]
    }
  }
}
```

请运行当前的 setup 来迁移可识别的旧 `npx`/`bunx` 注册项（会创建备份），然后重启客户端。无关或无法识别的注册项保持不变。Setup 不会预热单独的包运行器命令。

如果 setup 本身从包运行器缓存运行，则注册项依赖于该缓存条目和所选运行时保持安装状态。移除其中任何一个都会导致启动失败；它不会下载或解析另一个包。更改包请求、缓存根目录或运行时都会选择不同的安装。当注册项的脚本仍能解析到某个已安装的 `node_modules/rea-agents/package.json` 所指的 CLI 脚本时，doctor 会把另一个安装的注册项报告为归 REA 所有但已过期，setup 会创建备份并刷新它。当 npm 已移除 `npx rea-agents setup` 保存的 npx 缓存条目时，doctor 会把该注册项报告为归 REA 所有但已过期，`npx rea-agents@latest setup` 会在创建备份后替换它。其他已移除的安装会让所有权保持未知：请先恢复同一安装，或在再次运行 setup 之前手动移除已确认的 REA 注册项。全局安装提供更持久的路径。

## 包运行器与全局安装

包运行器可以读取项目配置。请从目标项目之外、也不在任何 REA 源码检出之内的可信工作目录获取 REA，并向分析命令传递绝对目标路径。若要从其检出目录运行 REA，请使用[源码检出说明](#run-rea-from-a-checkout)。REA 无法验证在其入口点启动之前发生的包获取。若要显式请求最新发行版，请使用：

```bash
npx rea-agents@latest setup
```

REA 运行 npm 所选择的版本。要更新较旧的智能体注册项，请运行最新版本命令并审阅其 setup 计划。对于无人值守的包下载，请在包名之前添加 `--yes`；这并不会批准 REA 的 setup 变更。

若要刻意回滚，请显式指定包请求：

```bash
npm exec --yes --package=rea-agents@2.4.0 -- rea setup
```

Setup 会把持久 MCP 注册项绑定到执行 setup 的那个安装。之后运行当前 setup 会通过常规的经审阅 setup 事务，迁移可识别的旧式包运行器注册项。

使用 Bun 时，`bunx rea-agents setup`（或 `bunx rea-agents@latest setup`）是等效的获取入口点。受管理的注册项直接使用选定的 Bun 可执行文件和 REA 入口脚本。Windows 注册项同样使用绝对的运行时和脚本路径，而不使用包运行器命令垫片。

REA 支持 Node.js 22.x（>=22.23.4）、24.x（>=24.22.1）和 26.12.1+。不支持 Node.js 23、25、较早的 26.x 发行版以及预发布版。它使用与该运行时已配对的 npm，并且从不升级 Node.js、npm 或 Homebrew。

当 REA 运行在 Bun 上时，`rea doctor` 的 `node` 检查会报告 Bun 版本和 Bun 声明的 Node.js 兼容版本；当该兼容版本在受支持范围内时通过。Bun 不会强制执行 REA 为其拥有的辅助进程设置的 V8 堆标志，因此在 Bun 下，Evidence 中报告这些限制的内容会记录为不可用。在 Windows 上，每个 JavaScript 辅助程序（源码分析器、source-map 编解码器和 HAR 解码器）拥有的 Job Object 会转而将其提交内存限制为该辅助程序的堆预算加上为 Bun 本身预留的 512 MiB，Evidence 会报告该限制。这需要匹配的打包 Windows 原生产物；缺少该控制的产物会拒绝启动该辅助程序，而不是无限制运行它。CI 只测试 Node.js。

运行不带 `--global` 的 `npm install rea-agents` 只会把可执行文件安装到当前项目的 `node_modules/.bin` 中；它不会让 `rea` 在 shell 的 `PATH` 中可用。请使用上面的 setup 命令进行引导式设置流程，使用 `npx -y rea-agents@latest` 执行无人值守的一次性命令，或使用 `npm install --global rea-agents` 全局安装以获得 shell 可用的 `rea` 命令。

对于许多并发的智能体会话，请直接从全局安装运行 setup，以避免为每个 MCP 连接保留单独的 npm 启动器进程：

```bash
npm install --global rea-agents
rea setup
```

审阅计划、批准选中的客户端变更，然后重启这些客户端。这会直接注册已安装的入口点；仅安装全局包并不会替换现有的 `npx` 注册项。每个客户端仍有自己的 REA 进程和分析状态。直接注册会跟随已安装的 CLI；请使用 `rea update` 更新它。再次通过 `npx` 运行 setup 会选择执行 setup 的安装，可能位于 npm 的临时包缓存中；只要该注册项仍使用它，请保留该缓存条目。

### REA 启动前的 npm 工作区错误

`npx` 启动可能会在执行 REA 之前检查调用方的 npm 项目。例如，某个直接依赖的覆盖与其声明规格冲突时，即使所请求的 REA 包已缓存，也可能引发 npm 的 `EOVERRIDE`。这属于包运行器失败：REA 尚未启动，也无法返回 MCP 错误。[#3690](https://github.com/morluto/rea/issues/3690) 在 OpenCode 之外以及通过该客户端的工作区默认启动都复现了该问题。

请使用上面的直接全局安装 setup 流程替换受影响的包运行器注册项，然后重启客户端。如果 REA 已全局安装，请运行已安装的 `rea setup --client <client-id> --dry-run`，审阅计划中的直接启动器，并应用获批的作用域。仅安装全局副本不会更改现有注册项。请保留客户端的工作目录：为绕过 npm 检查而更改它可能会改变相对目标路径的含义。直接的 REA 入口点会保留该目录，而无需让 npm 解析工作区的依赖图。

### 全局安装包装脚本

可选的 curl 包装脚本只安装全局 npm 包。在运行之前，请审阅来自发行标签的安装器。此示例使用 6.10.1。若要安装其他发行版，请替换版本号。

```bash
rea_version=6.10.1
curl -fsSL "https://raw.githubusercontent.com/morluto/rea/rea-agents-${rea_version}/install.sh" -o rea-install.sh &&
  less rea-install.sh &&
  bash rea-install.sh --version "$rea_version"
```

标签选择脚本修订版。`--version` 选择 npm 包版本。这些命令不会验证下载脚本的签名。脚本会在安装前打印版本、运行时、npm 命令和目标位置。如果存在控制终端，它会启动 `rea setup`；否则，它会打印稍后要运行的命令。

默认分支 URL 跟踪 `main`，不是固定的发行版。仅在确实想要该可变脚本时使用它：

```bash
curl -fsSL https://raw.githubusercontent.com/morluto/rea/main/install.sh |
  bash -s -- --dry-run
```

受支持的选项有 `--version <semver>`、`--dry-run`、`--no-setup`、`--no-prompt` 和 `--verbose`。`--no-prompt` 和非交互式 shell 都不会授予安装外部依赖的权限。

Hopper setup 会区分已确认被占用的目标与目标检查失败。它还会把本地归档暂存和已安装启动器检查失败与下载失败或启动器缺失分开报告。请遵循报告的 operation、路径和可用的文件系统代码；未解析的检查并不能证明目标存在或启动器缺失。
