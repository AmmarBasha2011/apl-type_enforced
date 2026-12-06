"""مولّد تلقائياً — مكتبة type_enforced لـ APL.

مكتبة type_enforced للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية type_enforced، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TYPE_ENFORCED_FUNCS = {
    "نوع_ينفورسيد_سبيسياليزيد_إنشاء_سبيسياليزيد_كلاس": "type_enforced.specialized.create_specialized_class",
    "نوع_ينفورسيد_سبيسياليزيد_بويلد_سبيسياليزيد_استدعاء": "type_enforced.specialized.build_specialized_call",
    "نوع_ينفورسيد_سبيسياليزيد_بويلد_ينلينيد_كود": "type_enforced.specialized.build_inlined_code",
    "نوع_ينفورسيد_سبيسياليزيد_جينيرات_نوع_تشيك_است": "type_enforced.specialized.generate_type_check_ast",
    "نوع_ينفورسيد_سبيسياليزيد_كان_سبيسياليز_نوع": "type_enforced.specialized.can_specialize_type",
    "نوع_ينفورسيد_سبيسياليزيد_هل_تيبيديكت_نوع": "type_enforced.specialized.is_typeddict_type",
    "نوع_ينفورسيد_سبيسياليزيد_هل_سيلف_نوع": "type_enforced.specialized.is_self_type",
    "نوع_ينفورسيد_سبيسياليزيد_هل_سيمبل_نوع": "type_enforced.specialized.is_simple_type",
    "نوع_ينفورسيد_سبيسياليزيد_هل_كالابل_نوع": "type_enforced.specialized.is_callable_type",
    "نوع_ينفورسيد_سبيسياليزيد_هل_ونينيتياليزيد_كلاس_نوع": "type_enforced.specialized.is_uninitialized_class_type",
    "نوع_ينفورسيد_كب_فاست_استدعاء": "type_enforced.cpp.FastCall",
    "نوع_ينفورسيد_كب_فاليداتور": "type_enforced.cpp.Validator",
    "نوع_ينفورسيد_كب_فاليداتور_فاليدات": "type_enforced.cpp.Validator.validate",
    "نوع_ينفورسيد_وتيلس_بارتيال": "type_enforced.utils.Partial",
    "نوع_ينفورسيد_وتيلس_جينيريك_كونسترينت": "type_enforced.utils.GenericConstraint",
    "نوع_ينفورسيد_وتيلس_ديب_ميرج": "type_enforced.utils.DeepMerge",
    "نوع_ينفورسيد_وتيلس_كب_تشيك": "type_enforced.utils.cpp_check",
    "نوع_ينفورسيد_وتيلس_كونسترينت": "type_enforced.utils.Constraint",
    "نوع_ينفورسيد_وتيلس_ميرج_نوع_ديكتس": "type_enforced.utils.merge_type_dicts",
    "نوع_ينفورسيد_وتيلس_ويث_سوبكلاسيس": "type_enforced.utils.WithSubclasses",
    "نوع_ينفورسيد_وتيلس_يملك_كب": "type_enforced.utils.has_cpp",
    "نوع_ينفورسيد_ينفورسير_فونكتيون_ميثود_ينفورسير": "type_enforced.enforcer.FunctionMethodEnforcer",
    "نوع_ينفورسيد_ينفورسير_فونكتيون_ميثود_ينفورسير_ميتا": "type_enforced.enforcer.FunctionMethodEnforcerMeta",
}

TYPE_ENFORCED_CONSTS = {
}

IMPORT_MODULES = ['type_enforced', 'type_enforced.cpp', 'type_enforced.enforcer', 'type_enforced.specialized', 'type_enforced.utils']
IMPORT_CHECK = r"(?<![\w.])(?:type_enforced)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TYPE_ENFORCED_HELP = [
    "# type_enforced - مكتبة type_enforced للغة APL",
]

_TYPE_ENFORCED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _type_enforced_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TYPE_ENFORCED_CONSTS:
        return TYPE_ENFORCED_CONSTS[word]
    if word in TYPE_ENFORCED_FUNCS:
        return TYPE_ENFORCED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TYPE_ENFORCED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TYPE_ENFORCED_TOKEN.sub(_type_enforced_replace, text)
