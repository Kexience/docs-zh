---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/admin/javascript/
source_hash: sha256:a0a3d0f74a9f3426fcbf1c4136edd1f079b30385ab5f67c6d66d7a5ddd6e87f2
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 管理后台中的 JavaScript 自定义

## 内联表单事件

你可能希望在管理后台修改表单中添加或删除内联表单时执行一些 JavaScript。`formset:added` 和 `formset:removed` 事件让你可以做到这一点。`event.detail.formsetName` 是该行所属的表单集。对于 `formset:added` 事件，`event.target` 是新添加的那一行。

在你自定义的 `change_form.html` 模板中，扩展 `admin_change_form_document_ready` 块并添加事件监听代码：

```html+django
{% extends 'admin/change_form.html' %}
{% load static %}

{% block admin_change_form_document_ready %}
{{ block.super }}
<script src="{% static 'app/formset_handlers.js' %}"></script>
{% endblock %}
```

**app/static/app/formset_handlers.js**

```javascript
document.addEventListener('formset:added', (event) => {
    if (event.detail.formsetName == 'author_set') {
        // Do something
    }
});
document.addEventListener('formset:removed', (event) => {
    // Row removed
});
```

有两点需要记住：

- 如果你继承的是 `admin/change_form.html`，JavaScript 代码必须放在模板块中，否则它不会被渲染到最终的 HTML 中。
- 添加 `{{ block.super }}` 是因为 Django 的 `admin_change_form_document_ready` 块包含处理修改表单中各种操作的 JavaScript 代码，我们也需要把它渲染出来。

### 支持 4.1 之前的 Django 版本

如果你的事件监听器仍需支持旧版本的 Django，就必须使用 jQuery 来注册事件监听器。jQuery 能处理 JavaScript 事件，但反过来则不成立。

你可以检查 `event.detail.formsetName` 是否存在，并回退到旧的监听器签名，如下所示：

```javascript
function handleFormsetAdded(row, formsetName) {
    // Do something
}

$(document).on('formset:added', (event, $row, formsetName) => {
    if (event.detail && event.detail.formsetName) {
        // Django >= 4.1
        handleFormsetAdded(event.target, event.detail.formsetName)
    } else {
        // Django < 4.1, use $row and formsetName
        handleFormsetAdded($row.get(0), formsetName)
    }
})
```
