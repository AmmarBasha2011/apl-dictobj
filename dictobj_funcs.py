"""مولّد تلقائياً — مكتبة dictobj لـ APL.

مكتبة dictobj للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dictobj، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DICTOBJ_FUNCS = {
    "ديكتوبج_ديكتيوناري_وبجيكت": "dictobj.DictionaryObject",
    "ديكتوبج_ديكتيوناري_وبجيكت_اسديكت": "dictobj.DictionaryObject.asdict",
    "ديكتوبج_ديكتيوناري_وبجيكت_قيم": "dictobj.DictionaryObject.values",
    "ديكتوبج_ديكتيوناري_وبجيكت_مفاتيح": "dictobj.DictionaryObject.keys",
    "ديكتوبج_موتابل_ديكتيوناري_وبجيكت": "dictobj.MutableDictionaryObject",
}

DICTOBJ_CONSTS = {
}

IMPORT_MODULES = ['dictobj']
IMPORT_CHECK = r"(?<![\w.])(?:dictobj)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DICTOBJ_HELP = [
    "# dictobj - مكتبة dictobj للغة APL",
]

_DICTOBJ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dictobj_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DICTOBJ_CONSTS:
        return DICTOBJ_CONSTS[word]
    if word in DICTOBJ_FUNCS:
        return DICTOBJ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DICTOBJ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DICTOBJ_TOKEN.sub(_dictobj_replace, text)
