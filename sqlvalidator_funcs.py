"""مولّد تلقائياً — مكتبة sqlvalidator لـ APL.

مكتبة sqlvalidator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlvalidator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLVALIDATOR_FUNCS = {
    "سقلفاليداتور_جرامار_توكينيسير_إلى_توكينس": "sqlvalidator.grammar.tokeniser.to_tokens",
    "سقلفاليداتور_جرامار_توكينيسير_جلب_توكينس_ونتيل_كلوسينج_بارينثيسيس": "sqlvalidator.grammar.tokeniser.get_tokens_until_closing_parenthesis",
    "سقلفاليداتور_جرامار_توكينيسير_جلب_توكينس_ونتيل_نوت_ين": "sqlvalidator.grammar.tokeniser.get_tokens_until_not_in",
    "سقلفاليداتور_جرامار_توكينيسير_جلب_توكينس_ونتيل_واحد_من": "sqlvalidator.grammar.tokeniser.get_tokens_until_one_of",
    "سقلفاليداتور_جرامار_توكينيسير_قسّم_توكينس": "sqlvalidator.grammar.tokeniser.split_tokens",
    "سقلفاليداتور_جرامار_توكينيسير_قسّم_ويث_سيب": "sqlvalidator.grammar.tokeniser.split_with_sep",
    "سقلفاليداتور_جرامار_توكينيسير_قسّم_ويث_يسكابينج": "sqlvalidator.grammar.tokeniser.split_with_escaping",
    "سقلفاليداتور_جرامار_توكينيسير_لوير": "sqlvalidator.grammar.tokeniser.lower",
    "سقلفاليداتور_جرامار_توكينيسير_ميرج_تدفق": "sqlvalidator.grammar.tokeniser.merge_stream",
    "سقلفاليداتور_جرامار_سقل_اديتيون": "sqlvalidator.grammar.sql.Addition",
    "سقلفاليداتور_جرامار_سقل_اربط": "sqlvalidator.grammar.sql.Join",
    "سقلفاليداتور_جرامار_سقل_اربط_فاليدات": "sqlvalidator.grammar.sql.Join.validate",
    "سقلفاليداتور_جرامار_سقل_اري": "sqlvalidator.grammar.sql.Array",
    "سقلفاليداتور_جرامار_سقل_اري_اج_فونكتيون_استدعاء": "sqlvalidator.grammar.sql.ArrayAggFunctionCall",
    "سقلفاليداتور_جرامار_سقل_اريثماتيك_وبيراتور": "sqlvalidator.grammar.sql.ArithmaticOperator",
    "سقلفاليداتور_جرامار_سقل_الياس": "sqlvalidator.grammar.sql.Alias",
    "سقلفاليداتور_جرامار_سقل_الياس_ترانسفورم": "sqlvalidator.grammar.sql.Alias.transform",
    "سقلفاليداتور_جرامار_سقل_الياس_فاليدات": "sqlvalidator.grammar.sql.Alias.validate",
    "سقلفاليداتور_جرامار_سقل_اناليتيكس_كلاوس": "sqlvalidator.grammar.sql.AnalyticsClause",
    "سقلفاليداتور_جرامار_سقل_اناليتيكس_كلاوس_فاليدات": "sqlvalidator.grammar.sql.AnalyticsClause.validate",
    "سقلفاليداتور_جرامار_سقل_بارينثيسيس": "sqlvalidator.grammar.sql.Parenthesis",
    "سقلفاليداتور_جرامار_سقل_بارينثيسيس_فاليدات": "sqlvalidator.grammar.sql.Parenthesis.validate",
    "سقلفاليداتور_جرامار_سقل_بولين": "sqlvalidator.grammar.sql.Boolean",
    "سقلفاليداتور_جرامار_سقل_بولين_شرط": "sqlvalidator.grammar.sql.BooleanCondition",
    "سقلفاليداتور_جرامار_سقل_بولين_شرط_ترانسفورم": "sqlvalidator.grammar.sql.BooleanCondition.transform",
    "سقلفاليداتور_جرامار_سقل_بولين_شرط_فاليدات": "sqlvalidator.grammar.sql.BooleanCondition.validate",
    "سقلفاليداتور_جرامار_سقل_بيتويس_وبيراتيون": "sqlvalidator.grammar.sql.BitwiseOperation",
    "سقلفاليداتور_جرامار_سقل_تابل": "sqlvalidator.grammar.sql.Table",
    "سقلفاليداتور_جرامار_سقل_تاريخ_جزء_يكستراكتيون": "sqlvalidator.grammar.sql.DatePartExtraction",
    "سقلفاليداتور_جرامار_سقل_ترانسفورم": "sqlvalidator.grammar.sql.transform",
    "سقلفاليداتور_جرامار_سقل_تشينيد_كولومنس": "sqlvalidator.grammar.sql.ChainedColumns",
    "سقلفاليداتور_جرامار_سقل_تشينيد_كولومنس_فاليدات": "sqlvalidator.grammar.sql.ChainedColumns.validate",
    "سقلفاليداتور_جرامار_سقل_جمّع_حسب_كلاوس": "sqlvalidator.grammar.sql.GroupByClause",
    "سقلفاليداتور_جرامار_سقل_جمّع_حسب_كلاوس_فاليدات": "sqlvalidator.grammar.sql.GroupByClause.validate",
    "سقلفاليداتور_جرامار_سقل_حد_كلاوس": "sqlvalidator.grammar.sql.LimitClause",
    "سقلفاليداتور_جرامار_سقل_حد_كلاوس_فاليدات": "sqlvalidator.grammar.sql.LimitClause.validate",
    "سقلفاليداتور_جرامار_سقل_ريبلاك_كلاوس": "sqlvalidator.grammar.sql.ReplaceClause",
    "سقلفاليداتور_جرامار_سقل_ريبلاك_كلاوس_فاليدات": "sqlvalidator.grammar.sql.ReplaceClause.validate",
    "سقلفاليداتور_جرامار_سقل_سيليكت_ستاتيمينت": "sqlvalidator.grammar.sql.SelectStatement",
    "سقلفاليداتور_جرامار_سقل_سيليكت_ستاتيمينت_ترانسفورم": "sqlvalidator.grammar.sql.SelectStatement.transform",
    "سقلفاليداتور_جرامار_سقل_سيليكت_ستاتيمينت_فاليدات": "sqlvalidator.grammar.sql.SelectStatement.validate",
    "سقلفاليداتور_جرامار_سقل_سيليكت_كل_كلاوس": "sqlvalidator.grammar.sql.SelectAllClause",
    "سقلفاليداتور_جرامار_سقل_شرط": "sqlvalidator.grammar.sql.Condition",
    "سقلفاليداتور_جرامار_سقل_شرط_فاليدات": "sqlvalidator.grammar.sql.Condition.validate",
    "سقلفاليداتور_جرامار_سقل_عدد_فونكتيون_استدعاء": "sqlvalidator.grammar.sql.CountFunctionCall",
    "سقلفاليداتور_جرامار_سقل_عشري": "sqlvalidator.grammar.sql.Float",
    "سقلفاليداتور_جرامار_سقل_عند_كلاوس": "sqlvalidator.grammar.sql.OnClause",
    "سقلفاليداتور_جرامار_سقل_فهرس": "sqlvalidator.grammar.sql.Index",
    "سقلفاليداتور_جرامار_سقل_فونكتيون_استدعاء": "sqlvalidator.grammar.sql.FunctionCall",
    "سقلفاليداتور_جرامار_سقل_فونكتيون_استدعاء_فاليدات": "sqlvalidator.grammar.sql.FunctionCall.validate",
    "سقلفاليداتور_جرامار_سقل_فيلتيريد_فونكتيون_استدعاء": "sqlvalidator.grammar.sql.FilteredFunctionCall",
    "سقلفاليداتور_جرامار_سقل_فيلتيريد_فونكتيون_استدعاء_فاليدات": "sqlvalidator.grammar.sql.FilteredFunctionCall.validate",
    "سقلفاليداتور_جرامار_سقل_كاس": "sqlvalidator.grammar.sql.Case",
    "سقلفاليداتور_جرامار_سقل_كاست_فونكتيون_استدعاء": "sqlvalidator.grammar.sql.CastFunctionCall",
    "سقلفاليداتور_جرامار_سقل_كولومن": "sqlvalidator.grammar.sql.Column",
    "سقلفاليداتور_جرامار_سقل_كولومن_فاليدات": "sqlvalidator.grammar.sql.Column.validate",
    "سقلفاليداتور_جرامار_سقل_كومبينيد_كويريس": "sqlvalidator.grammar.sql.CombinedQueries",
    "سقلفاليداتور_جرامار_سقل_نافذة_فرام_كلاوس": "sqlvalidator.grammar.sql.WindowFrameClause",
    "سقلفاليداتور_جرامار_سقل_نص": "sqlvalidator.grammar.sql.String",
    "سقلفاليداتور_جرامار_سقل_نوع": "sqlvalidator.grammar.sql.Type",
    "سقلفاليداتور_جرامار_سقل_نول": "sqlvalidator.grammar.sql.Null",
    "سقلفاليداتور_جرامار_سقل_نيجاتيون": "sqlvalidator.grammar.sql.Negation",
    "سقلفاليداتور_جرامار_سقل_هافينج_كلاوس": "sqlvalidator.grammar.sql.HavingClause",
    "سقلفاليداتور_جرامار_سقل_هافينج_كلاوس_فاليدات": "sqlvalidator.grammar.sql.HavingClause.validate",
    "سقلفاليداتور_جرامار_سقل_وردير_حسب_عنصر": "sqlvalidator.grammar.sql.OrderByItem",
    "سقلفاليداتور_جرامار_سقل_وردير_حسب_عنصر_فاليدات": "sqlvalidator.grammar.sql.OrderByItem.validate",
    "سقلفاليداتور_جرامار_سقل_وردير_حسب_كلاوس": "sqlvalidator.grammar.sql.OrderByClause",
    "سقلفاليداتور_جرامار_سقل_وردير_حسب_كلاوس_ترانسفورم": "sqlvalidator.grammar.sql.OrderByClause.transform",
    "سقلفاليداتور_جرامار_سقل_وردير_حسب_كلاوس_فاليدات": "sqlvalidator.grammar.sql.OrderByClause.validate",
    "سقلفاليداتور_جرامار_سقل_وسينج_كلاوس": "sqlvalidator.grammar.sql.UsingClause",
    "سقلفاليداتور_جرامار_سقل_وفسيت_كلاوس": "sqlvalidator.grammar.sql.OffsetClause",
    "سقلفاليداتور_جرامار_سقل_وفسيت_كلاوس_فاليدات": "sqlvalidator.grammar.sql.OffsetClause.validate",
    "سقلفاليداتور_جرامار_سقل_ونيست": "sqlvalidator.grammar.sql.Unnest",
    "سقلفاليداتور_جرامار_سقل_وهير_كلاوس": "sqlvalidator.grammar.sql.WhereClause",
    "سقلفاليداتور_جرامار_سقل_وهير_كلاوس_ترانسفورم": "sqlvalidator.grammar.sql.WhereClause.transform",
    "سقلفاليداتور_جرامار_سقل_وهير_كلاوس_فاليدات": "sqlvalidator.grammar.sql.WhereClause.validate",
    "سقلفاليداتور_جرامار_سقل_ويث_ستاتيمينت": "sqlvalidator.grammar.sql.WithStatement",
    "سقلفاليداتور_جرامار_سقل_ويث_ستاتيمينت_ترانسفورم": "sqlvalidator.grammar.sql.WithStatement.transform",
    "سقلفاليداتور_جرامار_سقل_ويث_كويري": "sqlvalidator.grammar.sql.WithQuery",
    "سقلفاليداتور_جرامار_سقل_يكسبريسيون": "sqlvalidator.grammar.sql.Expression",
    "سقلفاليداتور_جرامار_سقل_يكسبريسيون_ريسولف_ريتورن_نوع": "sqlvalidator.grammar.sql.Expression.resolve_return_type",
    "سقلفاليداتور_جرامار_سقل_يكسبريسيون_فاليدات": "sqlvalidator.grammar.sql.Expression.validate",
    "سقلفاليداتور_جرامار_سقل_يكسيبت_كلاوس": "sqlvalidator.grammar.sql.ExceptClause",
    "سقلفاليداتور_جرامار_سقل_ينتيجير": "sqlvalidator.grammar.sql.Integer",
    "سقلفاليداتور_جرامار_ليكسير_SQL_ستاتيمينت_بارسير": "sqlvalidator.grammar.lexer.SQLStatementParser",
    "سقلفاليداتور_جرامار_ليكسير_SQL_ستاتيمينت_بارسير_بارس": "sqlvalidator.grammar.lexer.SQLStatementParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_اربط_نوع_بارسير": "sqlvalidator.grammar.lexer.JoinTypeParser",
    "سقلفاليداتور_جرامار_ليكسير_اربط_نوع_بارسير_بارس": "sqlvalidator.grammar.lexer.JoinTypeParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_بارسينج_خطأ": "sqlvalidator.grammar.lexer.ParsingError",
    "سقلفاليداتور_جرامار_ليكسير_جمّع_حسب_بارسير": "sqlvalidator.grammar.lexer.GroupByParser",
    "سقلفاليداتور_جرامار_ليكسير_جمّع_حسب_بارسير_بارس": "sqlvalidator.grammar.lexer.GroupByParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_حد_كلاوس_بارسير": "sqlvalidator.grammar.lexer.LimitClauseParser",
    "سقلفاليداتور_جرامار_ليكسير_حد_كلاوس_بارسير_بارس": "sqlvalidator.grammar.lexer.LimitClauseParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_سيليكت_ستاتيمينت_بارسير": "sqlvalidator.grammar.lexer.SelectStatementParser",
    "سقلفاليداتور_جرامار_ليكسير_سيليكت_ستاتيمينت_بارسير_بارس": "sqlvalidator.grammar.lexer.SelectStatementParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_ضبط_وبيراتور_نوع_بارسير": "sqlvalidator.grammar.lexer.SetOperatorTypeParser",
    "سقلفاليداتور_جرامار_ليكسير_ضبط_وبيراتور_نوع_بارسير_بارس": "sqlvalidator.grammar.lexer.SetOperatorTypeParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_فروم_ستاتيمينت_بارسير": "sqlvalidator.grammar.lexer.FromStatementParser",
    "سقلفاليداتور_جرامار_ليكسير_فروم_ستاتيمينت_بارسير_بارس": "sqlvalidator.grammar.lexer.FromStatementParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_كاس_بارسير": "sqlvalidator.grammar.lexer.CaseParser",
    "سقلفاليداتور_جرامار_ليكسير_كاس_بارسير_بارس": "sqlvalidator.grammar.lexer.CaseParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_نص_بارسير": "sqlvalidator.grammar.lexer.StringParser",
    "سقلفاليداتور_جرامار_ليكسير_نص_بارسير_بارس": "sqlvalidator.grammar.lexer.StringParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_هافينج_كلاوس_بارسير": "sqlvalidator.grammar.lexer.HavingClauseParser",
    "سقلفاليداتور_جرامار_ليكسير_هافينج_كلاوس_بارسير_بارس": "sqlvalidator.grammar.lexer.HavingClauseParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_وردير_حسب_بارسير": "sqlvalidator.grammar.lexer.OrderByParser",
    "سقلفاليداتور_جرامار_ليكسير_وردير_حسب_بارسير_بارس": "sqlvalidator.grammar.lexer.OrderByParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_وردير_حسب_عنصر_بارسير": "sqlvalidator.grammar.lexer.OrderByItemParser",
    "سقلفاليداتور_جرامار_ليكسير_وردير_حسب_عنصر_بارسير_بارس": "sqlvalidator.grammar.lexer.OrderByItemParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_وفسيت_كلاوس_بارسير": "sqlvalidator.grammar.lexer.OffsetClauseParser",
    "سقلفاليداتور_جرامار_ليكسير_وفسيت_كلاوس_بارسير_بارس": "sqlvalidator.grammar.lexer.OffsetClauseParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_ونيست_بارسير": "sqlvalidator.grammar.lexer.UnnestParser",
    "سقلفاليداتور_جرامار_ليكسير_ونيست_بارسير_بارس": "sqlvalidator.grammar.lexer.UnnestParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_وهير_كلاوس_بارسير": "sqlvalidator.grammar.lexer.WhereClauseParser",
    "سقلفاليداتور_جرامار_ليكسير_وهير_كلاوس_بارسير_بارس": "sqlvalidator.grammar.lexer.WhereClauseParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_ويث_ستاتيمينت_بارسير": "sqlvalidator.grammar.lexer.WithStatementParser",
    "سقلفاليداتور_جرامار_ليكسير_ويث_ستاتيمينت_بارسير_بارس": "sqlvalidator.grammar.lexer.WithStatementParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_يكسبريسيون_بارسير": "sqlvalidator.grammar.lexer.ExpressionParser",
    "سقلفاليداتور_جرامار_ليكسير_يكسبريسيون_بارسير_بارس": "sqlvalidator.grammar.lexer.ExpressionParser.parse",
    "سقلفاليداتور_جرامار_ليكسير_يكسبريسيون_قائمة_بارسير": "sqlvalidator.grammar.lexer.ExpressionListParser",
    "سقلفاليداتور_جرامار_ليكسير_يكسبريسيون_قائمة_بارسير_بارس": "sqlvalidator.grammar.lexer.ExpressionListParser.parse",
    "سقلفاليداتور_سقل_فاليداتور_SQL_كويري": "sqlvalidator.sql_validator.SQLQuery",
    "سقلفاليداتور_سقل_فاليداتور_SQL_كويري_فورمات": "sqlvalidator.sql_validator.SQLQuery.format",
    "سقلفاليداتور_سقل_فاليداتور_SQL_كويري_هل_فاليد": "sqlvalidator.sql_validator.SQLQuery.is_valid",
    "سقلفاليداتور_سقل_فاليداتور_بارس": "sqlvalidator.sql_validator.parse",
    "سقلفاليداتور_سقل_فورماتير_فورمات_سقل": "sqlvalidator.sql_formatter.format_sql",
    "سقلفاليداتور_ملف_هاندلير_اناليس_دير": "sqlvalidator.file_handler.analyse_dir",
    "سقلفاليداتور_ملف_هاندلير_اناليس_ملف": "sqlvalidator.file_handler.analyse_file",
    "سقلفاليداتور_ملف_هاندلير_برينت_فاليداتيون_سوماري": "sqlvalidator.file_handler.print_validation_summary",
    "سقلفاليداتور_ملف_هاندلير_برينت_فورمات_سوماري": "sqlvalidator.file_handler.print_format_summary",
    "سقلفاليداتور_ملف_هاندلير_كومبوت_ملف_كونتينت": "sqlvalidator.file_handler.compute_file_content",
    "سقلفاليداتور_ملف_هاندلير_هاندل_سقل_نص": "sqlvalidator.file_handler.handle_sql_string",
    "سقلفاليداتور_ملف_هاندلير_هاندل_واحد_ينبوت": "sqlvalidator.file_handler.handle_one_input",
    "سقلفاليداتور_ملف_هاندلير_هاندل_ينبوتس": "sqlvalidator.file_handler.handle_inputs",
    "سقلفاليداتور_ملف_هاندلير_هل_سيليكت_نص": "sqlvalidator.file_handler.is_select_string",
    "سقلفاليداتور_ملف_هاندلير_ينبوت_SQL_اناليس_معلومات": "sqlvalidator.file_handler.InputSQLAnalyseInfo",
    "سقلفاليداتور_ملف_هاندلير_ينبوت_SQL_اناليس_معلومات_حدّث": "sqlvalidator.file_handler.InputSQLAnalyseInfo.update",
}

SQLVALIDATOR_CONSTS = {
    "سقلفاليداتور_جرامار_سقل_افتراضي_LINE_طول": "sqlvalidator.grammar.sql.DEFAULT_LINE_LENGTH",
    "سقلفاليداتور_جرامار_سقل_ريبلاك_كلاوس_كيورد": "sqlvalidator.grammar.sql.ReplaceClause.KEYWORD",
    "سقلفاليداتور_جرامار_سقل_سيليكت_كل_كلاوس_كيورد": "sqlvalidator.grammar.sql.SelectAllClause.KEYWORD",
    "سقلفاليداتور_جرامار_سقل_نيجاتيون_محمول": "sqlvalidator.grammar.sql.Negation.PREDICATE",
    "سقلفاليداتور_جرامار_سقل_يكسيبت_كلاوس_كيورد": "sqlvalidator.grammar.sql.ExceptClause.KEYWORD",
    "سقلفاليداتور_ملف_هاندلير_NO_سقلفاليداتيون_كومينت": "sqlvalidator.file_handler.NO_SQLVALIDATION_COMMENT",
    "سقلفاليداتور_ملف_هاندلير_NO_سقلفورمات_كومينت": "sqlvalidator.file_handler.NO_SQLFORMAT_COMMENT",
}

IMPORT_MODULES = ['sqlvalidator', 'sqlvalidator.file_handler', 'sqlvalidator.grammar.lexer', 'sqlvalidator.grammar.sql', 'sqlvalidator.grammar.tokeniser', 'sqlvalidator.sql_formatter', 'sqlvalidator.sql_validator']
IMPORT_CHECK = r"(?<![\w.])(?:sqlvalidator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLVALIDATOR_HELP = [
    "# sqlvalidator - مكتبة sqlvalidator للغة APL",
]

_SQLVALIDATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlvalidator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLVALIDATOR_CONSTS:
        return SQLVALIDATOR_CONSTS[word]
    if word in SQLVALIDATOR_FUNCS:
        return SQLVALIDATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLVALIDATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLVALIDATOR_TOKEN.sub(_sqlvalidator_replace, text)
