# مكتبة pyhocon للغة APL

مكتبة pyhocon للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyhocon`.

## التثبيت

```
عمار مكتبة تحميل pyhocon
```

أو من داخل مشروعك:

```apl
استورد pyhocon
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyhocon`، فلازم تكون متسطبة:

```
pip install pyhocon
```

## الكلمات اللي بتضيفها

**77 عنصراً عربياً** (الدوال: 73، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيهوكون_إعداد_بارسير_NO_سوبستيتوتيون` | `pyhocon.config_parser.NO_SUBSTITUTION` | دالة |
| `بيهوكون_إعداد_بارسير_STR_سوبستيتوتيون` | `pyhocon.config_parser.STR_SUBSTITUTION` | دالة |
| `بيهوكون_إعداد_بارسير_إعداد_بارسير` | `pyhocon.config_parser.ConfigParser` | دالة |
| `بيهوكون_إعداد_بارسير_إعداد_بارسير_بارس` | `pyhocon.config_parser.ConfigParser.parse` | دالة |
| `بيهوكون_إعداد_بارسير_إعداد_بارسير_ريسولف_باكاج_مسار` | `pyhocon.config_parser.ConfigParser.resolve_package_path` | دالة |
| `بيهوكون_إعداد_بارسير_إعداد_بارسير_ريسولف_سوبستيتوتيونس` | `pyhocon.config_parser.ConfigParser.resolve_substitutions` | دالة |
| `بيهوكون_إعداد_بارسير_إعداد_بارسير_ونريسولف_سوبستيتوتيونس_إلى_قيمة` | `pyhocon.config_parser.ConfigParser.unresolve_substitutions_to_value` | دالة |
| `بيهوكون_إعداد_بارسير_إعداد_تري_بارسير` | `pyhocon.config_parser.ConfigTreeParser` | دالة |
| `بيهوكون_إعداد_بارسير_إعداد_تري_بارسير_بوست_بارس` | `pyhocon.config_parser.ConfigTreeParser.postParse` | دالة |
| `بيهوكون_إعداد_بارسير_إعداد_فاكتوري` | `pyhocon.config_parser.ConfigFactory` | دالة |
| `بيهوكون_إعداد_بارسير_إعداد_فاكتوري_بارس_URL` | `pyhocon.config_parser.ConfigFactory.parse_URL` | دالة |
| `بيهوكون_إعداد_بارسير_إعداد_فاكتوري_بارس_ملف` | `pyhocon.config_parser.ConfigFactory.parse_file` | دالة |
| `بيهوكون_إعداد_بارسير_إعداد_فاكتوري_بارس_نص` | `pyhocon.config_parser.ConfigFactory.parse_string` | دالة |
| `بيهوكون_إعداد_بارسير_إعداد_فاكتوري_فروم_قاموس` | `pyhocon.config_parser.ConfigFactory.from_dict` | دالة |
| `بيهوكون_إعداد_بارسير_افتراضي_سوبستيتوتيون` | `pyhocon.config_parser.DEFAULT_SUBSTITUTION` | دالة |
| `بيهوكون_إعداد_بارسير_ثابت_جلب_اتر` | `pyhocon.config_parser.fixed_get_attr` | دالة |
| `بيهوكون_إعداد_بارسير_جد_باكاج_ديرس` | `pyhocon.config_parser.find_package_dirs` | دالة |
| `بيهوكون_إعداد_بارسير_قائمة_بارسير` | `pyhocon.config_parser.ListParser` | دالة |
| `بيهوكون_إعداد_بارسير_قائمة_بارسير_بوست_بارس` | `pyhocon.config_parser.ListParser.postParse` | دالة |
| `بيهوكون_إعداد_بارسير_كونكاتيناتيد_قيمة_بارسير` | `pyhocon.config_parser.ConcatenatedValueParser` | دالة |
| `بيهوكون_إعداد_بارسير_كونكاتيناتيد_قيمة_بارسير_بوست_بارس` | `pyhocon.config_parser.ConcatenatedValueParser.postParse` | دالة |
| `بيهوكون_إعداد_بارسير_مانداتوري_سوبستيتوتيون` | `pyhocon.config_parser.MANDATORY_SUBSTITUTION` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري` | `pyhocon.config_tree.ConfigTree` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_اس_بلين_ورديريد_قاموس` | `pyhocon.config_tree.ConfigTree.as_plain_ordered_dict` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_اسحب` | `pyhocon.config_tree.ConfigTree.pop` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_بارس_مفتاح` | `pyhocon.config_tree.ConfigTree.parse_key` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_بوت` | `pyhocon.config_tree.ConfigTree.put` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_جلب` | `pyhocon.config_tree.ConfigTree.get` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_جلب_إعداد` | `pyhocon.config_tree.ConfigTree.get_config` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_جلب_صحيح` | `pyhocon.config_tree.ConfigTree.get_int` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_جلب_عشري` | `pyhocon.config_tree.ConfigTree.get_float` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_جلب_قائمة` | `pyhocon.config_tree.ConfigTree.get_list` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_جلب_منطقي` | `pyhocon.config_tree.ConfigTree.get_bool` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_جلب_نص` | `pyhocon.config_tree.ConfigTree.get_string` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_ريسولف` | `pyhocon.config_tree.ConfigTree.resolve` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_عناصر` | `pyhocon.config_tree.ConfigTree.items` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_ميرج_كونفيجس` | `pyhocon.config_tree.ConfigTree.merge_configs` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تري_ويث_فالباك` | `pyhocon.config_tree.ConfigTree.with_fallback` | دالة |
| `بيهوكون_إعداد_تري_إعداد_تضمين` | `pyhocon.config_tree.ConfigInclude` | دالة |
| `بيهوكون_إعداد_تري_إعداد_سوبستيتوتيون` | `pyhocon.config_tree.ConfigSubstitution` | دالة |
| `بيهوكون_إعداد_تري_إعداد_سوبستيتوتيون_راو_نص` | `pyhocon.config_tree.ConfigSubstitution.raw_str` | دالة |
| `بيهوكون_إعداد_تري_إعداد_قائمة` | `pyhocon.config_tree.ConfigList` | دالة |
| `بيهوكون_إعداد_تري_إعداد_قيم` | `pyhocon.config_tree.ConfigValues` | دالة |
| `بيهوكون_إعداد_تري_إعداد_قيم_بوت` | `pyhocon.config_tree.ConfigValues.put` | دالة |
| `بيهوكون_إعداد_تري_إعداد_قيم_ترانسفورم` | `pyhocon.config_tree.ConfigValues.transform` | دالة |
| `بيهوكون_إعداد_تري_إعداد_قيم_جلب_سوبستيتوتيونس` | `pyhocon.config_tree.ConfigValues.get_substitutions` | دالة |
| `بيهوكون_إعداد_تري_إعداد_قيم_ريكومبوت` | `pyhocon.config_tree.ConfigValues.recompute` | دالة |
| `بيهوكون_إعداد_تري_إعداد_قيم_يملك_سوبستيتوتيون` | `pyhocon.config_tree.ConfigValues.has_substitution` | دالة |
| `بيهوكون_إعداد_تري_إعداد_كوتيد_نص` | `pyhocon.config_tree.ConfigQuotedString` | دالة |
| `بيهوكون_إعداد_تري_إعداد_ونكوتيد_نص` | `pyhocon.config_tree.ConfigUnquotedString` | دالة |
| `بيهوكون_إعداد_تري_لاشيء_قيمة` | `pyhocon.config_tree.NoneValue` | دالة |
| `بيهوكون_إعداد_تري_نون_يكسيستينت_مفتاح` | `pyhocon.config_tree.NonExistentKey` | دالة |
| `بيهوكون_إعداد_تري_ونديفينيد_مفتاح` | `pyhocon.config_tree.UndefinedKey` | دالة |
| `بيهوكون_بيريود_بارسير_بارس_بيريود` | `pyhocon.period_parser.parse_period` | دالة |
| `بيهوكون_بيريود_بارسير_بيريود` | `pyhocon.period_parser.period` | دالة |
| `بيهوكون_بيريود_بارسير_جلب_بيريود_يكسبر` | `pyhocon.period_parser.get_period_expr` | دالة |
| `بيهوكون_بيريود_بارسير_كونفيرت_بيريود` | `pyhocon.period_parser.convert_period` | دالة |
| `بيهوكون_بيريود_سيرياليزير_ريلاتيف_فرق_إلى_فرق_زمني` | `pyhocon.period_serializer.relative_delta_to_timedelta` | دالة |
| `بيهوكون_بيريود_سيرياليزير_فرق_زمني_إلى_نص` | `pyhocon.period_serializer.timedelta_to_str` | دالة |
| `بيهوكون_بيريود_سيرياليزير_فرق_زمني_إلى_هوكون` | `pyhocon.period_serializer.timedelta_to_hocon` | دالة |
| `بيهوكون_بيريود_سيرياليزير_هل_فرق_زمني_ليك` | `pyhocon.period_serializer.is_timedelta_like` | دالة |
| `بيهوكون_تول_مين` | `pyhocon.tool.main` | دالة |
| `بيهوكون_كونفيرتير_HOCON_كونفيرتير` | `pyhocon.converter.HOCONConverter` | دالة |
| `بيهوكون_كونفيرتير_HOCON_كونفيرتير_إلى_بروبيرتيس` | `pyhocon.converter.HOCONConverter.to_properties` | دالة |
| `بيهوكون_كونفيرتير_HOCON_كونفيرتير_إلى_جسون` | `pyhocon.converter.HOCONConverter.to_json` | دالة |
| `بيهوكون_كونفيرتير_HOCON_كونفيرتير_إلى_هوكون` | `pyhocon.converter.HOCONConverter.to_hocon` | دالة |
| `بيهوكون_كونفيرتير_HOCON_كونفيرتير_إلى_يامل` | `pyhocon.converter.HOCONConverter.to_yaml` | دالة |
| `بيهوكون_كونفيرتير_HOCON_كونفيرتير_كونفيرت` | `pyhocon.converter.HOCONConverter.convert` | دالة |
| `بيهوكون_كونفيرتير_HOCON_كونفيرتير_كونفيرت_فروم_ملف` | `pyhocon.converter.HOCONConverter.convert_from_file` | دالة |
| `بيهوكون_يكسيبتيونس_إعداد_استثناء` | `pyhocon.exceptions.ConfigException` | دالة |
| `بيهوكون_يكسيبتيونس_إعداد_سوبستيتوتيون_استثناء` | `pyhocon.exceptions.ConfigSubstitutionException` | دالة |
| `بيهوكون_يكسيبتيونس_إعداد_ميسينج_استثناء` | `pyhocon.exceptions.ConfigMissingException` | دالة |
| `بيهوكون_يكسيبتيونس_إعداد_ورونج_نوع_استثناء` | `pyhocon.exceptions.ConfigWrongTypeException` | دالة |
| `بيهوكون_إعداد_بارسير_U_KEY_FMT` | `pyhocon.config_parser.U_KEY_FMT` | ثابت |
| `بيهوكون_إعداد_بارسير_U_KEY_SEP` | `pyhocon.config_parser.U_KEY_SEP` | ثابت |
| `بيهوكون_إعداد_تري_إعداد_تري_KEY_SEP` | `pyhocon.config_tree.ConfigTree.KEY_SEP` | ثابت |
| `بيهوكون_تول_LOG_فورمات` | `pyhocon.tool.LOG_FORMAT` | ثابت |
