---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/connect_device.html
source_hash: sha256:e35de391aba1d63a9853874c80d471e124576ee4e1684aabf06854087b241e18
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 与设备连接

IoT驱动程序允许任何Odoo模块与连接到IoT Box的任何设备实时通信。与IoT Box的通信是双向的，因此Odoo客户端可以向任何受支持的设备发送命令并从其接收信息。

要为设备添加支持，我们只需要：

- 一个`Interface`，用于检测特定类型的已连接设备
- 一个`Driver`，用于与单个设备通信

每次启动时，IoT Box将加载可在已连接的Odoo实例上找到的所有接口和驱动程序。每个模块可以包含一个`iot_handlers`目录，该目录将被复制到IoT Box。此目录的结构如下

```text
your_module
├── ...
└── iot_handlers
    ├── drivers
    │   ├── DriverName.py
    │   └── ...
    │
    └── interfaces
        ├── InterfaceName.py
        └── ...
```

## 检测设备

连接到IoT Box的设备通过`Interfaces`进行检测。每种受支持的连接类型（USB、Bluetooth、Video、Printers、Serial等）都有一个Interface。该接口维护已检测设备的列表并将其与正确的Driver关联。

受支持的设备将同时显示在可通过其IP地址访问的IoT Box主页上，以及已连接Odoo实例的IoT模块中。

<a id="interface"></a>

### 接口

Interface的作用是维护通过特定连接类型连接的设备列表。创建新接口需要

- 扩展`Interface`类
- 设置`connection_type`类属性
- 实现`get_devices`方法，该方法应返回包含每个已检测设备数据的字典。此数据将作为参数提供给Driver的构造函数和`supported`方法。

> **注意**
> 设置`_loop_delay`属性将修改对`get_devices`调用之间的间隔。默认情况下，此间隔设置为3秒。

```python
from odoo.addons.hw_drivers.interface import Interface

class InterfaceName(Interface):
    connection_type = 'ConnectionType'

    def get_devices(self):
        return {
            'device_identifier_1': {...},
            ...
        }
```

<a id="driver"></a>

### 驱动程序

接口检索到已检测设备的列表后，它将遍历所有具有相同`connection_type`属性的Driver，并在所有已检测设备上测试它们各自的`supported`方法。如果某个Driver的supported方法返回`True`，则将为相应设备创建此Driver的实例。

> **注意**
> 驱动程序的`supported`方法具有优先顺序。子类的`supported`方法将始终在父类的方法之前进行测试。可以通过修改Driver的`priority`属性来调整此优先级。

创建新Driver需要：

- 扩展`Driver`
- 设置`connection_type`类属性。
- 设置`device_type`、`device_connection`和`device_name`属性。
- 定义`supported`方法

```python
from odoo.addons.hw_drivers.driver import Driver

class DriverName(Driver):
    connection_type = 'ConnectionType'

    def __init__(self, identifier, device):
        super(NewDriver, self).__init__(identifier, device)
        self.device_type = 'DeviceType'
        self.device_connection = 'DeviceConnection'
        self.device_name = 'DeviceName'

    @classmethod
    def supported(cls, device):
        ...
```

## 与设备通信

新设备被检测到并显示在IoT模块中后，下一步是与其通信。由于该盒子只有本地IP地址，因此只能从同一本地网络访问它。因此，通信需要在浏览器端以JavaScript进行。

该过程取决于通信的方向：-从浏览器到盒子，通过[动作](#actions)-从盒子到浏览器，通过[长轮询](#longpolling)

这两个通道都通过同一个JS对象`DeviceProxy`访问，该对象使用IoT Box的IP和设备标识符进行实例化。

```javascript
var DeviceProxy = require('iot.DeviceProxy');

var iot_device = new DeviceProxy({
    iot_ip: iot_ip,
    identifier: device_identifier
});
```

<a id="actions"></a>

### 动作

动作用于告知所选设备执行特定动作，例如拍照、打印收据等。

> **注意**
> 必须注意，在此路由上盒子不会发送任何“应答”，仅发送请求状态。如果动作有应答，则必须通过长轮询检索。

可以在DeviceProxy对象上执行动作。

```javascript
iot_device.action(data);
```

在驱动程序中，定义一个`action`方法，该方法将在从Odoo模块调用时执行。它将调用期间给出的数据作为参数。

```python
def action(self, data):
    ...
```

<a id="longpolling"></a>

### 长轮询

当Odoo中的任何模块想要从特定设备读取数据时，它会创建一个由盒子的IP/域和设备标识符标识的监听器，并向其传递一个回调函数，以便在每次设备状态更改时调用。该回调以新数据作为参数进行调用。

```javascript
iot_device.add_listener(this._onValueChange.bind(this));

_onValueChange: function (result) {
    ...
}
```

在Driver中，通过调用`event_manager`中的`device_changed`函数来释放事件。然后，监听器上设置的所有回调都将以`self.data`作为参数进行调用。

```python
from odoo.addons.hw_drivers.event_manager import event_manager

class DriverName(Driver):
    connection_type = 'ConnectionType'

    def methodName(self):
        self.data = {
            'value': 0.5,
            ...
        }
        event_manager.device_changed(self)
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/connect_device.html
