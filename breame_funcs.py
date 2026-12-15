"""مولّد تلقائياً — مكتبة breame لـ APL.

مكتبة breame للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية breame، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BREAME_FUNCS = {
    "بريم_تيرمينولوجي_جلب_اميريكان_تيرم_ديفينيتيون": "breame.terminology.get_american_term_definition",
    "بريم_تيرمينولوجي_جلب_بريتيش_تيرم_ديفينيتيون": "breame.terminology.get_british_term_definition",
    "بريم_تيرمينولوجي_هل_اميريكان_ينجليش_تيرم": "breame.terminology.is_american_english_term",
    "بريم_تيرمينولوجي_هل_بريتيش_ينجليش_تيرم": "breame.terminology.is_british_english_term",
    "بريم_سبيلينج_اميريكان_سبيلينج_يكسيستس": "breame.spelling.american_spelling_exists",
    "بريم_سبيلينج_بريتيش_سبيلينج_يكسيستس": "breame.spelling.british_spelling_exists",
    "بريم_سبيلينج_جلب_اميريكان_سبيلينج": "breame.spelling.get_american_spelling",
    "بريم_سبيلينج_جلب_بريتيش_سبيلينج": "breame.spelling.get_british_spelling",
    "بريم_مينينجس_جلب_مينينج_ديفينيتيونس": "breame.meanings.get_meaning_definitions",
    "بريم_مينينجس_ديفيرينت_مينينجس_يكسيست": "breame.meanings.different_meanings_exist",
    "بريم_وتيلس_بروسيس_كلمة": "breame.utils.process_word",
}

BREAME_CONSTS = {
}

IMPORT_MODULES = ['breame', 'breame.meanings', 'breame.spelling', 'breame.terminology', 'breame.utils']
IMPORT_CHECK = r"(?<![\w.])(?:breame)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BREAME_HELP = [
    "# breame - مكتبة breame للغة APL",
]

_BREAME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _breame_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BREAME_CONSTS:
        return BREAME_CONSTS[word]
    if word in BREAME_FUNCS:
        return BREAME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BREAME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BREAME_TOKEN.sub(_breame_replace, text)
