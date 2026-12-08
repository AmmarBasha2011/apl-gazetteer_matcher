"""مولّد تلقائياً — مكتبة gazetteer_matcher لـ APL.

مكتبة gazetteer_matcher للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gazetteer_matcher، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GAZETTEER_MATCHER_FUNCS = {
    "جازيتير_ماتشير_أرقام_تري_نود": "gazetteer_matcher.numbers.TrieNode",
    "جازيتير_ماتشير_أرقام_رقم_كلمة_تري": "gazetteer_matcher.numbers.NumberWordTrie",
    "جازيتير_ماتشير_أرقام_رقم_كلمة_تري_جد": "gazetteer_matcher.numbers.NumberWordTrie.find",
    "جازيتير_ماتشير_أرقام_رقم_كلمة_تري_شاريد": "gazetteer_matcher.numbers.NumberWordTrie.shared",
    "جازيتير_ماتشير_إعداد_باكاج_بيانات_مسار": "gazetteer_matcher.config.package_data_path",
    "جازيتير_ماتشير_إعداد_حمّل_هوم": "gazetteer_matcher.config.load_home",
    "جازيتير_ماتشير_إعداد_فراس_توكينس": "gazetteer_matcher.config.phrase_tokens",
    "جازيتير_ماتشير_إعداد_ماتشير_إعداد": "gazetteer_matcher.config.MatcherConfig",
    "جازيتير_ماتشير_إعداد_ماتشير_إعداد_حمّل": "gazetteer_matcher.config.MatcherConfig.load",
    "جازيتير_ماتشير_إعداد_نورماليز_توكينس": "gazetteer_matcher.config.normalize_tokens",
    "جازيتير_ماتشير_إعداد_يمبتي_هوم": "gazetteer_matcher.config.empty_home",
    "جازيتير_ماتشير_تاجير_سبان_تاجير": "gazetteer_matcher.tagger.SpanTagger",
    "جازيتير_ماتشير_تاجير_سبان_تاجير_تاج": "gazetteer_matcher.tagger.SpanTagger.tag",
    "جازيتير_ماتشير_تاجير_سبان_تاجير_ديريفيد_نوميريك_سبانس": "gazetteer_matcher.tagger.SpanTagger.derived_numeric_spans",
    "جازيتير_ماتشير_تاجير_سبان_تاجير_فوزي_اكتيون_سبانس": "gazetteer_matcher.tagger.SpanTagger.fuzzy_action_spans",
    "جازيتير_ماتشير_تاجير_سبان_تاجير_فوزي_جازيتير_سبانس": "gazetteer_matcher.tagger.SpanTagger.fuzzy_gazetteer_spans",
    "جازيتير_ماتشير_تاجير_سبان_تاجير_يكساكت_سبانس": "gazetteer_matcher.tagger.SpanTagger.exact_spans",
    "جازيتير_ماتشير_تاجير_فراس_ينتري": "gazetteer_matcher.tagger.PhraseEntry",
    "جازيتير_ماتشير_ديبوج_ريندير_توكينس": "gazetteer_matcher.debug.render_tokens",
    "جازيتير_ماتشير_ديبوج_ريندير_جسون": "gazetteer_matcher.debug.render_json",
    "جازيتير_ماتشير_ديبوج_ريندير_سبانس": "gazetteer_matcher.debug.render_spans",
    "جازيتير_ماتشير_ديبوج_ريندير_كانديدات": "gazetteer_matcher.debug.render_candidate",
    "جازيتير_ماتشير_ديبوج_ريندير_ينتيربريتاتيون": "gazetteer_matcher.debug.render_interpretation",
    "جازيتير_ماتشير_ديبوج_ينتيربريتاتيون_إلى_قاموس": "gazetteer_matcher.debug.interpretation_to_dict",
    "جازيتير_ماتشير_ريسبونس_مفاتيح_ريسبونس_مفاتيح": "gazetteer_matcher.response_keys.ResponseKeys",
    "جازيتير_ماتشير_ريسبونس_مفاتيح_ريسبونس_مفاتيح_مفتاح_فور": "gazetteer_matcher.response_keys.ResponseKeys.key_for",
    "جازيتير_ماتشير_ريسبونسيس_ريجيكتيون_ريسبوندير": "gazetteer_matcher.responses.RejectionResponder",
    "جازيتير_ماتشير_ريسبونسيس_ريجيكتيون_ريسبوندير_تارجيت_فراس": "gazetteer_matcher.responses.RejectionResponder.target_phrase",
    "جازيتير_ماتشير_ريسبونسيس_ريجيكتيون_ريسبوندير_ريندير": "gazetteer_matcher.responses.RejectionResponder.render",
    "جازيتير_ماتشير_ستشيماس_ينتينت_كاتالوج": "gazetteer_matcher.schemas.IntentCatalog",
    "جازيتير_ماتشير_ستشيماس_ينتينت_كاتالوج_توافيق": "gazetteer_matcher.schemas.IntentCatalog.combinations",
    "جازيتير_ماتشير_ستشيماس_ينتينت_كاتالوج_سوبورت_سوماري": "gazetteer_matcher.schemas.IntentCatalog.support_summary",
    "جازيتير_ماتشير_ستشيماس_ينتينت_كاتالوج_ينتينت_دومين": "gazetteer_matcher.schemas.IntentCatalog.intent_domain",
    "جازيتير_ماتشير_ستشيماس_ينتينت_كومبيناتيون": "gazetteer_matcher.schemas.IntentCombination",
    "جازيتير_ماتشير_فوزي_تشويك_باتش": "gazetteer_matcher.fuzzy.ChoiceBatch",
    "جازيتير_ماتشير_فوزي_تشويك_باتش_يكستراكت": "gazetteer_matcher.fuzzy.ChoiceBatch.extract",
    "جازيتير_ماتشير_فوزي_تشويك_باتش_يليجيبل_تشويسيس": "gazetteer_matcher.fuzzy.ChoiceBatch.eligible_choices",
    "جازيتير_ماتشير_فوزي_توكين_رتّب_راتيو": "gazetteer_matcher.fuzzy.token_sort_ratio",
    "جازيتير_ماتشير_فوزي_داميراو_ليفينشتين_ديستانك": "gazetteer_matcher.fuzzy.damerau_levenshtein_distance",
    "جازيتير_ماتشير_فوزي_راتيو": "gazetteer_matcher.fuzzy.ratio",
    "جازيتير_ماتشير_فوزي_طابق": "gazetteer_matcher.fuzzy.Match",
    "جازيتير_ماتشير_فوزي_ليفينشتين_ديستانك": "gazetteer_matcher.fuzzy.levenshtein_distance",
    "جازيتير_ماتشير_فوزي_ناتيف_افيلابل": "gazetteer_matcher.fuzzy.native_available",
    "جازيتير_ماتشير_فوزي_نورماليز": "gazetteer_matcher.fuzzy.normalize",
    "جازيتير_ماتشير_فوزي_يكستراكت": "gazetteer_matcher.fuzzy.extract",
    "جازيتير_ماتشير_كلي_مين": "gazetteer_matcher.cli.main",
    "جازيتير_ماتشير_ماتشير_جازيتير_ماتشير": "gazetteer_matcher.matcher.GazetteerMatcher",
    "جازيتير_ماتشير_ماتشير_جازيتير_ماتشير_تارجيت_دومين": "gazetteer_matcher.matcher.GazetteerMatcher.target_domain",
    "جازيتير_ماتشير_ماتشير_جازيتير_ماتشير_ديسبلي_اسم": "gazetteer_matcher.matcher.GazetteerMatcher.display_name",
    "جازيتير_ماتشير_ماتشير_جازيتير_ماتشير_سوبورت_سوماري": "gazetteer_matcher.matcher.GazetteerMatcher.support_summary",
    "جازيتير_ماتشير_ماتشير_جازيتير_ماتشير_ضبط_هوم": "gazetteer_matcher.matcher.GazetteerMatcher.set_home",
    "جازيتير_ماتشير_ماتشير_جازيتير_ماتشير_ينتيربريت": "gazetteer_matcher.matcher.GazetteerMatcher.interpret",
    "جازيتير_ماتشير_موديلس_اري_سبيك": "gazetteer_matcher.models.AreaSpec",
    "جازيتير_ماتشير_موديلس_تارجيت_ريفيرينك": "gazetteer_matcher.models.TargetReference",
    "جازيتير_ماتشير_موديلس_تارجيت_ريفيرينك_فور_اري": "gazetteer_matcher.models.TargetReference.for_area",
    "جازيتير_ماتشير_موديلس_تارجيت_ريفيرينك_فور_فلور": "gazetteer_matcher.models.TargetReference.for_floor",
    "جازيتير_ماتشير_موديلس_تارجيت_ريفيرينك_فور_ينتيتي": "gazetteer_matcher.models.TargetReference.for_entity",
    "جازيتير_ماتشير_موديلس_توكين": "gazetteer_matcher.models.Token",
    "جازيتير_ماتشير_موديلس_سبان": "gazetteer_matcher.models.Span",
    "جازيتير_ماتشير_موديلس_سبان_توكين_ينديكسيس": "gazetteer_matcher.models.Span.token_indexes",
    "جازيتير_ماتشير_موديلس_سلوت_خيار": "gazetteer_matcher.models.SlotOption",
    "جازيتير_ماتشير_موديلس_سيجمينت_ديبوج": "gazetteer_matcher.models.SegmentDebug",
    "جازيتير_ماتشير_موديلس_فرام_كانديدات": "gazetteer_matcher.models.FrameCandidate",
    "جازيتير_ماتشير_موديلس_فرام_كانديدات_سيمانتيك_مفتاح": "gazetteer_matcher.models.FrameCandidate.semantic_key",
    "جازيتير_ماتشير_موديلس_فلور_سبيك": "gazetteer_matcher.models.FloorSpec",
    "جازيتير_ماتشير_موديلس_كوست": "gazetteer_matcher.models.Cost",
    "جازيتير_ماتشير_موديلس_هوم": "gazetteer_matcher.models.Home",
    "جازيتير_ماتشير_موديلس_ونبويلت_كومبيناتيون": "gazetteer_matcher.models.UnbuiltCombination",
    "جازيتير_ماتشير_موديلس_ينتيتي_سبيك": "gazetteer_matcher.models.EntitySpec",
    "جازيتير_ماتشير_موديلس_ينتيربريتاتيون": "gazetteer_matcher.models.Interpretation",
}

GAZETTEER_MATCHER_CONSTS = {
}

IMPORT_MODULES = ['gazetteer_matcher', 'gazetteer_matcher.cli', 'gazetteer_matcher.config', 'gazetteer_matcher.debug', 'gazetteer_matcher.explain', 'gazetteer_matcher.fuzzy', 'gazetteer_matcher.matcher', 'gazetteer_matcher.models', 'gazetteer_matcher.numbers', 'gazetteer_matcher.response_keys', 'gazetteer_matcher.responses', 'gazetteer_matcher.schemas', 'gazetteer_matcher.tagger']
IMPORT_CHECK = r"(?<![\w.])(?:gazetteer_matcher)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GAZETTEER_MATCHER_HELP = [
    "# gazetteer_matcher - مكتبة gazetteer_matcher للغة APL",
]

_GAZETTEER_MATCHER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gazetteer_matcher_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GAZETTEER_MATCHER_CONSTS:
        return GAZETTEER_MATCHER_CONSTS[word]
    if word in GAZETTEER_MATCHER_FUNCS:
        return GAZETTEER_MATCHER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GAZETTEER_MATCHER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GAZETTEER_MATCHER_TOKEN.sub(_gazetteer_matcher_replace, text)
