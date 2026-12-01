---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/master_odoo_web_framework/02_create_gallery_view.html
source_hash: sha256:fb49eb8d6b575dac3514e9a2be2b05f391737ecede95efccf48466229d47f53b
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第2章：创建图库视图

让我们看看如何从零开始创建一个新视图。在某种程度上，这并不难做到，但确实没有很好的资源来说明如何做到。请注意，大多数情况应该通过自定义现有视图或使用客户端动作来解决。

对于本练习，我们假设要创建一个`gallery`视图，该视图让我们可以用图像字段表示一组记录。

这个问题当然可以用看板视图解决，但这意味着无法在同一动作中同时拥有常规看板视图和图库视图。

让我们来制作一个图库视图。每个图库视图将由其架构中的`image_field`属性定义：

```xml
<gallery image_field="some_field"/>
```

要完成本章中的任务，您需要安装awesome_gallery附加模块。该附加模块包含添加新视图所需的服务器文件。

![../../../_images/overview2.png](https://www.odoo.com/documentation/19.0/_images/overview2.png)

解决方案

本章每个练习的解决方案托管在[官方Odoo教程仓库](https://github.com/odoo/tutorials/commits/19.0-master-odoo-web-framework-solutions/awesome_gallery)上。

## 1. 制作helloworld视图

第一步是创建一个带有简单组件的JavaScript实现。

1. 在`static/src`中创建`gallery_view.js`、`gallery_controller.js`和`gallery_controller.xml`文件。
2. 在`gallery_controller.js`中实现一个简单的helloworld组件。
3. 在`gallery_view.js`中，导入控制器，创建一个视图对象，并将其注册到视图注册表中，名称为`gallery`。
   > **示例**
   > 以下是如何定义视图对象的示例：
   >
   > ```js
import { registry } from "@web/core/registry";
import { MyController } from "./my_controller";

export const myView = {
      type: "my_view",
      display_name: "MyView",
      icon: "oi oi-view-list",
      multiRecord: true,
      Controller: MyController,
};

registry.category("views").add("my_controller", myView);
```
4. 将`gallery`添加为`contacts.action_contacts`动作中的视图类型之一。
5. 确保在切换到图库视图时可以看到helloworld组件。

![../../../_images/view_button.png](https://www.odoo.com/documentation/19.0/_images/view_button.png)

![../../../_images/new_view.png](https://www.odoo.com/documentation/19.0/_images/new_view.png)

## 2. 使用Layout组件

到目前为止，我们的图库视图看起来不像标准视图。让我们使用`Layout`组件来获得与其他视图相同的标准功能。

1. 导入`Layout`组件并将其添加到`GalleryController`的`components`中。
2. 更新模板以使用`Layout`。它需要一个`display`属性，该属性可以在`props.display`中找到。

![../../../_images/layout.png](https://www.odoo.com/documentation/19.0/_images/layout.png)

## 3. 解析架构

目前，我们的图库视图没有做太多事情。让我们从读取视图架构中包含的信息开始。

解析架构的过程通常使用特定于每个视图的`ArchParser`完成。它继承自通用的`XMLParser`类。

> **示例**
> 以下是ArchParser可能的样子示例：
>
> ```js
export class MyCustomArchParser {
    parse(xmlDoc) {
       const myAttribute = xmlDoc.getAttribute("my_attribute")
       return {
           myAttribute,
       }
    }
}
```

1. 在其自己的文件中创建`ArchParser`类。
2. 使用它读取`image_field`信息。
3. 更新`gallery`视图代码，将其添加到控制器接收的属性中。

> **注意**
> 像这样做可能有点小题大做，因为我们基本上只需要从架构中读取一个属性，但这是其他所有odoo视图使用的设计，因为它让我们可以将一些预处理从控制器中提取出来。

> **另见**
> [示例：图表架构解析器](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/views/graph/graph_arch_parser.js)

## 4. 加载一些数据

现在让我们从服务器获取一些真实数据。为此，我们必须使用orm服务的`webSearchRead`。

> **示例**
> 以下是使用`webSearchRead`从模型获取记录的示例：
>
> ```js
const { length, records } = this.orm.webSearchRead(this.resModel, domain, {
   specification: {
        [this.fieldToFetch]: {},
        [this.secondFieldToFetch]: {},
    },
    context: {
        bin_size: true,
    }
})
```

1. 向`GalleryController`添加`loadImages(domain) {...}`方法。它应该执行来自orm服务的`webSearchRead`调用，以获取与域对应的记录，并使用在属性中接收的`imageField`。
2. 如果您没有在调用的上下文中包含`bin_size`，您将收到以base64编码的图像字段。确保将`bin_size`放在上下文中以接收图像字段的大小。我们稍后将显示图像。
3. 修改`setup`代码，在`onWillStart`和`onWillUpdateProps`钩子中调用该方法。
4. 修改模板，在`Layout`组件的默认插槽内显示每个图像的id和大小。

> **注意**
> 加载数据的代码将在下一个练习中移动到适当的模型中。

![../../../_images/gallery_data.png](https://www.odoo.com/documentation/19.0/_images/gallery_data.png)

## 5. 解决并发问题

目前，我们的代码不能防止并发。如果将域更改两次，将触发两次`loadImages(domain)`。因此，我们有两个请求，它们可能因不同因素在不同时间到达。在收到第二个请求的响应之后再收到第一个请求的响应将导致状态不一致。

来自Odoo的`KeepLast`原语解决了这个问题，它管理任务列表，并且只保持最后一个任务处于活动状态。

1. 从`@web/core/utils/concurrency`导入`KeepLast`。
2. 在模型中实例化一个`KeepLast`对象。
3. 将`webSearchRead`调用添加到`KeepLast`中，以便仅解析最后一个调用。

> **另见**
> [示例：KeepLast的用法](https://github.com/odoo/odoo/blob/ebf646b44f747567ff8788c884f7f18dffd453e0/addons/web/static/src/core/model_field_selector/model_field_selector_popover.js#L164)

## 6. 重组代码

真实视图组织得更有条理。在本例中，这可能是小题大做，但其目的是学习如何在Odoo中组织代码。此外，这将更好地适应不断变化的需求。

1. 将所有模型代码移动到其自己的`GalleryModel`类中。
2. 将所有渲染代码移动到`GalleryRenderer`组件中。
3. 在`GalleryController`中导入`GalleryModel`和`GalleryRenderer`以使其正常工作。

## 7. 使视图可扩展

要扩展视图，可以导入图库视图对象并根据自己的喜好对其进行修改。问题是，目前无法定义自定义模型或渲染器，因为它在控制器中是硬编码的。

1. 在图库视图文件中导入`GalleryModel`和`GalleryRenderer`。
2. 向图库视图对象添加`Model`和`Renderer`键，并将它们分配给`GalleryModel`和`GalleryRenderer`。将`Model`和`Renderer`作为属性传递给控制器。
3. 删除控制器中的硬编码导入，并从属性中获取它们。
4. 使用[t-component](https://github.com/odoo/owl/blob/master/doc/v2/reference/component.md#dynamic-sub-components)来拥有动态子组件。

> **注意**
> 现在有人可以通过修改渲染器来扩展图库视图，方法如下：
>
> ```js
import { registry } from '@web/core/registry';
import { galleryView } from '@awesome_gallery/gallery_view';
import { GalleryRenderer } from '@awesome_gallery/gallery_renderer';

export class MyExtendedGalleryRenderer extends GalleryRenderer {
   static template = "my_module.MyExtendedGalleryRenderer";
   setup() {
      super.setup();
      console.log("my gallery renderer extension");
   }
}

registry.category("views").add("my_gallery", {
   ...galleryView,
   Renderer: MyExtendedGalleryRenderer,
});
```

## 8. 显示图像

更新渲染器，以便在设置字段时以美观的方式显示图像。如果`image_field`为空，则显示一个空框。

有一个控制器允许从记录中检索图像。您可以使用此代码片段来构造链接：

```js
import { url } from "@web/core/utils/urls";
const url = url("/web/image", {
   model: resModel,
   id: image_id,
   field: imageField,
});
```

![../../../_images/tshirt_images.png](https://www.odoo.com/documentation/19.0/_images/tshirt_images.png)

## 9. 点击时切换到表单视图

更新渲染器以响应对图像的点击并切换到表单视图。您可以使用来自动作服务的`switchView`函数。

> **另见**
> [代码：switchView函数](https://github.com/odoo/odoo/blob/db2092d8d389fdd285f54e9b34a5a99cc9523d27/addons/web/static/src/webclient/actions/action_service.js#L1064)

## 10. 添加可选工具提示

在鼠标悬停时显示一些附加信息很有用。

1. 更新代码以允许架构上有一个可选的附加属性：
   ```xml
<gallery image_field="some_field" tooltip_field="some_other_field"/>
```
2. 在鼠标悬停时，显示工具提示字段的内容。如果该字段是字符字段、数字字段或多对一字段，它应该可以工作。要向html元素添加工具提示，可以将字符串放在该元素的`data-tooltip`属性中。
3. 更新客户图库视图架构，将客户添加为工具提示字段。

![../../../_images/image_tooltip.png](https://www.odoo.com/documentation/19.0/_images/image_tooltip.png)

> **另见**
> [示例：t-att-data-tooltip的用法](https://github.com/odoo/odoo/blob/145fe958c212ddef9fab56a232c8b2d3db635c8e/addons/survey/static/src/views/widgets/survey_question_trigger/survey_question_trigger.xml#L8)

## 11. 添加分页

让我们在控制面板上添加一个分页器，并像在常规Odoo视图中一样管理所有分页。

![../../../_images/pagination.png](https://www.odoo.com/documentation/19.0/_images/pagination.png)

> **另见**
> - [代码：usePager钩子](https://github.com/odoo/odoo/blob/19.0/addons/web/static/src/search/pager_hook.js)
> - [示例：列表控制器中的usePager](https://github.com/odoo/odoo/blob/48ef812a635f70571b395f82ffdb2969ce99da9e/addons/web/static/src/views/list/list_controller.js#L109-L128)

## 12. 验证视图

到目前为止，我们有一个美观且有用的视图。但在现实生活中，我们可能会遇到用户错误编码其图库视图的`arch`的问题：它目前只是一段非结构化的XML。

让我们添加一些验证！在Odoo中，XML文档可以用RN文件（RelaxNG文件）描述，然后进行验证。

1. 添加一个描述当前语法的RNG文件：
   - 强制属性`image_field`。
   - 可选属性：`tooltip_field`。
2. 添加一些代码以确保所有视图都根据此RNG文件进行验证。
3. 顺便确保`image_field`和`tooltip_field`是当前模型的字段。

由于验证RNG文件并非易事，以下代码片段可提供帮助：

```python
# -*- coding: utf-8 -*-
import logging
import os

from lxml import etree

from odoo.loglevels import ustr
from odoo.tools import misc, view_validation

_logger = logging.getLogger(__name__)

_viewname_validator = None

@view_validation.validate('viewname')
def schema_viewname(arch, **kwargs):
      """ Check the gallery view against its schema

      :type arch: etree._Element
      """
      global _viewname_validator

      if _viewname_validator is None:
         with misc.file_open(os.path.join('modulename', 'rng', 'viewname.rng')) as f:
            _viewname_validator = etree.RelaxNG(etree.parse(f))

      if _viewname_validator.validate(arch):
         return True

      for error in _viewname_validator.error_log:
         _logger.error(ustr(error))
      return False
```

> **另见**
> [示例：图表视图的RNG文件](https://github.com/odoo/odoo/blob/70942e4cfb7a8993904b4d142e3b1749a40db806/odoo/addons/base/rng/graph_view.rng)

## 13. 上传图像

我们的图库视图不允许用户上传图像。让我们来实现该功能。

1. 使用`FileUploader`组件在每个图像上添加一个按钮。
2. `FileUploader`组件接受`onUploaded`属性，该属性在用户上传图像时被调用。确保调用来自orm服务的`webSave`以上传新图像。
3. 您可能注意到图像已上传，但浏览器没有重新渲染。这是因为图像链接没有更改，因此浏览器不会重新获取它们。将记录中的`write_date`包含到图像网址中。
4. 确保点击上传按钮不会触发switchView。

![../../../_images/upload_image.png](https://www.odoo.com/documentation/19.0/_images/upload_image.png)

> **另见**
> - [示例：FileUploader的用法](https://github.com/odoo/odoo/blob/7710c3331ebd22f8396870bd0731f8c1152d9c41/addons/mail/static/src/web/activity/activity.xml#L48-L52)
> - [Odoo：webSave定义](https://github.com/odoo/odoo/blob/ebd538a1942c532bcf1c9deeab3c25efe23b6893/addons/web/static/src/core/orm_service.js#L312)

## 14. 高级工具提示模板

目前，我们只能指定一个工具提示字段。但如果我们想允许为其编写特定模板，该怎么办？

> **示例**
> 这是一个图库架构视图的示例，在完成本练习后应该可以工作。
>
> ```xml
<record id="contacts_gallery_view" model="ir.ui.view">
   <field name="name">awesome_gallery.orders.gallery</field>
   <field name="model">res.partner</field>
   <field name="arch" type="xml">
      <gallery image_field="image_1920" tooltip_field="name">
         <field name="email"/> <!-- Specify to the model that email should be fetched -->
         <field name="name"/>  <!-- Specify to the model that name should be fetched -->
         <tooltip-template> <!-- Specify the owl template for the tooltip -->
            <p class="m-0">name: <field name="name"/></p> <!-- field is compiled into a t-esc-->
            <p class="m-0">e-mail: <field name="email"/></p>
         </tooltip-template>
      </gallery>
   </field>
</record>
```

1. 将`awesome_gallery/views/views.xml`中的`res.partner`图库架构视图替换为上述示例中的架构。如果它未通过rng验证，请不要担心。
2. 修改图库rng验证器以接受新的架构结构。您可以使用此rng代码片段来验证tooltip-template标签
   ```xml
<rng:define name="tooltip-template">
   <rng:element name="tooltip-template">
         <rng:zeroOrMore>
            <rng:text/>
            <rng:ref name="any"/>
         </rng:zeroOrMore>
   </rng:element>
</rng:define>

<rng:define name="any">
   <rng:element>
         <rng:anyName/>
         <rng:zeroOrMore>
            <rng:choice>
               <rng:attribute>
                     <rng:anyName/>
               </rng:attribute>
               <rng:text/>
               <rng:ref name="any"/>
            </rng:choice>
         </rng:zeroOrMore>
   </rng:element>
</rng:define>
```
3. 架构解析器应该解析字段和工具提示模板。从`@web/core/utils/xml`导入`visitXML`并使用它来解析字段名和工具提示模板。
4. 确保模型通过在规范中包含已解析的字段名来调用`webSearchRead`。
5. 渲染器（或您为其创建的任何子组件）应该接收已解析的工具提示模板。操作此模板，将`<field>`元素替换为`<t t-esc="x">`元素。该模板是一个`Element`对象，因此可以像HTML元素一样对其进行操作。
6. 通过来自`@odoo/owl`的`xml`函数将模板注册到Owl。
7. 使用来自`@web/core/tooltip/tooltip_hook`的`useTooltip`钩子来显示工具提示。该钩子将Owl模板和模板所需的变量作为参数。

![../../../_images/advanced_tooltip.png](https://www.odoo.com/documentation/19.0/_images/advanced_tooltip.png)

> **另见**
> - [示例：在Kaban中使用的useTooltip](https://github.com/odoo/odoo/blob/0e6481f359e2e4dd4f5b5147a1754bb3cca57311/addons/web/static/src/views/kanban/kanban_record.js#L189-L192)
> - [示例：visitXML用法](https://github.com/odoo/odoo/blob/48ef812a635f70571b395f82ffdb2969ce99da9e/addons/web/static/src/views/list/list_arch_parser.js#L19)
> - [Owl：使用xml辅助函数的内联模板](https://github.com/odoo/owl/blob/master/doc/v2/reference/templates.md#inline-templates)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/master_odoo_web_framework/02_create_gallery_view.html
