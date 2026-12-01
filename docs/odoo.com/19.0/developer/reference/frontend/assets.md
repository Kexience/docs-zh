---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/assets.html
source_hash: sha256:86958a2eceb1b92f2c6a7ad6bda0cb6b25aa8f769704c61794907c56f582291c
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 资源

在Odoo中管理资源并不像在其他一些应用中那样简单。原因之一是我们有多种情形，其中需要部分而非全部资源。例如，网页客户端、销售点应用、网站乃至移动应用的需求各不相同。此外，某些资源可能很大，但很少需要：在这种情况下，我们可能希望[延迟加载（按需）](#frontend-assets-lazy-loading)它们。

<a id="asset-types"></a>

## 资源类型

存在三种不同的资源类型：代码（`js`文件）、样式（`css`或`scss`文件）和模板（`xml`文件）。

`Code`

Odoo支持三种不同类型的javascript文件。所有这些文件随后会被处理（原生JS模块会被转换为odoo模块），然后被压缩（如果不在`debug=assets`[模式](./framework_overview.md#frontend-framework-assets-debug-mode)下），并拼接。结果随后会被保存为文件附件。这些文件附件通常通过页面`<head>`部分中的`<script>`标签（作为静态文件）加载。

`Style`

可以使用`css`或[scss](https://sass-lang.com/)进行样式设置。与javascript文件一样，这些文件会被处理（`scss`文件会被转换为`css`），然后被压缩（同样，如果不在`debug=assets`[模式](./framework_overview.md#frontend-framework-assets-debug-mode)下），并拼接。结果随后会被保存为文件附件。然后它们通常通过页面`<head>`部分中的`<link>`标签（作为静态文件）加载。

`Template`

模板（静态`xml`文件）以不同方式处理：每当需要它们时，只需从文件系统读取，并拼接。

每当浏览器加载odoo时，它会调用`/web/webclient/qweb/`控制器来获取[模板](./qweb.md#reference-qweb)。

需要了解的是，在大多数情况下，浏览器仅在首次加载页面时执行请求。这是因为这些资源中的每一个都与校验和相关联，该校验和被注入页面源代码中。校验和随后会被添加到网址中，这意味着可以安全地将缓存标头设置为较长时间。

<a id="bundles"></a>

## 资源包

Odoo资源按*资源包*分组。每个资源包（特定类型的*文件路径列表*：`xml`、`js`、`css`或`scss`）列在[模块清单文件](../backend/module.md#reference-module-manifest)中。文件可以使用[glob](https://en.wikipedia.org/wiki/Glob_(programming))语法声明，这意味着可以使用单行声明多个资源文件。

资源包在每个模块的`__manifest__.py`中定义，使用专用的`assets`键，其中包含字典。该字典将资源包名称（键）映射到其包含的文件列表（值）。如下所示：

```python
'assets': {
    'web.assets_backend': [
        'web/static/src/xml/**/*',
    ],
    'web.assets_common': [
        'web/static/lib/bootstrap/**/*',
        'web/static/src/js/boot.js',
        'web/static/src/js/webclient.js',
        'web/static/src/xml/webclient.xml',
    ],
    'web.assets_unit_tests': [
        'web/static/src/js/webclient.test.js',
    ],
},
```

以下是大多数odoo开发者需要了解的一些重要资源包列表：

- `web.assets_common`：此资源包包含网页客户端、网站以及销售点共用的大多数资源。它应包含odoo框架的较低层级构建块。请注意，它包含定义odoo模块系统的`boot.js`文件。
- `web.assets_backend`：此资源包包含网页客户端特有的代码（特别是网页客户端／动作管理器／视图／静态XML模板）
- `web.assets_frontend`：此资源包涉及公共网站特有的所有内容：电子商务、门户、论坛、博客、……
- `web.assets_unit_tests`：所有javascript单元测试代码（测试、辅助函数、模拟对象）

### 操作

通常，处理资源很简单：只需向常用资源包（如`assets_common`或`assets_backend`）添加一些新文件。但还有其他操作可用于涵盖一些更特定的用例。

请注意，所有针对特定资源文件的指令（即`before`、`after`、`replace`和`remove`）都需要该文件事先已声明，要么在层次结构中更靠上的清单文件中声明，要么在具有较小序列的`ir.asset`记录中声明。

#### `append`

此操作添加一个或多个文件。由于它是最常见的操作，只需使用文件名即可完成：

```python
'web.assets_common': [
    'my_addon/static/src/js/**/*',
],
```

默认情况下，向资源包添加简单字符串会将匹配glob模式的文件追加到资源包末尾。显然，该模式也可以直接是单个文件路径。

#### `prepend`

在资源包开头添加一个或多个文件。

当需要将特定文件放在资源包中其他文件之前时很有用（例如对于css文件）。`prepend`操作使用以下语法调用：`('prepend', <path>)`。

```python
'web.assets_common': [
    ('prepend', 'my_addon/static/src/css/bootstrap_overridden.scss'),
],
```

#### `before`

在特定文件之前添加一个或多个文件。

在资源包开头前置文件可能不够精确。`before`指令可用于将给定文件添加到目标文件正*之前*。它通过用3元素元组`('before', <target>, <path>)`替换常规路径来声明。

```python
'web.assets_common': [
    ('before', 'web/static/src/css/bootstrap_overridden.scss', 'my_addon/static/src/css/bootstrap_overridden.scss'),
],
```

#### `after`

在特定文件之后添加一个或多个文件。

与`before`相同，匹配的文件会被追加到目标文件正*之后*。它通过用3元素元组`('after', <target>, <path>)`替换常规路径来声明。

```python
'web.assets_common': [
    ('after', 'web/static/src/css/list_view.scss', 'my_addon/static/src/css/list_view.scss'),
],
```

#### `include`

使用嵌套资源包。

`include`指令是一种在其他资源包中使用资源包以最小化清单文件大小的方法。在Odoo中，我们使用子资源包（按约定以下划线为前缀）来批量处理在多个其他资源包中使用的文件。然后可以像这样将子资源包指定为对`('include', <bundle>)`：

```python
'web.assets_common': [
    ('include', 'web._primary_variables'),
],
```

#### `remove`

移除一个或多个文件。

在某些情况下，您可能希望从资源包中移除一个或多个文件。这可以使用`remove`指令通过指定对`('remove', <target>)`来完成：

```python
'web.assets_common': [
    ('remove', 'web/static/src/js/boot.js'),
],
```

#### `replace`

用一个或多个文件替换资源文件。

假设资源不仅需要被移除，您还希望在完全相同的位置插入该资源的新版本。这可以使用`replace`指令通过3元素元组`('replace', <target>, <path>)`来完成：

```python
'web.assets_common': [
    ('replace', 'web/static/src/js/boot.js', 'my_addon/static/src/js/boot.js'),
],
```

### 加载顺序

资源加载顺序有时至关重要且必须是确定性的，主要为了样式表优先级和设置脚本。Odoo中的资源按以下方式处理：

1. 当调用资源包时（例如`t-call-assets="web.assets_common"`），会生成空资源列表
2. 获取与该资源包匹配的所有`ir.asset`类型的记录，并按序列号排序。然后处理序列严格小于16的所有记录，并将其应用于当前资源列表。
3. 在其清单文件中为所述资源包声明资源的所有模块将其资源操作应用于此列表。这按照模块依赖顺序完成（例如`web`资源在`website`之前处理）。如果指令尝试添加列表中已存在的文件，则不对该文件执行任何操作。换句话说，列表中仅保留文件的首次出现。
4. 然后处理并应用其余`ir.asset`记录（那些序列大于或等于16的记录）。

在清单文件中声明的资源可能需要按特定顺序加载，例如在加载lib文件夹时`jquery.js`必须在所有其他jquery脚本之前加载。一种解决方案是创建具有较小序列的[ir.asset](#frontend-assets-ir-asset)记录或‘prepend’指令，但还有另一种更简单的方法。

由于资源列表中每个文件路径的唯一性得到保证，您可以在包含它的glob之前提及任何特定文件。因此，该文件将在列表中出现在glob包含的所有其他文件之前。

```python
'web.assets_common': [
    'my_addon/static/lib/jquery/jquery.js',
    'my_addon/static/lib/jquery/**/*',
],
```

> **注意**
> 移除／替换模块*a*中声明的资源的模块*b*必须依赖于它。尝试操作尚未声明的资源将导致错误。

<a id="lazy-loading"></a>

## 延迟加载

有时动态加载文件和／或资源包很有用，例如仅在需要库时加载。为此，Odoo框架提供了一些辅助函数，位于`@web/core/assets`中。

```javascript
await loadAssets({
    jsLibs: ["/web/static/lib/stacktracejs/stacktrace.js"],
});
```

`loadAssets(assets)`

- **参数** — - **assets**（`Object()`）–应加载的各种资源的描述
- **返回** — Promise<void>

加载由`assets`参数描述的资源。它是一个对象，可能包含以下键：

| 键 | 类型 | 描述 |
|---|---|---|
| `jsLibs` | `string[]` | javascript文件网址列表 |
| `cssLibs` | `string[]` | css文件网址列表 |

`useAssets(assets)`

- **参数** — - **assets**（`Object()`）–应加载的各种资源的描述

当组件需要在其`onWillStart`方法中加载某些资源时，此钩子很有用。它在内部调用`loadAssets`。

<a id="the-asset-model-ir-asset"></a>

## 资源模型（`ir.asset`）

在大多数情况下，在清单文件中声明的资源已基本足够。然而，为了更大的灵活性，框架还支持在数据库中声明的动态资源。

这通过创建`ir.asset`记录来完成。这些记录将被处理，就像在模块清单文件中找到一样，并且它们与其清单文件对应项具有相同的表达能力。

`class odoo.addons.base.models.ir_asset.IrAsset(env: Environment, ids: tuple[IdType, ...], prefetch_ids: Reversible[IdType])`

此模型有两个作用：

1. 它提供返回在给定附加模块列表中声明的所有文件路径列表的函数（参见_get_addon_paths）；
2. 它允许创建‘ir.asset’记录以向特定资源包添加额外指令。

`name`

资源记录的名称（用于识别目的）。

`bundle`

将应用资源的资源包。

`directive (default= append)`

此字段决定如何解释`path`（以及需要的`target`）。以下是可用指令及其所需参数的列表：

- **append**：`path`
- **prepend**：`path`
- **before**：`target`、`path`
- **after**：`target`、`path`
- **include**：`path`（解释为**资源包名称**）
- **remove**：`path`（解释为要移除的**目标资源**）
- **replace**：`target`、`path`

`path`

定义以下之一的字符串：

- 附加模块文件系统中资源文件的**相对路径**；
- 附加模块文件系统中一组资源文件的**glob模式**；
- 附件或外部资源文件的**网址**；
- 使用`include`指令时的**资源包名称**。

`target`

用于在资源包中指定位置的目标文件。仅可与`replace`、`before`和`after`指令一起使用。

`active (default= True)`

记录是否有效

`sequence (default= 16)`

资源记录的加载顺序（升序）。序列小于16意味着该资源将在清单文件中声明的资源*之前*处理。

> **另见**
> 请注意，`ir.asset`用例主要用于与网站相关的应用，因为它允许条件资源（例如，启用样式选项时）。
>
> 在这种情况下，在XML中定义记录时，应优先使用`<asset id="...">`语法，而非`<record id="..." model="ir.asset">`语法。
>
> 参见[资源](../backend/data.md#reference-data-asset)，特别是关于`active`值的内容。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/assets.html
