"""مولّد تلقائياً — مكتبة ekispert لـ APL.

مكتبة ekispert للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ekispert، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EKISPERT_FUNCS = {
    "يكيسبيرت_كلينت_يكيسبيرت": "ekispert.client.Ekispert",
    "يكيسبيرت_كلينت_يكيسبيرت_جلب": "ekispert.client.Ekispert.get",
    "يكيسبيرت_كلينت_يكيسبيرت_جيو_ستاتيون_كويري": "ekispert.client.Ekispert.geoStationQuery",
    "يكيسبيرت_كلينت_يكيسبيرت_ستاتيون_كويري": "ekispert.client.Ekispert.stationQuery",
    "يكيسبيرت_كلينت_يكيسبيرت_ستاتيون_ليغت_كويري": "ekispert.client.Ekispert.stationLightQuery",
    "يكيسبيرت_كلينت_يكيسبيرت_كاورس_بلين_كويري": "ekispert.client.Ekispert.coursePlainQuery",
    "يكيسبيرت_كلينت_يكيسبيرت_كاورس_ريبيمينت_كويري": "ekispert.client.Ekispert.courseRepaymentQuery",
    "يكيسبيرت_كلينت_يكيسبيرت_كاورس_يكستريم_كويري": "ekispert.client.Ekispert.courseExtremeQuery",
    "يكيسبيرت_كلينت_يكيسبيرت_مولتيبل_مدى_كويري": "ekispert.client.Ekispert.multipleRangeQuery",
    "يكيسبيرت_وتيلس_وتيلس": "ekispert.utils.Utils",
    "يكيسبيرت_وتيلس_وتيلس_جلب_اس_اري": "ekispert.utils.Utils.get_as_array",
    "يكيسبيرت_وتيلس_وتيلس_جلب_اس_بولين_نص": "ekispert.utils.Utils.get_as_boolean_string",
}

EKISPERT_CONSTS = {
}

IMPORT_MODULES = ['ekispert', 'ekispert.client', 'ekispert.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ekispert)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EKISPERT_HELP = [
    "# ekispert - مكتبة ekispert للغة APL",
]

_EKISPERT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ekispert_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EKISPERT_CONSTS:
        return EKISPERT_CONSTS[word]
    if word in EKISPERT_FUNCS:
        return EKISPERT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EKISPERT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EKISPERT_TOKEN.sub(_ekispert_replace, text)
