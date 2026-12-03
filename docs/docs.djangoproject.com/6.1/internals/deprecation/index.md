---
source_url: https://docs.djangoproject.com/en/6.1/internals/deprecation/
source_hash: sha256:01c2f96f234b29a2e92da31d63d6aa248fa9b935b22fc23f729a595e67bd8d9f
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# Django 弃用时间线

本文档概述 Django 的各个部分在被弃用之后，何时会被移除或以不向后兼容的方式改动（依据[弃用政策](../release-process/index.md#internal-release-deprecation-policy)）。关于每一项的更多细节，通常可以在前两个版本的发行说明中找到。

## 2028

关于这些改动的更多细节，参见 [Django 6.0 发行说明](https://docs.djangoproject.com/en/6.1/releases/6.0/#deprecated-features-6-0)。

- `BaseDatabaseCreation.create_test_db()` 的 `serialize` 关键字参数将被移除。
- `django.contrib.postgres.aggregates.StringAgg` 类将被移除。
- `django.contrib.postgres.aggregates.mixins.OrderableAggMixin` 类将被移除。
- `urlize` 和 `urlizetrunc` 模板过滤器中的默认协议将从 HTTP 改为 HTTPS。
- `URLIZE_ASSUME_HTTPS` 过渡性配置项将被移除。
- 在列别名或注解中使用百分号将抛出 `ValueError`。
- 把 `ADMINS` 或 `MANAGERS` 配置项设置为 (name, address) 元组列表的支持将被移除。
- `django.core.paginator.Paginator` 和 `django.core.paginator.AsyncPaginator` 的 `orphans` 参数大于或等于 `per_page` 参数将不再被允许。
- [`django.core.mail`](../../topics/email/index.md#module-django.core.mail) 的 API 将不再接受某些参数作为位置参数。这些参数必须改为以关键字参数的形式传入。
- 支持把 Python 传统的邮件 `email.mime.base.MIMEBase` 对象传给 `EmailMessage.attach()`（或在消息的 `attachments` 列表中包含一个）将被移除。
- `django.core.mail.BadHeaderError` 异常将被移除。
- `django.core.mail.SafeMIMEText` 和 `SafeMIMEMultipart` 类将被移除。
- `django.core.mail.forbid_multi_line_headers()` 和 `django.core.mail.message.sanitize_address()` 函数将被移除。

关于这些改动的更多细节，参见 [Django 6.1 发行说明](https://docs.djangoproject.com/en/6.1/releases/6.1/#deprecated-features-6-1)。

- 以 `flat=True` 且不指定字段名调用 [`QuerySet.values_list()`](../../ref/models/querysets/index.md#django.db.models.query.QuerySet.values_list) 将抛出 `TypeError`。
- 查询 [`JSONField`](../../ref/models/fields/index.md#django.db.models.JSONField) 顶层值时使用 `None` 将编译为 SQL `IS NULL`。请改为使用 [`JSONNull`](../../ref/models/expressions/index.md#django.db.models.JSONNull) 查询 JSON `null` 值。
- `django.db.models.fields.BLANK_CHOICE_DASH` 常量将被移除。
- `USE_BLANK_CHOICE_DASH` 过渡性配置项将被移除。
- `SIGNED_COOKIE_LEGACY_SALT_FALLBACK` 过渡性配置项将被移除。
- 覆盖在已弃用的 `get_placeholder` 方法之上的 `Field.get_placeholder_sql` 兼容层将被移除。
- `SQLCompiler.quote_name_unless_alias()` 方法将被移除。
- `EMAIL_BACKEND`、`EMAIL_FILE_PATH`、`EMAIL_HOST`、`EMAIL_HOST_PASSWORD`、`EMAIL_HOST_USER`、`EMAIL_PORT`、`EMAIL_USE_TLS`、`EMAIL_USE_SSL`、`EMAIL_SSL_CERTFILE`、`EMAIL_SSL_KEYFILE` 和 `EMAIL_TIMEOUT` 配置项将被移除。
- `django.core.mail.get_connection()` 函数将被移除。
- 以下参数和属性将被移除：[`send_mail()`](../../topics/email/index.md#django.core.mail.send_mail)、[`send_mass_mail()`](../../topics/email/index.md#django.core.mail.send_mass_mail)、[`mail_admins()`](../../topics/email/index.md#django.core.mail.mail_admins)、[`mail_managers()`](../../topics/email/index.md#django.core.mail.mail_managers)、[`EmailMessage`](../../topics/email/index.md#django.core.mail.EmailMessage) 构造函数以及 [`EmailMessage.send()`](../../topics/email/index.md#django.core.mail.EmailMessage.send) 中的 `connection`、`fail_silently`、`auth_user` 和 `auth_password` 参数；同时，对 `EmailMessage.connection` 属性的支持也将被移除。
- 直接创建 `smtp.EmailBackend` 类的实例将不再被支持，该后端的类文档将被移除。
- `BaseEmailBackend.__init__()` 方法会对未知的关键字参数抛出错误，并移除对 `fail_silently` 的支持。
- [`log.AdminEmailHandler`](../../ref/logging/index.md#django.utils.log.AdminEmailHandler) 的 `email_backend` 参数将被移除。
- `django.contrib.postgres.aggregates.BitAnd`、`django.contrib.postgres.aggregates.BitOr` 和 `django.contrib.postgres.aggregates.BitXor` 类将被移除。
- 对双点变量查找（例如 `{{ book..title }}`）的支持被移除。
- `django.utils.crypto.salted_hmac()` 和 `django.core.signing.base64_hmac()` 的 `algorithm` 参数默认值将从 `"sha1"` 改为 `"sha256"`。
- 不带参数调用 [`QuerySet.select_related()`](../../ref/models/querysets/index.md#django.db.models.query.QuerySet.select_related) 将抛出 [`TypeError`](https://docs.python.org/3/builtins/exceptions.html#TypeError)。
- 如果给 [`QuerySet.select_related()`](../../ref/models/querysets/index.md#django.db.models.query.QuerySet.select_related) 传入 `True`，它将抛出 [`TypeError`](https://docs.python.org/3/builtins/exceptions.html#TypeError)，而不是 [`AttributeError`](https://docs.python.org/3/builtins/exceptions.html#AttributeError)。
- 如果子类化 [`ModelAdmin`](../../ref/contrib/admin/index.md#django.contrib.admin.ModelAdmin) 时把其 [`list_select_related`](../../ref/contrib/admin/index.md#django.contrib.admin.ModelAdmin.list_select_related) 属性设为 `True`，将抛出 [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError)。
- 如果 [`ModelAdmin`](../../ref/contrib/admin/index.md#django.contrib.admin.ModelAdmin) 的 [`get_list_select_related()`](../../ref/contrib/admin/index.md#django.contrib.admin.ModelAdmin.get_list_select_related) 方法返回 `True`，将抛出 [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError)。
- 在不带新的 `action_location` 参数的情况下覆盖 `ModelAdmin.get_actions()` 的支持将被移除。
- 对 `ModelAdmin.get_actions()` 返回值的字典值进行解包或索引的支持将被移除。请改用 [`Action`](../../ref/contrib/admin/actions/index.md#django.contrib.admin.Action) 属性。
- 在不带新的 `action_location` 参数的情况下覆盖 `ModelAdmin.get_action_choices()` 的支持将被移除。
- `django.db.transaction.savepoint()` 这个 `django.db.transaction.savepoint_create()` 的别名将被移除。
- 不支持 `fetch_mode` 关键字参数的 `Model.from_db()` 方法将不再被支持。

## 6.1

关于这些改动的更多细节，参见 [Django 5.2 发行说明](https://docs.djangoproject.com/en/6.1/releases/5.2/#deprecated-features-5-2)。

- `django.contrib.staticfiles.finders.find()` 的 `all` 关键字参数将被移除。
- `django.contrib.auth.login()` 和 `django.contrib.auth.alogin()` 中当 `user` 为 `None` 时分别回退到 `request.user` 和 `request.auser()` 的行为将被移除。
- PostgreSQL 专有的聚合函数 `django.contrib.postgres.aggregates.ArrayAgg`、`django.contrib.postgres.aggregates.JSONBAgg` 和 `django.contrib.postgres.aggregates.StringAgg` 的 `ordering` 关键字参数将被移除。
- 对覆盖 `process_request()` 但未覆盖 `aprocess_request()` 的 `RemoteUserMiddleware` 子类的支持将被移除。

## 6.0

关于这些改动的更多细节，参见 [Django 5.0 发行说明](https://docs.djangoproject.com/en/6.1/releases/5.0/#deprecated-features-5-0)。

- `DjangoDivFormRenderer` 和 `Jinja2DivFormRenderer` 过渡性表单渲染器将被移除。
- 支持向 `BaseConstraint` 传递位置参数将被移除。
- `ModelAdmin.lookup_allowed()` 的子类签名中将要求提供 `request`。
- `django.db.models.sql.datastructures.Join` 将不再回退到 `get_joining_columns()`。
- `ForeignObject` 和 `ForeignObjectRel` 的 `get_joining_columns()` 方法将被移除。
- `ForeignObject.get_reverse_joining_columns()` 方法将被移除。
- `forms.URLField` 的默认协议将从 `"http"` 改为 `"https"`。
- 不支持不传 args 或 kwargs 调用 `format_html()`。
- 对 `cx_Oracle` 的支持将被移除。
- `BaseDatabaseOperations.field_cast_sql()` 将被移除。
- `django.db.models.enums.ChoicesType` 的别名 `ChoicesMeta` 将被移除。
- `Prefetch.get_current_queryset()` 方法将被移除。
- 关联管理器和描述符的 `get_prefetch_queryset()` 方法将被移除。
- `get_prefetcher()` 和 `prefetch_related_objects()` 将不再回退到 `get_prefetch_queryset()`。
- `FORMS_URLFIELD_ASSUME_HTTPS` 过渡性配置项将被移除。

关于这些改动的更多细节，参见 [Django 5.1 发行说明](https://docs.djangoproject.com/en/6.1/releases/5.1/#deprecated-features-5-1)。

- `ModelAdmin.log_deletion()` 和 `LogEntryManager.log_action()` 方法将被移除。
- 未记录的 `django.utils.itercompat.is_iterable()` 函数和 `django.utils.itercompat` 模块将被移除。
- `django.contrib.gis.geoip2.GeoIP2.coords()` 方法将被移除。
- `django.contrib.gis.geoip2.GeoIP2.open()` 方法将被移除。
- 支持向 `Model.save()` 和 `Model.asave()` 传递位置参数将被移除。
- `django.contrib.gis.gdal.OGRGeometry.coord_dim` 的 setter 将被移除。
- `django.urls.register_converter()` 将不再允许覆盖已有的转换器。
- `CheckConstraint` 的 `check` 关键字参数将被移除。
- [`FileSystemStorage`](../../ref/files/storage/index.md#django.core.files.storage.FileSystemStorage) 的 `OS_OPEN_FLAGS` 属性将被移除。
- `FieldCacheMixin` 的 `get_cache_name()` 方法将被移除。

## 5.1

关于这些改动的更多细节，参见 [Django 4.2 发行说明](https://docs.djangoproject.com/en/6.1/releases/4.2/#deprecated-features-4-2)。

- `BaseUserManager.make_random_password()` 方法将被移除。
- 模型的 `Meta.index_together` 选项将被移除。
- `length_is` 模板过滤器将被移除。
- `django.contrib.auth.hashers.SHA1PasswordHasher`、`django.contrib.auth.hashers.UnsaltedSHA1PasswordHasher` 和 `django.contrib.auth.hashers.UnsaltedMD5PasswordHasher` 将被移除。
- 模型 `django.contrib.postgres.fields.CICharField`、`django.contrib.postgres.fields.CIEmailField` 和 `django.contrib.postgres.fields.CITextField` 将被移除。为兼容历史迁移，将保留存根字段。
- `django.contrib.postgres.fields.CIText` mixin 将被移除。
- `BaseGeometryWidget` 的 `map_width` 和 `map_height` 属性将被移除。
- `SimpleTestCase.assertFormsetError()` 方法将被移除。
- `TransactionTestCase.assertQuerysetEqual()` 方法将被移除。
- 支持向 `JSONField` 及相关查找和表达式传递编码后的 JSON 字符串字面量将被移除。
- 支持向 `Signer` 和 `TimestampSigner` 传递位置参数将被移除。
- `DEFAULT_FILE_STORAGE` 和 `STATICFILES_STORAGE` 配置项将被移除。
- `django.core.files.storage.get_storage_class()` 函数将被移除。

## 5.0

关于这些改动的更多细节，参见 [Django 4.0 发行说明](https://docs.djangoproject.com/en/6.1/releases/4.0/#deprecated-features-4-0)。

- `SERIALIZE` 测试配置项将被移除。
- 未记录的 `django.utils.baseconv` 模块将被移除。
- 未记录的 `django.utils.datetime_safe` 模块将被移除。
- `USE_TZ` 配置项的默认值将从 `False` 改为 `True`。
- 在请求上下文之外构建的站点地图的默认站点地图协议将从 `'http'` 改为 `'https'`。
- `DiscoverRunner.build_suite()` 和 `DiscoverRunner.run_tests()` 的 `extra_tests` 参数将被移除。
- `django.contrib.postgres.aggregates.ArrayAgg`、`JSONBAgg` 和 `StringAgg` 聚合在没有行时将返回 `None`，而不是分别返回 `[]`、`[]` 和 `''`。
- `USE_L10N` 配置项将被移除。
- `USE_DEPRECATED_PYTZ` 过渡性配置项将被移除。
- 对 `pytz` 时区的支持将被移除。
- 以下函数和方法将移除 `is_dst` 参数：

  - `QuerySet.datetimes()`
  - `django.utils.timezone.make_aware()`
  - `django.db.models.functions.Trunc()`
  - `django.db.models.functions.TruncSecond()`
  - `django.db.models.functions.TruncMinute()`
  - `django.db.models.functions.TruncHour()`
  - `django.db.models.functions.TruncDay()`
  - `django.db.models.functions.TruncWeek()`
  - `django.db.models.functions.TruncMonth()`
  - `django.db.models.functions.TruncQuarter()`
  - `django.db.models.functions.TruncYear()`
- `django.contrib.gis.admin.GeoModelAdmin` 和 `OSMGeoAdmin` 类将被移除。
- 未记录的 `BaseForm._html_output()` 方法将被移除。
- 渲染 `ErrorDict` 和 `ErrorList` 时返回 `str` 而不是 `SafeString` 的能力将被移除。

关于这些改动的更多细节，参见 [Django 4.1 发行说明](https://docs.djangoproject.com/en/6.1/releases/4.1/#deprecated-features-4-1)。

- `SitemapIndexItem.__str__()` 方法将被移除。
- `CSRF_COOKIE_MASKED` 过渡性配置项将被移除。
- `django.utils.functional.cached_property()` 的 `name` 参数将被移除。
- `django.contrib.postgres.constraints.ExclusionConstraint` 的 `opclasses` 参数将被移除。
- 向 `SimpleTestCase.assertFormError()` 和 `assertFormsetError()` 传递 `errors=None` 的未记录能力将被移除。
- `django.contrib.sessions.serializers.PickleSerializer` 将被移除。
- 在预取关联对象的查询集上使用 `QuerySet.iterator()` 而不提供 `chunk_size` 参数将不再被允许。
- 向关联过滤器传递未保存的模型实例将不再被允许。
- `RemoteUserBackend.configure_user()` 子类的签名中将要求提供 `created=True`。
- 对通过 `GET` 请求在 `django.contrib.auth.views.LogoutView` 和 `django.contrib.auth.views.logout_then_login()` 中登出的支持将被移除。
- `django.utils.timezone.utc` 这个 `datetime.timezone.utc` 的别名将被移除。
- 向 `SimpleTestCase.assertFormError()` 和 `assertFormsetError()` 传递响应对象和表单/表单集名称将不再被允许。
- `django.contrib.gis.admin.OpenLayersWidget` 将被移除。
- `django.contrib.auth.hashers.CryptPasswordHasher` 将被移除。
- `"django/forms/default.html"` 和 `"django/forms/formsets/default.html"` 模板将被移除。
- 向 `Expression.asc()` 和 `Expression.desc()` 方法以及 `OrderBy` 表达式传递 `nulls_first=False` 或 `nulls_last=False` 的能力将被移除。

## 4.1

关于这些改动的更多细节，参见 [Django 3.2 发行说明](https://docs.djangoproject.com/en/6.1/releases/3.2/#deprecated-features-3-2)。

- 在 `TestCase.setUpTestData()` 中把不支持用 `copy.deepcopy()` 创建深拷贝的对象赋给类属性的支持将被移除。
- `BaseCommand.requires_system_checks` 将不再支持布尔值。
- `django.core.validators.EmailValidator` 的 `whitelist` 参数和 `domain_whitelist` 属性将被移除。
- `default_app_config` 模块变量将被移除。
- 与字符串值比较时，`TransactionTestCase.assertQuerysetEqual()` 将不再自动对查询集调用 `repr()`。
- `django.core.cache.backends.memcached.MemcachedCache` 将被移除。
- 对 `django.contrib.messages.storage.cookie.CookieStorage` 所使用的 Django 3.2 之前消息格式的支持将被移除。

## 4.0

关于这些改动的更多细节，参见 [Django 3.0 发行说明](https://docs.djangoproject.com/en/6.1/releases/3.0/#deprecated-features-3-0)。

- `django.utils.http.urlquote()`、`urlquote_plus()`、`urlunquote()` 和 `urlunquote_plus()` 将被移除。
- `django.utils.encoding.force_text()` 和 `smart_text()` 将被移除。
- `django.utils.translation.ugettext()`、`ugettext_lazy()`、`ugettext_noop()`、`ungettext()` 和 `ungettext_lazy()` 将被移除。
- `django.views.i18n.set_language()` 将不再在 `request.session` 中设置用户语言（键为 `django.utils.translation.LANGUAGE_SESSION_KEY`）。
- `django.db.models.Expression.get_group_by_cols()` 的子类签名中将要求提供 `alias=None`。
- `django.utils.text.unescape_entities()` 将被移除。
- `django.utils.http.is_safe_url()` 将被移除。

关于这些改动的更多细节，参见 [Django 3.1 发行说明](https://docs.djangoproject.com/en/6.1/releases/3.1/#deprecated-features-3-1)。

- `PASSWORD_RESET_TIMEOUT_DAYS` 配置项将被移除。
- 以非布尔值作为右侧值使用 [`isnull`](../../ref/models/querysets/index.md#std-fieldlookup-isnull) 查找的未记录用法将不再被允许。
- `django.db.models.query_utils.InvalidQuery` 异常类将被移除。
- `django-admin.py` 入口点将被移除。
- `HttpRequest.is_ajax()` 方法将被移除。
- 对 `django.contrib.messages.storage.cookie.CookieStorage` 所使用的 Django 3.1 之前 cookie 值编码格式的支持将被移除。
- 管理站点中对 Django 3.1 之前的 password重置令牌（使用 SHA-1 哈希算法）的支持将被移除。
- 对 Django 3.1 之前的会话编码格式的支持将被移除。
- 对 Django 3.1 之前的 `django.core.signing.Signer` 签名（用 SHA-1 算法编码）的支持将被移除。
- 在 `django.core.signing.loads()` 中对 Django 3.1 之前的 `django.core.signing.dumps()` 签名（用 SHA-1 算法编码）的支持将被移除。
- 对 Django 3.1 之前的用户会话（使用 SHA-1 算法）的支持将被移除。
- `django.utils.deprecation.MiddlewareMixin.__init__()` 的 `get_response` 参数将成为必需，并且不再接受 `None`。
- `django.dispatch.Signal` 的 `providing_args` 参数将被移除。
- `django.utils.crypto.get_random_string()` 的 `length` 参数将成为必需。
- `ModelMultipleChoiceField` 的 `list` 消息将被移除。
- 支持向 `QuerySet.order_by()` 传递原始列别名将被移除。
- 模型 `NullBooleanField` 将被移除。为兼容历史迁移，将保留存根字段。
- `django.conf.urls.url()` 将被移除。
- 模型 `django.contrib.postgres.fields.JSONField` 将被移除。为兼容历史迁移，将保留存根字段。
- `django.contrib.postgres.forms.JSONField`、`django.contrib.postgres.fields.jsonb.KeyTransform` 和 `django.contrib.postgres.fields.jsonb.KeyTextTransform` 将被移除。
- `{% ifequal %}` 和 `{% ifnotequal %}` 模板标签将被移除。
- `DEFAULT_HASHING_ALGORITHM` 过渡性配置项将被移除。

## 3.1

关于这些改动的更多细节，参见 [Django 2.2 发行说明](https://docs.djangoproject.com/en/6.1/releases/2.2/#deprecated-features-2-2)。

- `django.utils.timezone.FixedOffset` 将被移除。
- `django.core.paginator.QuerySetPaginator` 将被移除。
- 模型的 `Meta.ordering` 将不再影响 `GROUP BY` 查询。
- `django.contrib.postgres.fields.FloatRangeField` 和 `django.contrib.postgres.forms.FloatRangeField` 将被移除。
- `FILE_CHARSET` 配置项将被移除。
- `django.contrib.staticfiles.storage.CachedStaticFilesStorage` 将被移除。
- `RemoteUserBackend.configure_user()` 将要求把 `request` 作为第一个位置参数。
- 对 `SimpleTestCase.allow_database_queries` 和 `TransactionTestCase.multi_db` 的支持将被移除。

## 3.0

关于这些改动的更多细节，参见 [Django 2.0 发行说明](https://docs.djangoproject.com/en/6.1/releases/2.0/#deprecated-features-2-0)。

- `django.db.backends.postgresql_psycopg2` 模块将被移除。
- `django.shortcuts.render_to_response()` 将被移除。
- `DEFAULT_CONTENT_TYPE` 配置项将被移除。
- `HttpRequest.xreadlines()` 将被移除。
- 对 `Field.from_db_value()` 和 `Expression.convert_value()` 的 `context` 参数的支持将被移除。
- `QuerySet.earliest()` 和 `latest()` 的 `field_name` 关键字参数将被移除。

关于这些改动的更多细节，参见 [Django 2.1 发行说明](https://docs.djangoproject.com/en/6.1/releases/2.1/#deprecated-features-2-1)。

- `django.contrib.gis.db.models.functions.ForceRHR` 将被移除。
- `django.utils.http.cookie_date()` 将被移除。
- `staticfiles` 和 `admin_static` 模板标签库将被移除。
- `django.contrib.staticfiles.templatetags.static()` 将被移除。
- 允许在不带 `obj` 参数的情况下定义 `InlineModelAdmin.has_add_permission()` 的兼容层将被移除。

## 2.1

关于这些改动的更多细节，参见 [Django 1.11 发行说明](https://docs.djangoproject.com/en/6.1/releases/1.11/#deprecated-features-1-11)。

- `contrib.auth.views.login()`、`logout()`、`password_change()`、`password_change_done()`、`password_reset()`、`password_reset_done()`、`password_reset_confirm()` 和 `password_reset_complete()` 将被移除。
- `contrib.auth.views.logout_then_login()` 的 `extra_context` 参数将被移除。
- `django.test.runner.setup_databases()` 将被移除。
- `django.utils.translation.string_concat()` 将被移除。
- `django.core.cache.backends.memcached.PyLibMCCache` 将不再支持把 `pylibmc` 行为配置作为 `OPTIONS` 的顶层属性传入。
- `django.utils.http.is_safe_url()` 的 `host` 参数将被移除。
- 渲染 `{% include %}` 模板标签时对异常进行静默处理的行为将被移除。
- `DatabaseIntrospection.get_indexes()` 将被移除。
- 认证后端的 `authenticate()` 方法将要求把 `request` 作为第一个位置参数。
- `django.db.models.permalink()` 装饰器将被移除。
- `USE_ETAGS` 配置项将被移除。`CommonMiddleware` 和 `django.utils.cache.patch_response_headers()` 将不再设置 ETag。
- `Model._meta.has_auto_field` 属性将被移除。
- `url()` 对正则表达式分组中内联标志（`(?i)`、`(?L)`、`(?m)`、`(?s)` 和 `(?u)`）的支持将被移除。
- 对不带 `renderer` 参数的 `Widget.render()` 方法的支持将被移除。

## 2.0

关于这些改动的更多细节，参见 [Django 1.9 发行说明](https://docs.djangoproject.com/en/6.1/releases/1.9/#deprecated-features-1-9)。

- `django.dispatch.signals.Signal.disconnect()` 的 `weak` 参数将被移除。
- `django.db.backends.base.BaseDatabaseOperations.check_aggregate_support()` 将被移除。
- `django.forms.extras` 包将被移除。
- `assignment_tag` 辅助函数将被移除。
- `assertsRedirects` 的 `host` 参数将被移除。允许在路径相同时把绝对 URL 视为等同于相对 URL 的兼容层也将被移除。
- `Field.rel` 将被移除。
- `Field.remote_field.to` 属性将被移除。
- `ForeignKey` 和 `OneToOneField` 的 `on_delete` 参数将成为必需。
- `django.db.models.fields.add_lazy_relation()` 将被移除。
- 启用时区支持时，对于不支持时区的数据库后端，在 ORM 之外执行的 SQL 查询（例如通过 `cursor.execute()`）中把带时区的 datetime 作为参数传入时，将不再把它们转换为 UTC 的 naive 值。
- `django.contrib.auth.tests.utils.skipIfCustomUser()` 装饰器将被移除。
- `GeoManager` 和 `GeoQuerySet` 类将被移除。
- `django.contrib.gis.geoip` 模块将被移除。
- 模板加载器的 `supports_recursion` 检查将从以下位置移除：

  - `django.template.engine.Engine.find_template()`
  - `django.template.loader_tags.ExtendsNode.find_template()`
  - `django.template.loaders.base.Loader.supports_recursion()`
  - `django.template.loaders.cached.Loader.supports_recursion()`
- `load_template()` 和 `load_template_sources()` 模板加载器方法将被移除。
- 模板加载器的 `template_dirs` 参数将被移除：

  - `django.template.loaders.base.Loader.get_template()`
  - `django.template.loaders.cached.Loader.cache_key()`
  - `django.template.loaders.cached.Loader.get_template()`
  - `django.template.loaders.cached.Loader.get_template_sources()`
  - `django.template.loaders.filesystem.Loader.get_template_sources()`
- `django.template.loaders.base.Loader.__call__()` 方法将被移除。
- 对带单个位置参数的自定义错误视图的支持将被放弃。
- `django.utils.feedgenerator.Atom1Feed` 和 `django.utils.feedgenerator.RssFeed` 的 `mime_type` 属性将被移除，改用 `content_type`。
- `django.conf.urls.include()` 的 `app_name` 参数将被移除。
- 支持把 3 元组作为第一个参数传给 `include()` 将被移除。
- 支持在没有应用命名空间的情况下设置 URL 实例命名空间将被移除。
- `Field._get_val_from_obj()` 将被移除，改用 `Field.value_from_object()`。
- `django.template.loaders.eggs.Loader` 将被移除。
- `contrib.auth` 视图的 `current_app` 参数将被移除。
- `SimpleTestCase.assertRaisesMessage()` 的 `callable_obj` 关键字参数将被移除。
- 对 `ModelAdmin` 方法的 `allow_tags` 属性的支持将被移除。
- `SyndicationFeed.add_item()` 的 `enclosure` 关键字参数将被移除。
- `django.template.base.Origin` 的别名 `django.template.loader.LoaderOrigin` 和 `django.template.base.StringOrigin` 将被移除。

关于这些改动的更多细节，参见 [Django 1.10 发行说明](https://docs.djangoproject.com/en/6.1/releases/1.10/#deprecated-features-1-10)。

- `makemigrations --exit` 选项将被移除。
- 支持直接给反向外键或多对多关系赋值将被移除。
- `django.contrib.gis.geos.GEOSGeometry` 的 `get_srid()` 和 `set_srid()` 方法将被移除。
- `django.contrib.gis.geos.Point` 的 `get_x()`、`set_x()`、`get_y()`、`set_y()`、`get_z()` 和 `set_z()` 方法将被移除。
- `django.contrib.gis.geos.Point` 的 `get_coords()` 和 `set_coords()` 方法将被移除。
- `django.contrib.gis.geos.MultiPolygon` 的 `cascaded_union` 属性将被移除。
- `django.utils.functional.allow_lazy()` 将被移除。
- `shell --plain` 选项将被移除。
- `django.core.urlresolvers` 模块将被移除。
- 模型 `CommaSeparatedIntegerField` 将被移除。为兼容历史迁移，将保留存根字段。
- 对模板 `Context.has_key()` 方法的支持将被移除。
- 对 `django.core.files.storage.Storage.accessed_time()`、`created_time()` 和 `modified_time()` 方法的支持将被移除。
- 在设置了 `Meta.default_related_name` 时使用模型名进行查询查找的支持将被移除。
- `__search` 查询查找和 `DatabaseOperations.fulltext_search_sql()` 方法将被移除。
- 支持不带 `_apply_rel_filters()` 方法的自定义关联管理器类的兼容层将被移除。
- 把 `User.is_authenticated()` 和 `User.is_anonymous()` 作为方法使用将不再被支持。
- `Model._meta` 的私有属性 `virtual_fields` 将被移除。
- `Field.contribute_to_class()` 中的私有关键字参数 `virtual_only` 以及 `Model._meta.add_field()` 中的 `virtual` 将被移除。
- `javascript_catalog()` 和 `json_catalog()` 视图将被移除。
- `django.contrib.gis.utils.precision_wkt()` 函数将被移除。
- 在多表继承中，`OneToOneField` 被隐式提升为 `parent_link` 的行为将被移除。
- 对 `Widget._format_value()` 的支持将被移除。
- `FileField` 的 `get_directory_name()` 和 `get_filename()` 方法将被移除。
- `mark_for_escaping()` 函数及其使用的类 `EscapeData`、`EscapeBytes`、`EscapeText`、`EscapeString` 和 `EscapeUnicode` 将被移除。
- `escape` 过滤器将改为使用 `django.utils.html.conditional_escape()`。
- `Manager.use_for_related_fields` 将被移除。
- 模型 `Manager` 的继承将遵循 MRO 继承规则，用于选择启用该行为的 `Meta.manager_inheritance_from_future` 将被移除。
- 对使用 `settings.MIDDLEWARE_CLASSES` 的旧式中间件的支持将被移除。

## 1.10

关于这些变更的更多细节，请参阅 [Django 1.8 发行说明](https://docs.djangoproject.com/en/6.1/releases/1.8/#deprecated-features-1-8)。

- 不再支持把 `SQLCompiler` 直接当作调用其 `quote_name_unless_alias` 方法的别名来调用。
- `cycle` 和 `firstof` 模板标签将从 `future` 模板标签库中移除（该库用于 1.6/1.7 的弃用过渡期）。
- `django.conf.urls.patterns()` 将被移除。
- 不再支持 `django.conf.urls.i18n.i18n_patterns()` 的 `prefix` 参数。
- `SimpleTestCase.urls` 将被移除。
- 在 `for` 模板标签中使用不正确的解包值数量时，将抛出异常，而不再静默失败。
- 不再支持使用带点号的 Python 路径来反向解析 URL。
- 不再支持为 `LOGIN_URL` 和 `LOGIN_REDIRECT_URL` 配置项使用带点号的 Python 路径。
- 自定义管理命令将不再支持 [`optparse`](https://docs.python.org/3/library/optparse.html#module-optparse)（改由 [`argparse`](https://docs.python.org/3/library/argparse.html#module-argparse) 取代）。
- 类 `django.core.management.NoArgsCommand` 将被移除。请改用 [`BaseCommand`](../../howto/custom-management-commands/index.md#django.core.management.BaseCommand)，它默认不接受参数。
- `django.core.context_processors` 模块将被移除。
- `django.db.models.sql.aggregates` 模块将被移除。
- `django.contrib.gis.db.models.sql.aggregates` 模块将被移除。
- `django.db.sql.query.Query` 的以下方法和属性将被移除：

  - 属性：`aggregates` 和 `aggregate_select`
  - 方法：`add_aggregate`、`set_aggregate_mask` 和 `append_aggregate_mask`。
- `django.template.resolve_variable` 将被移除。
- [`django.db.models.options.Options`](../../ref/models/meta/index.md#django.db.models.options.Options)（`Model._meta`）中的以下私有 API 将被移除：

  - `get_field_by_name()`
  - `get_all_field_names()`
  - `get_fields_with_model()`
  - `get_concrete_fields_with_model()`
  - `get_m2m_with_model()`
  - `get_all_related_objects()`
  - `get_all_related_objects_with_model()`
  - `get_all_related_many_to_many_objects()`
  - `get_all_related_m2m_objects_with_model()`
- `django.forms.RegexField` 的 `error_message` 参数将被移除。
- `unordered_list` 过滤器将不再支持旧式列表。
- 不再支持 `url()` 接受字符串形式的 `view` 参数。
- 用于把 `django.forms.Form._has_changed()` 重命名为 `has_changed()` 的向后兼容兼容层将被移除。
- `removetags` 模板过滤器将被移除。
- `django.utils.html` 中的 `remove_tags()` 和 `strip_entities()` 函数将被移除。
- `django.contrib.auth.views.password_reset()` 的 `is_admin_site` 参数将被移除。
- `django.db.models.field.subclassing.SubfieldBase` 将被移除。
- `django.utils.checksums` 将被移除；其功能已包含在 `django-localflavor` 1.1+ 中。
- `django.contrib.admin.helpers.InlineAdminForm` 上的 `original_content_type_id` 属性将被移除。
- 用于允许 `FormMixin.get_form()` 的 `form_class` 参数没有默认值也能定义的向后兼容兼容层将被移除。
- 以下配置项将被移除：

  - `ALLOWED_INCLUDE_ROOTS`
  - `TEMPLATE_CONTEXT_PROCESSORS`
  - `TEMPLATE_DEBUG`
  - `TEMPLATE_DIRS`
  - `TEMPLATE_LOADERS`
  - `TEMPLATE_STRING_IF_INVALID`
- 向后兼容别名 `django.template.loader.BaseLoader` 将被移除。
- 由 [`get_template()`](../../topics/templates/index.md#django.template.loader.get_template) 和 [`select_template()`](../../topics/templates/index.md#django.template.loader.select_template) 返回的 Django 模板对象，其 [`render()`](../../topics/templates/index.md#django.template.backends.base.Template.render) 方法将不再接受 [`Context`](../../ref/templates/api/index.md#django.template.Context)。
- [模板响应 API](../../ref/template-response/index.md)将强制使用 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict) 和后端相关的模板对象，分别替代原先的 [`Context`](../../ref/templates/api/index.md#django.template.Context) 和 [`Template`](../../ref/templates/api/index.md#django.template.Template)。
- 下列函数和类的 `current_app` 参数将被移除：

  - `django.shortcuts.render()`
  - `django.template.Context()`
  - `django.template.RequestContext()`
  - `django.template.response.TemplateResponse()`
- 下列函数的 `dictionary` 和 `context_instance` 参数将被移除：

  - `django.shortcuts.render()`
  - `django.shortcuts.render_to_response()`
  - `django.template.loader.render_to_string()`
- 下列函数的 `dirs` 参数将被移除：

  - `django.template.loader.get_template()`
  - `django.template.loader.select_template()`
  - `django.shortcuts.render()`
  - `django.shortcuts.render_to_response()`
- 无论 `MIDDLEWARE_CLASSES` 中是否包含 `'django.contrib.auth.middleware.SessionAuthenticationMiddleware'`，都将启用会话验证。
- 私有属性 `django.db.models.Field.related` 将被移除。
- `migrate` 管理命令的 `--list` 选项将被移除。
- `ssi` 模板标签将被移除。
- 不再支持 `if` 模板标签中的 `=` 比较运算符。
- 用于允许 `Storage.get_available_name()` 和 `Storage.save()` 在没有 `max_length` 参数的情况下定义的向后兼容层将被移除。
- 不再支持 `ModelFormMixin.success_url` 中旧的 `%(<foo>)s` 语法。
- `GeoQuerySet` 的聚合方法 `collect()`、`extent()`、`extent3d()`、`make_line()` 和 `unionagg()` 将被移除。
- 不再支持在创建内容类型实例时指定 `ContentType.name`。
- 不再支持 `allow_migrate` 的旧签名。它已从 `allow_migrate(self, db, model)` 改为 `allow_migrate(self, db, app_label, model_name=None, **hints)`。
- 不再支持 `{% cycle %}` 使用逗号分隔参数的语法。
- 当 [`Signer`](../../topics/signing/index.md#django.core.signing.Signer) 被给予无效分隔符时发出的警告将变为异常。

## 1.9

关于这些变更的更多细节，请参阅 [Django 1.7 发行说明](https://docs.djangoproject.com/en/6.1/releases/1.7/#deprecated-features-1-7)。

- `django.utils.dictconfig` 将被移除。
- `django.utils.importlib` 将被移除。
- `django.utils.tzinfo` 将被移除。
- `django.utils.unittest` 将被移除。
- `syncdb` 命令将被移除。
- `django.db.models.signals.pre_syncdb` 和 `django.db.models.signals.post_syncdb` 将被移除。
- 数据库路由上的 `allow_syncdb` 将不再自动变为 `allow_migrate`。
- 对没有迁移的应用进行自动同步将被移除。除把 `--run-syncdb` 选项传给 `migrate` 之外，迁移将成为所有应用的强制要求。
- 用于没有迁移的应用的 SQL 管理命令 `sql`、`sqlall`、`sqlclear`、`sqldropindexes` 和 `sqlindexes` 将被移除。
- 不再支持自动加载 `initial_data` fixture 和初始 SQL 数据。
- 所有模型都需要在已安装的应用中定义，或声明显式的 [`app_label`](../../ref/models/options/index.md#django.db.models.Options.app_label)。此外，将无法在其所属应用加载之前导入它们。特别是，将无法在应用根包中导入模型。
- 模型和表单的 `IPAddressField` 将被移除。为兼容历史迁移，会保留一个存根字段。
- 将不再支持 `AppCommand.handle_app()`。
- 将无法再从 `django.contrib.sites.models` 导入 `RequestSite` 和 `get_current_site()`。
- 通过 `runfcgi` 管理命令提供的 FastCGI 支持将被移除。请使用 WSGI 部署你的项目。
- `django.utils.datastructures.SortedDict` 将被移除。请改用 Python 标准库中的 [`collections.OrderedDict`](https://docs.python.org/3/library/collections.html#collections.OrderedDict)。
- `ModelAdmin.declared_fieldsets` 将被移除。
- 为统一所有 util 与 utils 的引用，Django 代码库中 `util.py` 的实例已被重命名为 `utils.py`。提供向后兼容的模块将被移除：

  - `django.contrib.admin.util`
  - `django.contrib.gis.db.backends.util`
  - `django.db.backends.util`
  - `django.forms.util`
- `ModelAdmin.get_formsets` 将被移除。
- 为把 `BaseMemcachedCache._get_memcache_timeout()` 方法重命名为 `get_backend_timeout()` 而引入的向后兼容层将被移除。
- [`dumpdata`](../../ref/django-admin/index.md#django-admin-dumpdata) 的 `--natural` 和 `-n` 选项将被移除。
- `serializers.serialize()` 的 `use_natural_keys` 参数将被移除。
- 私有 API `django.forms.forms.get_declared_fields()` 将被移除。
- 不再支持把 `SplitDateTimeWidget` 与 `DateTimeField` 一起使用。
- `WSGIRequest.REQUEST` 属性将被移除。
- 类 `django.utils.datastructures.MergeDict` 将被移除。
- 语言代码 `zh-cn` 和 `zh-tw` 将被移除，并已分别由语言代码 `zh-hans` 和 `zh-hant` 取代。
- 内部的 `django.utils.functional.memoize` 将被移除。
- `django.core.cache.get_cache` 将被移除。请向 [`CACHES`](../../ref/settings/index.md#std-setting-CACHES) 添加合适的条目，并改用 [`django.core.cache.caches`](../../topics/cache/index.md#django.core.cache.caches)。
- `django.db.models.loading` 将被移除。
- 将无法再向查询集传递可调用对象作为参数。
- `BaseCommand.requires_model_validation` 将被移除，改用 `requires_system_checks`。管理验证器将被管理检查取代。
- `ModelAdmin.validator_class` 和 `default_validator_class` 属性将被移除。
- `ModelAdmin.validate()` 将被移除。
- `django.db.backends.DatabaseValidation.validate_field` 将被移除，改用 `check_field` 方法。
- `validate` 管理命令将被移除。
- `django.utils.module_loading.import_by_path` 将被移除，改用 `django.utils.module_loading.import_string`。
- `ssi` 和 `url` 模板标签将从 `future` 模板标签库中移除（该库用于 1.3/1.4 的弃用过渡期）。
- `django.utils.text.javascript_quote` 将被移除。
- 将不再支持把数据库测试配置作为数据库配置中以 `TEST_` 为前缀的独立条目。
- [`ModelChoiceField`](../../ref/forms/fields/index.md#django.forms.ModelChoiceField) 和 [`ModelMultipleChoiceField`](../../ref/forms/fields/index.md#django.forms.ModelMultipleChoiceField) 的 `cache_choices` 选项将被移除。
- [`RedirectView.permanent`](../../ref/class-based-views/base/index.md#django.views.generic.base.RedirectView.permanent) 属性的默认值将从 `True` 改为 `False`。
- `django.contrib.sitemaps.FlatPageSitemap` 将被移除，改用 `django.contrib.flatpages.sitemaps.FlatPageSitemap`。
- 私有 API `django.test.utils.TestTemplateLoader` 将被移除。
- `django.contrib.contenttypes.generic` 模块将被移除。
- 私有 API `django.db.models.sql.where.WhereNode.make_atom()` 和 `django.db.models.sql.where.Constraint` 将被移除。

## 1.8

关于这些变更的更多细节，请参阅 [Django 1.6 发行说明](https://docs.djangoproject.com/en/6.1/releases/1.6/#deprecated-features-1-6)。

- `django.contrib.comments` 将被移除。
- 以下事务管理 API 将被移除：

  - `TransactionMiddleware`，
  - `django.db.transaction` 中定义的装饰器和上下文管理器 `autocommit`、`commit_on_success` 和 `commit_manually`，
  - 同样在 `django.db.transaction` 中定义的函数 `commit_unless_managed` 和 `rollback_unless_managed`，
  - `TRANSACTIONS_MANAGED` 配置项。
- [`cycle`](../../ref/templates/builtins/index.md#std-templatetag-cycle) 和 [`firstof`](../../ref/templates/builtins/index.md#std-templatetag-firstof) 模板标签将自动转义其参数。在 1.6 和 1.7 中，该行为由 `future` 模板标签库中这两个标签的版本提供。
- `SEND_BROKEN_LINK_EMAILS` 配置项将被移除。请改在 `MIDDLEWARE_CLASSES` 配置中添加 [`django.middleware.common.BrokenLinkEmailsMiddleware`](../../ref/middleware/index.md#django.middleware.common.BrokenLinkEmailsMiddleware) 中间件。
- `django.middleware.doc.XViewMiddleware` 将被移除。请改用 `django.contrib.admindocs.middleware.XViewMiddleware`。
- `Model._meta.module_name` 已被重命名为 `model_name`。
- 移除为把 `get_query_set` 及类似查询集方法重命名而引入的向后兼容层。这会影响下列类：`BaseModelAdmin`、`ChangeList`、`BaseCommentNode`、`GenericForeignKey`、`Manager`、`SingleRelatedObjectDescriptor` 和 `ReverseSingleRelatedObjectDescriptor`。
- 移除为把属性 `ChangeList.root_query_set` 和 `ChangeList.query_set` 重命名而引入的向后兼容层。
- `django.views.defaults.shortcut` 将被移除，这是从 Django 核心代码库中移除所有 `django.contrib` 引用这一目标的一部分。请改用 `django.contrib.contenttypes.views.shortcut`。`django.conf.urls.shortcut` 也将被移除。
- 对 Python 图像库（PIL）模块的支持将被移除，因为它似乎已不再积极维护，并且在 Python 3 上无法工作。
- 以下私有 API 将被移除：

  - `django.db.backend`
  - `django.db.close_connection()`
  - `django.db.backends.creation.BaseDatabaseCreation.set_autocommit()`
  - `django.db.transaction.is_managed()`
  - `django.db.transaction.managed()`
- `django.forms.widgets.RadioInput` 将被移除，改用 `django.forms.widgets.RadioChoiceInput`。
- 模块 `django.test.simple` 和类 `django.test.simple.DjangoTestSuiteRunner` 将被移除。请改用 `django.test.runner.DiscoverRunner`。
- 模块 `django.test._doctest` 将被移除。请改用 Python 标准库中的 doctest 模块。
- `CACHE_MIDDLEWARE_ANONYMOUS_ONLY` 配置项将被移除。
- 对于多对多模型字段，Django 将不再在模型层或表单层使用硬编码的 *按住 “Control”，或在 Mac 上按住 “Command”，以选择多个。* 字符串来覆盖或追加到用户提供的 `help_text` 之后。
- `Model._meta.get_(add|change|delete)_permission` 方法将被移除。
- 出于向后兼容而读取会话键 `django_language` 的行为将被移除。
- 地理站点地图将被移除（`django.contrib.gis.sitemaps.views.index` 和 `django.contrib.gis.sitemaps.views.sitemap`）。
- `django.utils.html.fix_ampersands`、`fix_ampersands` 模板过滤器以及 `django.utils.html.clean_html` 将按加速弃用流程被移除。

## 1.7

关于这些变更的更多细节，请参阅 [Django 1.5 发行说明](https://docs.djangoproject.com/en/6.1/releases/1.5/#deprecated-features-1-5)。

- 模块 `django.utils.simplejson` 将被移除。应改用提供 [`json`](https://docs.python.org/3/library/json.html#module-json) 的标准库。
- 函数 `django.utils.itercompat.product` 将被移除。应改用 Python 内置版本。
- 当 INSTALLED_APPS 和 TEMPLATE_DIRS 配置项被指定为普通字符串而非元组时的自动纠正功能将被移除，并改为抛出异常。
- [`HttpResponse`](../../ref/request-response/index.md#django.http.HttpResponse)、[`SimpleTemplateResponse`](../../ref/template-response/index.md#django.template.response.SimpleTemplateResponse) 和 [`TemplateResponse`](../../ref/template-response/index.md#django.template.response.TemplateResponse) 的 `__init__` 方法的 `mimetype` 参数将被移除。应改用 `content_type`。这也适用于 `render_to_response()` 快捷函数以及站点地图视图 [`index()`](../../ref/contrib/sitemaps/index.md#django.contrib.sitemaps.views.index) 和 [`sitemap()`](../../ref/contrib/sitemaps/index.md#django.contrib.sitemaps.views.sitemap)。
- 当 [`HttpResponse`](../../ref/request-response/index.md#django.http.HttpResponse) 以迭代器实例化时，或当 [`content`](../../ref/request-response/index.md#django.http.HttpResponse.content) 被设为迭代器时，该迭代器将被立即消费。
- `AUTH_PROFILE_MODULE` 配置项以及 User 模型上的 `get_profile()` 方法将被移除。
- `cleanup` 管理命令将被移除。它已被 `clearsessions` 取代。
- `daily_cleanup.py` 脚本将被移除。
- [`select_related()`](../../ref/models/querysets/index.md#django.db.models.query.QuerySet.select_related) 的 `depth` 关键字参数将被移除。
- [`django.test.utils`](../../topics/testing/advanced/index.md#module-django.test.utils) 中未经文档化的函数 `get_warnings_state()`/`restore_warnings_state()` 以及 [django.test.*TestCase](../../topics/testing/tools/index.md#django-testcase-subclasses) 的 `save_warnings_state()`/`restore_warnings_state()` 方法已被弃用。请改用自 Python 2.6 起可用的 [`warnings.catch_warnings`](https://docs.python.org/3/library/warnings.html#warnings.catch_warnings) 上下文管理器。
- [`AuthenticationForm`](../../topics/auth/default/index.md#django.contrib.auth.forms.AuthenticationForm) 中未经文档化的 `check_for_test_cookie` 方法将按加速弃用流程被移除。继承该表单的用户应移除对该方法的调用，而应确保其认证相关的视图受到 CSRF 保护，这样可以确保 cookie 处于启用状态。
- `django.contrib.auth.views.password_reset_confirm()` 中支持 base36 编码用户 ID 的版本（`django.contrib.auth.views.password_reset_confirm_uidb36`）将被移除。如果你的站点运行 Django 1.6 的时间已超过 `PASSWORD_RESET_TIMEOUT_DAYS`，此变更不会产生任何影响。否则，在升级到 Django 1.7 之前生成的任何 password 重置链接在升级后都将失效。
- `django.utils.encoding.StrAndUnicode` mix-in 将被移除。

## 1.6

关于这些变更的更多细节，请参阅 [Django 1.4 发行说明](https://docs.djangoproject.com/en/6.1/releases/1.4/#deprecated-features-1-4)。

- `django.contrib.databrowse` 将被移除。
- `django.contrib.localflavor` 将按加速弃用流程被移除。
- `django.contrib.markup` 将按加速弃用流程被移除。
- 兼容模块 `django.utils.copycompat` 和 `django.utils.hashcompat` 以及函数 `django.utils.itercompat.all` 和 `django.utils.itercompat.any` 将被移除。应改用 Python 内置版本。
- 装饰器 `csrf_response_exempt` 和 `csrf_view_exempt` 将被移除。自 1.4 起，`csrf_response_exempt` 已是一个空操作（它返回同一个函数），而 `csrf_view_exempt` 是 `django.views.decorators.csrf.csrf_exempt` 的同义词，应改用它来替代。
- Django 1.3 中为了引入对 PyLibMC 的支持，`django.core.cache.backends.memcached.CacheClass` 后端被拆分为两个。历史上的 `CacheClass` 将被移除，改用 `django.core.cache.backends.memcached.MemcachedCache`。
- `django.contrib.localflavor.uk` 中以 UK 为前缀的对象将只能通过其 GB 前缀名称访问（GB 是英国正确的 ISO 3166 代码）。
- `IGNORABLE_404_STARTS` 和 `IGNORABLE_404_ENDS` 配置项在 1.4 发行版中已被 [`IGNORABLE_404_URLS`](../../ref/settings/index.md#std-setting-IGNORABLE_404_URLS) 取代。它们将被移除。
- 表单向导在 1.4 中已被重构为使用带可插拔后端的类视图。先前的实现将被移除。
- 调用 [`cache_page()`](../../topics/cache/index.md#django.views.decorators.cache.cache_page) 的旧式做法将被移除。
- 用于自动为 `'mail_admins'` 日志处理器添加 debug-false 过滤器的向后兼容层将被移除。如果需要，应在 [`LOGGING`](../../ref/settings/index.md#std-setting-LOGGING) 配置中显式包含该过滤器。
- 内置的截断函数 `django.utils.text.truncate_words()` 和 `django.utils.text.truncate_html_words()` 将被移除，改用 `django.utils.text.Truncator` 类。
- `django.contrib.gis.geoip.GeoIP` 类在 1.4 中已移至 `django.contrib.gis.geoip`——位于 `django.contrib.gis.utils` 中的快捷方式将被移除。
- `django.conf.urls.defaults` 将被移除。函数 `include()`、`patterns()` 和 `url()`，以及 [`handler404`](../../ref/urls/index.md#django.conf.urls.handler404) 和 [`handler500`](../../ref/urls/index.md#django.conf.urls.handler500) 现在都可以通过 `django.conf.urls` 使用。
- 函数 `setup_environ()` 和 `execute_manager()` 将从 [`django.core.management`](../../howto/custom-management-commands/index.md#module-django.core.management) 中移除。这也意味着旧式（1.4 之前）的 `manage.py` 文件将不再可用。
- 将 `is_safe` 和 `needs_autoescape` 标志作为模板过滤器函数属性的做法将不再受支持。
- 属性 `HttpRequest.raw_post_data` 在 1.4 中已被重命名为 `HttpRequest.body`。向后兼容将被移除——`HttpRequest.raw_post_data` 将不再可用。
- `ModelAdmin.response_add()` 中 `post_url_continue` 参数的值必须为 `None`（以重定向到新建对象的编辑页面）或预先格式化好的 url。诸如先前默认值 `'../%s/'` 之类的字符串格式将不再被接受。

## 1.5

关于这些变更的更多细节，请参阅 [Django 1.3 发行说明](https://docs.djangoproject.com/en/6.1/releases/1.3/#deprecated-features-1-3)。

- 在没有 [`SECRET_KEY`](../../ref/settings/index.md#std-setting-SECRET_KEY) 的情况下启动 Django 将抛出异常，而不再产生 `DeprecationWarning`。（这比通常的弃用流程有所加速；请参阅 [Django 1.4 发行说明](https://docs.djangoproject.com/en/6.1/releases/1.4/)。）
- `mod_python` 请求处理器将被移除。应改用 `mod_wsgi` 处理器。
- [测试客户端](../../topics/testing/tools/index.md#test-client)返回的 `django.test.client.Response` 对象上的 `template` 属性将被移除。应改用 [`templates`](../../topics/testing/tools/index.md#django.test.Response.templates) 属性。
- `django.test.simple.DjangoTestRunner` 将被移除。请改用原生支持 `unittest` 的类。`django.test.simple.DjangoTestRunner` 的功能（包括 fail-fast 和 Ctrl-C 终止测试）可以由 [`unittest.TextTestRunner`](https://docs.python.org/3/library/unittest.html#unittest.TextTestRunner) 提供。
- 未经文档化的函数 `django.contrib.formtools.utils.security_hash` 将被移除，请改用 `django.contrib.formtools.utils.form_hmac`
- 基于函数的通用视图模块将被移除，改用其基于类的等价物，概述见[此处](../../topics/class-based-views/index.md)。
- `django.core.servers.basehttp.AdminMediaHandler` 将被移除。请改用 `django.contrib.staticfiles.handlers.StaticFilesHandler`。
- 模板标签库 `adminmedia` 以及模板标签 `{%
  admin_media_prefix %}` 将被移除，改用通用的静态文件处理。（这比通常的弃用流程更快；请参阅 [Django 1.4 发行说明](https://docs.djangoproject.com/en/6.1/releases/1.4/)。）
- `url` 和 `ssi` 模板标签将被修改，使每个标签的第一个参数都是模板变量，而非隐含的字符串。在 1.4 中，该行为由 `future` 模板标签库中这两个标签的版本提供。
- `reset` 和 `sqlreset` 管理命令将被移除。
- 认证后端将需要支持把非活跃用户传递给所有涉及权限的方法。`supports_inactive_user` 属性将不再被检查，可以从自定义后端中移除。
- 当对没有 SRID 值的几何对象调用 [`transform()`](../../ref/contrib/gis/geos/index.md#django.contrib.gis.geos.GEOSGeometry.transform) 时，它将抛出 [`GEOSException`](../../ref/contrib/gis/geos/index.md#django.contrib.gis.geos.GEOSException)。
- `django.http.CompatCookie` 将被移除，改用 `django.http.SimpleCookie`。
- `django.core.context_processors.PermWrapper` 和 `django.core.context_processors.PermLookupDict` 将被移除，分别改用对应的 `django.contrib.auth.context_processors.PermWrapper` 和 `django.contrib.auth.context_processors.PermLookupDict`。
- 为确保在模板中有一种一致的方式来组合路径，[`MEDIA_URL`](../../ref/settings/index.md#std-setting-MEDIA_URL) 或 [`STATIC_URL`](../../ref/settings/index.md#std-setting-STATIC_URL) 配置项将被要求以尾斜杠结尾。
- `django.db.models.fields.URLField.verify_exists` 将被移除。由于难以解决的安全性和性能问题，该功能在 1.3.1 中已被弃用，并将遵循略微加速的弃用时间表。
- 位于所谓*项目路径*下的译文将在运行时执行的译文构建过程中被忽略。[`LOCALE_PATHS`](../../ref/settings/index.md#std-setting-LOCALE_PATHS) 配置项可用于同一任务，只需在其值中包含存放非应用特定译文的 `locale` 目录的文件系统路径即可。
- Markup 贡献应用将不再支持早于 2.1 的 Python-Markdown 库版本。由于这是一项与安全相关的弃用，采用了加速的时间表。
- `CACHE_BACKEND` 配置项将被移除。应在 [`CACHES`](../../ref/settings/index.md#std-setting-CACHES) 配置中指定缓存后端。

## 1.4

关于这些变更的更多细节，请参阅 [Django 1.2 发行说明](https://docs.djangoproject.com/en/6.1/releases/1.2/#deprecated-features-1-2)。

- `CsrfResponseMiddleware` 和 `CsrfMiddleware` 将被移除。请在表单内使用 `{% csrf_token %}` 模板标签以启用 CSRF 保护。`CsrfViewMiddleware` 保留，并且默认启用。
- 在 1.2 中已移至核心的 CSRF 功能的旧导入路径（`django.contrib.csrf.*`）将被移除。
- `django.contrib.gis.db.backend` 模块将被移除，改用具体的后端。
- `SMTPConnection` 将被移除，改用通用的电子邮件后端 API。
- 数据库后端上用于生成多对多 SQL 的函数将被移除。
- 使用 `DATABASE_*` 系列顶层配置项来定义数据库连接的能力将被移除。
- 使用简写形式指定数据库后端（即用 `sqlite3` 代替 `django.db.backends.sqlite3`）的能力将被移除。
- `get_db_prep_save`、`get_db_prep_value` 和 `get_db_prep_lookup` 方法将需要支持多数据库。
- `Message` 模型（位于 `django.contrib.auth` 中）、它在 `User` 模型中的关联管理器（`user.message_set`）以及相关联的方法（`user.message_set.create()` 和 `user.get_and_delete_messages()`）将被移除。应改用[消息框架](../../ref/contrib/messages/index.md)。认证上下文处理器返回的相关 `messages` 变量也将被移除。请注意，这意味着管理应用将依赖消息上下文处理器。
- 认证后端将需要支持用于权限检查的 `obj` 参数。`supports_object_permissions` 属性将不再被检查，可以从自定义后端中移除。
- 认证后端将需要支持把 `AnonymousUser` 类传递给所有涉及权限的方法。`supports_anonymous_user` 变量将不再被检查，可以从自定义后端中移除。
- 指定可调用模板加载器而非 `Loader` 类的能力将被移除，内置模板加载器中为向后兼容而包含的 `load_template_source` 函数也将被移除。
- `django.utils.translation.get_date_formats()` 和 `django.utils.translation.get_partial_date_formats()`。这些函数将被移除；请使用感知区域设置的 `django.utils.formats.get_format()` 来获取合适的格式。
- 在 `django.forms.fields` 中，常量 `DEFAULT_DATE_INPUT_FORMATS`、`DEFAULT_TIME_INPUT_FORMATS` 和 `DEFAULT_DATETIME_INPUT_FORMATS` 将被移除。请使用 `django.utils.formats.get_format()` 来获取合适的格式。
- 使用基于函数的测试运行器的能力将被移除，同时移除的还有 `django.test.simple.run_tests()` 测试运行器。
- `django.contrib.syndication` 中的 `views.feed()` 视图和 `feeds.Feed` 类将被移除。应改用基于类的视图 `views.Feed`。
- `django.core.context_processors.auth`。此发行版将移除旧的实现，改用 `django.contrib.auth.context_processors.auth` 中的新实现。
- `postgresql` 数据库后端将被移除，请改用 `postgresql_psycopg2` 后端。
- `no` 语言代码将被移除，并已由 `nb` 语言代码取代。
- 认证后端将需要定义布尔属性 `supports_inactive_user`，直到 1.5 版为止，届时将假定所有后端都会处理非活跃用户。
- `django.db.models.fields.XMLField` 将被移除。它作为 1.3 发行版的一部分被弃用。由于自移除 `oldforms` 以来，该字段除了充当简单的 `TextField` 之外没有再扮演任何角色，因此采用了加速的弃用时间表。所有对 `XMLField` 的使用都可以用 `TextField` 替代。
- `django.core.files.storage.Storage`（及其子类）的 `open()` 方法中未经文档化的 `mixin` 参数将被移除。

## 1.3

关于这些变更的更多细节，请参阅 [Django 1.1 发行说明](https://docs.djangoproject.com/en/6.1/releases/1.1/#deprecated-features-1-1)。

- `AdminSite.root()`。这种挂接管理 URL 的方法将被移除，改用包含 `admin.site.urls` 的方式。
- 认证后端需要定义布尔属性 `supports_object_permissions` 和 `supports_anonymous_user`，直到 1.4 版为止；届时将假定所有后端都会支持这些选项。
