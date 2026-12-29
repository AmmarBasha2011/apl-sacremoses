Last updated: 2026-12-04

# مكتبة sacremoses للغة APL

مكتبة sacremoses للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sacremoses`.

## التثبيت

```
عمار مكتبة تحميل sacremoses
```

أو من داخل مشروعك:

```apl
استورد sacremoses
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sacremoses`، فلازم تكون متسطبة:

```
pip install sacremoses
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 52، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ساكريموسيس_ترويكاس_موسيس_ترويكاسير` | `sacremoses.truecase.MosesTruecaser` | دالة |
| `ساكريموسيس_ترويكاس_موسيس_ترويكاسير_ترويكاس` | `sacremoses.truecase.MosesTruecaser.truecase` | دالة |
| `ساكريموسيس_ترويكاس_موسيس_ترويكاسير_ترويكاس_ملف` | `sacremoses.truecase.MosesTruecaser.truecase_file` | دالة |
| `ساكريموسيس_ترويكاس_موسيس_ترويكاسير_ترين` | `sacremoses.truecase.MosesTruecaser.train` | دالة |
| `ساكريموسيس_ترويكاس_موسيس_ترويكاسير_ترين_فروم_ملف` | `sacremoses.truecase.MosesTruecaser.train_from_file` | دالة |
| `ساكريموسيس_ترويكاس_موسيس_ترويكاسير_ترين_فروم_ملف_وبجيكت` | `sacremoses.truecase.MosesTruecaser.train_from_file_object` | دالة |
| `ساكريموسيس_ترويكاس_موسيس_ترويكاسير_ساف_موديل` | `sacremoses.truecase.MosesTruecaser.save_model` | دالة |
| `ساكريموسيس_ترويكاس_موسيس_ترويكاسير_قسّم_كسمل` | `sacremoses.truecase.MosesTruecaser.split_xml` | دالة |
| `ساكريموسيس_ترويكاس_موسيس_ترويكاسير_ليرن_ترويكاس_ويغتس` | `sacremoses.truecase.MosesTruecaser.learn_truecase_weights` | دالة |
| `ساكريموسيس_ترويكاس_موسيس_ديترويكاسير` | `sacremoses.truecase.MosesDetruecaser` | دالة |
| `ساكريموسيس_ترويكاس_موسيس_ديترويكاسير_ديترويكاس` | `sacremoses.truecase.MosesDetruecaser.detruecase` | دالة |
| `ساكريموسيس_تشينيس_كونفيرت_تشينيس` | `sacremoses.chinese.convert_chinese` | دالة |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير` | `sacremoses.tokenize.MosesTokenizer` | دالة |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_بين_توكينيز` | `sacremoses.tokenize.MosesTokenizer.penn_tokenize` | دالة |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_توكينيز` | `sacremoses.tokenize.MosesTokenizer.tokenize` | دالة |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_ريبلاك_مولتيدوتس` | `sacremoses.tokenize.MosesTokenizer.replace_multidots` | دالة |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_ريستور_مولتيدوتس` | `sacremoses.tokenize.MosesTokenizer.restore_multidots` | دالة |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_هاندليس_نونبريكينج_بريفيكسيس` | `sacremoses.tokenize.MosesTokenizer.handles_nonbreaking_prefixes` | دالة |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_ونوسيد_بروتيكت_ماركير` | `sacremoses.tokenize.MosesTokenizer.unused_protect_marker` | دالة |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_يسانيالفا` | `sacremoses.tokenize.MosesTokenizer.isanyalpha` | دالة |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_يسكاب_كسمل` | `sacremoses.tokenize.MosesTokenizer.escape_xml` | دالة |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_يسلوير` | `sacremoses.tokenize.MosesTokenizer.islower` | دالة |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_يملك_نوميريك_فقط` | `sacremoses.tokenize.MosesTokenizer.has_numeric_only` | دالة |
| `ساكريموسيس_توكينيز_موسيس_ديتوكينيزير` | `sacremoses.tokenize.MosesDetokenizer` | دالة |
| `ساكريموسيس_توكينيز_موسيس_ديتوكينيزير_توكينيز` | `sacremoses.tokenize.MosesDetokenizer.tokenize` | دالة |
| `ساكريموسيس_توكينيز_موسيس_ديتوكينيزير_ديتوكينيز` | `sacremoses.tokenize.MosesDetokenizer.detokenize` | دالة |
| `ساكريموسيس_توكينيز_موسيس_ديتوكينيزير_ونيسكاب_كسمل` | `sacremoses.tokenize.MosesDetokenizer.unescape_xml` | دالة |
| `ساكريموسيس_سوبوردس_سوبورد_توكينيزير` | `sacremoses.subwords.SubwordTokenizer` | دالة |
| `ساكريموسيس_سوبوردس_سوبورد_توكينيزير_جلب_زوج_إحصاءات` | `sacremoses.subwords.SubwordTokenizer.get_pair_statistics` | دالة |
| `ساكريموسيس_سوبوردس_سوبورد_توكينيزير_جلب_فوكابولاري` | `sacremoses.subwords.SubwordTokenizer.get_vocabulary` | دالة |
| `ساكريموسيس_سوبوردس_سوبورد_توكينيزير_حدّث_زوج_إحصاءات` | `sacremoses.subwords.SubwordTokenizer.update_pair_statistics` | دالة |
| `ساكريموسيس_سوبوردس_سوبورد_توكينيزير_ريبلاك_زوج` | `sacremoses.subwords.SubwordTokenizer.replace_pair` | دالة |
| `ساكريموسيس_سوبوردس_سوبورد_توكينيزير_ليرن` | `sacremoses.subwords.SubwordTokenizer.learn` | دالة |
| `ساكريموسيس_سوبوردس_سوبورد_توكينيزير_موديفي_توكين` | `sacremoses.subwords.SubwordTokenizer.modify_token` | دالة |
| `ساكريموسيس_كلي_باراليل_ور_نوت` | `sacremoses.cli.parallel_or_not` | دالة |
| `ساكريموسيس_كلي_بروسيس_بيبيلين` | `sacremoses.cli.process_pipeline` | دالة |
| `ساكريموسيس_كلي_بروسيسور` | `sacremoses.cli.processor` | دالة |
| `ساكريموسيس_كوربوس_بيرلونيبروبس` | `sacremoses.corpus.Perluniprops` | دالة |
| `ساكريموسيس_كوربوس_بيرلونيبروبس_تشارس` | `sacremoses.corpus.Perluniprops.chars` | دالة |
| `ساكريموسيس_كوربوس_نونبريكينج_بريفيكسيس` | `sacremoses.corpus.NonbreakingPrefixes` | دالة |
| `ساكريموسيس_كوربوس_نونبريكينج_بريفيكسيس_كلمات` | `sacremoses.corpus.NonbreakingPrefixes.words` | دالة |
| `ساكريموسيس_نورماليز_موسيس_بونكت_نورماليزير` | `sacremoses.normalize.MosesPunctNormalizer` | دالة |
| `ساكريموسيس_نورماليز_موسيس_بونكت_نورماليزير_احذف_كونترول_تشارس` | `sacremoses.normalize.MosesPunctNormalizer.remove_control_chars` | دالة |
| `ساكريموسيس_نورماليز_موسيس_بونكت_نورماليزير_ريبلاك_ونيكود_بونكت` | `sacremoses.normalize.MosesPunctNormalizer.replace_unicode_punct` | دالة |
| `ساكريموسيس_نورماليز_موسيس_بونكت_نورماليزير_نورماليز` | `sacremoses.normalize.MosesPunctNormalizer.normalize` | دالة |
| `ساكريموسيس_وتيل_CJK_تشارس` | `sacremoses.util.CJKChars` | دالة |
| `ساكريموسيس_وتيل_باراليليز_بريبروسيس` | `sacremoses.util.parallelize_preprocess` | دالة |
| `ساكريموسيس_وتيل_بيرويس` | `sacremoses.util.pairwise` | دالة |
| `ساكريموسيس_وتيل_جراوبير` | `sacremoses.util.grouper` | دالة |
| `ساكريموسيس_وتيل_كسمل_ونيسكاب` | `sacremoses.util.xml_unescape` | دالة |
| `ساكريموسيس_وتيل_كسمل_يسكاب` | `sacremoses.util.xml_escape` | دالة |
| `ساكريموسيس_وتيل_هل_كجك` | `sacremoses.util.is_cjk` | دالة |
| `ساكريموسيس_ترويكاس_موسيس_ترويكاسير_MAX_MODEL_ينتريس` | `sacremoses.truecase.MosesTruecaser.MAX_MODEL_ENTRIES` | ثابت |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_BASIC_بروتيكتيد_باتيرن_1` | `sacremoses.tokenize.MosesTokenizer.BASIC_PROTECTED_PATTERN_1` | ثابت |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_BASIC_بروتيكتيد_باتيرن_2` | `sacremoses.tokenize.MosesTokenizer.BASIC_PROTECTED_PATTERN_2` | ثابت |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_BASIC_بروتيكتيد_باتيرن_3` | `sacremoses.tokenize.MosesTokenizer.BASIC_PROTECTED_PATTERN_3` | ثابت |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_BASIC_بروتيكتيد_باتيرن_4` | `sacremoses.tokenize.MosesTokenizer.BASIC_PROTECTED_PATTERN_4` | ثابت |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_BASIC_بروتيكتيد_باتيرن_5` | `sacremoses.tokenize.MosesTokenizer.BASIC_PROTECTED_PATTERN_5` | ثابت |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_MAX_بروتيكتيد_توكينس` | `sacremoses.tokenize.MosesTokenizer.MAX_PROTECTED_TOKENS` | ثابت |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_بروتيكت_ماركير` | `sacremoses.tokenize.MosesTokenizer.PROTECT_MARKER` | ثابت |
| `ساكريموسيس_توكينيز_موسيس_توكينيزير_بروتيكت_يسكاب` | `sacremoses.tokenize.MosesTokenizer.PROTECT_ESCAPE` | ثابت |
| `ساكريموسيس_كلي_MAX_بروتيكتيد_باتيرنس` | `sacremoses.cli.MAX_PROTECTED_PATTERNS` | ثابت |
