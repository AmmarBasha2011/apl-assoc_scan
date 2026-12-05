"""مولّد تلقائياً — مكتبة assoc_scan لـ APL.

مكتبة assoc_scan للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية assoc_scan، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASSOC_SCAN_FUNCS = {
    "اسوك_سكان_اسوك_سكان_اسوسياتيف_سكان": "assoc_scan.assoc_scan.associative_scan",
    "اسوك_سكان_اسوك_سكان_اسوك_سكان": "assoc_scan.assoc_scan.AssocScan",
    "اسوك_سكان_اسوك_سكان_اسوك_سكان_فوروارد": "assoc_scan.assoc_scan.AssocScan.forward",
    "اسوك_سكان_اسوك_سكان_افتراضي": "assoc_scan.assoc_scan.default",
    "اسوك_سكان_اسوك_سكان_باك_واحد_ويث_ينفيرس": "assoc_scan.assoc_scan.pack_one_with_inverse",
    "اسوك_سكان_اسوك_سكان_حشو_عند_ديم": "assoc_scan.assoc_scan.pad_at_dim",
    "اسوك_سكان_اسوك_سكان_يكسيستس": "assoc_scan.assoc_scan.exists",
}

ASSOC_SCAN_CONSTS = {
}

IMPORT_MODULES = ['assoc_scan', 'assoc_scan.assoc_scan']
IMPORT_CHECK = r"(?<![\w.])(?:assoc_scan)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASSOC_SCAN_HELP = [
    "# assoc_scan - مكتبة assoc_scan للغة APL",
]

_ASSOC_SCAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _assoc_scan_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASSOC_SCAN_CONSTS:
        return ASSOC_SCAN_CONSTS[word]
    if word in ASSOC_SCAN_FUNCS:
        return ASSOC_SCAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASSOC_SCAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASSOC_SCAN_TOKEN.sub(_assoc_scan_replace, text)
