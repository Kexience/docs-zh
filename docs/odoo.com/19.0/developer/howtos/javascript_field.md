---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/javascript_field.html
source_hash: sha256:e4e163a80fce7fff1d9b604412a39749731d4430ee782449012e7509558b3c3a
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 自定义字段

<a id="subclass-an-existing-field-component"></a>

## 继承现有字段组件

让我们举一个例子，我们想要扩展`BooleanField`以创建一个布尔字段，每当复选框被勾选时，该字段便以红色显示“Late!”。

1. 创建扩展所需字段组件的新微件组件。
   <a id="id1"></a>
   `late_order_boolean_field.js`
```javascript
import { registry } from "@web/core/registry";
import { BooleanField } from "@web/views/fields/boolean/boolean_field";
import { Component, xml } from "@odoo/owl";

class LateOrderBooleanField extends BooleanField {
   static template = "my_module.LateOrderBooleanField";
}
```
2. 创建字段模板。
   该组件使用名为`my_module.LateOrderBooleanField`的新模板。通过继承`BooleanField`的当前模板来创建它。
   <a id="id2"></a>
   `late_order_boolean_field.xml`
```xml
<?xml version="1.0" encoding="UTF-8" ?>
<templates xml:space="preserve">
    <t t-name="my_module.LateOrderBooleanField" t-inherit="web.BooleanField">
        <xpath expr="//CheckBox" position="after">
              <span t-if="props.value" class="text-danger"> Late! </span>
        </xpath>
    </t>
</templates>
```
3. 将该组件注册到字段注册表。
   <a id="id3"></a>
   `late_order_boolean_field.js`
```
registry.category("fields").add("late_boolean", LateOrderBooleanField);
```
4. 将该微件作为字段的属性添加到视图架构中。
```xml
<field name="somefield" widget="late_boolean"/>
```

<a id="create-a-new-field-component"></a>

## 创建新字段组件

假设我们想要创建一个以红色显示简单文本的字段。

1. 创建代表我们新字段的新Owl组件
   `my_text_field.js`
```js
import { standardFieldProps } from "@web/views/fields/standard_field_props";
import { Component, xml } from "@odoo/owl";
import { registry } from "@web/core/registry";

export class MyTextField extends Component {
   static template = xml`
      <input t-att-id="props.id" class="text-danger" t-att-value="props.value" onChange.bind="onChange" />
   `;
   static props = { ...standardFieldProps };
   static supportedTypes = ["char"];

   /**
   * @param {boolean} newValue
   */
   onChange(newValue) {
      this.props.update(newValue);
   }
}
```
   导入的`standardFieldProps`包含由`View`传递的标准属性，例如用于更新值的`update`函数、模型中字段的`type`、`readonly`布尔值以及其他属性。
2. 在同一文件中，将该组件注册到字段注册表。
   `my_text_field.js`
```js
registry.category("fields").add("my_text_field", MyTextField);
```
   这会将架构中的微件名称映射到其实际组件。
3. 将该微件作为字段的属性添加到视图架构中。
```xml
<field name="somefield" widget="my_text_field"/>
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/javascript_field.html
