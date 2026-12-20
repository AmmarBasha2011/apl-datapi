"""مولّد تلقائياً — مكتبة datapi لـ APL.

مكتبة datapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATAPI_FUNCS = {
    "داتا_بي_آي_إعداد_اقرأ_إعداد": "datapi.config.read_config",
    "داتا_بي_آي_إعداد_جلب_إعداد": "datapi.config.get_config",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت": "datapi.api_client.ApiClient",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_ابلي_كونسترينتس": "datapi.api_client.ApiClient.apply_constraints",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_اكسيبت_ليسينك": "datapi.api_client.ApiClient.accept_licence",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_تشيك_اوثينتيكاتيون": "datapi.api_client.ApiClient.check_authentication",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_اكسيبتيد_ليسينسيس": "datapi.api_client.ApiClient.get_accepted_licences",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_بروسيس": "datapi.api_client.ApiClient.get_process",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_بروسيسيس": "datapi.api_client.ApiClient.get_processes",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_جوبس": "datapi.api_client.ApiClient.get_jobs",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_ريسولتس": "datapi.api_client.ApiClient.get_results",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_ريموت": "datapi.api_client.ApiClient.get_remote",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_كوليكتيون": "datapi.api_client.ApiClient.get_collection",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_كوليكتيونس": "datapi.api_client.ApiClient.get_collections",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_ليسينسيس": "datapi.api_client.ApiClient.get_licences",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_دونلود_ريسولتس": "datapi.api_client.ApiClient.download_results",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_ريتريف": "datapi.api_client.ApiClient.retrieve",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_ستار_كوليكتيون": "datapi.api_client.ApiClient.star_collection",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_سوبميت": "datapi.api_client.ApiClient.submit",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_سوبميت_اند_انتظار_عند_ريسولتس": "datapi.api_client.ApiClient.submit_and_wait_on_results",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_ونستار_كوليكتيون": "datapi.api_client.ApiClient.unstar_collection",
    "داتا_بي_آي_ابي_كلينت_ابي_كلينت_يستيمات_كوستس": "datapi.api_client.ApiClient.estimate_costs",
    "داتا_بي_آي_بروسيسينج_ابي_ريسبونس": "datapi.processing.ApiResponse",
    "داتا_بي_آي_بروسيسينج_ابي_ريسبونس_باجيناتيد": "datapi.processing.ApiResponsePaginated",
    "داتا_بي_آي_بروسيسينج_ابي_ريسبونس_خطأ": "datapi.processing.ApiResponse.error",
    "داتا_بي_آي_بروسيسينج_ابي_ريسبونس_ديبوج": "datapi.processing.ApiResponse.debug",
    "داتا_بي_آي_بروسيسينج_ابي_ريسبونس_سجل": "datapi.processing.ApiResponse.log",
    "داتا_بي_آي_بروسيسينج_ابي_ريسبونس_سجل_ميساجيس": "datapi.processing.ApiResponse.log_messages",
    "داتا_بي_آي_بروسيسينج_ابي_ريسبونس_فروم_ريكويست": "datapi.processing.ApiResponse.from_request",
    "داتا_بي_آي_بروسيسينج_ابي_ريسبونس_معلومات": "datapi.processing.ApiResponse.info",
    "داتا_بي_آي_بروسيسينج_ابي_ريسبونس_وارنينج": "datapi.processing.ApiResponse.warning",
    "داتا_بي_آي_بروسيسينج_بروسيس": "datapi.processing.Process",
    "داتا_بي_آي_بروسيسينج_بروسيس_ابلي_كونسترينتس": "datapi.processing.Process.apply_constraints",
    "داتا_بي_آي_بروسيسينج_بروسيس_سوبميت": "datapi.processing.Process.submit",
    "داتا_بي_آي_بروسيسينج_بروسيس_يستيمات_كوستس": "datapi.processing.Process.estimate_costs",
    "داتا_بي_آي_بروسيسينج_بروسيسيس": "datapi.processing.Processes",
    "داتا_بي_آي_بروسيسينج_بروسيسينج": "datapi.processing.Processing",
    "داتا_بي_آي_بروسيسينج_بروسيسينج_جلب_بروسيس": "datapi.processing.Processing.get_process",
    "داتا_بي_آي_بروسيسينج_بروسيسينج_جلب_بروسيسيس": "datapi.processing.Processing.get_processes",
    "داتا_بي_آي_بروسيسينج_بروسيسينج_جلب_جوب": "datapi.processing.Processing.get_job",
    "داتا_بي_آي_بروسيسينج_بروسيسينج_جلب_جوبس": "datapi.processing.Processing.get_jobs",
    "داتا_بي_آي_بروسيسينج_بروسيسينج_سوبميت": "datapi.processing.Processing.submit",
    "داتا_بي_آي_بروسيسينج_بروسيسينج_فيليد_خطأ": "datapi.processing.ProcessingFailedError",
    "داتا_بي_آي_بروسيسينج_جلب_ليفيل_اند_ميساج": "datapi.processing.get_level_and_message",
    "داتا_بي_آي_بروسيسينج_جوب": "datapi.processing.Job",
    "داتا_بي_آي_بروسيسينج_جوب_جلب_ريموت": "datapi.processing.Job.get_remote",
    "داتا_بي_آي_بروسيسينج_جوب_ماك_ريموت": "datapi.processing.Job.make_remote",
    "داتا_بي_آي_بروسيسينج_جوبس": "datapi.processing.Jobs",
    "داتا_بي_آي_بروسيسينج_خطأ_جسون_إلى_ميساج": "datapi.processing.error_json_to_message",
    "داتا_بي_آي_بروسيسينج_دونلود_خطأ": "datapi.processing.DownloadError",
    "داتا_بي_آي_بروسيسينج_ريسولتس": "datapi.processing.Results",
    "داتا_بي_آي_بروسيسينج_ريسولتس_دونلود": "datapi.processing.Results.download",
    "داتا_بي_آي_بروسيسينج_ريكويست_كوارجس": "datapi.processing.RequestKwargs",
    "داتا_بي_آي_بروسيسينج_ريموت": "datapi.processing.Remote",
    "داتا_بي_آي_بروسيسينج_ريموت_احذف": "datapi.processing.Remote.delete",
    "داتا_بي_آي_بروسيسينج_ريموت_جلب_ريسولتس": "datapi.processing.Remote.get_results",
    "داتا_بي_آي_بروسيسينج_ريموت_حدّث": "datapi.processing.Remote.update",
    "داتا_بي_آي_بروسيسينج_ريموت_خطأ": "datapi.processing.Remote.error",
    "داتا_بي_آي_بروسيسينج_ريموت_دونلود": "datapi.processing.Remote.download",
    "داتا_بي_آي_بروسيسينج_ريموت_ديبوج": "datapi.processing.Remote.debug",
    "داتا_بي_آي_بروسيسينج_ريموت_ريبلي": "datapi.processing.Remote.reply",
    "داتا_بي_آي_بروسيسينج_ريموت_سجل": "datapi.processing.Remote.log",
    "داتا_بي_آي_بروسيسينج_ريموت_ماك_ريسولتس": "datapi.processing.Remote.make_results",
    "داتا_بي_آي_بروسيسينج_ريموت_معلومات": "datapi.processing.Remote.info",
    "داتا_بي_آي_بروسيسينج_ريموت_وارنينج": "datapi.processing.Remote.warning",
    "داتا_بي_آي_بروسيسينج_سجل": "datapi.processing.log",
    "داتا_بي_آي_بروسيسينج_كادس_ريس_فور_ستاتوس": "datapi.processing.cads_raise_for_status",
    "داتا_بي_آي_بروسيسينج_لينك_خطأ": "datapi.processing.LinkError",
    "داتا_بي_آي_بروفيل_بروفيل": "datapi.profile.Profile",
    "داتا_بي_آي_بروفيل_بروفيل_اكسيبت_ليسينك": "datapi.profile.Profile.accept_licence",
    "داتا_بي_آي_بروفيل_بروفيل_اكسيبتيد_ليسينسيس": "datapi.profile.Profile.accepted_licences",
    "داتا_بي_آي_بروفيل_بروفيل_تشيك_اوثينتيكاتيون": "datapi.profile.Profile.check_authentication",
    "داتا_بي_آي_بروفيل_بروفيل_ستار_كوليكتيون": "datapi.profile.Profile.star_collection",
    "داتا_بي_آي_بروفيل_بروفيل_ونستار_كوليكتيون": "datapi.profile.Profile.unstar_collection",
    "داتا_بي_آي_كاتالوجوي_كاتالوجوي": "datapi.catalogue.Catalogue",
    "داتا_بي_آي_كاتالوجوي_كاتالوجوي_جلب_كوليكتيون": "datapi.catalogue.Catalogue.get_collection",
    "داتا_بي_آي_كاتالوجوي_كاتالوجوي_جلب_كوليكتيونس": "datapi.catalogue.Catalogue.get_collections",
    "داتا_بي_آي_كاتالوجوي_كاتالوجوي_جلب_ليسينسيس": "datapi.catalogue.Catalogue.get_licenses",
    "داتا_بي_آي_كاتالوجوي_كوليكتيون": "datapi.catalogue.Collection",
    "داتا_بي_آي_كاتالوجوي_كوليكتيون_ابلي_كونسترينتس": "datapi.catalogue.Collection.apply_constraints",
    "داتا_بي_آي_كاتالوجوي_كوليكتيون_سوبميت": "datapi.catalogue.Collection.submit",
    "داتا_بي_آي_كاتالوجوي_كوليكتيون_يستيمات_كوستس": "datapi.catalogue.Collection.estimate_costs",
    "داتا_بي_آي_كاتالوجوي_كوليكتيونس": "datapi.catalogue.Collections",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_تسجيل_كونتيكست": "datapi.legacy_api_client.LoggingContext",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت": "datapi.legacy_api_client.LegacyApiClient",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_خطأ": "datapi.legacy_api_client.LegacyApiClient.error",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_دونلود": "datapi.legacy_api_client.LegacyApiClient.download",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_ديبوج": "datapi.legacy_api_client.LegacyApiClient.debug",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_روبوست": "datapi.legacy_api_client.LegacyApiClient.robust",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_ريتريف": "datapi.legacy_api_client.LegacyApiClient.retrieve",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_ريس_تولبوكس_خطأ": "datapi.legacy_api_client.LegacyApiClient.raise_toolbox_error",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_ريموت": "datapi.legacy_api_client.LegacyApiClient.remote",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_ستاتوس": "datapi.legacy_api_client.LegacyApiClient.status",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_سجل": "datapi.legacy_api_client.LegacyApiClient.log",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_سيرفيك": "datapi.legacy_api_client.LegacyApiClient.service",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_معلومات": "datapi.legacy_api_client.LegacyApiClient.info",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_وارنينج": "datapi.legacy_api_client.LegacyApiClient.warning",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_وركفلو": "datapi.legacy_api_client.LegacyApiClient.workflow",
    "داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_يسوي_ديبريكاتيد_كوارجس_وارنينج": "datapi.legacy_api_client.LegacyApiClient.issue_deprecated_kwargs_warning",
    "داتا_بي_آي_وتيلس_نص_إلى_تاريخ_ووقت": "datapi.utils.string_to_datetime",
}

DATAPI_CONSTS = {
    "داتا_بي_آي_إعداد_إعداد_بريفيكس": "datapi.config.CONFIG_PREFIX",
    "داتا_بي_آي_إعداد_سوبورتيد_API_فيرسيون": "datapi.config.SUPPORTED_API_VERSION",
}

IMPORT_MODULES = ['datapi', 'datapi.api_client', 'datapi.catalogue', 'datapi.config', 'datapi.legacy_api_client', 'datapi.processing', 'datapi.profile', 'datapi.utils']
IMPORT_CHECK = r"(?<![\w.])(?:datapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATAPI_HELP = [
    "# datapi - مكتبة datapi للغة APL",
]

_DATAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATAPI_CONSTS:
        return DATAPI_CONSTS[word]
    if word in DATAPI_FUNCS:
        return DATAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATAPI_TOKEN.sub(_datapi_replace, text)
