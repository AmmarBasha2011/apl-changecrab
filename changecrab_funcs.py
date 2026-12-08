"""مولّد تلقائياً — مكتبة changecrab لـ APL.

مكتبة changecrab للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية changecrab، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHANGECRAB_FUNCS = {
    "تشانجيكراب_كلينت_تشانج_كراب": "changecrab.client.ChangeCrab",
    "تشانجيكراب_كلينت_تشانج_كراب_إنشاء_بوست": "changecrab.client.ChangeCrab.create_post",
    "تشانجيكراب_كلينت_تشانج_كراب_إنشاء_تشانجيلوج": "changecrab.client.ChangeCrab.create_changelog",
    "تشانجيكراب_كلينت_تشانج_كراب_احذف_بوست": "changecrab.client.ChangeCrab.delete_post",
    "تشانجيكراب_كلينت_تشانج_كراب_احذف_تشانجيلوج": "changecrab.client.ChangeCrab.delete_changelog",
    "تشانجيكراب_كلينت_تشانج_كراب_جلب_تشانجيلوج": "changecrab.client.ChangeCrab.get_changelog",
    "تشانجيكراب_كلينت_تشانج_كراب_حدّث_بوست": "changecrab.client.ChangeCrab.update_post",
    "تشانجيكراب_كلينت_تشانج_كراب_حدّث_تشانجيلوج": "changecrab.client.ChangeCrab.update_changelog",
    "تشانجيكراب_كلينت_تشانج_كراب_قائمة_بوستس": "changecrab.client.ChangeCrab.list_posts",
    "تشانجيكراب_كلينت_تشانج_كراب_قائمة_تشانجيلوجس": "changecrab.client.ChangeCrab.list_changelogs",
    "تشانجيكراب_كلينت_تشانج_كراب_قائمة_كاتيجوريس": "changecrab.client.ChangeCrab.list_categories",
    "تشانجيكراب_موديلس_بوست": "changecrab.models.Post",
    "تشانجيكراب_موديلس_بوست_إلى_قاموس": "changecrab.models.Post.to_dict",
    "تشانجيكراب_موديلس_بوست_فروم_ابي": "changecrab.models.Post.from_api",
    "تشانجيكراب_موديلس_بوست_كاتيجوري": "changecrab.models.PostCategory",
    "تشانجيكراب_موديلس_بوست_كاتيجوري_فروم_ابي": "changecrab.models.PostCategory.from_api",
    "تشانجيكراب_موديلس_تشانجيلوج": "changecrab.models.Changelog",
    "تشانجيكراب_موديلس_تشانجيلوج_إلى_قاموس": "changecrab.models.Changelog.to_dict",
    "تشانجيكراب_موديلس_تشانجيلوج_فروم_ابي": "changecrab.models.Changelog.from_api",
    "تشانجيكراب_موديلس_كاتيجوري": "changecrab.models.Category",
    "تشانجيكراب_موديلس_كاتيجوري_إلى_قاموس": "changecrab.models.Category.to_dict",
    "تشانجيكراب_موديلس_كاتيجوري_فروم_ابي": "changecrab.models.Category.from_api",
    "تشانجيكراب_يكسيبتيونس_اوثينتيكاتيون_خطأ": "changecrab.exceptions.AuthenticationError",
    "تشانجيكراب_يكسيبتيونس_تشانج_كراب_خطأ": "changecrab.exceptions.ChangeCrabError",
    "تشانجيكراب_يكسيبتيونس_سيرفير_خطأ": "changecrab.exceptions.ServerError",
    "تشانجيكراب_يكسيبتيونس_فاليداتيون_خطأ": "changecrab.exceptions.ValidationError",
    "تشانجيكراب_يكسيبتيونس_معدل_حد_خطأ": "changecrab.exceptions.RateLimitError",
    "تشانجيكراب_يكسيبتيونس_نوت_فاوند_خطأ": "changecrab.exceptions.NotFoundError",
}

CHANGECRAB_CONSTS = {
    "تشانجيكراب_كلينت_تشانج_كراب_افتراضي_BASE_URL": "changecrab.client.ChangeCrab.DEFAULT_BASE_URL",
    "تشانجيكراب_كلينت_تشانج_كراب_افتراضي_MAX_ريتريس": "changecrab.client.ChangeCrab.DEFAULT_MAX_RETRIES",
    "تشانجيكراب_كلينت_تشانج_كراب_افتراضي_RETRY_DELAY": "changecrab.client.ChangeCrab.DEFAULT_RETRY_DELAY",
    "تشانجيكراب_كلينت_تشانج_كراب_افتراضي_مهلة": "changecrab.client.ChangeCrab.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['changecrab', 'changecrab.client', 'changecrab.exceptions', 'changecrab.models']
IMPORT_CHECK = r"(?<![\w.])(?:changecrab)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHANGECRAB_HELP = [
    "# changecrab - مكتبة changecrab للغة APL",
]

_CHANGECRAB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _changecrab_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHANGECRAB_CONSTS:
        return CHANGECRAB_CONSTS[word]
    if word in CHANGECRAB_FUNCS:
        return CHANGECRAB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHANGECRAB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHANGECRAB_TOKEN.sub(_changecrab_replace, text)
