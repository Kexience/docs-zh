---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/backend/performance.html
source_hash: sha256:8a64c34274fd4db1ccd21786b737cb6e8320ff52b86717c2ba144b349ca4d4c7
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 性能

<a id="profiling"></a>

## 性能分析

性能分析是指分析程序的执行并测量聚合数据。这些数据可以是每个函数的耗时、已执行的SQL查询……

尽管性能分析本身并不能提升程序的性能，但它对于发现性能问题并确定程序中应对其负责的部分非常有帮助。

Odoo提供了一个集成的性能分析工具，允许在执行期间记录所有已执行的查询和堆栈跟踪。它可用于分析用户会话的一组请求，或特定部分代码。性能分析结果既可以使用集成的[speedscope](https://github.com/jlfwong/speedscope)开源应用进行查看，该应用允许可视化火焰图视图，也可以通过先将其保存到JSON文件或数据库中，再使用自定义工具进行分析。

### 启用性能分析器

性能分析器既可以从用户界面启用，这是最简单的方式，但仅允许分析网页请求，也可以从Python代码启用，这允许分析包括测试在内的任何代码片段。

1. [启用开发者模式](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html#developer-mode)。
2. 在开始性能分析会话之前，必须在数据库上全局启用性能分析器。这可以通过两种方式完成：
   - 打开[开发者模式工具](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html#developer-mode-tools)，然后切换启用性能分析按钮。向导会建议一组性能分析的到期时间。点击启用性能分析以全局启用性能分析器。
     ![../../../_images/enable_profiling_wizard.png](https://www.odoo.com/documentation/19.0/_images/enable_profiling_wizard.png)
   - 前往设置–>常规设置–>性能，并将所需时间设置到启用性能分析截止于字段。
3. 在数据库上启用性能分析器后，用户可以在其会话上启用它。为此，请再次在[开发者模式工具](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html#developer-mode-tools)中切换启用性能分析按钮。默认情况下，会启用推荐的选项记录SQL和记录跟踪。要了解有关不同选项的更多信息，请前往[收集器](#performance-profiling-collectors)。
   ![../../../_images/profiling_debug_menu.png](https://www.odoo.com/documentation/19.0/_images/profiling_debug_menu.png)

启用性能分析器后，向服务器发出的所有请求都会被分析，并保存到`ir.profile`记录中。此类记录会被分组到当前性能分析会话中，该会话从启用性能分析器时开始，直到禁用时结束。

> **注意**
> Odoo Online数据库无法进行性能分析。

手动启动性能分析器可以方便地分析特定方法或部分代码。此代码可以是测试、计算方法、整个加载过程等。

要从Python代码启动性能分析器，请将其作为上下文管理器调用。您可以通过参数指定*要*记录的内容。有一个用于分析测试类的快捷方式：`self.profile()`。有关`collectors`参数的更多信息，请参阅[收集器](#performance-profiling-collectors)。

> **示例**
> ```python
with Profiler():
    do_stuff()
```

> **示例**
> ```python
with Profiler(collectors=['sql', PeriodicCollector(interval=0.1)]):
    do_stuff()
```

> **示例**
> ```python
with self.profile():
    with self.assertQueryCount(__system__=1211):
        do_stuff()
```
>
> > **注意**
> > 为了捕获退出上下文管理器时发出的查询（例如，刷新），性能分析器在`assertQueryCount`之外调用。

`class odoo.tools.profiler.Profiler`

用作开始记录某些执行的上下文管理器。默认将保存SQL和异步堆栈跟踪。

`__init__(collectors=None, db=Ellipsis, profile_session=None, description=None, disable_gc=False, params=None, log=False)`

- **Parameters**——- **db**–用于保存结果的数据库名称。默认将尝试自动确定数据库。使用值`None`以不在数据库中保存结果。- **collectors**–字符串和Collector对象的列表，例如：[‘sql’，PeriodicCollector(interval=0.2)]。使用`None`表示默认收集器- **profile_session**–用于对多个性能分析进行分组的会话描述。使用make_session(name)以采用默认格式。- **description**–当前性能分析器的描述建议：（路由名称／测试方法／加载模块，……）- **disable_gc**–在性能分析期间禁用gc的标志（有助于在性能分析期间避免gc，尤其是在SQL执行期间）- **params**–收集器可用的参数（如帧间隔）

启用性能分析器后，测试方法的所有执行都会被分析并保存到`ir.profile`记录中。此类记录会被分组到单个性能分析会话中。这在使用`@warmup`和`@users`装饰器时特别有用。

由于在堆栈跟踪中所有调用都被分组在一起，分析被多次调用的方法的性能分析结果可能会很复杂。添加**执行上下文**作为上下文管理器，以将结果分解为多个帧。

> **示例**
> ```python
for index in range(max_index):
    with ExecutionContext(current_index=index):  # Identify each call in speedscope results.
        do_stuff()
```

### 分析结果

要浏览性能分析结果，请确保[已在数据库上全局启用性能分析器](#performance-profiling-enable)，然后打开[开发者模式工具](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html#developer-mode-tools)并点击性能分析部分右上角的按钮。随即会打开按性能分析会话分组的`ir.profile`记录的列表视图。

![../../../_images/profiling_web.png](https://www.odoo.com/documentation/19.0/_images/profiling_web.png)

每条记录都有一个可点击的链接，可在新标签页中打开speedscope结果。

![../../../_images/flamegraph_example.png](https://www.odoo.com/documentation/19.0/_images/flamegraph_example.png)

Speedscope超出了本文档的范围，但有许多工具可以尝试：搜索、高亮相似帧、缩放到帧、时间线、左重、三明治视图……

根据已激活的性能分析选项，Odoo会生成不同的视图模式，您可以从顶部菜单访问它们。

![../../../_images/speedscope_modes.png](https://www.odoo.com/documentation/19.0/_images/speedscope_modes.png)

- Combined视图显示所有SQL查询和跟踪合并在一起的结果。
- Combined no context视图显示相同的结果，但忽略已保存的执行上下文<performance/profiling/enable>`。
- sql（no gap）视图显示所有SQL查询，就像它们一个接一个地执行一样，没有任何Python逻辑。这仅对优化SQL有用。
- sql（density）视图仅显示所有SQL查询，并在它们之间留有间隙。这有助于发现是SQL还是Python代码的问题，并识别许多小查询可以批量处理的区域。
- frames视图仅显示[定期收集器](#performance-profiling-collectors-periodic)的结果。

> **重要**
> 尽管性能分析器已设计为尽可能轻量，但它仍可能影响性能，尤其是在使用[同步收集器](#performance-profiling-collectors-sync)时。在分析speedscope结果时请记住这一点。

### 收集器

如果说性能分析器关乎性能分析的*何时*，那么收集器则负责*何事*。

每个收集器都以各自的格式和方式专门收集性能分析数据。它们可以通过[开发者模式工具](https://www.odoo.com/documentation/19.0/applications/general/developer_mode.html#developer-mode-tools)中各自的专用切换按钮从用户界面单独启用，或通过其键或类从Python代码启用。

Odoo中目前有四个可用的收集器：

| 名称 | 切换按钮 | Python键 | Python类 |
|---|---|---|---|
| [SQL收集器](#performance-profiling-collectors-sql) | 记录sql | `sql` | `SqlCollector` |
| [定期收集器](#performance-profiling-collectors-periodic) | 记录跟踪 | `traces_async` | `PeriodicCollector` |
| [QWeb收集器](#performance-profiling-collectors-qweb) | 记录qweb | `qweb` | `QwebCollector` |
| [同步收集器](#performance-profiling-collectors-sync) | 否 | `traces_sync` | `SyncCollector` |

默认情况下，性能分析器会启用SQL收集器和定期收集器。无论是从用户界面还是从Python代码启用，都是如此。

#### SQL收集器

SQL收集器保存当前线程中（针对所有游标）向数据库发出的所有SQL查询，以及堆栈跟踪。收集器的开销会为每个查询添加到被分析的线程中，这意味着在大量小查询上使用它可能会影响执行时间和其他性能分析器。

它对于调试查询计数特别有用，或用于在合并的speedscope视图中向[定期收集器](#performance-profiling-collectors-periodic)添加信息。

`class odoo.tools.profiler.SQLCollector`

保存当前线程中所有已执行的查询及调用堆栈。

#### 定期收集器

该收集器在单独的线程中运行，并以每个间隔保存被分析线程的堆栈跟踪。间隔（默认为10毫秒）可以通过用户界面中的间隔选项定义，或通过Python代码中的`interval`参数定义。

> **警告**
> 如果间隔设置为非常低的值，分析长请求将产生内存问题。如果间隔设置为非常高的值，短函数执行的信息将会丢失。

由于其单独的线程，它对执行时间的影响应该非常低，因此它是分析性能的最佳方式之一。

`class odoo.tools.profiler.PeriodicCollector(interval=None)`

#### QWeb收集器

该收集器保存所有指令的Python执行时间和查询。与[SQL收集器](#performance-profiling-collectors-sql)一样，在执行大量小指令时开销可能很大。收集的数据与其他收集器不同，可以使用自定义微件从`ir.profile`表单视图进行分析。

它主要用于优化视图。

`class odoo.tools.profiler.QwebCollector`

记录带有指令跟踪的qweb执行。

#### 同步收集器

该收集器保存每个函数调用和返回时的堆栈，并在同一线程上运行，这会极大地影响性能。

它有助于调试和理解复杂流程，并跟踪其在代码中的执行。但由于开销很高，不建议用于性能分析。

`class odoo.tools.profiler.SyncCollector`

同步记录完整执行。请注意，启动Odoo时可能需要提高–limit-memory-hard。

### 性能陷阱

- 注意随机性。多次执行可能导致不同结果。例如，在执行期间触发的垃圾收集器。
- 注意阻塞调用。在某些情况下，外部`c_call`在释放GIL之前可能需要一些时间，从而导致[定期收集器](#performance-profiling-collectors-periodic)出现意外长的帧。性能分析器应能检测到此情况并发出警告。如有需要，可以在此类调用之前手动触发性能分析器。
- 注意缓存。在`view`／`assets`／……进入缓存之前进行性能分析可能导致不同结果。
- 注意性能分析器的开销。当执行大量小查询时，[SQL收集器](#performance-profiling-collectors-sql)的开销可能很大。性能分析便于发现问题，但您可能希望禁用性能分析器以测量代码更改的真实影响。
- 性能分析结果可能占用大量内存。在某些情况下（例如，分析安装或长请求），您可能会达到内存限制，尤其是在渲染speedscope结果时，这可能导致HTTP 500错误。在这种情况下，您可能需要使用更高的内存限制启动服务器：`--limit-memory-hard $((8*1024**3))`。

<a id="good-practices"></a>

## 良好实践

### 批量操作

在使用记录集时，批量执行操作几乎总是更好。

> **示例**
> 不要在循环遍历记录集时调用运行SQL查询的方法，因为它将为该集合中的每条记录执行一次。
>
> ```python
def _compute_count(self):
    for record in self:
        domain = [('related_id', '=', record.id)]
        record.count = other_model.search_count(domain)
```
>
> 相反，请用`_read_group`替换`search_count`，以便为整批记录执行一条SQL查询。
>
> ```python
def _compute_count(self):
    domain = [('related_id', 'in', self.ids)]
    counts_data = other_model._read_group(domain, ['related_id'], ['__count'])
    mapped_data = dict(counts_data)
    for record in self:
        record.count = mapped_data.get(record, 0)
```
>
> > **注意**
> > 该示例并非在所有情况下都是最优或正确的。它仅是`search_count`的替代方案。另一种方案可以是预取并计数反向`One2many`字段。

> **示例**
> 不要逐条创建记录。
>
> ```python
for name in ['foo', 'bar']:
    model.create({'name': name})
```
>
> 相反，请累积创建值并对批量调用`create`方法。这样做基本没有影响，并有助于框架优化字段计算。
>
> ```python
create_values = []
for name in ['foo', 'bar']:
    create_values.append({'name': name})
records = model.create(create_values)
```

> **示例**
> 在循环内浏览单条记录时，未能预取记录集的字段。
>
> ```python
for record_id in record_ids:
    model.browse(record_id)
    record.foo  # One query is executed per record.
```
>
> 相反，请先浏览整个记录集。
>
> ```python
records = model.browse(record_ids)
for record in records:
    record.foo  # One query is executed for the entire recordset.
```
>
> 我们可以通过读取包含每条记录标识的字段`prefetch_ids`来验证记录是否已批量预取。同时浏览所有记录是不切实际的，
>
> 如有需要，可以使用`with_prefetch`方法禁用批量预取：
>
> ```python
for values in values_list:
    message = self.browse(values['id']).with_prefetch(self.ids)
```

### 降低算法复杂度

算法复杂度是衡量算法完成所需时间相对于输入规模`n`的指标。当复杂度较高时，随着输入变大，执行时间会快速增长。在某些情况下，可以通过正确准备输入数据来降低算法复杂度。

> **示例**
> 对于给定问题，让我们考虑一个由两个嵌套循环构成的朴素算法，其复杂度为O(n²)。
>
> ```python
for record in self:
    for result in results:
        if results['id'] == record.id:
            record.foo = results['foo']
            break
```
>
> 假设所有结果具有不同的标识，我们可以准备数据以降低复杂度。
>
> ```python
mapped_result = {result['id']: result['foo'] for result in results}
for record in self:
    record.foo = mapped_result.get(record.id)
```

> **示例**
> 选择不良的数据结构来保存输入可能导致二次复杂度。
>
> ```python
invalid_ids = self.search(domain).ids
for record in self:
    if record.id in invalid_ids:
        ...
```
>
> 如果`invalid_ids`是类似列表的数据结构，算法的复杂度可能是二次的。
>
> 相反，更建议使用集合操作，例如将`invalid_ids`转换为集合。
>
> ```python
invalid_ids = set(invalid_ids)
for record in self:
    if record.id in invalid_ids:
        ...
```
>
> 根据输入，也可以使用记录集操作。
>
> ```python
invalid_ids = self.search(domain)
for record in self - invalid_ids:
    ...
```

### 使用索引

数据库索引有助于加快搜索操作，无论是通过中的搜索还是通过用户界面。

```python
name = fields.Char(string="Name", index=True)
```

> **警告**
> 注意不要为每个字段建立索引，因为索引会占用空间，并在执行`INSERT`、`UPDATE`和`DELETE`之一时影响性能。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/backend/performance.html
