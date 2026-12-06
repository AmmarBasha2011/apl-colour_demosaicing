"""مولّد تلقائياً — مكتبة colour_demosaicing لـ APL.

مكتبة colour_demosaicing للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية colour_demosaicing، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COLOUR_DEMOSAICING_FUNCS = {
    "كولاور_ديموسيسينج_بير_ديموسيسينج_بيلينير_ديموسيسينج_CFA_بير_بيلينير": "colour_demosaicing.bayer.demosaicing.bilinear.demosaicing_CFA_Bayer_bilinear",
    "كولاور_ديموسيسينج_بير_ديموسيسينج_مالفار_2004_ديموسيسينج_CFA_بير_مالفار_2004": "colour_demosaicing.bayer.demosaicing.malvar2004.demosaicing_CFA_Bayer_Malvar2004",
    "كولاور_ديموسيسينج_بير_ديموسيسينج_مينون_2007_ديموسيسينج_CFA_بير_مينون_2007": "colour_demosaicing.bayer.demosaicing.menon2007.demosaicing_CFA_Bayer_Menon2007",
    "كولاور_ديموسيسينج_بير_ديموسيسينج_مينون_2007_ريفينينج_ستيب_مينون_2007": "colour_demosaicing.bayer.demosaicing.menon2007.refining_step_Menon2007",
    "كولاور_ديموسيسينج_بير_ماسكس_ماسكس_CFA_بير": "colour_demosaicing.bayer.masks.masks_CFA_Bayer",
    "كولاور_ديموسيسينج_بير_موسيسينج_موسيسينج_CFA_بير": "colour_demosaicing.bayer.mosaicing.mosaicing_CFA_Bayer",
}

COLOUR_DEMOSAICING_CONSTS = {
    "كولاور_ديموسيسينج_ROOT_ريساورسيس": "colour_demosaicing.ROOT_RESOURCES",
    "كولاور_ديموسيسينج_ROOT_ريساورسيس_TESTS": "colour_demosaicing.ROOT_RESOURCES_TESTS",
    "كولاور_ديموسيسينج_ROOT_ريساورسيس_يكسامبليس": "colour_demosaicing.ROOT_RESOURCES_EXAMPLES",
}

IMPORT_MODULES = ['colour_demosaicing', 'colour_demosaicing.bayer.demosaicing.bilinear', 'colour_demosaicing.bayer.demosaicing.malvar2004', 'colour_demosaicing.bayer.demosaicing.menon2007', 'colour_demosaicing.bayer.masks', 'colour_demosaicing.bayer.mosaicing']
IMPORT_CHECK = r"(?<![\w.])(?:colour_demosaicing)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COLOUR_DEMOSAICING_HELP = [
    "# colour_demosaicing - مكتبة colour_demosaicing للغة APL",
]

_COLOUR_DEMOSAICING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _colour_demosaicing_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COLOUR_DEMOSAICING_CONSTS:
        return COLOUR_DEMOSAICING_CONSTS[word]
    if word in COLOUR_DEMOSAICING_FUNCS:
        return COLOUR_DEMOSAICING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COLOUR_DEMOSAICING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COLOUR_DEMOSAICING_TOKEN.sub(_colour_demosaicing_replace, text)
