---
source_url: https://docs.djangoproject.com/en/6.1/topics/class-based-views/intro/
source_hash: sha256:b5c1d0b6be80fd1cfe80d36c4fbdd08828f72354de6ceede983276fa869a5e58
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 基于类的视图简介

基于类的视图提供了一种替代方式，用 Python 对象而不是函数来实现视图。它们并不取代基于函数的视图，但与基于函数的视图相比，它们有一些差别和优势：

- 与特定 HTTP 方法（`GET`、`POST` 等）相关的代码组织，可以通过单独的方法来处理，而不必用条件分支。
- 可以使用 mixin（多重继承）这类面向对象技术，把代码分解成可复用的组件。

## 通用视图、基于类的视图和基于类的通用视图之间的关系与历史

最初只有视图函数约定，Django 把一个 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 传给你的函数，并期望返回一个 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse)。这就是 Django 当时提供的全部内容。

早期人们就意识到，视图开发中存在一些常见的惯用法和模式。于是引入了基于函数的通用视图，以抽象这些模式并简化常见情况下的视图开发。

基于函数的通用视图的问题在于，虽然它们很好地覆盖了简单情况，但除了若干配置选项之外，没有办法扩展或定制它们，这限制了它们在许多实际应用中的可用性。

基于类的通用视图的创建目标与基于函数的通用视图相同，都是为了让视图开发更容易。不过，其解决方案的实现方式——通过使用 mixin——提供了一套工具集，使得基于类的通用视图比基于函数的对应物更具可扩展性和灵活性。

如果你过去尝试过基于函数的通用视图并觉得它们不够用，请不要把基于类的通用视图理解成基于类的等价物，而应把它看作解决通用视图当初想要解决的那些原始问题的一种全新方法。

Django 用来构建基于类的通用视图的基类和 mixin 工具集是为了最大限度的灵活性而构建的，因此它们带有许多以默认方法实现和属性形式存在的钩子，在最简单的用例中你不太会关心它们。例如，它没有把 `form_class` 限制为类属性，而是使用 `get_form` 方法，该方法调用 `get_form_class` 方法，后者在默认实现中返回类的 `form_class` 属性。这给了你多种指定使用哪个表单的方式，从属性到完全动态的可调用钩子。对简单情况来说，这些选项看起来增加了空洞的复杂度，但没有它们，更高级的设计就会受到限制。

## 使用基于类的视图

基于类的视图的核心是：它允许你用不同的类实例方法来响应不同的 HTTP 请求方法，而不是在单个视图函数里用条件分支代码来做。

所以，在视图函数中处理 HTTP `GET` 的代码大概长这样：

```python
from django.http import HttpResponse

def my_view(request):
    if request.method == "GET":
        # <view logic>
        return HttpResponse("result")
```

在基于类的视图中，这会变成：

```python
from django.http import HttpResponse
from django.views import View

class MyView(View):
    def get(self, request):
        # <view logic>
        return HttpResponse("result")
```

因为 Django 的 URL 解析器期望把请求和相关参数发送给一个可调用函数，而不是一个类，所以基于类的视图有一个 [`as_view()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.as_view) 类方法，它返回一个函数，当有请求到达与该模式匹配的 URL 时就可以调用这个函数。这个函数会创建该类的一个实例，调用 [`setup()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.setup) 来初始化它的属性，然后调用它的 [`dispatch()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.dispatch) 方法。`dispatch` 会检查请求以判断它是 `GET`、`POST` 还是别的，并在定义了匹配方法时把请求转发给它，否则抛出 [`HttpResponseNotAllowed`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponseNotAllowed)：

```python
# urls.py
from django.urls import path
from myapp.views import MyView

urlpatterns = [
    path("about/", MyView.as_view()),
]
```

值得说明的是，你的方法返回的东西与从基于函数的视图中返回的东西完全相同，也就是某种形式的 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse)。这意味着在基于类的视图内部使用 [http 快捷函数](../../http/shortcuts/index.md)或 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse) 对象都是合法的。

尽管一个最小的基于类的视图不需要任何类属性就能完成工作，但类属性在许多基于类的设计中很有用，而配置或设置类属性有两种方式。

第一种是标准的 Python 做法：在子类中继承并覆盖属性和方法。所以如果你的父类有一个像这样的 `greeting` 属性：

```python
from django.http import HttpResponse
from django.views import View

class GreetingView(View):
    greeting = "Good Day"

    def get(self, request):
        return HttpResponse(self.greeting)
```

你可以在子类中覆盖它：

```python
class MorningGreetingView(GreetingView):
    greeting = "Morning to ya"
```

另一种方式是在 URLconf 中把类属性作为关键字参数传给 [`as_view()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.as_view) 调用：

```python
urlpatterns = [
    path("about/", GreetingView.as_view(greeting="G'day")),
]
```

> **注意**
>
> 虽然你的类会为分派给它的每个请求都实例化一次，但通过 [`as_view()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.as_view) 入口设置的类属性只在你的 URL 被导入时配置一次。

## 使用 mixin

mixin 是一种多重继承形式，可以把多个父类的行为和属性组合起来。

例如，在基于类的通用视图中有一种叫 [`TemplateResponseMixin`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin) 的 mixin，它的主要目的是定义 [`render_to_response()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin.render_to_response) 方法。当它与 [`View`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View) 基类的行为组合起来时，结果就是一个 [`TemplateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.TemplateView) 类，它会把请求分派给相应的匹配方法（这一行为定义在 `View` 基类中），并且拥有一个 [`render_to_response()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin.render_to_response) 方法，该方法使用 [`template_name`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-simple/#django.views.generic.base.TemplateResponseMixin.template_name) 属性返回一个 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse) 对象（这一行为定义在 `TemplateResponseMixin` 中）。

mixin 是在多个类之间复用代码的绝佳方式，但它们也有一些代价。你的代码越是分散在各个 mixin 中，就越难读懂一个子类究竟在做什么，如果你继承的东西有很深的继承树，也就越难知道该覆盖哪些 mixin 的哪些方法。

还要注意，你只能从一个通用视图继承——也就是说，只有一个父类可以继承自 [`View`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View)，其余（如果有的话）都应该是 mixin。试图从多个继承自 `View` 的类继承——例如，试图在列表顶部使用一个表单并把 [`ProcessFormView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/mixins-editing/#django.views.generic.edit.ProcessFormView) 和 [`ListView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/generic-display/#django.views.generic.list.ListView) 组合起来——不会如预期般工作。

## 用基于类的视图处理表单

一个处理表单的基本基于函数的视图可能长这样：

```python
from django.http import HttpResponseRedirect
from django.shortcuts import render

from .forms import MyForm

def myview(request):
    if request.method == "POST":
        form = MyForm(request.POST)
        if form.is_valid():
            # <process form cleaned data>
            return HttpResponseRedirect("/success/")
    else:
        form = MyForm(initial={"key": "value"})

    return render(request, "form_template.html", {"form": form})
```

类似的基于类的视图可能长这样：

```python
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.views import View

from .forms import MyForm

class MyFormView(View):
    form_class = MyForm
    initial = {"key": "value"}
    template_name = "form_template.html"

    def get(self, request, *args, **kwargs):
        form = self.form_class(initial=self.initial)
        return render(request, self.template_name, {"form": form})

    def post(self, request, *args, **kwargs):
        form = self.form_class(request.POST)
        if form.is_valid():
            # <process form cleaned data>
            return HttpResponseRedirect("/success/")

        return render(request, self.template_name, {"form": form})
```

这是个最小的例子，但你可以看到，你随后可以通过覆盖任何类属性（例如通过 URLconf 配置 `form_class`），或者通过继承并覆盖一个或多个方法（或者两者都做！）来定制这个视图。

## 装饰基于类的视图

基于类的视图的扩展并不局限于使用 mixin。你也可以使用装饰器。由于基于类的视图不是函数，装饰它们的方式会因你使用的是 `as_view()` 还是创建一个子类而不同。

### 在 URLconf 中装饰

你可以通过装饰 [`as_view()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.as_view) 方法的结果来调整基于类的视图。最容易的地方是在部署视图的 URLconf 中：

```python
from django.contrib.auth.decorators import login_required, permission_required
from django.views.generic import TemplateView

from .views import VoteView

urlpatterns = [
    path("about/", login_required(TemplateView.as_view(template_name="secret.html"))),
    path("vote/", permission_required("polls.can_vote")(VoteView.as_view())),
]
```

这种方式会按实例应用装饰器。如果你想让视图的每个实例都被装饰，就需要采用不同的方式。

### 装饰类

要装饰基于类的视图的每个实例，你需要装饰类定义本身。为此，你把装饰器应用到类的 [`dispatch()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.dispatch) 方法上。

类上的方法并不完全等同于独立的函数，所以你不能直接把函数装饰器应用到方法上——你需要先把它转换成方法装饰器。`method_decorator` 装饰器把函数装饰器转换成方法装饰器，使它可以用在实例方法上。例如：

```python
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView

class ProtectedView(TemplateView):
    template_name = "secret.html"

    @method_decorator(login_required)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)
```

或者更简洁地说，你可以改为装饰类，并把要装饰的方法名称作为关键字参数 `name` 传入：

```python
@method_decorator(login_required, name="dispatch")
class ProtectedView(TemplateView):
    template_name = "secret.html"
```

如果你有一组在多个地方用到的常用装饰器，可以定义一个装饰器列表或元组，用它代替多次调用 `method_decorator()`。下面这两个类是等价的：

```python
decorators = [never_cache, login_required]

@method_decorator(decorators, name="dispatch")
class ProtectedView(TemplateView):
    template_name = "secret.html"

@method_decorator(never_cache, name="dispatch")
@method_decorator(login_required, name="dispatch")
class ProtectedView(TemplateView):
    template_name = "secret.html"
```

装饰器会按传给装饰器的顺序处理请求。在这个例子里，`never_cache()` 会在 `login_required()` 之前处理请求。

在这个例子中，`ProtectedView` 的每个实例都会有登录保护。这些例子使用了 `login_required`，不过使用 [`LoginRequiredMixin`](../../auth/default/index.md#django.contrib.auth.mixins.LoginRequiredMixin) 也能获得相同的行为。

> **注意**
>
> `method_decorator` 会把 `*args` 和 `**kwargs` 作为参数传给类上被装饰的方法。如果你的方法不接受一组兼容的参数，它会抛出 `TypeError` 异常。
