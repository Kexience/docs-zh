---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/forms.html
source_hash: sha256:51b915ac0ad6069b1cb11f28159c45b8d816c1050347676c19dea137609011ca
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

<a id="forms"></a>

# 表单

Odoo中的表单功能非常强大。它们与其他应用程序直接集成，可用于多种不同的用途。

在本章中，您将了解如何：

- 在自定义主题中添加表单。
- 更改表单的动作。
- 借助Bootstrap变量美化表单。

<a id="default-form"></a>

## 默认表单

要向页面添加表单，请复制并粘贴网站构建器在页面中生成的代码。

它看起来应类似于以下内容。

```xml
<form
   action="/website/form/" method="post"
   enctype="multipart/form-data"
   class="o_mark_required"
   data-mark="*" data-pre-fill="true"
   data-success-mode="redirect"
   data-success-page="/contactus-thank-you"
   data-model_name="mail.mail">
   <div class="s_website_form_rows row s_col_no_bgcolor">
         <div class="form-group s_website_form_field col-12 s_website_form_dnone" data-name="Field">
            <!-- Form fields -->
         </div>
   </div>
</form>
```

<a id="actions"></a>

## 动作

表单标签中有一个`data-model_name`。它使您能够为表单定义不同的动作。

发送电子邮件（默认使用此动作）。

```xml
<form data-model_name="mail.mail">
```

申请职位。

```xml
<form data-model_name="hr.applicant">
```

创建客户。

```xml
<form data-model_name="res.partner">
```

创建工单。

```xml
<form data-model_name="helpdesk.ticket">
```

创建商机。

```xml
<form data-model_name="crm.lead">
```

创建任务。

```xml
<form data-model_name="project.task">
```

> **注意**
> 默认动作是发送电子邮件，但根据数据库上安装的应用程序，还可以找到其他一些选项，例如：申请职位、创建客户、创建工单、创建商机等。
>
> 请注意，其中一些动作可能需要特定的必填字段才能正常运行。为了不遗漏某些要求，我们强烈建议使用网站构建器预设表单片段并复制粘贴生成的源代码。

<a id="success"></a>

## 成功

借助`data-success-mode`属性定义表单提交后发生的情况。

将用户重定向到`data-success-page`中定义的页面。

```xml
<form data-success-mode="redirect" data-success-page="/contactus-thank-you">
```

显示消息（在同一页面上）。

```xml
<form data-success-mode="message">
```

直接在表单标签下方添加成功消息。始终添加`d-none`类，以确保表单尚未提交时成功消息处于隐藏状态。

```xml
<div class="s_website_form_end_message d-none">
   <div class="oe_structure">
      <section class="s_text_block pt64 pb64" data-snippet="s_text_block">
         <div class="container">
            <h2 class="text-center">This is a success!</h2>
         </div>
      </section>
   </div>
</div>
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/forms.html
