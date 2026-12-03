---
source_url: https://orca.dev/docs/editing/viewers
source_hash: sha256:d91d77b0008a97f8e0559c975f1b01e98f07f88981c3f4511072eaf10ea42f28
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# HTML、Mermaid、PDF 与图片查看器

Orca 为大多数仓库里会出现的格式内置了查看器。

## HTML

用 **Open in Orca Browser** 或 **Open Preview to the Side** 打开本地、SSH 或已配对运行时的 `.html` 文件。Orca 会在沙箱化的浏览器标签页中本地渲染该文档，并通过工作区的文件连接读取该文件及其相对资源，所以远程设计文档依然清晰，而又不会暴露你桌面的文件系统。

预览在读取额外文件夹前会先询问，并且只为该标签页授予你批准的文件夹。外部 HTTP(S) 链接需要确认，并会在普通的 Orca 浏览器标签页中打开；文档预览内的下载被禁用。向你已授权的 provider 请求网页字体的页面（例如 Google Fonts 链接）会真实渲染，而不是回退。用 **Preview options** 从磁盘重新加载、打开源文件，或复制它的完整路径或工作区相对路径。

预览的文档芯片同时充当地址栏。编辑它并输入一个网页 URL，可以把该标签页变成普通浏览器标签页；在浏览器标签页里输入工作区 HTML 路径，可以把它变回预览。当中间没有其他页面历史时，**Back** 会在这两者之间跨越。

在已配对运行时上，HTML 文件必须位于工作区内。非常旧的已配对服务器可能渲染文档时不带二进制资源；如果远程图片不加载，请更新服务器。

## Mermaid

Mermaid 示意图会在 markdown 预览中内联渲染。独立的 `.mmd` 文件在专门的查看器中打开，支持平移 / 缩放。

## PDF

PDF 打开时适配预览窗格宽度，除非你保存过别的缩放值；调整窗格大小时适配宽度会随之调整。你可以滚动、缩放和选择文本。在触控板上双指捏合、Ctrl+滚轮，或用 `Cmd`/`Ctrl` 加 `=` / `-` / `0` 可以缩放页面，并保持光标下的位置。Orca 会跨标签页和重启记住你的 PDF 缩放。当你切走再回到某个 PDF 标签页（包括在同一会话中关闭再打开）时，滚动位置会恢复——页号加上页内偏移，让你回到离开的地方。位置只在会话内有效，Orca 重启后清空。

## 图片

`.png`、`.jpg`、`.svg`、`.webp`、`.gif`。图片 diff 模式会把同一个文件的两个版本并排比较。

## 音频与视频

音频和视频文件可以在 Orca 内用原生控件播放——`.mp3`、`.wav`、`.ogg`、`.m4a`、`.aac`、`.flac`、`.mp4`、`.mov`、`.webm`、`.mkv` 和 `.avi`。桌面端会串流本地、SSH 和已配对服务器的预览，所以大文件不必整体加载就能开始播放；本地文件还提供 **Open in Default App**，让你改用操作系统的播放器。Orca 无法解码的文件会显示为播放错误，而不是空白窗格。

## CSV / TSV

`.csv` 和 `.tsv` 文件会在一个可以就地编辑的表格中打开。点击单元格即可编辑，选择并复制 / 粘贴区域，用行和列菜单增删行列；**Columns** 菜单可以重排它们。排序或筛选用于查看数据——该视图永远不会改写文件的行顺序——整格为 `http(s)` 的链接点击即可打开。文件始终是唯一真相：编辑会保留它的 BOM、记录结尾、引号写法和末尾换行。你设置的列宽会在视图切换和应用重启后保留。适用于 fixture、导出文件，以及任何提交进仓库的表格数据。

查看器会自动检测分隔符（逗号、分号或制表符），**Delimiter** 选择器可以强制 **Auto**、**Comma**、**Semicolon** 或 **Tab**——对分号分隔的导出文件很有用。用工具栏可以切到原始文本视图。

1 MiB 及以上的文件会以只读分页预览打开：Orca 会为文件建立索引，只渲染屏幕上的行列，所以大导出依然响应流畅，而不必整体载入内存。表格编辑必须在此大小以下——更大的文件请切到原始文本视图。

## Jupyter notebook

打开 `.ipynb` 文件可以阅读渲染后的 markdown、代码单元格和已保存的输出。点击代码单元格即可编辑；双击 markdown 单元格或按 Enter 编辑其源码。编辑会保存到 notebook 文件，并保留 nbformat。

对于本地 Python notebook，按 **Shift+Enter** 运行单元格并前进，或按 **Cmd/Ctrl+Enter** 留在该单元格。从首次运行到关闭标签页，Orca 会为该 notebook 保持一个 Jupyter 内核，所以变量可以跨单元格保留。图表、富输出、错误和执行计数都随单元格显示。用 notebook 头部可以 **Run All**、**Interrupt**、**Restart** 或 **Clear All Outputs**。

头部的内核选择器会推荐附近的 `.venv` 或 `.conda` 环境。你也可以选择其他 Python 或浏览选择一个；Orca 会为该 notebook 记住这个选择。Python 需要 `ipykernel` 和 `jupyter_client`。如果缺少 `ipykernel`，Orca 会提议安装它。当所选 Python 阻止安装包时，选择 **Create .venv** 改为搭建一个工作区环境。设置对话框会显示进度和错误。

在运行 notebook 代码之前，请先确认 Orca 的信任提示。在你信任该 notebook 之前，Orca 不会启动工作区的 Python 解释器。SSH 工作区中的 notebook 以及其他语言的 notebook 仍然可以查看和编辑。要在工作区里找到 notebook，参见 [文件浏览器](file-explorer.md)。
