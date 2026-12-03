---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/gis/deployment/
source_hash: sha256:e4c6f53a5e9c7772367da1baf0e81f587f1380194da554d2cfba62ad9d31c52e
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 部署 GeoDjango

基本上，GeoDjango 应用的部署与普通 Django 应用的部署没有区别。请参阅 Django 的[部署文档](../../../../howto/deployment/index.md)。

> **警告**
>
> GeoDjango 使用 GDAL 地理空间库，而该库目前不是线程安全的。因此，*强烈*建议在部署时不要使用线程——换句话说，使用合适的 Apache 配置。
>
> 例如，在用 `mod_wsgi` 配置你的应用时，把 `WSGIDaemonProcess` 的 `threads` 属性设置为 `1`，除非 Apache 在运行你的 GeoDjango 应用时可能崩溃。改为增加 `processes` 的数量。
