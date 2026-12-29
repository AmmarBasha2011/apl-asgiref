Last updated: 2026-12-10

# مكتبة asgiref للغة APL

مكتبة asgiref للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `asgiref`.

## التثبيت

```
عمار مكتبة تحميل asgiref
```

أو من داخل مشروعك:

```apl
استورد asgiref
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `asgiref`، فلازم تكون متسطبة:

```
pip install asgiref
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 59، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسجيريف_تزامن_اسينك_إلى_تزامن` | `asgiref.sync.AsyncToSync` | دالة |
| `اسجيريف_تزامن_اسينك_إلى_تزامن_2` | `asgiref.sync.async_to_sync` | دالة |
| `اسجيريف_تزامن_اسينك_إلى_تزامن_مين_وراب` | `asgiref.sync.AsyncToSync.main_wrap` | دالة |
| `اسجيريف_تزامن_اسينك_سينجل_ثريد_كونتيكست` | `asgiref.sync.AsyncSingleThreadContext` | دالة |
| `اسجيريف_تزامن_تزامن_إلى_اسينك` | `asgiref.sync.SyncToAsync` | دالة |
| `اسجيريف_تزامن_تزامن_إلى_اسينك_2` | `asgiref.sync.sync_to_async` | دالة |
| `اسجيريف_تزامن_تزامن_إلى_اسينك_ثريد_هاندلير` | `asgiref.sync.SyncToAsync.thread_handler` | دالة |
| `اسجيريف_تزامن_ثريد_سينسيتيف_كونتيكست` | `asgiref.sync.ThreadSensitiveContext` | دالة |
| `اسجيريف_تزامن_ماركوراوتينيفونكتيون` | `asgiref.sync.markcoroutinefunction` | دالة |
| `اسجيريف_تيبينج_ASGI_2_بروتوكول` | `asgiref.typing.ASGI2Protocol` | دالة |
| `اسجيريف_تيبينج_ASGI_فيرسيونس` | `asgiref.typing.ASGIVersions` | دالة |
| `اسجيريف_تيبينج_HTTP_ديسكونيكت_يفينت` | `asgiref.typing.HTTPDisconnectEvent` | دالة |
| `اسجيريف_تيبينج_HTTP_ريسبونس_باثسيند_يفينت` | `asgiref.typing.HTTPResponsePathsendEvent` | دالة |
| `اسجيريف_تيبينج_HTTP_ريسبونس_بدء_يفينت` | `asgiref.typing.HTTPResponseStartEvent` | دالة |
| `اسجيريف_تيبينج_HTTP_ريسبونس_بودي_يفينت` | `asgiref.typing.HTTPResponseBodyEvent` | دالة |
| `اسجيريف_تيبينج_HTTP_ريسبونس_تريليرس_يفينت` | `asgiref.typing.HTTPResponseTrailersEvent` | دالة |
| `اسجيريف_تيبينج_HTTP_ريسبونس_ديبوج_يفينت` | `asgiref.typing.HTTPResponseDebugEvent` | دالة |
| `اسجيريف_تيبينج_HTTP_ريكويست_يفينت` | `asgiref.typing.HTTPRequestEvent` | دالة |
| `اسجيريف_تيبينج_HTTP_سكوب` | `asgiref.typing.HTTPScope` | دالة |
| `اسجيريف_تيبينج_HTTP_سيرفير_بوش_يفينت` | `asgiref.typing.HTTPServerPushEvent` | دالة |
| `اسجيريف_تيبينج_ليفيسبان_ستارتوب_فيليد_يفينت` | `asgiref.typing.LifespanStartupFailedEvent` | دالة |
| `اسجيريف_تيبينج_ليفيسبان_ستارتوب_كومبليت_يفينت` | `asgiref.typing.LifespanStartupCompleteEvent` | دالة |
| `اسجيريف_تيبينج_ليفيسبان_ستارتوب_يفينت` | `asgiref.typing.LifespanStartupEvent` | دالة |
| `اسجيريف_تيبينج_ليفيسبان_سكوب` | `asgiref.typing.LifespanScope` | دالة |
| `اسجيريف_تيبينج_ليفيسبان_شوتدون_فيليد_يفينت` | `asgiref.typing.LifespanShutdownFailedEvent` | دالة |
| `اسجيريف_تيبينج_ليفيسبان_شوتدون_كومبليت_يفينت` | `asgiref.typing.LifespanShutdownCompleteEvent` | دالة |
| `اسجيريف_تيبينج_ليفيسبان_شوتدون_يفينت` | `asgiref.typing.LifespanShutdownEvent` | دالة |
| `اسجيريف_تيبينج_ويب_سوكيت_أغلق_يفينت` | `asgiref.typing.WebSocketCloseEvent` | دالة |
| `اسجيريف_تيبينج_ويب_سوكيت_اكسيبت_يفينت` | `asgiref.typing.WebSocketAcceptEvent` | دالة |
| `اسجيريف_تيبينج_ويب_سوكيت_ديسكونيكت_يفينت` | `asgiref.typing.WebSocketDisconnectEvent` | دالة |
| `اسجيريف_تيبينج_ويب_سوكيت_ريسبونس_بدء_يفينت` | `asgiref.typing.WebSocketResponseStartEvent` | دالة |
| `اسجيريف_تيبينج_ويب_سوكيت_ريسبونس_بودي_يفينت` | `asgiref.typing.WebSocketResponseBodyEvent` | دالة |
| `اسجيريف_تيبينج_ويب_سوكيت_ريسيف_يفينت` | `asgiref.typing.WebSocketReceiveEvent` | دالة |
| `اسجيريف_تيبينج_ويب_سوكيت_سكوب` | `asgiref.typing.WebSocketScope` | دالة |
| `اسجيريف_تيبينج_ويب_سوكيت_سيند_يفينت` | `asgiref.typing.WebSocketSendEvent` | دالة |
| `اسجيريف_تيبينج_ويب_سوكيت_كونيكت_يفينت` | `asgiref.typing.WebSocketConnectEvent` | دالة |
| `اسجيريف_سيرفير_ستاتيليس_سيرفير` | `asgiref.server.StatelessServer` | دالة |
| `اسجيريف_سيرفير_ستاتيليس_سيرفير_ابليكاتيون_استثناء` | `asgiref.server.StatelessServer.application_exception` | دالة |
| `اسجيريف_سيرفير_ستاتيليس_سيرفير_ابليكاتيون_تشيكير` | `asgiref.server.StatelessServer.application_checker` | دالة |
| `اسجيريف_سيرفير_ستاتيليس_سيرفير_ابليكاتيون_سيند` | `asgiref.server.StatelessServer.application_send` | دالة |
| `اسجيريف_سيرفير_ستاتيليس_سيرفير_احذف_ابليكاتيون_ينستانك` | `asgiref.server.StatelessServer.delete_application_instance` | دالة |
| `اسجيريف_سيرفير_ستاتيليس_سيرفير_احذف_ولديست_ابليكاتيون_ينستانك` | `asgiref.server.StatelessServer.delete_oldest_application_instance` | دالة |
| `اسجيريف_سيرفير_ستاتيليس_سيرفير_ارون` | `asgiref.server.StatelessServer.arun` | دالة |
| `اسجيريف_سيرفير_ستاتيليس_سيرفير_جلب_ور_إنشاء_ابليكاتيون_ينستانك` | `asgiref.server.StatelessServer.get_or_create_application_instance` | دالة |
| `اسجيريف_سيرفير_ستاتيليس_سيرفير_شغّل` | `asgiref.server.StatelessServer.run` | دالة |
| `اسجيريف_سيرفير_ستاتيليس_سيرفير_هاندل` | `asgiref.server.StatelessServer.handle` | دالة |
| `اسجيريف_كورينت_ثريد_يكسيكوتور_كورينت_ثريد_يكسيكوتور` | `asgiref.current_thread_executor.CurrentThreadExecutor` | دالة |
| `اسجيريف_كورينت_ثريد_يكسيكوتور_كورينت_ثريد_يكسيكوتور_سوبميت` | `asgiref.current_thread_executor.CurrentThreadExecutor.submit` | دالة |
| `اسجيريف_كورينت_ثريد_يكسيكوتور_كورينت_ثريد_يكسيكوتور_شغّل_ونتيل_فوتور` | `asgiref.current_thread_executor.CurrentThreadExecutor.run_until_future` | دالة |
| `اسجيريف_كومباتيبيليتي_جوارانتي_سينجل_كالابل` | `asgiref.compatibility.guarantee_single_callable` | دالة |
| `اسجيريف_كومباتيبيليتي_داوبل_إلى_سينجل_كالابل` | `asgiref.compatibility.double_to_single_callable` | دالة |
| `اسجيريف_كومباتيبيليتي_هل_داوبل_كالابل` | `asgiref.compatibility.is_double_callable` | دالة |
| `اسجيريف_لوكال_لوكال` | `asgiref.local.Local` | دالة |
| `اسجيريف_مهلة_مهلة` | `asgiref.timeout.timeout` | دالة |
| `اسجيريف_وسجي_وسجي_إلى_اسجي` | `asgiref.wsgi.WsgiToAsgi` | دالة |
| `اسجيريف_وسجي_وسجي_إلى_اسجي_ينستانك` | `asgiref.wsgi.WsgiToAsgiInstance` | دالة |
| `اسجيريف_وسجي_وسجي_إلى_اسجي_ينستانك_بدء_ريسبونس` | `asgiref.wsgi.WsgiToAsgiInstance.start_response` | دالة |
| `اسجيريف_وسجي_وسجي_إلى_اسجي_ينستانك_بويلد_ينفيرون` | `asgiref.wsgi.WsgiToAsgiInstance.build_environ` | دالة |
| `اسجيريف_وسجي_وسجي_إلى_اسجي_ينستانك_شغّل_وسجي_اب` | `asgiref.wsgi.WsgiToAsgiInstance.run_wsgi_app` | دالة |
| `اسجيريف_تزامن_TYPE_تشيكينج` | `asgiref.sync.TYPE_CHECKING` | ثابت |
