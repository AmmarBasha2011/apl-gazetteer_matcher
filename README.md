Last updated: 2026-12-08

# مكتبة gazetteer_matcher للغة APL

مكتبة gazetteer_matcher للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gazetteer_matcher`.

## التثبيت

```
عمار مكتبة تحميل gazetteer_matcher
```

أو من داخل مشروعك:

```apl
استورد gazetteer_matcher
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gazetteer_matcher`، فلازم تكون متسطبة:

```
pip install gazetteer-matcher
```

## الكلمات اللي بتضيفها

**70 عنصراً عربياً** (الدوال: 70، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جازيتير_ماتشير_أرقام_تري_نود` | `gazetteer_matcher.numbers.TrieNode` | دالة |
| `جازيتير_ماتشير_أرقام_رقم_كلمة_تري` | `gazetteer_matcher.numbers.NumberWordTrie` | دالة |
| `جازيتير_ماتشير_أرقام_رقم_كلمة_تري_جد` | `gazetteer_matcher.numbers.NumberWordTrie.find` | دالة |
| `جازيتير_ماتشير_أرقام_رقم_كلمة_تري_شاريد` | `gazetteer_matcher.numbers.NumberWordTrie.shared` | دالة |
| `جازيتير_ماتشير_إعداد_باكاج_بيانات_مسار` | `gazetteer_matcher.config.package_data_path` | دالة |
| `جازيتير_ماتشير_إعداد_حمّل_هوم` | `gazetteer_matcher.config.load_home` | دالة |
| `جازيتير_ماتشير_إعداد_فراس_توكينس` | `gazetteer_matcher.config.phrase_tokens` | دالة |
| `جازيتير_ماتشير_إعداد_ماتشير_إعداد` | `gazetteer_matcher.config.MatcherConfig` | دالة |
| `جازيتير_ماتشير_إعداد_ماتشير_إعداد_حمّل` | `gazetteer_matcher.config.MatcherConfig.load` | دالة |
| `جازيتير_ماتشير_إعداد_نورماليز_توكينس` | `gazetteer_matcher.config.normalize_tokens` | دالة |
| `جازيتير_ماتشير_إعداد_يمبتي_هوم` | `gazetteer_matcher.config.empty_home` | دالة |
| `جازيتير_ماتشير_تاجير_سبان_تاجير` | `gazetteer_matcher.tagger.SpanTagger` | دالة |
| `جازيتير_ماتشير_تاجير_سبان_تاجير_تاج` | `gazetteer_matcher.tagger.SpanTagger.tag` | دالة |
| `جازيتير_ماتشير_تاجير_سبان_تاجير_ديريفيد_نوميريك_سبانس` | `gazetteer_matcher.tagger.SpanTagger.derived_numeric_spans` | دالة |
| `جازيتير_ماتشير_تاجير_سبان_تاجير_فوزي_اكتيون_سبانس` | `gazetteer_matcher.tagger.SpanTagger.fuzzy_action_spans` | دالة |
| `جازيتير_ماتشير_تاجير_سبان_تاجير_فوزي_جازيتير_سبانس` | `gazetteer_matcher.tagger.SpanTagger.fuzzy_gazetteer_spans` | دالة |
| `جازيتير_ماتشير_تاجير_سبان_تاجير_يكساكت_سبانس` | `gazetteer_matcher.tagger.SpanTagger.exact_spans` | دالة |
| `جازيتير_ماتشير_تاجير_فراس_ينتري` | `gazetteer_matcher.tagger.PhraseEntry` | دالة |
| `جازيتير_ماتشير_ديبوج_ريندير_توكينس` | `gazetteer_matcher.debug.render_tokens` | دالة |
| `جازيتير_ماتشير_ديبوج_ريندير_جسون` | `gazetteer_matcher.debug.render_json` | دالة |
| `جازيتير_ماتشير_ديبوج_ريندير_سبانس` | `gazetteer_matcher.debug.render_spans` | دالة |
| `جازيتير_ماتشير_ديبوج_ريندير_كانديدات` | `gazetteer_matcher.debug.render_candidate` | دالة |
| `جازيتير_ماتشير_ديبوج_ريندير_ينتيربريتاتيون` | `gazetteer_matcher.debug.render_interpretation` | دالة |
| `جازيتير_ماتشير_ديبوج_ينتيربريتاتيون_إلى_قاموس` | `gazetteer_matcher.debug.interpretation_to_dict` | دالة |
| `جازيتير_ماتشير_ريسبونس_مفاتيح_ريسبونس_مفاتيح` | `gazetteer_matcher.response_keys.ResponseKeys` | دالة |
| `جازيتير_ماتشير_ريسبونس_مفاتيح_ريسبونس_مفاتيح_مفتاح_فور` | `gazetteer_matcher.response_keys.ResponseKeys.key_for` | دالة |
| `جازيتير_ماتشير_ريسبونسيس_ريجيكتيون_ريسبوندير` | `gazetteer_matcher.responses.RejectionResponder` | دالة |
| `جازيتير_ماتشير_ريسبونسيس_ريجيكتيون_ريسبوندير_تارجيت_فراس` | `gazetteer_matcher.responses.RejectionResponder.target_phrase` | دالة |
| `جازيتير_ماتشير_ريسبونسيس_ريجيكتيون_ريسبوندير_ريندير` | `gazetteer_matcher.responses.RejectionResponder.render` | دالة |
| `جازيتير_ماتشير_ستشيماس_ينتينت_كاتالوج` | `gazetteer_matcher.schemas.IntentCatalog` | دالة |
| `جازيتير_ماتشير_ستشيماس_ينتينت_كاتالوج_توافيق` | `gazetteer_matcher.schemas.IntentCatalog.combinations` | دالة |
| `جازيتير_ماتشير_ستشيماس_ينتينت_كاتالوج_سوبورت_سوماري` | `gazetteer_matcher.schemas.IntentCatalog.support_summary` | دالة |
| `جازيتير_ماتشير_ستشيماس_ينتينت_كاتالوج_ينتينت_دومين` | `gazetteer_matcher.schemas.IntentCatalog.intent_domain` | دالة |
| `جازيتير_ماتشير_ستشيماس_ينتينت_كومبيناتيون` | `gazetteer_matcher.schemas.IntentCombination` | دالة |
| `جازيتير_ماتشير_فوزي_تشويك_باتش` | `gazetteer_matcher.fuzzy.ChoiceBatch` | دالة |
| `جازيتير_ماتشير_فوزي_تشويك_باتش_يكستراكت` | `gazetteer_matcher.fuzzy.ChoiceBatch.extract` | دالة |
| `جازيتير_ماتشير_فوزي_تشويك_باتش_يليجيبل_تشويسيس` | `gazetteer_matcher.fuzzy.ChoiceBatch.eligible_choices` | دالة |
| `جازيتير_ماتشير_فوزي_توكين_رتّب_راتيو` | `gazetteer_matcher.fuzzy.token_sort_ratio` | دالة |
| `جازيتير_ماتشير_فوزي_داميراو_ليفينشتين_ديستانك` | `gazetteer_matcher.fuzzy.damerau_levenshtein_distance` | دالة |
| `جازيتير_ماتشير_فوزي_راتيو` | `gazetteer_matcher.fuzzy.ratio` | دالة |
| `جازيتير_ماتشير_فوزي_طابق` | `gazetteer_matcher.fuzzy.Match` | دالة |
| `جازيتير_ماتشير_فوزي_ليفينشتين_ديستانك` | `gazetteer_matcher.fuzzy.levenshtein_distance` | دالة |
| `جازيتير_ماتشير_فوزي_ناتيف_افيلابل` | `gazetteer_matcher.fuzzy.native_available` | دالة |
| `جازيتير_ماتشير_فوزي_نورماليز` | `gazetteer_matcher.fuzzy.normalize` | دالة |
| `جازيتير_ماتشير_فوزي_يكستراكت` | `gazetteer_matcher.fuzzy.extract` | دالة |
| `جازيتير_ماتشير_كلي_مين` | `gazetteer_matcher.cli.main` | دالة |
| `جازيتير_ماتشير_ماتشير_جازيتير_ماتشير` | `gazetteer_matcher.matcher.GazetteerMatcher` | دالة |
| `جازيتير_ماتشير_ماتشير_جازيتير_ماتشير_تارجيت_دومين` | `gazetteer_matcher.matcher.GazetteerMatcher.target_domain` | دالة |
| `جازيتير_ماتشير_ماتشير_جازيتير_ماتشير_ديسبلي_اسم` | `gazetteer_matcher.matcher.GazetteerMatcher.display_name` | دالة |
| `جازيتير_ماتشير_ماتشير_جازيتير_ماتشير_سوبورت_سوماري` | `gazetteer_matcher.matcher.GazetteerMatcher.support_summary` | دالة |
| `جازيتير_ماتشير_ماتشير_جازيتير_ماتشير_ضبط_هوم` | `gazetteer_matcher.matcher.GazetteerMatcher.set_home` | دالة |
| `جازيتير_ماتشير_ماتشير_جازيتير_ماتشير_ينتيربريت` | `gazetteer_matcher.matcher.GazetteerMatcher.interpret` | دالة |
| `جازيتير_ماتشير_موديلس_اري_سبيك` | `gazetteer_matcher.models.AreaSpec` | دالة |
| `جازيتير_ماتشير_موديلس_تارجيت_ريفيرينك` | `gazetteer_matcher.models.TargetReference` | دالة |
| `جازيتير_ماتشير_موديلس_تارجيت_ريفيرينك_فور_اري` | `gazetteer_matcher.models.TargetReference.for_area` | دالة |
| `جازيتير_ماتشير_موديلس_تارجيت_ريفيرينك_فور_فلور` | `gazetteer_matcher.models.TargetReference.for_floor` | دالة |
| `جازيتير_ماتشير_موديلس_تارجيت_ريفيرينك_فور_ينتيتي` | `gazetteer_matcher.models.TargetReference.for_entity` | دالة |
| `جازيتير_ماتشير_موديلس_توكين` | `gazetteer_matcher.models.Token` | دالة |
| `جازيتير_ماتشير_موديلس_سبان` | `gazetteer_matcher.models.Span` | دالة |
| `جازيتير_ماتشير_موديلس_سبان_توكين_ينديكسيس` | `gazetteer_matcher.models.Span.token_indexes` | دالة |
| `جازيتير_ماتشير_موديلس_سلوت_خيار` | `gazetteer_matcher.models.SlotOption` | دالة |
| `جازيتير_ماتشير_موديلس_سيجمينت_ديبوج` | `gazetteer_matcher.models.SegmentDebug` | دالة |
| `جازيتير_ماتشير_موديلس_فرام_كانديدات` | `gazetteer_matcher.models.FrameCandidate` | دالة |
| `جازيتير_ماتشير_موديلس_فرام_كانديدات_سيمانتيك_مفتاح` | `gazetteer_matcher.models.FrameCandidate.semantic_key` | دالة |
| `جازيتير_ماتشير_موديلس_فلور_سبيك` | `gazetteer_matcher.models.FloorSpec` | دالة |
| `جازيتير_ماتشير_موديلس_كوست` | `gazetteer_matcher.models.Cost` | دالة |
| `جازيتير_ماتشير_موديلس_هوم` | `gazetteer_matcher.models.Home` | دالة |
| `جازيتير_ماتشير_موديلس_ونبويلت_كومبيناتيون` | `gazetteer_matcher.models.UnbuiltCombination` | دالة |
| `جازيتير_ماتشير_موديلس_ينتيتي_سبيك` | `gazetteer_matcher.models.EntitySpec` | دالة |
| `جازيتير_ماتشير_موديلس_ينتيربريتاتيون` | `gazetteer_matcher.models.Interpretation` | دالة |
