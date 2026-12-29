Last updated: 2026-12-05

# مكتبة sqlvalidator للغة APL

مكتبة sqlvalidator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sqlvalidator`.

## التثبيت

```
عمار مكتبة تحميل sqlvalidator
```

أو من داخل مشروعك:

```apl
استورد sqlvalidator
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sqlvalidator`، فلازم تكون متسطبة:

```
pip install sqlvalidator
```

## الكلمات اللي بتضيفها

**144 عنصراً عربياً** (الدوال: 137، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سقلفاليداتور_جرامار_توكينيسير_إلى_توكينس` | `sqlvalidator.grammar.tokeniser.to_tokens` | دالة |
| `سقلفاليداتور_جرامار_توكينيسير_جلب_توكينس_ونتيل_كلوسينج_بارينثيسيس` | `sqlvalidator.grammar.tokeniser.get_tokens_until_closing_parenthesis` | دالة |
| `سقلفاليداتور_جرامار_توكينيسير_جلب_توكينس_ونتيل_نوت_ين` | `sqlvalidator.grammar.tokeniser.get_tokens_until_not_in` | دالة |
| `سقلفاليداتور_جرامار_توكينيسير_جلب_توكينس_ونتيل_واحد_من` | `sqlvalidator.grammar.tokeniser.get_tokens_until_one_of` | دالة |
| `سقلفاليداتور_جرامار_توكينيسير_قسّم_توكينس` | `sqlvalidator.grammar.tokeniser.split_tokens` | دالة |
| `سقلفاليداتور_جرامار_توكينيسير_قسّم_ويث_سيب` | `sqlvalidator.grammar.tokeniser.split_with_sep` | دالة |
| `سقلفاليداتور_جرامار_توكينيسير_قسّم_ويث_يسكابينج` | `sqlvalidator.grammar.tokeniser.split_with_escaping` | دالة |
| `سقلفاليداتور_جرامار_توكينيسير_لوير` | `sqlvalidator.grammar.tokeniser.lower` | دالة |
| `سقلفاليداتور_جرامار_توكينيسير_ميرج_تدفق` | `sqlvalidator.grammar.tokeniser.merge_stream` | دالة |
| `سقلفاليداتور_جرامار_سقل_اديتيون` | `sqlvalidator.grammar.sql.Addition` | دالة |
| `سقلفاليداتور_جرامار_سقل_اربط` | `sqlvalidator.grammar.sql.Join` | دالة |
| `سقلفاليداتور_جرامار_سقل_اربط_فاليدات` | `sqlvalidator.grammar.sql.Join.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_اري` | `sqlvalidator.grammar.sql.Array` | دالة |
| `سقلفاليداتور_جرامار_سقل_اري_اج_فونكتيون_استدعاء` | `sqlvalidator.grammar.sql.ArrayAggFunctionCall` | دالة |
| `سقلفاليداتور_جرامار_سقل_اريثماتيك_وبيراتور` | `sqlvalidator.grammar.sql.ArithmaticOperator` | دالة |
| `سقلفاليداتور_جرامار_سقل_الياس` | `sqlvalidator.grammar.sql.Alias` | دالة |
| `سقلفاليداتور_جرامار_سقل_الياس_ترانسفورم` | `sqlvalidator.grammar.sql.Alias.transform` | دالة |
| `سقلفاليداتور_جرامار_سقل_الياس_فاليدات` | `sqlvalidator.grammar.sql.Alias.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_اناليتيكس_كلاوس` | `sqlvalidator.grammar.sql.AnalyticsClause` | دالة |
| `سقلفاليداتور_جرامار_سقل_اناليتيكس_كلاوس_فاليدات` | `sqlvalidator.grammar.sql.AnalyticsClause.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_بارينثيسيس` | `sqlvalidator.grammar.sql.Parenthesis` | دالة |
| `سقلفاليداتور_جرامار_سقل_بارينثيسيس_فاليدات` | `sqlvalidator.grammar.sql.Parenthesis.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_بولين` | `sqlvalidator.grammar.sql.Boolean` | دالة |
| `سقلفاليداتور_جرامار_سقل_بولين_شرط` | `sqlvalidator.grammar.sql.BooleanCondition` | دالة |
| `سقلفاليداتور_جرامار_سقل_بولين_شرط_ترانسفورم` | `sqlvalidator.grammar.sql.BooleanCondition.transform` | دالة |
| `سقلفاليداتور_جرامار_سقل_بولين_شرط_فاليدات` | `sqlvalidator.grammar.sql.BooleanCondition.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_بيتويس_وبيراتيون` | `sqlvalidator.grammar.sql.BitwiseOperation` | دالة |
| `سقلفاليداتور_جرامار_سقل_تابل` | `sqlvalidator.grammar.sql.Table` | دالة |
| `سقلفاليداتور_جرامار_سقل_تاريخ_جزء_يكستراكتيون` | `sqlvalidator.grammar.sql.DatePartExtraction` | دالة |
| `سقلفاليداتور_جرامار_سقل_ترانسفورم` | `sqlvalidator.grammar.sql.transform` | دالة |
| `سقلفاليداتور_جرامار_سقل_تشينيد_كولومنس` | `sqlvalidator.grammar.sql.ChainedColumns` | دالة |
| `سقلفاليداتور_جرامار_سقل_تشينيد_كولومنس_فاليدات` | `sqlvalidator.grammar.sql.ChainedColumns.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_جمّع_حسب_كلاوس` | `sqlvalidator.grammar.sql.GroupByClause` | دالة |
| `سقلفاليداتور_جرامار_سقل_جمّع_حسب_كلاوس_فاليدات` | `sqlvalidator.grammar.sql.GroupByClause.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_حد_كلاوس` | `sqlvalidator.grammar.sql.LimitClause` | دالة |
| `سقلفاليداتور_جرامار_سقل_حد_كلاوس_فاليدات` | `sqlvalidator.grammar.sql.LimitClause.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_ريبلاك_كلاوس` | `sqlvalidator.grammar.sql.ReplaceClause` | دالة |
| `سقلفاليداتور_جرامار_سقل_ريبلاك_كلاوس_فاليدات` | `sqlvalidator.grammar.sql.ReplaceClause.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_سيليكت_ستاتيمينت` | `sqlvalidator.grammar.sql.SelectStatement` | دالة |
| `سقلفاليداتور_جرامار_سقل_سيليكت_ستاتيمينت_ترانسفورم` | `sqlvalidator.grammar.sql.SelectStatement.transform` | دالة |
| `سقلفاليداتور_جرامار_سقل_سيليكت_ستاتيمينت_فاليدات` | `sqlvalidator.grammar.sql.SelectStatement.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_سيليكت_كل_كلاوس` | `sqlvalidator.grammar.sql.SelectAllClause` | دالة |
| `سقلفاليداتور_جرامار_سقل_شرط` | `sqlvalidator.grammar.sql.Condition` | دالة |
| `سقلفاليداتور_جرامار_سقل_شرط_فاليدات` | `sqlvalidator.grammar.sql.Condition.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_عدد_فونكتيون_استدعاء` | `sqlvalidator.grammar.sql.CountFunctionCall` | دالة |
| `سقلفاليداتور_جرامار_سقل_عشري` | `sqlvalidator.grammar.sql.Float` | دالة |
| `سقلفاليداتور_جرامار_سقل_عند_كلاوس` | `sqlvalidator.grammar.sql.OnClause` | دالة |
| `سقلفاليداتور_جرامار_سقل_فهرس` | `sqlvalidator.grammar.sql.Index` | دالة |
| `سقلفاليداتور_جرامار_سقل_فونكتيون_استدعاء` | `sqlvalidator.grammar.sql.FunctionCall` | دالة |
| `سقلفاليداتور_جرامار_سقل_فونكتيون_استدعاء_فاليدات` | `sqlvalidator.grammar.sql.FunctionCall.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_فيلتيريد_فونكتيون_استدعاء` | `sqlvalidator.grammar.sql.FilteredFunctionCall` | دالة |
| `سقلفاليداتور_جرامار_سقل_فيلتيريد_فونكتيون_استدعاء_فاليدات` | `sqlvalidator.grammar.sql.FilteredFunctionCall.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_كاس` | `sqlvalidator.grammar.sql.Case` | دالة |
| `سقلفاليداتور_جرامار_سقل_كاست_فونكتيون_استدعاء` | `sqlvalidator.grammar.sql.CastFunctionCall` | دالة |
| `سقلفاليداتور_جرامار_سقل_كولومن` | `sqlvalidator.grammar.sql.Column` | دالة |
| `سقلفاليداتور_جرامار_سقل_كولومن_فاليدات` | `sqlvalidator.grammar.sql.Column.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_كومبينيد_كويريس` | `sqlvalidator.grammar.sql.CombinedQueries` | دالة |
| `سقلفاليداتور_جرامار_سقل_نافذة_فرام_كلاوس` | `sqlvalidator.grammar.sql.WindowFrameClause` | دالة |
| `سقلفاليداتور_جرامار_سقل_نص` | `sqlvalidator.grammar.sql.String` | دالة |
| `سقلفاليداتور_جرامار_سقل_نوع` | `sqlvalidator.grammar.sql.Type` | دالة |
| `سقلفاليداتور_جرامار_سقل_نول` | `sqlvalidator.grammar.sql.Null` | دالة |
| `سقلفاليداتور_جرامار_سقل_نيجاتيون` | `sqlvalidator.grammar.sql.Negation` | دالة |
| `سقلفاليداتور_جرامار_سقل_هافينج_كلاوس` | `sqlvalidator.grammar.sql.HavingClause` | دالة |
| `سقلفاليداتور_جرامار_سقل_هافينج_كلاوس_فاليدات` | `sqlvalidator.grammar.sql.HavingClause.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_وردير_حسب_عنصر` | `sqlvalidator.grammar.sql.OrderByItem` | دالة |
| `سقلفاليداتور_جرامار_سقل_وردير_حسب_عنصر_فاليدات` | `sqlvalidator.grammar.sql.OrderByItem.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_وردير_حسب_كلاوس` | `sqlvalidator.grammar.sql.OrderByClause` | دالة |
| `سقلفاليداتور_جرامار_سقل_وردير_حسب_كلاوس_ترانسفورم` | `sqlvalidator.grammar.sql.OrderByClause.transform` | دالة |
| `سقلفاليداتور_جرامار_سقل_وردير_حسب_كلاوس_فاليدات` | `sqlvalidator.grammar.sql.OrderByClause.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_وسينج_كلاوس` | `sqlvalidator.grammar.sql.UsingClause` | دالة |
| `سقلفاليداتور_جرامار_سقل_وفسيت_كلاوس` | `sqlvalidator.grammar.sql.OffsetClause` | دالة |
| `سقلفاليداتور_جرامار_سقل_وفسيت_كلاوس_فاليدات` | `sqlvalidator.grammar.sql.OffsetClause.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_ونيست` | `sqlvalidator.grammar.sql.Unnest` | دالة |
| `سقلفاليداتور_جرامار_سقل_وهير_كلاوس` | `sqlvalidator.grammar.sql.WhereClause` | دالة |
| `سقلفاليداتور_جرامار_سقل_وهير_كلاوس_ترانسفورم` | `sqlvalidator.grammar.sql.WhereClause.transform` | دالة |
| `سقلفاليداتور_جرامار_سقل_وهير_كلاوس_فاليدات` | `sqlvalidator.grammar.sql.WhereClause.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_ويث_ستاتيمينت` | `sqlvalidator.grammar.sql.WithStatement` | دالة |
| `سقلفاليداتور_جرامار_سقل_ويث_ستاتيمينت_ترانسفورم` | `sqlvalidator.grammar.sql.WithStatement.transform` | دالة |
| `سقلفاليداتور_جرامار_سقل_ويث_كويري` | `sqlvalidator.grammar.sql.WithQuery` | دالة |
| `سقلفاليداتور_جرامار_سقل_يكسبريسيون` | `sqlvalidator.grammar.sql.Expression` | دالة |
| `سقلفاليداتور_جرامار_سقل_يكسبريسيون_ريسولف_ريتورن_نوع` | `sqlvalidator.grammar.sql.Expression.resolve_return_type` | دالة |
| `سقلفاليداتور_جرامار_سقل_يكسبريسيون_فاليدات` | `sqlvalidator.grammar.sql.Expression.validate` | دالة |
| `سقلفاليداتور_جرامار_سقل_يكسيبت_كلاوس` | `sqlvalidator.grammar.sql.ExceptClause` | دالة |
| `سقلفاليداتور_جرامار_سقل_ينتيجير` | `sqlvalidator.grammar.sql.Integer` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_SQL_ستاتيمينت_بارسير` | `sqlvalidator.grammar.lexer.SQLStatementParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_SQL_ستاتيمينت_بارسير_بارس` | `sqlvalidator.grammar.lexer.SQLStatementParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_اربط_نوع_بارسير` | `sqlvalidator.grammar.lexer.JoinTypeParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_اربط_نوع_بارسير_بارس` | `sqlvalidator.grammar.lexer.JoinTypeParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_بارسينج_خطأ` | `sqlvalidator.grammar.lexer.ParsingError` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_جمّع_حسب_بارسير` | `sqlvalidator.grammar.lexer.GroupByParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_جمّع_حسب_بارسير_بارس` | `sqlvalidator.grammar.lexer.GroupByParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_حد_كلاوس_بارسير` | `sqlvalidator.grammar.lexer.LimitClauseParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_حد_كلاوس_بارسير_بارس` | `sqlvalidator.grammar.lexer.LimitClauseParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_سيليكت_ستاتيمينت_بارسير` | `sqlvalidator.grammar.lexer.SelectStatementParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_سيليكت_ستاتيمينت_بارسير_بارس` | `sqlvalidator.grammar.lexer.SelectStatementParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_ضبط_وبيراتور_نوع_بارسير` | `sqlvalidator.grammar.lexer.SetOperatorTypeParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_ضبط_وبيراتور_نوع_بارسير_بارس` | `sqlvalidator.grammar.lexer.SetOperatorTypeParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_فروم_ستاتيمينت_بارسير` | `sqlvalidator.grammar.lexer.FromStatementParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_فروم_ستاتيمينت_بارسير_بارس` | `sqlvalidator.grammar.lexer.FromStatementParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_كاس_بارسير` | `sqlvalidator.grammar.lexer.CaseParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_كاس_بارسير_بارس` | `sqlvalidator.grammar.lexer.CaseParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_نص_بارسير` | `sqlvalidator.grammar.lexer.StringParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_نص_بارسير_بارس` | `sqlvalidator.grammar.lexer.StringParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_هافينج_كلاوس_بارسير` | `sqlvalidator.grammar.lexer.HavingClauseParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_هافينج_كلاوس_بارسير_بارس` | `sqlvalidator.grammar.lexer.HavingClauseParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_وردير_حسب_بارسير` | `sqlvalidator.grammar.lexer.OrderByParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_وردير_حسب_بارسير_بارس` | `sqlvalidator.grammar.lexer.OrderByParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_وردير_حسب_عنصر_بارسير` | `sqlvalidator.grammar.lexer.OrderByItemParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_وردير_حسب_عنصر_بارسير_بارس` | `sqlvalidator.grammar.lexer.OrderByItemParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_وفسيت_كلاوس_بارسير` | `sqlvalidator.grammar.lexer.OffsetClauseParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_وفسيت_كلاوس_بارسير_بارس` | `sqlvalidator.grammar.lexer.OffsetClauseParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_ونيست_بارسير` | `sqlvalidator.grammar.lexer.UnnestParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_ونيست_بارسير_بارس` | `sqlvalidator.grammar.lexer.UnnestParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_وهير_كلاوس_بارسير` | `sqlvalidator.grammar.lexer.WhereClauseParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_وهير_كلاوس_بارسير_بارس` | `sqlvalidator.grammar.lexer.WhereClauseParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_ويث_ستاتيمينت_بارسير` | `sqlvalidator.grammar.lexer.WithStatementParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_ويث_ستاتيمينت_بارسير_بارس` | `sqlvalidator.grammar.lexer.WithStatementParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_يكسبريسيون_بارسير` | `sqlvalidator.grammar.lexer.ExpressionParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_يكسبريسيون_بارسير_بارس` | `sqlvalidator.grammar.lexer.ExpressionParser.parse` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_يكسبريسيون_قائمة_بارسير` | `sqlvalidator.grammar.lexer.ExpressionListParser` | دالة |
| `سقلفاليداتور_جرامار_ليكسير_يكسبريسيون_قائمة_بارسير_بارس` | `sqlvalidator.grammar.lexer.ExpressionListParser.parse` | دالة |
| `سقلفاليداتور_سقل_فاليداتور_SQL_كويري` | `sqlvalidator.sql_validator.SQLQuery` | دالة |
| `سقلفاليداتور_سقل_فاليداتور_SQL_كويري_فورمات` | `sqlvalidator.sql_validator.SQLQuery.format` | دالة |
| `سقلفاليداتور_سقل_فاليداتور_SQL_كويري_هل_فاليد` | `sqlvalidator.sql_validator.SQLQuery.is_valid` | دالة |
| `سقلفاليداتور_سقل_فاليداتور_بارس` | `sqlvalidator.sql_validator.parse` | دالة |
| `سقلفاليداتور_سقل_فورماتير_فورمات_سقل` | `sqlvalidator.sql_formatter.format_sql` | دالة |
| `سقلفاليداتور_ملف_هاندلير_اناليس_دير` | `sqlvalidator.file_handler.analyse_dir` | دالة |
| `سقلفاليداتور_ملف_هاندلير_اناليس_ملف` | `sqlvalidator.file_handler.analyse_file` | دالة |
| `سقلفاليداتور_ملف_هاندلير_برينت_فاليداتيون_سوماري` | `sqlvalidator.file_handler.print_validation_summary` | دالة |
| `سقلفاليداتور_ملف_هاندلير_برينت_فورمات_سوماري` | `sqlvalidator.file_handler.print_format_summary` | دالة |
| `سقلفاليداتور_ملف_هاندلير_كومبوت_ملف_كونتينت` | `sqlvalidator.file_handler.compute_file_content` | دالة |
| `سقلفاليداتور_ملف_هاندلير_هاندل_سقل_نص` | `sqlvalidator.file_handler.handle_sql_string` | دالة |
| `سقلفاليداتور_ملف_هاندلير_هاندل_واحد_ينبوت` | `sqlvalidator.file_handler.handle_one_input` | دالة |
| `سقلفاليداتور_ملف_هاندلير_هاندل_ينبوتس` | `sqlvalidator.file_handler.handle_inputs` | دالة |
| `سقلفاليداتور_ملف_هاندلير_هل_سيليكت_نص` | `sqlvalidator.file_handler.is_select_string` | دالة |
| `سقلفاليداتور_ملف_هاندلير_ينبوت_SQL_اناليس_معلومات` | `sqlvalidator.file_handler.InputSQLAnalyseInfo` | دالة |
| `سقلفاليداتور_ملف_هاندلير_ينبوت_SQL_اناليس_معلومات_حدّث` | `sqlvalidator.file_handler.InputSQLAnalyseInfo.update` | دالة |
| `سقلفاليداتور_جرامار_سقل_افتراضي_LINE_طول` | `sqlvalidator.grammar.sql.DEFAULT_LINE_LENGTH` | ثابت |
| `سقلفاليداتور_جرامار_سقل_ريبلاك_كلاوس_كيورد` | `sqlvalidator.grammar.sql.ReplaceClause.KEYWORD` | ثابت |
| `سقلفاليداتور_جرامار_سقل_سيليكت_كل_كلاوس_كيورد` | `sqlvalidator.grammar.sql.SelectAllClause.KEYWORD` | ثابت |
| `سقلفاليداتور_جرامار_سقل_نيجاتيون_محمول` | `sqlvalidator.grammar.sql.Negation.PREDICATE` | ثابت |
| `سقلفاليداتور_جرامار_سقل_يكسيبت_كلاوس_كيورد` | `sqlvalidator.grammar.sql.ExceptClause.KEYWORD` | ثابت |
| `سقلفاليداتور_ملف_هاندلير_NO_سقلفاليداتيون_كومينت` | `sqlvalidator.file_handler.NO_SQLVALIDATION_COMMENT` | ثابت |
| `سقلفاليداتور_ملف_هاندلير_NO_سقلفورمات_كومينت` | `sqlvalidator.file_handler.NO_SQLFORMAT_COMMENT` | ثابت |
