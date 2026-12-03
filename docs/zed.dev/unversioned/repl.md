---
source_url: https://zed.dev/docs/repl
source_hash: sha256:2dd37a17024b41117600be21264588fdebcb28ae6845c16485086c34fffcafed
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# REPL

## 快速上手

Zed 内置的 REPL 使用 [Jupyter 内核](https://docs.jupyter.org/en/latest/projects/kernels.html)，因此你可以在普通的编辑器文件中交互式地运行代码。

<figure style="width: 100%; margin: 0; overflow: hidden; border-top-left-radius: 2px; border-top-right-radius: 2px;">
    <video loop controls playsinline>
        <source
            src="https://customer-snccc0j9v3kfzkif.cloudflarestream.com/aec66e79f23d6d1a0bee5e388a3f17cc/downloads/default.mp4"
            type='video/mp4; codecs="avc1.4D401E, mp4a.40.2"'
        />
    </video>
</figure>

## 安装

Zed 支持在多种语言中运行代码。要开始使用，你需要为想使用的语言安装一个内核。

**当前支持的语言：**

- [Python (ipykernel)](#python)
- [TypeScript (Deno)](#typescript-deno)
- [R (Ark)](#r-ark)
- [R (Xeus)](#r-xeus)
- [Julia](#julia)
- [Scala (Almond)](#scala)

安装完成后，你就可以在相应语言的文件中，或该语言支持的其他地方（例如 Markdown）使用 REPL。如果你最近才添加内核，请运行 <code class="hljs">repl: refresh kernelspecs</code> 命令，让它们在编辑器中可用。

![Markdown 文档会变成 notebook](https://images.zed.dev/blog/repl/typescript-deno-kernel-markdown.png)

## 使用 REPL

要启动 REPL，请打开一个使用目标语言的文件，并使用 <code class="hljs">repl: run</code> 命令（在 macOS 上默认为 `ctrl-shift-enter`）来运行一个代码块、选中内容或一行。你也可以点击工具栏中的 REPL 图标。

<code class="hljs">repl: run</code> 命令会在你的选中内容上执行，结果显示在选中内容下方。

输出可以用 <code class="hljs">repl: clear outputs</code> 命令清除，也可以从工具栏的 REPL 菜单中清除。

### Cell 模式

Zed 使用 Python 中的 `# %%` 和 TypeScript 中的 `// %%` 单元分隔符来支持[把 notebook 当作脚本](https://jupytext.readthedocs.io/en/latest/formats-scripts.html)。这让你可以在单个文件中编写代码，并像 notebook 一样逐个单元地运行它。

<code class="hljs">repl: run</code> 命令会把 `# %%` 标记之间的每个代码块作为单独的单元运行。

```python
# %% Cell 1
import time
import numpy as np

# %% Cell 2
import matplotlib.pyplot as plt
import matplotlib.pyplot as plt
from matplotlib import style
style.use('ggplot')
```

## 语言相关说明

### Python {#python}

#### 全局环境

要让你当前的 Python 拥有可用的内核，请运行：

```sh
pip install ipykernel
python -m ipykernel install --user
```

#### Conda 环境

```sh
source activate myenv
conda install ipykernel
python -m ipykernel install --user --name myenv --display-name "Python (myenv)"
```

#### 使用 pip 的 Virtualenv

```sh
source activate myenv
pip install ipykernel
python -m ipykernel install --user --name myenv --display-name "Python (myenv)"
```

> 注意：**在 macOS 上，你的系统 Python 无法使用**。请设置 [pyenv](https://github.com/pyenv/pyenv?tab=readme-ov-file#installation)，或使用虚拟环境。Zed 对 Python 的[工具链](./configuring-languages.md#toolchains)和 REPL 内核使用各自独立的选择。如果诊断结果与 REPL 不一致，请使用 <code class="hljs">toolchain: select</code> 让工具链与内核保持一致。阅读更多关于 [Python 的工具链选择器](languages/python.md#selecting-a-toolchain)的内容。

### R（Ark 内核） {#r-ark}

安装 [Ark](https://github.com/posit-dev/ark/releases)：下载适用于你操作系统的版本。例如在 macOS 上，只需解压 `ark` 二进制文件并将其放入 `/usr/local/bin`。然后运行：

```sh
ark --install
```

### R（Xeus 内核） {#r-xeus}

- 安装 [Xeus-R](https://github.com/jupyter-xeus/xeus-r)
- 安装适用于 Zed 的 R 扩展（在 Zed Extensions 中搜索 `R`）

<!--
待办：改进 R REPL（Ark 内核）的说明
-->

### TypeScript：Deno {#typescript-deno}

- [安装 Deno](https://docs.deno.com/runtime/manual/getting_started/installation/)，然后安装 Deno jupyter 内核：

```sh
deno jupyter --install
```

<!--
待办：改进 R REPL（Ark 内核）的说明
-->

### Julia

- 从[官方网站](https://julialang.org/downloads/)下载并安装 Julia。
- 安装适用于 Zed 的 Julia 扩展（在 Zed Extensions 中搜索 `Julia`）

<!--
待办：改进 Julia REPL 的说明
-->

### Scala

- 使用 `cs setup`（Coursier）[安装 Scala](https://www.scala-lang.org/download/)：
  - `brew install coursier/formulas/coursier && cs setup`
- REPL（Almond）[安装说明](https://almond.sh/docs/quick-start-install)：
  - `brew install --cask temurin`（Eclipse 基金会官方的 OpenJDK 二进制）
  - `brew install coursier/formulas/coursier && cs setup`
  - `coursier launch --use-bootstrap almond -- --install`

## 更改每种语言使用的内核 {#changing-kernels}

Zed 会自动检测可用的内核，并在内核选择器中对它们进行整理：

- **推荐**：与你当前活动工具链匹配的 Python 环境（如果检测到）
- **Python 环境**：虚拟环境（venv、virtualenv、Poetry、Pipenv、Conda、uv 等）
- **Jupyter 内核**：已安装的 Jupyter kernelspec
- **远程服务器**：已连接的远程 Jupyter 服务器

### 安装 ipykernel

即使没有安装 ipykernel，Python 环境也会出现在选择器中。缺少 ipykernel 的环境会变暗，并标注为 "ipykernel not installed."。当你选择其中一个时，Zed 会在该环境中自动运行 `pip install ipykernel`，并在安装完成后激活它。

### Zed 如何推荐内核

当你运行代码时，Zed 会自动选择一个内核：

1. **活动工具链匹配**：如果某个 Python 环境与你当前活动的工具链匹配并且有 ipykernel，Zed 会使用它
2. **第一个可用的 Python 环境**：否则使用第一个带有 ipykernel 的 Python 环境
3. **基于语言的回退**：如果没有就绪的 Python 环境，Zed 会选择与代码块语言匹配的 Jupyter 内核

你可以通过从选择器中显式选择一个内核来覆盖这一行为。

### 设置默认内核

要为某种语言配置不同的默认内核，你可以在 `settings.json` 中为任何受支持的语言指定内核：

```json 
{
  "jupyter": {
    "kernel_selections": {
      "python": "conda-env",
      "typescript": "deno",
      "javascript": "deno",
      "r": "ark"
    }
  }
}
```

## 交互式输入

当代码执行需要用户输入时（例如 Python 的 `input()` 函数），REPL 会在单元输出下方显示一个输入提示。

在文本字段中输入你的回复并按 `Enter` 提交。内核会收到你的输入并继续执行。

对于 password 输入，出于安全考虑，字符会以星号掩码显示。

如果在输入提示处于活动状态时执行被中断，当内核回到空闲状态时该提示会自动清除。

## 调试 Kernelspec

可用的内核通过 <code class="hljs">repl: sessions</code> 命令显示。要刷新可运行的内核，请使用 <code class="hljs">repl: refresh kernelspecs</code> 命令。

如果你安装了 `jupyter`，可以运行 `jupyter kernelspec list` 查看可用的内核。

```sh
$ jupyter kernelspec list
Available kernels:
  ark                   /Users/z/Library/Jupyter/kernels/ark
  conda-base            /Users/z/Library/Jupyter/kernels/conda-base
  deno                  /Users/z/Library/Jupyter/kernels/deno
  python-chatlab-dev    /Users/z/Library/Jupyter/kernels/python-chatlab-dev
  python3               /Users/z/Library/Jupyter/kernels/python3
  ruby                  /Users/z/Library/Jupyter/kernels/ruby
  rust                  /Users/z/Library/Jupyter/kernels/rust
```

> 注意：Zed 会尽力使用 `sys.prefix` 和 `CONDA_PREFIX` 来查找 Python 环境中的内核。如果你想显式控制这一点，请在环境中运行 `python -m ipykernel install --user --name myenv --display-name "Python (myenv)"` 直接安装内核。
