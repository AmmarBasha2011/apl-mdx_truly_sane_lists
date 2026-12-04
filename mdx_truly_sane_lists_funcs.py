"""مولّد تلقائياً — مكتبة mdx_truly_sane_lists لـ APL.

مكتبة mdx_truly_sane_lists للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mdx_truly_sane_lists، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MDX_TRULY_SANE_LISTS_FUNCS = {
    "مدكس_ترولي_سان_ليستس_مدكس_ترولي_سان_ليستس_ترولي_سان_O_قائمة_بروسيسور": "mdx_truly_sane_lists.mdx_truly_sane_lists.TrulySaneOListProcessor",
    "مدكس_ترولي_سان_ليستس_مدكس_ترولي_سان_ليستس_ترولي_سان_O_قائمة_بروسيسور_شغّل": "mdx_truly_sane_lists.mdx_truly_sane_lists.TrulySaneOListProcessor.run",
    "مدكس_ترولي_سان_ليستس_مدكس_ترولي_سان_ليستس_ترولي_سان_U_قائمة_بروسيسور": "mdx_truly_sane_lists.mdx_truly_sane_lists.TrulySaneUListProcessor",
    "مدكس_ترولي_سان_ليستس_مدكس_ترولي_سان_ليستس_ترولي_سان_بلوك_بروسيسور_ميكسين": "mdx_truly_sane_lists.mdx_truly_sane_lists.TrulySaneBlockProcessorMixin",
    "مدكس_ترولي_سان_ليستس_مدكس_ترولي_سان_ليستس_ترولي_سان_ديف_قائمة_بروسيسور": "mdx_truly_sane_lists.mdx_truly_sane_lists.TrulySaneDefListProcessor",
    "مدكس_ترولي_سان_ليستس_مدكس_ترولي_سان_ليستس_ترولي_سان_ديف_قائمة_يندينت_بروسيسور": "mdx_truly_sane_lists.mdx_truly_sane_lists.TrulySaneDefListIndentProcessor",
    "مدكس_ترولي_سان_ليستس_مدكس_ترولي_سان_ليستس_ترولي_سان_قائمة_يكستينسيون": "mdx_truly_sane_lists.mdx_truly_sane_lists.TrulySaneListExtension",
    "مدكس_ترولي_سان_ليستس_مدكس_ترولي_سان_ليستس_ترولي_سان_قائمة_يكستينسيون_مدّد_ماركدون": "mdx_truly_sane_lists.mdx_truly_sane_lists.TrulySaneListExtension.extendMarkdown",
    "مدكس_ترولي_سان_ليستس_مدكس_ترولي_سان_ليستس_ترولي_سان_قائمة_يندينت_بروسيسور": "mdx_truly_sane_lists.mdx_truly_sane_lists.TrulySaneListIndentProcessor",
    "مدكس_ترولي_سان_ليستس_مدكس_ترولي_سان_ليستس_ماك_يكستينسيون": "mdx_truly_sane_lists.mdx_truly_sane_lists.makeExtension",
}

MDX_TRULY_SANE_LISTS_CONSTS = {
    "مدكس_ترولي_سان_ليستس_مدكس_ترولي_سان_ليستس_ترولي_سان_U_قائمة_بروسيسور_TAG": "mdx_truly_sane_lists.mdx_truly_sane_lists.TrulySaneUListProcessor.TAG",
}

IMPORT_MODULES = ['mdx_truly_sane_lists', 'mdx_truly_sane_lists.mdx_truly_sane_lists']
IMPORT_CHECK = r"(?<![\w.])(?:mdx_truly_sane_lists)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MDX_TRULY_SANE_LISTS_HELP = [
    "# mdx_truly_sane_lists - مكتبة mdx_truly_sane_lists للغة APL",
]

_MDX_TRULY_SANE_LISTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mdx_truly_sane_lists_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MDX_TRULY_SANE_LISTS_CONSTS:
        return MDX_TRULY_SANE_LISTS_CONSTS[word]
    if word in MDX_TRULY_SANE_LISTS_FUNCS:
        return MDX_TRULY_SANE_LISTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MDX_TRULY_SANE_LISTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MDX_TRULY_SANE_LISTS_TOKEN.sub(_mdx_truly_sane_lists_replace, text)
