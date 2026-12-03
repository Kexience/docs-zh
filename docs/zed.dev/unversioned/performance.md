---
source_url: https://zed.dev/docs/performance
source_hash: sha256:4c391b7ef539239f478a48e218ca5a07d0da0cb21795f5518eae96f3c9c4863e
translated_at: 2026-12-03T16:15:15+08:00
translation_version: 1
---

# 粗略的快速 CPU 性能分析（火焰图）

如何使用我们的内部工具做性能剖析，让 Zed 保持快速。

看看 CPU 把最多时间花在哪里。强烈建议你使用
[samply](https://github.com/mstange/samply)。它会在浏览器中打开一个可交互的性能剖析（具体来说是
[firefox_profiler](https://profiler.firefox.com/) 的本地实例）。

安装和运行方式见 [samply](https://github.com/mstange/samply) 的 README。

profile.json 不含任何符号。Firefox profiler 可以把本地符号添加到剖析中。要做到这点，请点击右上角的"上传本地剖析"按钮。

<img width="851" height="auto" alt="image" src="https://github.com/user-attachments/assets/cbef2b51-0442-4ee9-bc5c-95f6ccf9be2c" style="display: block; margin: 0 auto;" />

# 深入的 CPU 性能分析（Tracing）

查看每个被标注的函数调用花了多长时间，以及它的参数（如果已配置）。

用 instrument 标注任何你需要在剖析中出现的函数。更多细节见
[tracing-instrument](https://docs.rs/tracing/latest/tracing/attr.instrument.html)：

```rust
#[instrument(skip_all)]
fn should_appear_in_profile(kitty: Cat) {
    sleep(QUITE_LONG)
}
```

然后用 `ZTRACING=1 cargo r --features tracy --release` 编译 Zed。release 构建是可选的，但强烈建议使用，因为和每个程序一样，Zed 的性能特征在优化后会显著变化。你不会想去追查在 release 中并不存在的性能下降。

## 一次性设置/构建分析器：

下载分析器：
[linux x86_64](https://zed-tracy-import-miniprofiler.nyc3.digitaloceanspaces.com/tracy-profiler-linux-x86_64)
[macos aarch64](https://zed-tracy-import-miniprofiler.nyc3.digitaloceanspaces.com/tracy-profiler-0.13.0-macos-aarch64)

### 备选方案：自己构建

- 克隆仓库：git@github.com:wolfpld/tracy.git
- `cd profiler && mkdir build && cd build`
- 运行 cmake 生成构建文件：`cmake -G Ninja -DCMAKE_BUILD_TYPE=Release ..`
- 构建分析器：`ninja`
- [可选] 把分析器移到方便的位置，例如 linux 上的 ~/.local/bin

## 用法

打开分析器（tracy-profiler），你应该会在 `Discovered clients` 列表中看到 zed，点击它。

<img width="392" height="auto" alt="image" src="https://github.com/user-attachments/assets/b6f06fc3-6b25-41c7-ade9-558cc93d6033" style="display: block; margin: 0 auto;"/>

Tracy 是一个极其强大的性能分析器，能做很多事情；但它的 UI 不太友好。这里不是深入讲解 Tracy 的地方，不过我想强调一个特别有用工作流，用于弄清某段代码为什么*有时*很慢。

步骤如下：

1. 点击顶部的火焰图按钮。

<img width="1815" height="auto" alt="Click flamechart" src="https://github.com/user-attachments/assets/9b488c60-90fa-4013-a663-f4e35ea753d2" />

2. 点击一个耗时很多的函数。

<img width="2001" height="auto" alt="Click snapshot" src="https://github.com/user-attachments/assets/ddb838ed-2c83-4dba-a750-b8a2d4ac6202" />

3. 点击 main thread 展开函数调用列表。

<img width="2313" height="auto" alt="Click main thread" src="https://github.com/user-attachments/assets/465dd883-9d3c-4384-a396-fce68b872d1a" />

4. 把该列表过滤到较慢的调用，然后点击列表中的某个慢调用

<img width="2264" height="auto" alt="Select the tail calls in the histogram to filter down the list of calls then click on one call" src="https://github.com/user-attachments/assets/a8fddc7c-f40a-4f11-a648-ca7cc193ff6f" />

5. 点击 zoom to zone，跳到时间轴中那个具体的函数调用

<img width="1822" height="auto" alt="Click zoom to zone" src="https://github.com/user-attachments/assets/3391664d-7297-41d4-be17-ac9b2e2c85d1" />

6. 滚动缩放，查看调用者的更多细节

<img width="1964" height="auto" alt="Scroll to zoom in" src="https://github.com/user-attachments/assets/625c2bf4-a68d-40c4-becb-ade16bc9a8bc" />

7. 点击某个调用者以获取*它*的统计信息。

<img width="1888" height="auto" alt="Click on any of the zones to get statistics" src="https://github.com/user-attachments/assets/7e578825-2b63-4b7f-88f7-0cb16b8a3387" />

通常 Tracy 时间轴中的蓝色条对应函数调用，但它们可以为代码库中的任何部分计时。在下面的示例中，我们添加了一个额外的 span "for block in edits"，并给它添加了元数据：block_height。你可以这样做：

```rust
let span = ztracing::debug_span!("for block in edits", block_height = block.height());
let _enter = span.enter(); // span guard, when this is dropped the span ends (and its duration is recorded)
```

# 任务/异步性能分析

获取 zed 前台执行器和后台执行器的剖析。检查是否有东西长时间阻塞前台，或在后台占用过多（时钟）时间。

该剖析器始终在后台运行。你可以从它的 UI 保存一份 trace，或直接查看实时结果。

## 设置/构建导入器：

下载导入器
[linux x86_64](https://zed-tracy-import-miniprofiler.nyc3.digitaloceanspaces.com/tracy-import-miniprofiler-linux-x86_64)
[mac aarch64](https://zed-tracy-import-miniprofiler.nyc3.digitaloceanspaces.com/tracy-import-miniprofiler-macos-aarch64)

### 备选方案：自己构建

- 克隆仓库 git@github.com:zed-industries/tracy.git 的 v0.12.2 分支
- `cd import && mkdir build && cd build`
- 运行 cmake 生成构建文件：`cmake -G Ninja -DCMAKE_BUILD_TYPE=Release ..`
- 构建导入器：`ninja`
- 对 trace 文件运行导入器：`./tracy-import-miniprofiler /path/to/trace.miniprof.json /path/to/output.tracy`
- 在 tracy 中打开该 trace：
  - 如果你在 windows 上，请从上游仓库的 releases 中下载 v0.12.2 版本
  - 如果你在其他平台上，请在网站上打开它：https://tracy.nereid.pl/（版本可能不匹配，所以效果可能因情况而异，最好还是我们自己托管一个……）

## 保存 trace：

- 运行操作：`zed open performance profiler`
- 点击保存按钮。这会打开一个保存对话框；如果对话框打不开，trace 会被保存到你的工作目录中。
- 用导入器转换该剖析文件，以便在 tracy 中导入：`./tracy-import-miniprofiler <path to performance_profile.miniprof.json> output.tracy`
- 打开 <https://tracy.nereid.pl/>，点击左上角的"电源按钮"，然后打开已保存的 trace。
- 现在缩放查看任务及其耗时

# 函数过慢时发出警告

```rust
let _timer = zlog::time!("my_function_name").warn_if_gt(std::time::Duration::from_millis(100));
```
