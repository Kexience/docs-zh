---
source_url: https://docs.djangoproject.com/en/6.1/topics/pagination/
source_hash: sha256:6f502d8ae7f34bd3726a9e016cc123c43c9921cd0b9dc96e9c37d80372633e53
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 分页

Django 提供了高层和低层两种方式来帮助你管理分页数据——也就是那些被拆分到多个页面上、带有“上一页/下一页”链接的数据。

## `Paginator` 类

在底层，所有分页方法都使用 [`Paginator`](https://docs.djangoproject.com/en/6.1/ref/paginator/#django.core.paginator.Paginator) 类。真正把 `QuerySet` 拆分成 [`Page`](https://docs.djangoproject.com/en/6.1/ref/paginator/#django.core.paginator.Page) 对象的繁重工作都由它完成。

## 示例

给 [`Paginator`](https://docs.djangoproject.com/en/6.1/ref/paginator/#django.core.paginator.Paginator) 一个对象列表，再加上你希望每页放多少项，它就会为你提供访问每页内容的方法：

```pycon
>>> from django.core.paginator import Paginator
>>> objects = ["john", "paul", "george", "ringo"]
>>> p = Paginator(objects, 2)

>>> p.count
4
>>> p.num_pages
2
>>> type(p.page_range)
<class 'range'>
>>> p.page_range
range(1, 3)

>>> page1 = p.page(1)
>>> page1
<Page 1 of 2>
>>> page1.object_list
['john', 'paul']

>>> page2 = p.page(2)
>>> page2.object_list
['george', 'ringo']
>>> page2.has_next()
False
>>> page2.has_previous()
True
>>> page2.has_other_pages()
True
>>> page2.next_page_number()
Traceback (most recent call last):
...
EmptyPage: That page contains no results
>>> page2.previous_page_number()
1
>>> page2.start_index()  # The 1-based index of the first item on this page
3
>>> page2.end_index()  # The 1-based index of the last item on this page
4

>>> p.page(0)
Traceback (most recent call last):
...
EmptyPage: That page number is less than 1
>>> p.page(3)
Traceback (most recent call last):
...
EmptyPage: That page contains no results
```

> **注意**
>
> 请注意，你可以给 `Paginator` 传入列表/元组、Django `QuerySet`，或任何其他带有 `count()` 或 `__len__()` 方法的对象。在确定传入对象中包含多少对象时，`Paginator` 会首先尝试调用 `count()`，如果传入对象没有 `count()` 方法，则回退使用 `len()`。这让诸如 Django 的 `QuerySet` 之类的对象可以在可用时使用更高效的 `count()` 方法。

## 对 `ListView` 进行分页

[`django.views.generic.list.ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.list.ListView) 提供了一种内置方式来对展示的列表进行分页。你可以在视图类中添加一个 [`paginate_by`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-multiple-object/#django.views.generic.list.MultipleObjectMixin.paginate_by) 属性来实现，例如：

```python
from django.views.generic import ListView

from myapp.models import Contact

class ContactListView(ListView):
    paginate_by = 2
    model = Contact
```

这会限制每页的对象数量，并向 `context` 中添加 `paginator` 和 `page_obj`。为了让用户能够在页面之间导航，可以在模板中添加指向下一页和上一页的链接，像这样：

```html+django
{% for contact in page_obj %}
    {# Each "contact" is a Contact model object. #}
    {{ contact.full_name|upper }}<br>
    ...
{% endfor %}

<div class="pagination">
    <span class="step-links">
        {% if page_obj.has_previous %}
            <a href="?page=1">&laquo; first</a>
            <a href="?page={{ page_obj.previous_page_number }}">previous</a>
        {% endif %}

        <span class="current">
            Page {{ page_obj.number }} of {{ page_obj.paginator.num_pages }}.
        </span>

        {% if page_obj.has_next %}
            <a href="?page={{ page_obj.next_page_number }}">next</a>
            <a href="?page={{ page_obj.paginator.num_pages }}">last &raquo;</a>
        {% endif %}
    </span>
</div>
```

## 在视图函数中使用 `Paginator`

下面是一个在视图函数中使用 [`Paginator`](https://docs.djangoproject.com/en/6.1/ref/paginator/#django.core.paginator.Paginator) 对查询集进行分页的示例：

```python
from django.core.paginator import Paginator
from django.shortcuts import render

from myapp.models import Contact

def listing(request):
    contact_list = Contact.objects.all()
    paginator = Paginator(contact_list, 25)  # Show 25 contacts per page.

    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request, "list.html", {"page_obj": page_obj})
```

在 `list.html` 模板中，你可以像上面 `ListView` 的模板那样加入页面之间的导航。
