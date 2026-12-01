---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/backend/module.html
source_hash: sha256:c8c572c5e4e5617de2f6ab3888b91791cbd2d667fad9c3109b98fe262d833a8e
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 模块清单文件

<a id="manifest"></a>

## 清单文件

清单文件用于将一个python包声明为Odoo模块，并指定模块元数据。

它是一个名为`__manifest__.py`的文件，包含单个Python字典，其中每个键指定模块元数据。

```
{
    'name': "A Module",
    'version': '1.0',
    'depends': ['base'],
    'author': "Author Name",
    'category': 'Category',
    'description': """
    Description text
    """,
    # data files always loaded at installation
    'data': [
        'views/mymodule_view.xml',
    ],
    # data files containing optionally loaded demonstration data
    'demo': [
        'demo/demo_data.xml',
    ],
}
```

可用的清单文件字段有：

`name (str, required)`

该模块的人类可读名称

`version (str)`

此模块的版本，应遵循[语义化版本](https://semver.org)规则

`description (str)`

该模块的扩展描述，采用reStructuredText格式

`author (str)`

模块作者的名称

`website (str)`

模块作者的网站网址

`license (str, defaults: LGPL-3)`

该模块的分发许可证。可能的值：

- `GPL-2`
- `GPL-2 or any later version`
- `GPL-3`
- `GPL-3 or any later version`
- `AGPL-3`
- `LGPL-3`
- `Other OSI approved licence`
- `OEEL-1` (Odoo Enterprise Edition License v1.0)
- `OPL-1` (Odoo Proprietary License v1.0)
- `Other proprietary`

`category (str, default: Uncategorized)`

在Odoo中的分类类别，该模块的大致业务领域。

虽然建议使用[现有类别](https://github.com/odoo/odoo/blob/19.0/odoo/addons/base/data/ir_module_category_data.xml)，但该字段为自由格式，未知类别会被即时创建。可以使用分隔符`/`创建类别层级，例如`Foo / Bar`将创建一个类别`Foo`、一个作为`Foo`子类别的类别`Bar`，并将`Bar`设置为该模块的类别。

`depends (list(str))`

必须在此模块之前加载的Odoo模块，要么因为此模块使用了它们创建的功能，要么因为它修改了它们定义的资源。

安装模块时，其所有依赖项都会先于其安装。同样，依赖项会在模块加载之前加载。

> **注意**
> 模块`base`始终安装在任何Odoo实例中。但您仍需将其指定为依赖项，以确保在`base`更新时您的模块也会更新。

`data (list(str))`

必须随模块始终安装或更新的数据文件列表。模块根目录中的路径列表

`demo (list(str))`

仅在*演示模式*下安装或更新的数据文件列表

`auto_install (bool or list(str), default: False)`

如果为`True`，当其所有依赖项都已安装时，此模块将自动安装。

它通常用于实现两个原本独立的模块之间协同集成的“链接模块”。

例如，`sale_crm`同时依赖于`sale`和`crm`，并设置为`auto_install`。当`sale`和`crm`都已安装时，它会自动将CRM活动跟踪添加到销售订单，而`sale`或`crm`彼此都无需感知对方。

如果它是一个列表，则必须包含依赖项的子集。一旦子集中的所有依赖项都已安装，此模块将自动安装。其余依赖项也将自动安装。如果列表为空，则无论其依赖项如何，此模块将始终自动安装，并且这些依赖项也将被安装。

`external_dependencies (dict(key=list(str)))`

包含python和／或二进制依赖项的字典。

对于python依赖项，必须为此字典定义`python`键，并应为其分配要导入的python模块列表。

对于二进制依赖项，必须为此字典定义`bin`键，并应为其分配二进制可执行文件名称列表。

如果主机上未安装python模块，或者在主机的PATH环境变量中找不到二进制可执行文件，则不会安装该模块。

`application (bool, default: False)`

该模块应被视为功能完备的应用程序（`True`），还是仅为现有应用程序模块提供一些额外功能的技术模块（`False`）。

`assets (dict)`

关于如何在各种资源包中加载所有静态文件的定义。有关如何描述资源包的更多详细信息，请参阅[资源包](../frontend/assets.md#reference-assets)页面。

`installable (bool default: True)`

用户是否应该能够从Web界面安装该模块。

`maintainer (str)`

负责维护此模块的个人或实体，默认假定作者即为维护者。

`{pre_init, post_init, uninstall}_hook (str)`

用于模块安装／卸载的钩子，其值应为字符串，表示在模块的`__init__.py`中定义的函数的名称。

`pre_init_hook`仅接受env作为其参数，此函数在模块安装之前执行。

`post_init_hook`仅接受env作为其参数，此函数在模块安装之后立即执行。

`uninstall_hook`仅接受env作为其参数，此函数在模块卸载之后执行。

仅当此模块所需的设置／清理通过应用程序接口极难或不可能实现时，才应使用这些钩子。

`sequence (int)`

您的模块在应用程序模块内的列表中的显示位置。数字越小，您的模块在列表中的位置越靠前。默认情况下，其设置为`100`。

`active (bool)`

已弃用。由`auto_install`取代。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/backend/module.html
