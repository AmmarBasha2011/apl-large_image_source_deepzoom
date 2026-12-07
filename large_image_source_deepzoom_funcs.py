"""مولّد تلقائياً — مكتبة large_image_source_deepzoom لـ APL.

مكتبة large_image_source_deepzoom للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية large_image_source_deepzoom، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LARGE_IMAGE_SOURCE_DEEPZOOM_FUNCS = {
    "لارج_يماج_ساورك_ديبزوم_افتح": "large_image_source_deepzoom.open",
    "لارج_يماج_ساورك_ديبزوم_ديبزوم_ملف_تيل_ساورك": "large_image_source_deepzoom.DeepzoomFileTileSource",
    "لارج_يماج_ساورك_ديبزوم_ديبزوم_ملف_تيل_ساورك_جلب_تيل": "large_image_source_deepzoom.DeepzoomFileTileSource.getTile",
    "لارج_يماج_ساورك_ديبزوم_ديبزوم_ملف_تيل_ساورك_جلب_ينتيرنال_ميتاداتا": "large_image_source_deepzoom.DeepzoomFileTileSource.getInternalMetadata",
    "لارج_يماج_ساورك_ديبزوم_كان_اقرأ": "large_image_source_deepzoom.canRead",
}

LARGE_IMAGE_SOURCE_DEEPZOOM_CONSTS = {
    "لارج_يماج_ساورك_ديبزوم_TILE_فورمات_PIL": "large_image_source_deepzoom.TILE_FORMAT_PIL",
}

IMPORT_MODULES = ['large_image_source_deepzoom']
IMPORT_CHECK = r"(?<![\w.])(?:large_image_source_deepzoom)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LARGE_IMAGE_SOURCE_DEEPZOOM_HELP = [
    "# large_image_source_deepzoom - مكتبة large_image_source_deepzoom للغة APL",
]

_LARGE_IMAGE_SOURCE_DEEPZOOM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _large_image_source_deepzoom_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LARGE_IMAGE_SOURCE_DEEPZOOM_CONSTS:
        return LARGE_IMAGE_SOURCE_DEEPZOOM_CONSTS[word]
    if word in LARGE_IMAGE_SOURCE_DEEPZOOM_FUNCS:
        return LARGE_IMAGE_SOURCE_DEEPZOOM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LARGE_IMAGE_SOURCE_DEEPZOOM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LARGE_IMAGE_SOURCE_DEEPZOOM_TOKEN.sub(_large_image_source_deepzoom_replace, text)
