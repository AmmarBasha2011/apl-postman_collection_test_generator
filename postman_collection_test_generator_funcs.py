"""مولّد تلقائياً — مكتبة postman_collection_test_generator لـ APL.

مكتبة postman_collection_test_generator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية postman_collection_test_generator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POSTMAN_COLLECTION_TEST_GENERATOR_FUNCS = {
    "بوستمان_كوليكتيون_تيست_جينيراتور_جينيراتور_إعداد": "postman_collection_test_generator.generator.Config",
    "بوستمان_كوليكتيون_تيست_جينيراتور_جينيراتور_إنشاء_وتيلس_فيليس": "postman_collection_test_generator.generator.create_utils_files",
    "بوستمان_كوليكتيون_تيست_جينيراتور_جينيراتور_بروسيس_عناصر": "postman_collection_test_generator.generator.process_items",
    "بوستمان_كوليكتيون_تيست_جينيراتور_جينيراتور_جينيرات_ستيب_كونتينت": "postman_collection_test_generator.generator.generate_step_content",
    "بوستمان_كوليكتيون_تيست_جينيراتور_جينيراتور_جينيرات_سيرفيك_كونتينت": "postman_collection_test_generator.generator.generate_service_content",
    "بوستمان_كوليكتيون_تيست_جينيراتور_جينيراتور_جينيرات_غيركين_كونتينت": "postman_collection_test_generator.generator.generate_gherkin_content",
    "بوستمان_كوليكتيون_تيست_جينيراتور_جينيراتور_جينيرات_ملف": "postman_collection_test_generator.generator.generate_file",
    "بوستمان_كوليكتيون_تيست_جينيراتور_جينيراتور_ديتيكت_دوبليكاتيس": "postman_collection_test_generator.generator.detect_duplicates",
    "بوستمان_كوليكتيون_تيست_جينيراتور_جينيراتور_مين": "postman_collection_test_generator.generator.main",
    "بوستمان_كوليكتيون_تيست_جينيراتور_جينيراتور_ينسور_ديريكتوريس": "postman_collection_test_generator.generator.ensure_directories",
}

POSTMAN_COLLECTION_TEST_GENERATOR_CONSTS = {
}

IMPORT_MODULES = ['postman_collection_test_generator', 'postman_collection_test_generator.generator']
IMPORT_CHECK = r"(?<![\w.])(?:postman_collection_test_generator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POSTMAN_COLLECTION_TEST_GENERATOR_HELP = [
    "# postman_collection_test_generator - مكتبة postman_collection_test_generator للغة APL",
]

_POSTMAN_COLLECTION_TEST_GENERATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _postman_collection_test_generator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POSTMAN_COLLECTION_TEST_GENERATOR_CONSTS:
        return POSTMAN_COLLECTION_TEST_GENERATOR_CONSTS[word]
    if word in POSTMAN_COLLECTION_TEST_GENERATOR_FUNCS:
        return POSTMAN_COLLECTION_TEST_GENERATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POSTMAN_COLLECTION_TEST_GENERATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POSTMAN_COLLECTION_TEST_GENERATOR_TOKEN.sub(_postman_collection_test_generator_replace, text)
