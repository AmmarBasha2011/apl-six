"""مولّد تلقائياً — مكتبة six لـ APL.

مكتبة six للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية six، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIX_FUNCS = {
    "سيكس_أضف_موف": "six.add_move",
    "سيكس_أضف_ميتاكلاس": "six.add_metaclass",
    "سيكس_إنشاء_ونباوند_ميثود": "six.create_unbound_method",
    "سيكس_احذف_موف": "six.remove_move",
    "سيكس_اسيرت_ريجيكس": "six.assertRegex",
    "سيكس_اسيرت_ريسيس_ريجيكس": "six.assertRaisesRegex",
    "سيكس_اسيرت_عدد_يكوال": "six.assertCountEqual",
    "سيكس_اسيرت_نوت_ريجيكس": "six.assertNotRegex",
    "سيكس_ب": "six.b",
    "سيكس_بيثون_2_ونيكود_كومباتيبل": "six.python_2_unicode_compatible",
    "سيكس_جلب_ونباوند_فونكتيون": "six.get_unbound_function",
    "سيكس_ريريس": "six.reraise",
    "سيكس_ريس_فروم": "six.raise_from",
    "سيكس_مودول_سيكس_موفيس_ورليب": "six.Module_six_moves_urllib",
    "سيكس_مودول_سيكس_موفيس_ورليب_بارس": "six.Module_six_moves_urllib_parse",
    "سيكس_مودول_سيكس_موفيس_ورليب_خطأ": "six.Module_six_moves_urllib_error",
    "سيكس_مودول_سيكس_موفيس_ورليب_روبوتبارسير": "six.Module_six_moves_urllib_robotparser",
    "سيكس_مودول_سيكس_موفيس_ورليب_ريسبونس": "six.Module_six_moves_urllib_response",
    "سيكس_مودول_سيكس_موفيس_ورليب_ريكويست": "six.Module_six_moves_urllib_request",
    "سيكس_موفيد_اتريبوت": "six.MovedAttribute",
    "سيكس_موفيد_مودول": "six.MovedModule",
    "سيكس_و": "six.u",
    "سيكس_ويث_ميتاكلاس": "six.with_metaclass",
    "سيكس_يتيرفالويس": "six.itervalues",
    "سيكس_يتيركيس": "six.iterkeys",
    "سيكس_يتيرليستس": "six.iterlists",
    "سيكس_يتيريتيمس": "six.iteritems",
    "سيكس_ينسور_بيناري": "six.ensure_binary",
    "سيكس_ينسور_نص": "six.ensure_str",
    "سيكس_ينسور_نص_2": "six.ensure_text",
}

SIX_CONSTS = {
    "سيكس_PY2": "six.PY2",
    "سيكس_PY3": "six.PY3",
    "سيكس_PY34": "six.PY34",
    "سيكس_أقصى_حجم": "six.MAXSIZE",
}

IMPORT_MODULES = ['six']
IMPORT_CHECK = r"(?<![\w.])(?:six)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIX_HELP = [
    "# six - مكتبة six للغة APL",
]

_SIX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _six_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIX_CONSTS:
        return SIX_CONSTS[word]
    if word in SIX_FUNCS:
        return SIX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIX_TOKEN.sub(_six_replace, text)
