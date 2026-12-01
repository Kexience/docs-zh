---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/odoo_editor.html
source_hash: sha256:4d18e9b747dfe2ed716cbe172b1b26b7483bc58cc0a0a57c0045f87f42ca0952
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# Odoo Editor

Odoo Editor是Odoo自己的富文本编辑器。其源码可以在[odoo-editor目录](https://github.com/odoo/odoo/blob/19.0/addons/web_editor/static/src/js/editor/odoo-editor)中找到。

<a id="powerbox"></a>

## Powerbox

Powerbox是一块用户界面，其中包含按[类别](#reference-frontend-odoo-editor-powerbox-category)组织的[命令](#reference-frontend-odoo-editor-powerbox-command)。在编辑器中输入`/`时会出现该界面。用户输入文本时可以过滤这些命令，并可以使用方向键进行导航。

![输入“/”后打开的Powerbox。](https://www.odoo.com/documentation/19.0/_images/powerbox.png)

### 修改Powerbox

同一时间只应实例化一个Powerbox，这项工作由编辑器本身完成。其Powerbox实例可以在其`powerbox`实例变量中找到。要更改Powerbox的内容和选项，请在编辑器实例化之前更改传递给编辑器的选项。

> **重要**
> 切勿自行实例化Powerbox。请始终使用当前编辑器自身的实例。

> **示例**
> 假设我们想仅为`mass_mailing`模块向Powerbox添加一个新命令`Document`。我们想将其添加到名为`Documentation`的新类别中，并希望它位于Powerbox的最顶部。
>
> `mass_mailing`[扩展](https://github.com/odoo/odoo/blob/19.0/addons/mass_mailing/static/src/js/wysiwyg.js)`web_editor`的[Wysiwyg类](https://github.com/odoo/odoo/blob/19.0/addons/web_editor/static/src/js/wysiwyg/wysiwyg.js)，该类在其`start`方法中实例化编辑器。在此之前，它会调用自身的`_getPowerboxOptions`方法，可以方便地重写该方法以添加我们的新命令。
>
> 由于`mass_mailing`已经重写了`_getPowerboxOptions`，我们只需向其中添加我们的新命令：
>
> ```javascript
_getPowerboxOptions: function () {
    const options = this._super();
    // (existing code before the return statement)
    options.categories.push({
        name: _t('Documentation'),
        priority: 300,
    });
    options.commands.push({
        name: _t('Document'),
        category: _t('Documentation'),
        description: _t("Add this text to your mailing's documentation"),
        fontawesome: 'fa-book',
        priority: 1, // This is the only command in its category anyway.
    });
    return options;
}
```
>
> > **重要**
> > 为了使命令和类别的名称与描述能够被翻译，请确保将它们包裹在`_t`函数中。
>
> 为避免优先级失控攀升，请勿为优先级使用随机数字：查看已存在哪些其他优先级并据此选择您的值（就像您为`z-index`所做的那样）。

### 打开自定义Powerbox

可以使用自定义的类别和命令集打开Powerbox，从而绕过所有预先存在的类别和命令。为此，请调用Powerbox的`open`方法，并向其传递自定义命令和类别。

![粘贴图片网址时使用自定义类别和命令打开的Powerbox。](https://www.odoo.com/documentation/19.0/_images/powerbox-custom.png)

> **示例**
> 我们需要Powerbox的当前实例，该实例可以在当前编辑器中找到。在[Wysiwyg类](https://github.com/odoo/odoo/blob/19.0/addons/web_editor/static/src/js/wysiwyg/wysiwyg.js)中，您会发现它为`this.odooEditor.powerbox`。
>
> 现在，使用自定义“Documentation”类别中的自定义“Document”命令打开它：
>
> ```javascript
this.odooEditor.powerbox.open(
    [{
        name: _t('Document'),
        category: _t('Documentation'),
        description: _t("Add this text to your mailing's documentation"),
        fontawesome: 'fa-book',
        priority: 1, // This is the only command in its category anyway.
    }],
    [{
        name: _t('Documentation'),
        priority: 300,
    }]
);
```

### 过滤命令

有三种过滤命令的方法：

1. 通过`powerboxFilters`[Powerbox选项](#reference-frontend-odoo-editor-powerbox-options)。
2. 通过给定[命令](#reference-frontend-odoo-editor-powerbox-command)的`isDisabled`条目。
3. 用户只需在打开Powerbox后输入文本即可过滤命令。它会将该文本与类别和命令的名称进行模糊匹配。

![使用单词“head”过滤命令后的Powerbox。](https://www.odoo.com/documentation/19.0/_images/powerbox-filtered.png)

<a id="reference"></a>

### 参考

#### 类别

| 名称 | 类型 | 描述 |
|---|---|---|
| `name` | `string` | 该类别的名称 |
| `priority` | `number` | 用于对类别排序：优先级较高的类别在Powerbox中显示得更靠上（优先级相同的类别按字母顺序排序） |

> **注意**
> 如果存在多个同名的类别，它们将被合并为一个。其优先级将是最后声明的该类别版本中所定义的优先级。

#### 命令

| 名称 | 类型 | 描述 |
|---|---|---|
| `name` | `string` | 该命令的名称 |
| `category` | `string` | 该命令所属类别的名称 |
| `description` | `string` | 描述该命令的一段简短文本 |
| `fontawesome` | `string` | 将用作该命令图标的*Font Awesome*的名称 |
| `priority` | `number` | 用于对命令排序：优先级较高的命令在Powerbox中显示得更靠上（优先级相同的命令按字母顺序排序） |
| `callback` | `function` (`() => void`) | 选择该命令时要执行的函数（可以是异步的） |
| `isDisabled`（可选） | `function` (`() => void`) | 在特定条件下用于禁用该命令的函数（当其返回`true`时，该命令将被禁用） |

> **注意**
> 如果该命令指向尚不存在的类别，则将创建该类别并将其追加到Powerbox的末尾。

#### 选项

以下选项可以传递给OdooEditor，然后这些选项将被传递给Powerbox的实例：

| 名称 | 类型 | 描述 |
|---|---|---|
| `commands` | `array of commands` | 要添加到编辑器所定义的默认命令中的命令 |
| `categories` | `array of categories` | 要添加到编辑器所定义的默认类别中的类别 |
| `powerboxFilters` | `array of functions` (`commands => commands`) | 用于过滤Powerbox中显示的命令的函数 |
| `getContextFromParentRect` | `function` (`() => DOMRect`) | 返回编辑器的某个祖先元素的`DOMRect`的函数（当编辑器位于iframe中时可能有用） |

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/odoo_editor.html
