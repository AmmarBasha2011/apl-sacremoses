"""مولّد تلقائياً — مكتبة sacremoses لـ APL.

مكتبة sacremoses للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sacremoses، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SACREMOSES_FUNCS = {
    "ساكريموسيس_ترويكاس_موسيس_ترويكاسير": "sacremoses.truecase.MosesTruecaser",
    "ساكريموسيس_ترويكاس_موسيس_ترويكاسير_ترويكاس": "sacremoses.truecase.MosesTruecaser.truecase",
    "ساكريموسيس_ترويكاس_موسيس_ترويكاسير_ترويكاس_ملف": "sacremoses.truecase.MosesTruecaser.truecase_file",
    "ساكريموسيس_ترويكاس_موسيس_ترويكاسير_ترين": "sacremoses.truecase.MosesTruecaser.train",
    "ساكريموسيس_ترويكاس_موسيس_ترويكاسير_ترين_فروم_ملف": "sacremoses.truecase.MosesTruecaser.train_from_file",
    "ساكريموسيس_ترويكاس_موسيس_ترويكاسير_ترين_فروم_ملف_وبجيكت": "sacremoses.truecase.MosesTruecaser.train_from_file_object",
    "ساكريموسيس_ترويكاس_موسيس_ترويكاسير_ساف_موديل": "sacremoses.truecase.MosesTruecaser.save_model",
    "ساكريموسيس_ترويكاس_موسيس_ترويكاسير_قسّم_كسمل": "sacremoses.truecase.MosesTruecaser.split_xml",
    "ساكريموسيس_ترويكاس_موسيس_ترويكاسير_ليرن_ترويكاس_ويغتس": "sacremoses.truecase.MosesTruecaser.learn_truecase_weights",
    "ساكريموسيس_ترويكاس_موسيس_ديترويكاسير": "sacremoses.truecase.MosesDetruecaser",
    "ساكريموسيس_ترويكاس_موسيس_ديترويكاسير_ديترويكاس": "sacremoses.truecase.MosesDetruecaser.detruecase",
    "ساكريموسيس_تشينيس_كونفيرت_تشينيس": "sacremoses.chinese.convert_chinese",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير": "sacremoses.tokenize.MosesTokenizer",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_بين_توكينيز": "sacremoses.tokenize.MosesTokenizer.penn_tokenize",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_توكينيز": "sacremoses.tokenize.MosesTokenizer.tokenize",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_ريبلاك_مولتيدوتس": "sacremoses.tokenize.MosesTokenizer.replace_multidots",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_ريستور_مولتيدوتس": "sacremoses.tokenize.MosesTokenizer.restore_multidots",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_هاندليس_نونبريكينج_بريفيكسيس": "sacremoses.tokenize.MosesTokenizer.handles_nonbreaking_prefixes",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_ونوسيد_بروتيكت_ماركير": "sacremoses.tokenize.MosesTokenizer.unused_protect_marker",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_يسانيالفا": "sacremoses.tokenize.MosesTokenizer.isanyalpha",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_يسكاب_كسمل": "sacremoses.tokenize.MosesTokenizer.escape_xml",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_يسلوير": "sacremoses.tokenize.MosesTokenizer.islower",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_يملك_نوميريك_فقط": "sacremoses.tokenize.MosesTokenizer.has_numeric_only",
    "ساكريموسيس_توكينيز_موسيس_ديتوكينيزير": "sacremoses.tokenize.MosesDetokenizer",
    "ساكريموسيس_توكينيز_موسيس_ديتوكينيزير_توكينيز": "sacremoses.tokenize.MosesDetokenizer.tokenize",
    "ساكريموسيس_توكينيز_موسيس_ديتوكينيزير_ديتوكينيز": "sacremoses.tokenize.MosesDetokenizer.detokenize",
    "ساكريموسيس_توكينيز_موسيس_ديتوكينيزير_ونيسكاب_كسمل": "sacremoses.tokenize.MosesDetokenizer.unescape_xml",
    "ساكريموسيس_سوبوردس_سوبورد_توكينيزير": "sacremoses.subwords.SubwordTokenizer",
    "ساكريموسيس_سوبوردس_سوبورد_توكينيزير_جلب_زوج_إحصاءات": "sacremoses.subwords.SubwordTokenizer.get_pair_statistics",
    "ساكريموسيس_سوبوردس_سوبورد_توكينيزير_جلب_فوكابولاري": "sacremoses.subwords.SubwordTokenizer.get_vocabulary",
    "ساكريموسيس_سوبوردس_سوبورد_توكينيزير_حدّث_زوج_إحصاءات": "sacremoses.subwords.SubwordTokenizer.update_pair_statistics",
    "ساكريموسيس_سوبوردس_سوبورد_توكينيزير_ريبلاك_زوج": "sacremoses.subwords.SubwordTokenizer.replace_pair",
    "ساكريموسيس_سوبوردس_سوبورد_توكينيزير_ليرن": "sacremoses.subwords.SubwordTokenizer.learn",
    "ساكريموسيس_سوبوردس_سوبورد_توكينيزير_موديفي_توكين": "sacremoses.subwords.SubwordTokenizer.modify_token",
    "ساكريموسيس_كلي_باراليل_ور_نوت": "sacremoses.cli.parallel_or_not",
    "ساكريموسيس_كلي_بروسيس_بيبيلين": "sacremoses.cli.process_pipeline",
    "ساكريموسيس_كلي_بروسيسور": "sacremoses.cli.processor",
    "ساكريموسيس_كوربوس_بيرلونيبروبس": "sacremoses.corpus.Perluniprops",
    "ساكريموسيس_كوربوس_بيرلونيبروبس_تشارس": "sacremoses.corpus.Perluniprops.chars",
    "ساكريموسيس_كوربوس_نونبريكينج_بريفيكسيس": "sacremoses.corpus.NonbreakingPrefixes",
    "ساكريموسيس_كوربوس_نونبريكينج_بريفيكسيس_كلمات": "sacremoses.corpus.NonbreakingPrefixes.words",
    "ساكريموسيس_نورماليز_موسيس_بونكت_نورماليزير": "sacremoses.normalize.MosesPunctNormalizer",
    "ساكريموسيس_نورماليز_موسيس_بونكت_نورماليزير_احذف_كونترول_تشارس": "sacremoses.normalize.MosesPunctNormalizer.remove_control_chars",
    "ساكريموسيس_نورماليز_موسيس_بونكت_نورماليزير_ريبلاك_ونيكود_بونكت": "sacremoses.normalize.MosesPunctNormalizer.replace_unicode_punct",
    "ساكريموسيس_نورماليز_موسيس_بونكت_نورماليزير_نورماليز": "sacremoses.normalize.MosesPunctNormalizer.normalize",
    "ساكريموسيس_وتيل_CJK_تشارس": "sacremoses.util.CJKChars",
    "ساكريموسيس_وتيل_باراليليز_بريبروسيس": "sacremoses.util.parallelize_preprocess",
    "ساكريموسيس_وتيل_بيرويس": "sacremoses.util.pairwise",
    "ساكريموسيس_وتيل_جراوبير": "sacremoses.util.grouper",
    "ساكريموسيس_وتيل_كسمل_ونيسكاب": "sacremoses.util.xml_unescape",
    "ساكريموسيس_وتيل_كسمل_يسكاب": "sacremoses.util.xml_escape",
    "ساكريموسيس_وتيل_هل_كجك": "sacremoses.util.is_cjk",
}

SACREMOSES_CONSTS = {
    "ساكريموسيس_ترويكاس_موسيس_ترويكاسير_MAX_MODEL_ينتريس": "sacremoses.truecase.MosesTruecaser.MAX_MODEL_ENTRIES",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_BASIC_بروتيكتيد_باتيرن_1": "sacremoses.tokenize.MosesTokenizer.BASIC_PROTECTED_PATTERN_1",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_BASIC_بروتيكتيد_باتيرن_2": "sacremoses.tokenize.MosesTokenizer.BASIC_PROTECTED_PATTERN_2",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_BASIC_بروتيكتيد_باتيرن_3": "sacremoses.tokenize.MosesTokenizer.BASIC_PROTECTED_PATTERN_3",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_BASIC_بروتيكتيد_باتيرن_4": "sacremoses.tokenize.MosesTokenizer.BASIC_PROTECTED_PATTERN_4",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_BASIC_بروتيكتيد_باتيرن_5": "sacremoses.tokenize.MosesTokenizer.BASIC_PROTECTED_PATTERN_5",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_MAX_بروتيكتيد_توكينس": "sacremoses.tokenize.MosesTokenizer.MAX_PROTECTED_TOKENS",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_بروتيكت_ماركير": "sacremoses.tokenize.MosesTokenizer.PROTECT_MARKER",
    "ساكريموسيس_توكينيز_موسيس_توكينيزير_بروتيكت_يسكاب": "sacremoses.tokenize.MosesTokenizer.PROTECT_ESCAPE",
    "ساكريموسيس_كلي_MAX_بروتيكتيد_باتيرنس": "sacremoses.cli.MAX_PROTECTED_PATTERNS",
}

IMPORT_MODULES = ['sacremoses', 'sacremoses.chinese', 'sacremoses.cli', 'sacremoses.corpus', 'sacremoses.normalize', 'sacremoses.subwords', 'sacremoses.tokenize', 'sacremoses.truecase', 'sacremoses.util']
IMPORT_CHECK = r"(?<![\w.])(?:sacremoses)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SACREMOSES_HELP = [
    "# sacremoses - مكتبة sacremoses للغة APL",
]

_SACREMOSES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sacremoses_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SACREMOSES_CONSTS:
        return SACREMOSES_CONSTS[word]
    if word in SACREMOSES_FUNCS:
        return SACREMOSES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SACREMOSES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SACREMOSES_TOKEN.sub(_sacremoses_replace, text)
