---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/animations.html
source_hash: sha256:325e3ffbd725e429fe02a7086d75e6f8d53ed6c42e5a875ab537d68ca687182e
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

<a id="animations"></a>

# 动画

Odoo使用引人注目的动画，可以让您的网站栩栩如生。默认情况下，我们可以使用三种动画：

- 出现时动画
- 滚动时动画
- 悬停时动画

<a id="on-appearance"></a>

## 出现时

标准情况下，借助网站构建器，您可以在列、文本和图像元素出现时为其添加动画。Odoo会检测您的元素何时进入视口并启动动画。可用的动画选择非常丰富：

- 淡入
- 弹入
- 旋转进入
- 缩放进入
- …

您可以在自定义主题的列上轻松定义动画。您需要添加两个类：`o_animate`和`o_anim_fade_in`。第二个类会根据您要使用的动画类型而变化。

添加`o_animate_both_scroll`类，以便在列每次出现在屏幕上时启动动画。默认情况下，动画仅启动一次。

您还应该直接在`style`属性中定义`animation-duration`和`animation-delay`。

此外，您还可以添加动画方向。例如，要使元素从屏幕底部开始动画，请添加`o_anim_from_bottom`类，并在`style`属性中设置`--wanim-intensity`以控制动画的方向强度。

**用法**

```xml
<div
   class="col-lg-6 o_animate o_anim_from_right o_anim_slide_in"
   style="--wanim-intensity: 50; animation-duration: 1s; animation-delay: 0;">
   <h2>A Section Subtitle</h2>
   <p>Write one or two paragraphs describing your product or services.</p>
</div>
```

![出现时动画选项](https://www.odoo.com/documentation/19.0/_images/appearance.png)

<a id="on-scroll"></a>

## 滚动时

与上文所见方式相同，每当视口滚动经过动画元素时，您都可以为列、文本和图像元素添加滚动时动画。

我们可以添加6种滚动时动画效果：

- 淡化
- 滑动
- 弹跳
- 旋转
- 缩小
- 放大

此外，我们还可以设置`in`或`out`效果、动画`direction`、动画`intensity`和`scroll zone`。

**用法**

```xml
<div
   class="col-lg-6 o_animate o_animate_on_scroll o_animate_out o_anim_fade_in o_anim_from_right"
   data-scroll-zone-start="50"
   data-scroll-zone-end="100"
   style="--wanim-intensity: 100;">
   <h2>A Section Subtitle</h2>
   <p>Write one or two paragraphs describing your product or services.</p>
</div>
```

| 选项 | 数据属性 | 值类型 |
|---|---|---|
| 强度 | `--wanim-intensity` | 整数（在CSS中） |
| 滚动区域起点 | `data-scroll-zone-start` | 整数 |
| 滚动区域终点 | `data-scroll-zone-end` | 整数 |

![滚动时动画选项](https://www.odoo.com/documentation/19.0/_images/scroll.png)

> **另见**
> [网站动画](https://github.com/odoo/odoo/blob/e901555e99e59590aa25595bf791d4856e085999/addons/website/static/src/scss/website.scss#L2388)

<a id="on-hover"></a>

## 悬停时

第三种动画仅与图像相关，每次悬停在动画图像上时触发。

我们可以从6种动画中选择以应用悬停效果：

- 叠加
- 放大
- 缩小
- 推拉缩放
- 描边
- 镜像模糊

**用法**

通过在图像标签上添加`o_animate_on_hover`类来启用悬停时动画。在`data-hover-effect`属性中定义动画类型。

> **注意**
> Odoo会处理图像并创建包含图像和动画的最终SVG文件。默认情况下，它还会应用常规图像形状。然后，此最终图像作为附件存储在数据库中，以便将来保持可编辑。

```xml
<img
   src="..."
   alt="..."
   class="img img-fluid o_we_custom_image o_animate_on_hover"
   data-hover-effect="overlay"
   data-hover-effect-color="rgba(0, 0, 0, 0.25)"
   data-shape="html_editor/geometric/geo_square"
   data-shape-colors=";;;;"
   data-filename="my-image.svg"
   data-format-mimetype="image/webp" />
```

| 选项 | 数据属性 | 值类型 |
|---|---|---|
| 动画 | `data-hover-effect` | 字符串 |
| 强度 | `data-hover-effect-intensity` | 整数 |
| 叠加／描边颜色 | `data-hover-effect-color` | 十六进制或RGBA值 |
| 描边宽度 | `data-hover-stroke-width` | 整数（保存为`px`） |
| 形状 | `data-shape` | 形状的路径 |
| 形状的颜色 | `data-shape-colors` | 形状中可用颜色的十六进制代码（最多5种）（每个值，即使为空，也用分号分隔，并指向形状文件中使用的调色板索引） |

![悬停时动画选项](https://www.odoo.com/documentation/19.0/_images/hover.png)

> **重要**
> 此时，您可以在模块中插入带有悬停时动画的图像，但该效果不会在模块安装后直接应用。由于网站构建器需要先处理图像（转换图像然后将其作为附件存储），因此只有在使用网站构建器重新选择效果并保存页面后，悬停时动画才可见。

> **另见**
> - [悬停效果选项（XML）](https://github.com/odoo/odoo/blob/654a1caafc2ab7b2841c372910b2e81dc6e9c035/addons/website/static/src/builder/plugins/options/animate_option.xml#L91)
> - [图像悬停插件（JavaScript）](https://github.com/odoo/odoo/blob/654a1caafc2ab7b2841c372910b2e81dc6e9c035/addons/website/static/src/builder/plugins/image/image_hover_plugin.js)
> - [图像形状：图像处理](./shapes.md#website-themes-shapes-img-standard-use)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/animations.html
