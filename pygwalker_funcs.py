"""مولّد تلقائياً — مكتبة pygwalker لـ APL.

مكتبة bin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGWALKER_FUNCS = {
    "بين_بيجوالكير_كوماند_كوماند_ريسيت_إعداد": "bin.pygwalker_command.command_reset_config",
    "بين_بيجوالكير_كوماند_كوماند_ريسيت_كل_إعداد": "bin.pygwalker_command.command_reset_all_config",
    "بين_بيجوالكير_كوماند_كوماند_ضبط_إعداد": "bin.pygwalker_command.command_set_config",
    "بين_بيجوالكير_كوماند_كوماند_قائمة_إعداد": "bin.pygwalker_command.command_list_config",
    "بين_بيجوالكير_كوماند_مين": "bin.pygwalker_command.main",
}

PYGWALKER_CONSTS = {
    "بين_بيجوالكير_كوماند_إعداد_PATH": "bin.pygwalker_command.CONFIG_PATH",
}

IMPORT_MODULES = ['bin', 'bin.pygwalker_command']
IMPORT_CHECK = r"(?<![\w.])(?:bin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGWALKER_HELP = [
    "# pygwalker - مكتبة bin للغة APL",
]

_PYGWALKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygwalker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGWALKER_CONSTS:
        return PYGWALKER_CONSTS[word]
    if word in PYGWALKER_FUNCS:
        return PYGWALKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGWALKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGWALKER_TOKEN.sub(_pygwalker_replace, text)
