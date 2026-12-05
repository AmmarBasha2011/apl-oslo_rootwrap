"""مولّد تلقائياً — مكتبة oslo_rootwrap لـ APL.

مكتبة oslo_rootwrap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslo_rootwrap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLO_ROOTWRAP_FUNCS = {
    "وسلو_روتوراب_جسونربك_جسون_كلينت": "oslo_rootwrap.jsonrpc.JsonClient",
    "وسلو_روتوراب_جسونربك_جسون_كونيكتيون": "oslo_rootwrap.jsonrpc.JsonConnection",
    "وسلو_روتوراب_جسونربك_جسون_كونيكتيون_أغلق": "oslo_rootwrap.jsonrpc.JsonConnection.close",
    "وسلو_روتوراب_جسونربك_جسون_كونيكتيون_دومبس": "oslo_rootwrap.jsonrpc.JsonConnection.dumps",
    "وسلو_روتوراب_جسونربك_جسون_كونيكتيون_ريكف": "oslo_rootwrap.jsonrpc.JsonConnection.recv",
    "وسلو_روتوراب_جسونربك_جسون_كونيكتيون_ريكف_بايتات": "oslo_rootwrap.jsonrpc.JsonConnection.recv_bytes",
    "وسلو_روتوراب_جسونربك_جسون_كونيكتيون_ريكفال": "oslo_rootwrap.jsonrpc.JsonConnection.recvall",
    "وسلو_روتوراب_جسونربك_جسون_كونيكتيون_سيند": "oslo_rootwrap.jsonrpc.JsonConnection.send",
    "وسلو_روتوراب_جسونربك_جسون_كونيكتيون_سيند_بايتات": "oslo_rootwrap.jsonrpc.JsonConnection.send_bytes",
    "وسلو_روتوراب_جسونربك_جسون_كونيكتيون_لودس": "oslo_rootwrap.jsonrpc.JsonConnection.loads",
    "وسلو_روتوراب_جسونربك_جسون_كونيكتيون_هالف_أغلق": "oslo_rootwrap.jsonrpc.JsonConnection.half_close",
    "وسلو_روتوراب_جسونربك_جسون_ليستينير": "oslo_rootwrap.jsonrpc.JsonListener",
    "وسلو_روتوراب_جسونربك_جسون_ليستينير_أغلق": "oslo_rootwrap.jsonrpc.JsonListener.close",
    "وسلو_روتوراب_جسونربك_جسون_ليستينير_اكسيبت": "oslo_rootwrap.jsonrpc.JsonListener.accept",
    "وسلو_روتوراب_جسونربك_جسون_ليستينير_جلب_اكسيبتيد": "oslo_rootwrap.jsonrpc.JsonListener.get_accepted",
    "وسلو_روتوراب_جسونربك_ربك_JSON_ينكودير": "oslo_rootwrap.jsonrpc.RpcJSONEncoder",
    "وسلو_روتوراب_جسونربك_ربك_JSON_ينكودير_افتراضي": "oslo_rootwrap.jsonrpc.RpcJSONEncoder.default",
    "وسلو_روتوراب_جسونربك_ربك_وبجيكت_هوك": "oslo_rootwrap.jsonrpc.rpc_object_hook",
    "وسلو_روتوراب_جسونربك_سيلينت_اكسيبتير": "oslo_rootwrap.jsonrpc.silent_accepter",
    "وسلو_روتوراب_دايمون_جلب_ماناجير_كلاس": "oslo_rootwrap.daemon.get_manager_class",
    "وسلو_روتوراب_دايمون_دايمون_إيقاف": "oslo_rootwrap.daemon.daemon_stop",
    "وسلو_روتوراب_دايمون_دايمون_بدء": "oslo_rootwrap.daemon.daemon_start",
    "وسلو_روتوراب_دايمون_روتوراب_كلاس": "oslo_rootwrap.daemon.RootwrapClass",
    "وسلو_روتوراب_دايمون_روتوراب_كلاس_بريبار_تيمير": "oslo_rootwrap.daemon.RootwrapClass.prepare_timer",
    "وسلو_روتوراب_دايمون_روتوراب_كلاس_ريسيت_تيمير": "oslo_rootwrap.daemon.RootwrapClass.reset_timer",
    "وسلو_روتوراب_دايمون_روتوراب_كلاس_شغّل_واحد_كوماند": "oslo_rootwrap.daemon.RootwrapClass.run_one_command",
    "وسلو_روتوراب_دايمون_روتوراب_كلاس_شوتدون": "oslo_rootwrap.daemon.RootwrapClass.shutdown",
    "وسلو_روتوراب_دايمون_روتوراب_كلاس_كانسيل_تيمير": "oslo_rootwrap.daemon.RootwrapClass.cancel_timer",
    "وسلو_روتوراب_دايمون_روتوراب_كلاس_هاندل_مهلة": "oslo_rootwrap.daemon.RootwrapClass.handle_timeout",
    "وسلو_روتوراب_غلاف_بدء_سوبروسيس": "oslo_rootwrap.wrapper.start_subprocess",
    "وسلو_روتوراب_غلاف_بويلد_صفّي": "oslo_rootwrap.wrapper.build_filter",
    "وسلو_روتوراب_غلاف_حمّل_فيلتيرس": "oslo_rootwrap.wrapper.load_filters",
    "وسلو_روتوراب_غلاف_روتوراب_إعداد": "oslo_rootwrap.wrapper.RootwrapConfig",
    "وسلو_روتوراب_غلاف_سيتوب_سيسلوج": "oslo_rootwrap.wrapper.setup_syslog",
    "وسلو_روتوراب_غلاف_صفّي_طابق_نوت_يكسيكوتابل": "oslo_rootwrap.wrapper.FilterMatchNotExecutable",
    "وسلو_روتوراب_غلاف_طابق_صفّي": "oslo_rootwrap.wrapper.match_filter",
    "وسلو_روتوراب_غلاف_نو_صفّي_ماتشيد": "oslo_rootwrap.wrapper.NoFilterMatched",
    "وسلو_روتوراب_فيلتيرس_اقرأ_ملف_صفّي": "oslo_rootwrap.filters.ReadFileFilter",
    "وسلو_روتوراب_فيلتيرس_اقرأ_ملف_صفّي_طابق": "oslo_rootwrap.filters.ReadFileFilter.match",
    "وسلو_روتوراب_فيلتيرس_تشينينج_ريج_يكسب_صفّي": "oslo_rootwrap.filters.ChainingRegExpFilter",
    "وسلو_روتوراب_فيلتيرس_تشينينج_ريج_يكسب_صفّي_طابق": "oslo_rootwrap.filters.ChainingRegExpFilter.match",
    "وسلو_روتوراب_فيلتيرس_تشينينج_ريج_يكسب_صفّي_يكسيك_ارجس": "oslo_rootwrap.filters.ChainingRegExpFilter.exec_args",
    "وسلو_روتوراب_فيلتيرس_تشينينج_صفّي": "oslo_rootwrap.filters.ChainingFilter",
    "وسلو_روتوراب_فيلتيرس_تشينينج_صفّي_يكسيك_ارجس": "oslo_rootwrap.filters.ChainingFilter.exec_args",
    "وسلو_روتوراب_فيلتيرس_ريج_يكسب_صفّي": "oslo_rootwrap.filters.RegExpFilter",
    "وسلو_روتوراب_فيلتيرس_ريج_يكسب_صفّي_طابق": "oslo_rootwrap.filters.RegExpFilter.match",
    "وسلو_روتوراب_فيلتيرس_ريلباث": "oslo_rootwrap.filters.realpath",
    "وسلو_روتوراب_فيلتيرس_كوماند_صفّي": "oslo_rootwrap.filters.CommandFilter",
    "وسلو_روتوراب_فيلتيرس_كوماند_صفّي_بريكسيك": "oslo_rootwrap.filters.CommandFilter.preexec",
    "وسلو_روتوراب_فيلتيرس_كوماند_صفّي_جلب_كوماند": "oslo_rootwrap.filters.CommandFilter.get_command",
    "وسلو_روتوراب_فيلتيرس_كوماند_صفّي_جلب_يكسيك": "oslo_rootwrap.filters.CommandFilter.get_exec",
    "وسلو_روتوراب_فيلتيرس_كوماند_صفّي_جلب_ينفيرونمينت": "oslo_rootwrap.filters.CommandFilter.get_environment",
    "وسلو_روتوراب_فيلتيرس_كوماند_صفّي_طابق": "oslo_rootwrap.filters.CommandFilter.match",
    "وسلو_روتوراب_فيلتيرس_كيل_صفّي": "oslo_rootwrap.filters.KillFilter",
    "وسلو_روتوراب_فيلتيرس_كيل_صفّي_طابق": "oslo_rootwrap.filters.KillFilter.match",
    "وسلو_روتوراب_فيلتيرس_مسار_صفّي": "oslo_rootwrap.filters.PathFilter",
    "وسلو_روتوراب_فيلتيرس_مسار_صفّي_جلب_كوماند": "oslo_rootwrap.filters.PathFilter.get_command",
    "وسلو_روتوراب_فيلتيرس_مسار_صفّي_طابق": "oslo_rootwrap.filters.PathFilter.match",
    "وسلو_روتوراب_فيلتيرس_يب_صفّي": "oslo_rootwrap.filters.IpFilter",
    "وسلو_روتوراب_فيلتيرس_يب_صفّي_طابق": "oslo_rootwrap.filters.IpFilter.match",
    "وسلو_روتوراب_فيلتيرس_يب_نيتنس_يكسيك_صفّي": "oslo_rootwrap.filters.IpNetnsExecFilter",
    "وسلو_روتوراب_فيلتيرس_يب_نيتنس_يكسيك_صفّي_طابق": "oslo_rootwrap.filters.IpNetnsExecFilter.match",
    "وسلو_روتوراب_فيلتيرس_يب_نيتنس_يكسيك_صفّي_يكسيك_ارجس": "oslo_rootwrap.filters.IpNetnsExecFilter.exec_args",
    "وسلو_روتوراب_فيلتيرس_ينف_صفّي": "oslo_rootwrap.filters.EnvFilter",
    "وسلو_روتوراب_فيلتيرس_ينف_صفّي_جلب_كوماند": "oslo_rootwrap.filters.EnvFilter.get_command",
    "وسلو_روتوراب_فيلتيرس_ينف_صفّي_جلب_ينفيرونمينت": "oslo_rootwrap.filters.EnvFilter.get_environment",
    "وسلو_روتوراب_فيلتيرس_ينف_صفّي_طابق": "oslo_rootwrap.filters.EnvFilter.match",
    "وسلو_روتوراب_فيلتيرس_ينف_صفّي_يكسيك_ارجس": "oslo_rootwrap.filters.EnvFilter.exec_args",
    "وسلو_روتوراب_كلينت_كلينت": "oslo_rootwrap.client.Client",
    "وسلو_روتوراب_كلينت_كلينت_يكسيكوت": "oslo_rootwrap.client.Client.execute",
    "وسلو_روتوراب_كمد_دايمون": "oslo_rootwrap.cmd.daemon",
    "وسلو_روتوراب_كمد_شغّل_واحد_كوماند": "oslo_rootwrap.cmd.run_one_command",
    "وسلو_روتوراب_كمد_مين": "oslo_rootwrap.cmd.main",
}

OSLO_ROOTWRAP_CONSTS = {
    "وسلو_روتوراب_كلينت_شوتدون_ريتريس": "oslo_rootwrap.client.SHUTDOWN_RETRIES",
    "وسلو_روتوراب_كمد_RC_بادكونفيج": "oslo_rootwrap.cmd.RC_BADCONFIG",
    "وسلو_روتوراب_كمد_RC_نوكوماند": "oslo_rootwrap.cmd.RC_NOCOMMAND",
    "وسلو_روتوراب_كمد_RC_نويكسيكفاوند": "oslo_rootwrap.cmd.RC_NOEXECFOUND",
    "وسلو_روتوراب_كمد_RC_وناوثوريزيد": "oslo_rootwrap.cmd.RC_UNAUTHORIZED",
    "وسلو_روتوراب_كمد_سيجنال_BASE": "oslo_rootwrap.cmd.SIGNAL_BASE",
}

IMPORT_MODULES = ['oslo_rootwrap', 'oslo_rootwrap.client', 'oslo_rootwrap.cmd', 'oslo_rootwrap.daemon', 'oslo_rootwrap.filters', 'oslo_rootwrap.jsonrpc', 'oslo_rootwrap.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:oslo_rootwrap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLO_ROOTWRAP_HELP = [
    "# oslo_rootwrap - مكتبة oslo_rootwrap للغة APL",
]

_OSLO_ROOTWRAP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslo_rootwrap_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLO_ROOTWRAP_CONSTS:
        return OSLO_ROOTWRAP_CONSTS[word]
    if word in OSLO_ROOTWRAP_FUNCS:
        return OSLO_ROOTWRAP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLO_ROOTWRAP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLO_ROOTWRAP_TOKEN.sub(_oslo_rootwrap_replace, text)
