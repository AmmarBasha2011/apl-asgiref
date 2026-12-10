"""مولّد تلقائياً — مكتبة asgiref لـ APL.

مكتبة asgiref للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asgiref، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASGIREF_FUNCS = {
    "اسجيريف_تزامن_اسينك_إلى_تزامن": "asgiref.sync.AsyncToSync",
    "اسجيريف_تزامن_اسينك_إلى_تزامن_2": "asgiref.sync.async_to_sync",
    "اسجيريف_تزامن_اسينك_إلى_تزامن_مين_وراب": "asgiref.sync.AsyncToSync.main_wrap",
    "اسجيريف_تزامن_اسينك_سينجل_ثريد_كونتيكست": "asgiref.sync.AsyncSingleThreadContext",
    "اسجيريف_تزامن_تزامن_إلى_اسينك": "asgiref.sync.SyncToAsync",
    "اسجيريف_تزامن_تزامن_إلى_اسينك_2": "asgiref.sync.sync_to_async",
    "اسجيريف_تزامن_تزامن_إلى_اسينك_ثريد_هاندلير": "asgiref.sync.SyncToAsync.thread_handler",
    "اسجيريف_تزامن_ثريد_سينسيتيف_كونتيكست": "asgiref.sync.ThreadSensitiveContext",
    "اسجيريف_تزامن_ماركوراوتينيفونكتيون": "asgiref.sync.markcoroutinefunction",
    "اسجيريف_تيبينج_ASGI_2_بروتوكول": "asgiref.typing.ASGI2Protocol",
    "اسجيريف_تيبينج_ASGI_فيرسيونس": "asgiref.typing.ASGIVersions",
    "اسجيريف_تيبينج_HTTP_ديسكونيكت_يفينت": "asgiref.typing.HTTPDisconnectEvent",
    "اسجيريف_تيبينج_HTTP_ريسبونس_باثسيند_يفينت": "asgiref.typing.HTTPResponsePathsendEvent",
    "اسجيريف_تيبينج_HTTP_ريسبونس_بدء_يفينت": "asgiref.typing.HTTPResponseStartEvent",
    "اسجيريف_تيبينج_HTTP_ريسبونس_بودي_يفينت": "asgiref.typing.HTTPResponseBodyEvent",
    "اسجيريف_تيبينج_HTTP_ريسبونس_تريليرس_يفينت": "asgiref.typing.HTTPResponseTrailersEvent",
    "اسجيريف_تيبينج_HTTP_ريسبونس_ديبوج_يفينت": "asgiref.typing.HTTPResponseDebugEvent",
    "اسجيريف_تيبينج_HTTP_ريكويست_يفينت": "asgiref.typing.HTTPRequestEvent",
    "اسجيريف_تيبينج_HTTP_سكوب": "asgiref.typing.HTTPScope",
    "اسجيريف_تيبينج_HTTP_سيرفير_بوش_يفينت": "asgiref.typing.HTTPServerPushEvent",
    "اسجيريف_تيبينج_ليفيسبان_ستارتوب_فيليد_يفينت": "asgiref.typing.LifespanStartupFailedEvent",
    "اسجيريف_تيبينج_ليفيسبان_ستارتوب_كومبليت_يفينت": "asgiref.typing.LifespanStartupCompleteEvent",
    "اسجيريف_تيبينج_ليفيسبان_ستارتوب_يفينت": "asgiref.typing.LifespanStartupEvent",
    "اسجيريف_تيبينج_ليفيسبان_سكوب": "asgiref.typing.LifespanScope",
    "اسجيريف_تيبينج_ليفيسبان_شوتدون_فيليد_يفينت": "asgiref.typing.LifespanShutdownFailedEvent",
    "اسجيريف_تيبينج_ليفيسبان_شوتدون_كومبليت_يفينت": "asgiref.typing.LifespanShutdownCompleteEvent",
    "اسجيريف_تيبينج_ليفيسبان_شوتدون_يفينت": "asgiref.typing.LifespanShutdownEvent",
    "اسجيريف_تيبينج_ويب_سوكيت_أغلق_يفينت": "asgiref.typing.WebSocketCloseEvent",
    "اسجيريف_تيبينج_ويب_سوكيت_اكسيبت_يفينت": "asgiref.typing.WebSocketAcceptEvent",
    "اسجيريف_تيبينج_ويب_سوكيت_ديسكونيكت_يفينت": "asgiref.typing.WebSocketDisconnectEvent",
    "اسجيريف_تيبينج_ويب_سوكيت_ريسبونس_بدء_يفينت": "asgiref.typing.WebSocketResponseStartEvent",
    "اسجيريف_تيبينج_ويب_سوكيت_ريسبونس_بودي_يفينت": "asgiref.typing.WebSocketResponseBodyEvent",
    "اسجيريف_تيبينج_ويب_سوكيت_ريسيف_يفينت": "asgiref.typing.WebSocketReceiveEvent",
    "اسجيريف_تيبينج_ويب_سوكيت_سكوب": "asgiref.typing.WebSocketScope",
    "اسجيريف_تيبينج_ويب_سوكيت_سيند_يفينت": "asgiref.typing.WebSocketSendEvent",
    "اسجيريف_تيبينج_ويب_سوكيت_كونيكت_يفينت": "asgiref.typing.WebSocketConnectEvent",
    "اسجيريف_سيرفير_ستاتيليس_سيرفير": "asgiref.server.StatelessServer",
    "اسجيريف_سيرفير_ستاتيليس_سيرفير_ابليكاتيون_استثناء": "asgiref.server.StatelessServer.application_exception",
    "اسجيريف_سيرفير_ستاتيليس_سيرفير_ابليكاتيون_تشيكير": "asgiref.server.StatelessServer.application_checker",
    "اسجيريف_سيرفير_ستاتيليس_سيرفير_ابليكاتيون_سيند": "asgiref.server.StatelessServer.application_send",
    "اسجيريف_سيرفير_ستاتيليس_سيرفير_احذف_ابليكاتيون_ينستانك": "asgiref.server.StatelessServer.delete_application_instance",
    "اسجيريف_سيرفير_ستاتيليس_سيرفير_احذف_ولديست_ابليكاتيون_ينستانك": "asgiref.server.StatelessServer.delete_oldest_application_instance",
    "اسجيريف_سيرفير_ستاتيليس_سيرفير_ارون": "asgiref.server.StatelessServer.arun",
    "اسجيريف_سيرفير_ستاتيليس_سيرفير_جلب_ور_إنشاء_ابليكاتيون_ينستانك": "asgiref.server.StatelessServer.get_or_create_application_instance",
    "اسجيريف_سيرفير_ستاتيليس_سيرفير_شغّل": "asgiref.server.StatelessServer.run",
    "اسجيريف_سيرفير_ستاتيليس_سيرفير_هاندل": "asgiref.server.StatelessServer.handle",
    "اسجيريف_كورينت_ثريد_يكسيكوتور_كورينت_ثريد_يكسيكوتور": "asgiref.current_thread_executor.CurrentThreadExecutor",
    "اسجيريف_كورينت_ثريد_يكسيكوتور_كورينت_ثريد_يكسيكوتور_سوبميت": "asgiref.current_thread_executor.CurrentThreadExecutor.submit",
    "اسجيريف_كورينت_ثريد_يكسيكوتور_كورينت_ثريد_يكسيكوتور_شغّل_ونتيل_فوتور": "asgiref.current_thread_executor.CurrentThreadExecutor.run_until_future",
    "اسجيريف_كومباتيبيليتي_جوارانتي_سينجل_كالابل": "asgiref.compatibility.guarantee_single_callable",
    "اسجيريف_كومباتيبيليتي_داوبل_إلى_سينجل_كالابل": "asgiref.compatibility.double_to_single_callable",
    "اسجيريف_كومباتيبيليتي_هل_داوبل_كالابل": "asgiref.compatibility.is_double_callable",
    "اسجيريف_لوكال_لوكال": "asgiref.local.Local",
    "اسجيريف_مهلة_مهلة": "asgiref.timeout.timeout",
    "اسجيريف_وسجي_وسجي_إلى_اسجي": "asgiref.wsgi.WsgiToAsgi",
    "اسجيريف_وسجي_وسجي_إلى_اسجي_ينستانك": "asgiref.wsgi.WsgiToAsgiInstance",
    "اسجيريف_وسجي_وسجي_إلى_اسجي_ينستانك_بدء_ريسبونس": "asgiref.wsgi.WsgiToAsgiInstance.start_response",
    "اسجيريف_وسجي_وسجي_إلى_اسجي_ينستانك_بويلد_ينفيرون": "asgiref.wsgi.WsgiToAsgiInstance.build_environ",
    "اسجيريف_وسجي_وسجي_إلى_اسجي_ينستانك_شغّل_وسجي_اب": "asgiref.wsgi.WsgiToAsgiInstance.run_wsgi_app",
}

ASGIREF_CONSTS = {
    "اسجيريف_تزامن_TYPE_تشيكينج": "asgiref.sync.TYPE_CHECKING",
}

IMPORT_MODULES = ['asgiref', 'asgiref.compatibility', 'asgiref.current_thread_executor', 'asgiref.local', 'asgiref.server', 'asgiref.sync', 'asgiref.timeout', 'asgiref.typing', 'asgiref.wsgi']
IMPORT_CHECK = r"(?<![\w.])(?:asgiref)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASGIREF_HELP = [
    "# asgiref - مكتبة asgiref للغة APL",
]

_ASGIREF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asgiref_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASGIREF_CONSTS:
        return ASGIREF_CONSTS[word]
    if word in ASGIREF_FUNCS:
        return ASGIREF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASGIREF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASGIREF_TOKEN.sub(_asgiref_replace, text)
