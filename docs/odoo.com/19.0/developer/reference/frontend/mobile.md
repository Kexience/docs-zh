---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/frontend/mobile.html
source_hash: sha256:a265b17358a4bf1813984e72085f0ca41d7b817f5f9753746c3e5dec6c0db356
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 移动端JavaScript

<a id="introduction"></a>

## 简介

在Odoo 10.0中，我们发布了一款移动应用，它允许您访问所有**Odoo应用**（甚至您自定义的模块）。

该应用程序是**Odoo Web**和**原生移动组件**的组合。换句话说，它是一个加载在原生移动WebView容器中的Odoo Web实例。

本页介绍如何通过Odoo Web（经由JavaScript）访问移动原生组件，如相机、振动、通知和Toast。为此，您无需成为移动开发者，如果您了解Odoo JavaScript API，就可以访问所有可用的移动功能。

> **警告**
> 这些功能仅适用于**Odoo Enterprise 10.0+**。

<a id="how-does-it-work"></a>

## 它是如何工作的？

移动应用程序的内部工作原理：

![../../../_images/mobile_working.jpg](https://www.odoo.com/documentation/19.0/_images/mobile_working.jpg)

当然，它是一个加载在移动原生Web容器上的网页。但它以这样一种方式集成，使您可以从网页JavaScript访问原生资源。

WebPages（Odoo Web）位于每个图层的顶部，其中第二层是Odoo Web（JS）与原生移动组件之间的Bridge。

当触发来自JavaScript的任何调用时，它会经过Bridge，Bridge会将其传递给原生调用者以执行该动作。

当原生组件完成其工作后，它会再次传递给Bridge，您将在JavaScript中获得输出。

原生组件所用的处理时间取决于您向原生资源请求的内容。例如相机或GPS Location。

<a id="how-to-use-it"></a>

## 如何使用？

就像Odoo Web框架一样，Mobile API可以通过从**web_mobile.rpc**获取对象在任何地方使用。

![../../../_images/odoo_mobile_api.png](https://www.odoo.com/documentation/19.0/_images/odoo_mobile_api.png)

移动RPC对象提供了可用方法的列表（这仅适用于移动应用）。

检查该方法是否可用，然后执行它。

### 方法

> **注意**
> 每种方法都返回一个JQuery Deferred对象，该对象返回一个数据JSON字典。

#### 在设备上显示Toast

`showToast()`

- **参数** — - **args** (`object()`) – **message**要显示的文本

Toast在小弹窗中提供有关操作的简单反馈。它仅填充消息所需的空间量，当前活动仍然可见且可交互。

```javascript
mobile.methods.showToast({'message': 'Message sent'});
```

![../../../_images/toast.png](https://www.odoo.com/documentation/19.0/_images/toast.png)

#### 振动设备

`vibrate()`

- **参数** — - **args** (`object()`) –在指定的时间段（以毫秒为单位）内持续振动。

使用给定的持续时间振动移动设备。

```javascript
mobile.methods.vibrate({'duration': 100});
```

#### 显示带动作的Snackbar

`showSnackBar()`

- **参数** — - **args** (`object()`) –（*必需*）要在Snackbar中显示的**Message**和Snackbar中的动作**button label**（可选）
- **返回值** — `True`如果用户点击Action按钮，`False`如果SnackBar在一段时间后自动消失。

Snackbar提供有关操作的轻量反馈。它们在移动设备上在屏幕底部显示简短消息，或在较大设备上在左下角显示。Snackbar显示在屏幕上所有其他元素之上，一次只能显示一个。

```javascript
mobile.methods.showSnackBar({'message': 'Message is deleted', 'btn_text': 'Undo'}).then(function(result){
    if(result){
        // Do undo operation
    }else{
        // Snack Bar dismissed
    }
});
```

![../../../_images/snackbar.png](https://www.odoo.com/documentation/19.0/_images/snackbar.png)

#### 显示通知

`showNotification()`

- **参数** — - **args** (`object()`) –标准通知中通知的**title**（第一行）、通知的**message**（第二行）。

通知是您可以在应用程序常规UI之外向用户显示的消息。当您告知系统发出通知时，它首先作为通知区域中的图标出现。要查看通知的详细信息，用户打开通知抽屉。通知区域和通知抽屉都是用户可以随时查看的系统控制区域。

```javascript
mobile.showNotification({'title': 'Simple Notification', 'message': 'This is a test for a simple notification'})
```

![../../../_images/mobile_notification.png](https://www.odoo.com/documentation/19.0/_images/mobile_notification.png)

#### 在设备上创建联系人

`addContact()`

- **参数** — - **args** (`object()`) –包含联系人详细信息的字典。可能的键（name、mobile、phone、fax、email、website、street、street2、country_id、state_id、city、zip、parent_id、function和image）

使用给定的联系人详细信息创建新的设备联系人。

```javascript
var contact = {
    'name': 'Michel Fletcher',
    'mobile': '9999999999',
    'phone': '7954856587',
    'fax': '765898745',
    'email': 'michel.fletcher@agrolait.example.com',
    'website': 'http://www.agrolait.com',
    'street': '69 rue de Namur',
    'street2': false,
    'country_id': [21, 'Belgium'],
    'state_id': false,
    'city': 'Wavre',
    'zip': '1300',
    'parent_id': [8, 'Agrolait'],
    'function': 'Analyst',
    'image': '<<BASE 64 Image Data>>'
}

mobile.methods.addContact(contact);
```

![../../../_images/mobile_contact_create.png](https://www.odoo.com/documentation/19.0/_images/mobile_contact_create.png)

#### 扫描条形码

`scanBarcode()`

- **返回值** —从任何条形码扫描的`code`

条形码API在设备上实时检测任何方向的条形码。

条形码API可以读取以下条形码格式：

- 1D条形码：EAN-13、EAN-8、UPC-A、UPC-E、Code-39、Code-93、Code-128、ITF、Codabar
- 2D条形码：QR Code、Data Matrix、PDF-417、AZTEC

```javascript
mobile.methods.scanBarcode().then(function(code){
    if(code){
        // Perform operation with the scanned code
    }
});
```

#### 在设备上切换帐户

`switchAccount()`

使用switchAccount在设备上从一个帐户切换到另一个帐户。

```javascript
mobile.methods.switchAccount();
```

![../../../_images/mobile_switch_account.png](https://www.odoo.com/documentation/19.0/_images/mobile_switch_account.png)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/frontend/mobile.html
