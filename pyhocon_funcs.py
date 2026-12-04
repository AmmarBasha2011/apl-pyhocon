"""مولّد تلقائياً — مكتبة pyhocon لـ APL.

مكتبة pyhocon للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyhocon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYHOCON_FUNCS = {
    "بيهوكون_إعداد_بارسير_NO_سوبستيتوتيون": "pyhocon.config_parser.NO_SUBSTITUTION",
    "بيهوكون_إعداد_بارسير_STR_سوبستيتوتيون": "pyhocon.config_parser.STR_SUBSTITUTION",
    "بيهوكون_إعداد_بارسير_إعداد_بارسير": "pyhocon.config_parser.ConfigParser",
    "بيهوكون_إعداد_بارسير_إعداد_بارسير_بارس": "pyhocon.config_parser.ConfigParser.parse",
    "بيهوكون_إعداد_بارسير_إعداد_بارسير_ريسولف_باكاج_مسار": "pyhocon.config_parser.ConfigParser.resolve_package_path",
    "بيهوكون_إعداد_بارسير_إعداد_بارسير_ريسولف_سوبستيتوتيونس": "pyhocon.config_parser.ConfigParser.resolve_substitutions",
    "بيهوكون_إعداد_بارسير_إعداد_بارسير_ونريسولف_سوبستيتوتيونس_إلى_قيمة": "pyhocon.config_parser.ConfigParser.unresolve_substitutions_to_value",
    "بيهوكون_إعداد_بارسير_إعداد_تري_بارسير": "pyhocon.config_parser.ConfigTreeParser",
    "بيهوكون_إعداد_بارسير_إعداد_تري_بارسير_بوست_بارس": "pyhocon.config_parser.ConfigTreeParser.postParse",
    "بيهوكون_إعداد_بارسير_إعداد_فاكتوري": "pyhocon.config_parser.ConfigFactory",
    "بيهوكون_إعداد_بارسير_إعداد_فاكتوري_بارس_URL": "pyhocon.config_parser.ConfigFactory.parse_URL",
    "بيهوكون_إعداد_بارسير_إعداد_فاكتوري_بارس_ملف": "pyhocon.config_parser.ConfigFactory.parse_file",
    "بيهوكون_إعداد_بارسير_إعداد_فاكتوري_بارس_نص": "pyhocon.config_parser.ConfigFactory.parse_string",
    "بيهوكون_إعداد_بارسير_إعداد_فاكتوري_فروم_قاموس": "pyhocon.config_parser.ConfigFactory.from_dict",
    "بيهوكون_إعداد_بارسير_افتراضي_سوبستيتوتيون": "pyhocon.config_parser.DEFAULT_SUBSTITUTION",
    "بيهوكون_إعداد_بارسير_ثابت_جلب_اتر": "pyhocon.config_parser.fixed_get_attr",
    "بيهوكون_إعداد_بارسير_جد_باكاج_ديرس": "pyhocon.config_parser.find_package_dirs",
    "بيهوكون_إعداد_بارسير_قائمة_بارسير": "pyhocon.config_parser.ListParser",
    "بيهوكون_إعداد_بارسير_قائمة_بارسير_بوست_بارس": "pyhocon.config_parser.ListParser.postParse",
    "بيهوكون_إعداد_بارسير_كونكاتيناتيد_قيمة_بارسير": "pyhocon.config_parser.ConcatenatedValueParser",
    "بيهوكون_إعداد_بارسير_كونكاتيناتيد_قيمة_بارسير_بوست_بارس": "pyhocon.config_parser.ConcatenatedValueParser.postParse",
    "بيهوكون_إعداد_بارسير_مانداتوري_سوبستيتوتيون": "pyhocon.config_parser.MANDATORY_SUBSTITUTION",
    "بيهوكون_إعداد_تري_إعداد_تري": "pyhocon.config_tree.ConfigTree",
    "بيهوكون_إعداد_تري_إعداد_تري_اس_بلين_ورديريد_قاموس": "pyhocon.config_tree.ConfigTree.as_plain_ordered_dict",
    "بيهوكون_إعداد_تري_إعداد_تري_اسحب": "pyhocon.config_tree.ConfigTree.pop",
    "بيهوكون_إعداد_تري_إعداد_تري_بارس_مفتاح": "pyhocon.config_tree.ConfigTree.parse_key",
    "بيهوكون_إعداد_تري_إعداد_تري_بوت": "pyhocon.config_tree.ConfigTree.put",
    "بيهوكون_إعداد_تري_إعداد_تري_جلب": "pyhocon.config_tree.ConfigTree.get",
    "بيهوكون_إعداد_تري_إعداد_تري_جلب_إعداد": "pyhocon.config_tree.ConfigTree.get_config",
    "بيهوكون_إعداد_تري_إعداد_تري_جلب_صحيح": "pyhocon.config_tree.ConfigTree.get_int",
    "بيهوكون_إعداد_تري_إعداد_تري_جلب_عشري": "pyhocon.config_tree.ConfigTree.get_float",
    "بيهوكون_إعداد_تري_إعداد_تري_جلب_قائمة": "pyhocon.config_tree.ConfigTree.get_list",
    "بيهوكون_إعداد_تري_إعداد_تري_جلب_منطقي": "pyhocon.config_tree.ConfigTree.get_bool",
    "بيهوكون_إعداد_تري_إعداد_تري_جلب_نص": "pyhocon.config_tree.ConfigTree.get_string",
    "بيهوكون_إعداد_تري_إعداد_تري_ريسولف": "pyhocon.config_tree.ConfigTree.resolve",
    "بيهوكون_إعداد_تري_إعداد_تري_عناصر": "pyhocon.config_tree.ConfigTree.items",
    "بيهوكون_إعداد_تري_إعداد_تري_ميرج_كونفيجس": "pyhocon.config_tree.ConfigTree.merge_configs",
    "بيهوكون_إعداد_تري_إعداد_تري_ويث_فالباك": "pyhocon.config_tree.ConfigTree.with_fallback",
    "بيهوكون_إعداد_تري_إعداد_تضمين": "pyhocon.config_tree.ConfigInclude",
    "بيهوكون_إعداد_تري_إعداد_سوبستيتوتيون": "pyhocon.config_tree.ConfigSubstitution",
    "بيهوكون_إعداد_تري_إعداد_سوبستيتوتيون_راو_نص": "pyhocon.config_tree.ConfigSubstitution.raw_str",
    "بيهوكون_إعداد_تري_إعداد_قائمة": "pyhocon.config_tree.ConfigList",
    "بيهوكون_إعداد_تري_إعداد_قيم": "pyhocon.config_tree.ConfigValues",
    "بيهوكون_إعداد_تري_إعداد_قيم_بوت": "pyhocon.config_tree.ConfigValues.put",
    "بيهوكون_إعداد_تري_إعداد_قيم_ترانسفورم": "pyhocon.config_tree.ConfigValues.transform",
    "بيهوكون_إعداد_تري_إعداد_قيم_جلب_سوبستيتوتيونس": "pyhocon.config_tree.ConfigValues.get_substitutions",
    "بيهوكون_إعداد_تري_إعداد_قيم_ريكومبوت": "pyhocon.config_tree.ConfigValues.recompute",
    "بيهوكون_إعداد_تري_إعداد_قيم_يملك_سوبستيتوتيون": "pyhocon.config_tree.ConfigValues.has_substitution",
    "بيهوكون_إعداد_تري_إعداد_كوتيد_نص": "pyhocon.config_tree.ConfigQuotedString",
    "بيهوكون_إعداد_تري_إعداد_ونكوتيد_نص": "pyhocon.config_tree.ConfigUnquotedString",
    "بيهوكون_إعداد_تري_لاشيء_قيمة": "pyhocon.config_tree.NoneValue",
    "بيهوكون_إعداد_تري_نون_يكسيستينت_مفتاح": "pyhocon.config_tree.NonExistentKey",
    "بيهوكون_إعداد_تري_ونديفينيد_مفتاح": "pyhocon.config_tree.UndefinedKey",
    "بيهوكون_بيريود_بارسير_بارس_بيريود": "pyhocon.period_parser.parse_period",
    "بيهوكون_بيريود_بارسير_بيريود": "pyhocon.period_parser.period",
    "بيهوكون_بيريود_بارسير_جلب_بيريود_يكسبر": "pyhocon.period_parser.get_period_expr",
    "بيهوكون_بيريود_بارسير_كونفيرت_بيريود": "pyhocon.period_parser.convert_period",
    "بيهوكون_بيريود_سيرياليزير_ريلاتيف_فرق_إلى_فرق_زمني": "pyhocon.period_serializer.relative_delta_to_timedelta",
    "بيهوكون_بيريود_سيرياليزير_فرق_زمني_إلى_نص": "pyhocon.period_serializer.timedelta_to_str",
    "بيهوكون_بيريود_سيرياليزير_فرق_زمني_إلى_هوكون": "pyhocon.period_serializer.timedelta_to_hocon",
    "بيهوكون_بيريود_سيرياليزير_هل_فرق_زمني_ليك": "pyhocon.period_serializer.is_timedelta_like",
    "بيهوكون_تول_مين": "pyhocon.tool.main",
    "بيهوكون_كونفيرتير_HOCON_كونفيرتير": "pyhocon.converter.HOCONConverter",
    "بيهوكون_كونفيرتير_HOCON_كونفيرتير_إلى_بروبيرتيس": "pyhocon.converter.HOCONConverter.to_properties",
    "بيهوكون_كونفيرتير_HOCON_كونفيرتير_إلى_جسون": "pyhocon.converter.HOCONConverter.to_json",
    "بيهوكون_كونفيرتير_HOCON_كونفيرتير_إلى_هوكون": "pyhocon.converter.HOCONConverter.to_hocon",
    "بيهوكون_كونفيرتير_HOCON_كونفيرتير_إلى_يامل": "pyhocon.converter.HOCONConverter.to_yaml",
    "بيهوكون_كونفيرتير_HOCON_كونفيرتير_كونفيرت": "pyhocon.converter.HOCONConverter.convert",
    "بيهوكون_كونفيرتير_HOCON_كونفيرتير_كونفيرت_فروم_ملف": "pyhocon.converter.HOCONConverter.convert_from_file",
    "بيهوكون_يكسيبتيونس_إعداد_استثناء": "pyhocon.exceptions.ConfigException",
    "بيهوكون_يكسيبتيونس_إعداد_سوبستيتوتيون_استثناء": "pyhocon.exceptions.ConfigSubstitutionException",
    "بيهوكون_يكسيبتيونس_إعداد_ميسينج_استثناء": "pyhocon.exceptions.ConfigMissingException",
    "بيهوكون_يكسيبتيونس_إعداد_ورونج_نوع_استثناء": "pyhocon.exceptions.ConfigWrongTypeException",
}

PYHOCON_CONSTS = {
    "بيهوكون_إعداد_بارسير_U_KEY_FMT": "pyhocon.config_parser.U_KEY_FMT",
    "بيهوكون_إعداد_بارسير_U_KEY_SEP": "pyhocon.config_parser.U_KEY_SEP",
    "بيهوكون_إعداد_تري_إعداد_تري_KEY_SEP": "pyhocon.config_tree.ConfigTree.KEY_SEP",
    "بيهوكون_تول_LOG_فورمات": "pyhocon.tool.LOG_FORMAT",
}

IMPORT_MODULES = ['pyhocon', 'pyhocon.config_parser', 'pyhocon.config_tree', 'pyhocon.converter', 'pyhocon.exceptions', 'pyhocon.period_parser', 'pyhocon.period_serializer', 'pyhocon.tool']
IMPORT_CHECK = r"(?<![\w.])(?:pyhocon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYHOCON_HELP = [
    "# pyhocon - مكتبة pyhocon للغة APL",
]

_PYHOCON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyhocon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYHOCON_CONSTS:
        return PYHOCON_CONSTS[word]
    if word in PYHOCON_FUNCS:
        return PYHOCON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYHOCON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYHOCON_TOKEN.sub(_pyhocon_replace, text)
