---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/website_theme/06_going_live.html
source_hash: sha256:2e06d4b255940a941a08f43f666beab61efa6d2eb0e1510d9eb8415f028edec6
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第6章——上线

<a id="translations"></a>

## 翻译

恭喜！您的客户拥有设计精美的主页和联系人页面，电子商务已完全适配Airproof设计。太棒了！

现在，客户希望将网站翻译成法语。为此：

1. 在设置中将法语添加到网站，并通过预设在页眉中启用语言切换器。
2. 然后对于翻译，您有多个选项（通常在生产环境上线后进行）。对于本练习，我们将在本地测试其中2个：
   - 通过编辑器翻译`Airproof Mini`产品页面的内容。
   - 通过视图翻译主页轮播的内容。

> **另见**
> 请参阅关于[前端](../../howtos/website_themes/translations.md#website-themes-translations-frontend)和[后端](../../howtos/website_themes/translations.md#website-themes-translations-backend)翻译的参考文档。

> **注意**
> 您也可以通过`.po`文件的[导出／导入](../../howtos/website_themes/translations.md#website-themes-translations-export)创建翻译。然而，此方法仅在模块的导入期间有效一次。之后再通过`.po`文件进行更改会相当复杂。因此，我们建议您通过编辑器或直接通过视图进行翻译。

解决方案

要为语言切换器添加的预设为：

<a id="id1"></a>

`/website_airproof/data/presets.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
   <!-- Activate language selector -->
   <record id="website.header_language_selector" model="ir.ui.view">
      <field name="active" eval="True" />
   </record>
</odoo>
```

通过编辑器进行翻译：

1. 将网站切换为法语。
2. 转到产品页面。
3. 点击编辑‣翻译。
4. 修改以`yellow`突出显示的所有部分。

通过视图进行翻译：

1. 激活开发者模式。
2. 转到设置，然后在菜单技术‣用户界面：视图中。
3. 搜索要翻译的页面的名称。在本例中，在`View Architecture`中搜索`homepage`。
4. 找到您的页面后，点击EN（位于页面架构顶部）。
5. 这会打开一个弹出窗口，您首先会在其中看到英文部分。然后在下方，可以看到所有可进行的法语翻译。

<a id="module-import"></a>

## 模块导入

做得好！网站现已完全完成，您的模块已准备好安装在客户的SaaS数据库中。

在此之前，请在新数据库上测试导入过程。

> **另见**
> 请参阅关于如何在Odoo SaaS数据库上[部署模块](../../howtos/website_themes/going_live.md)的参考文档。

- 确保在模块安装之前已在数据库上安装`base_import_module`。
- 验证已安装所有必需的应用。
- 跳过主题安装步骤，从零开始。

<a id="conclusion"></a>

## 结论

恭喜您完成**为网站主题构建模块**教程！您已成功经历每个阶段，从设置开发环境到启动完全定制的Odoo网站主题。

在整个过程中，您已掌握：

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/website_theme/06_going_live.html
