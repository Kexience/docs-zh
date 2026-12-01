---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/javascript_client_action.html
source_hash: sha256:1a3d1c085684b7db4565648f8a77d107b5e4674208194550c8d262d3334fb3d6
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 创建客户端动作

客户端动作触发完全在客户端实现的动作。使用客户端动作的好处之一是能够轻松创建高度定制的界面。客户端动作通常由OWL组件定义；我们还可以使用Web框架并使用服务、核心组件、钩子、……

1. 创建[客户端动作](../reference/backend/actions.md#reference-actions-client)，别忘了让其可访问。
   ```xml
<record model="ir.actions.client" id="my_client_action">
    <field name="name">My Client Action</field>
    <field name="tag">my_module.MyClientAction</field>
</record>
```
2. 创建代表该客户端动作的组件。
   <a id="id1"></a>
   `my_client_action.js`
   ```js
import { registry } from "@web/core/registry";

import { Component } from  "@odoo/owl";

class MyClientAction extends Component {
    static template = "my_module.clientaction";
}

// remember the tag name we put in the first step
registry.category("actions").add("my_module.MyClientAction", MyClientAction);
```
   <a id="id2"></a>
   `my_client_action.xml`
   ```xml
<?xml version="1.0" encoding="UTF-8" ?>
<templates xml:space="preserve">
    <t t-name="awesome_tshirt.clientaction">
        Hello world
    </t>
</templates>
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/javascript_client_action.html
