"""مولّد تلقائياً — مكتبة suntime لـ APL.

مكتبة suntime للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية suntime، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUNTIME_FUNCS = {
    "سونتيم_سونتيم_بولار_نيغت_استثناء": "suntime.suntime.PolarNightException",
    "سونتيم_سونتيم_سون": "suntime.suntime.Sun",
    "سونتيم_سونتيم_سون_جلب_سون_فرق_زمني": "suntime.suntime.Sun.get_sun_timedelta",
    "سونتيم_سونتيم_سون_جلب_سونريس_وقت": "suntime.suntime.Sun.get_sunrise_time",
    "سونتيم_سونتيم_سون_جلب_سونسيت_وقت": "suntime.suntime.Sun.get_sunset_time",
    "سونتيم_سونتيم_سون_جلب_لوكال_سونريس_وقت": "suntime.suntime.Sun.get_local_sunrise_time",
    "سونتيم_سونتيم_سون_جلب_لوكال_سونسيت_وقت": "suntime.suntime.Sun.get_local_sunset_time",
    "سونتيم_سونتيم_سون_وقت_استثناء": "suntime.suntime.SunTimeException",
    "سونتيم_سونتيم_ميدنيغت_سون_استثناء": "suntime.suntime.MidnightSunException",
}

SUNTIME_CONSTS = {
    "سونتيم_سونتيم_TO_RAD": "suntime.suntime.TO_RAD",
}

IMPORT_MODULES = ['suntime', 'suntime.suntime']
IMPORT_CHECK = r"(?<![\w.])(?:suntime)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUNTIME_HELP = [
    "# suntime - مكتبة suntime للغة APL",
]

_SUNTIME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _suntime_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUNTIME_CONSTS:
        return SUNTIME_CONSTS[word]
    if word in SUNTIME_FUNCS:
        return SUNTIME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUNTIME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUNTIME_TOKEN.sub(_suntime_replace, text)
