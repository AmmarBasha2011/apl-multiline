"""مولّد تلقائياً — مكتبة multiline لـ APL.

مكتبة multiline للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية multiline، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MULTILINE_FUNCS = {
    "مكتبة_مولتيلين_جسون_بارسير_دومبس": "multiline.multiline_json_parser.dumps",
    "مكتبة_مولتيلين_جسون_بارسير_ريبلاك_جديد_سطر": "multiline.multiline_json_parser.replace_new_line",
    "مكتبة_مولتيلين_جسون_بارسير_فرّغ": "multiline.multiline_json_parser.dump",
    "مكتبة_مولتيلين_جسون_بارسير_كوستوم_بارسير": "multiline.multiline_json_parser.custom_parser",
    "مكتبة_مولتيلين_جسون_بارسير_كونفيرت_مولتيلين_إلى_سينجليلين_ديك": "multiline.multiline_json_parser.convert_multiline_to_singleline_dec",
}

MULTILINE_CONSTS = {
}

IMPORT_MODULES = ['multiline', 'multiline.multiline_json_parser']
IMPORT_CHECK = r"(?<![\w.])(?:multiline)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MULTILINE_HELP = [
    "# multiline - مكتبة multiline للغة APL",
]

_MULTILINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _multiline_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MULTILINE_CONSTS:
        return MULTILINE_CONSTS[word]
    if word in MULTILINE_FUNCS:
        return MULTILINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MULTILINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MULTILINE_TOKEN.sub(_multiline_replace, text)
