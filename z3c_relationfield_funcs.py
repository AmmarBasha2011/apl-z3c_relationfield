"""مولّد تلقائياً — مكتبة z3c_relationfield لـ APL.

مكتبة z3c_relationfield للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية z3c، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

Z3C_RELATIONFIELD_FUNCS = {
    "ز_3_ك_بت_باجيتيمبلات_أساس_تيمبلات": "z3c.pt.pagetemplate.BaseTemplate",
    "ز_3_ك_بت_باجيتيمبلات_أساس_تيمبلات_بيند": "z3c.pt.pagetemplate.BaseTemplate.bind",
    "ز_3_ك_بت_باجيتيمبلات_أساس_تيمبلات_ريندير": "z3c.pt.pagetemplate.BaseTemplate.render",
    "ز_3_ك_بت_باجيتيمبلات_أساس_تيمبلات_ملف": "z3c.pt.pagetemplate.BaseTemplateFile",
    "ز_3_ك_بت_باجيتيمبلات_باج_تيمبلات": "z3c.pt.pagetemplate.PageTemplate",
    "ز_3_ك_بت_باجيتيمبلات_باج_تيمبلات_ملف": "z3c.pt.pagetemplate.PageTemplateFile",
    "ز_3_ك_بت_باجيتيمبلات_باوند_باج_تيمبلات": "z3c.pt.pagetemplate.BoundPageTemplate",
    "ز_3_ك_بت_باجيتيمبلات_عرض_باج_تيمبلات": "z3c.pt.pagetemplate.ViewPageTemplate",
    "ز_3_ك_بت_باجيتيمبلات_عرض_باج_تيمبلات_ملف": "z3c.pt.pagetemplate.ViewPageTemplateFile",
    "ز_3_ك_بت_باجيتيمبلات_وباكوي_قاموس": "z3c.pt.pagetemplate.OpaqueDict",
    "ز_3_ك_بت_لودير_تيمبلات_لودير": "z3c.pt.loader.TemplateLoader",
    "ز_3_ك_بت_لودير_تيمبلات_لودير_حمّل_باج": "z3c.pt.loader.TemplateLoader.load_page",
    "ز_3_ك_بت_ناميسباسيس_ادابتير_ناميسباسيس": "z3c.pt.namespaces.AdapterNamespaces",
    "ز_3_ك_بت_ناميسباسيس_ادابتير_ناميسباسيس_جلب_فونكتيون_ناميسباك": "z3c.pt.namespaces.AdapterNamespaces.getFunctionNamespace",
    "ز_3_ك_بت_ناميسباسيس_ادابتير_ناميسباسيس_ريجيستير_فونكتيون_ناميسباك": "z3c.pt.namespaces.AdapterNamespaces.registerFunctionNamespace",
    "ز_3_ك_بت_يكسبريسيونس_بروفيدير_يكسبر": "z3c.pt.expressions.ProviderExpr",
    "ز_3_ك_بت_يكسبريسيونس_بيثون_يكسبر": "z3c.pt.expressions.PythonExpr",
    "ز_3_ك_بت_يكسبريسيونس_بيثون_يكسبر_ريوريت": "z3c.pt.expressions.PythonExpr.rewrite",
    "ز_3_ك_بت_يكسبريسيونس_ريندير_كونتينت_بروفيدير": "z3c.pt.expressions.render_content_provider",
    "ز_3_ك_بت_يكسبريسيونس_كونتيكست_يكسبريسيون_ميكسين": "z3c.pt.expressions.ContextExpressionMixin",
    "ز_3_ك_بت_يكسبريسيونس_مسار_ترافيرس": "z3c.pt.expressions.path_traverse",
    "ز_3_ك_بت_يكسبريسيونس_مسار_يكسبر": "z3c.pt.expressions.PathExpr",
    "ز_3_ك_بت_يكسبريسيونس_مسار_يكسبر_ترانسلات": "z3c.pt.expressions.PathExpr.translate",
    "ز_3_ك_بت_يكسبريسيونس_نوكال_يكسبر": "z3c.pt.expressions.NocallExpr",
    "ز_3_ك_بت_يكسبريسيونس_نوكال_يكسبر_ترانسلات": "z3c.pt.expressions.NocallExpr.translate",
    "ز_3_ك_بت_يكسبريسيونس_يكسيستس_يكسبر": "z3c.pt.expressions.ExistsExpr",
    "ز_3_ك_ريلاتيونفيلد_ريلاتيون_إنشاء_ريلاتيون": "z3c.relationfield.relation.create_relation",
    "ز_3_ك_ريلاتيونفيلد_ريلاتيون_تيمبوراري_ريلاتيون_قيمة": "z3c.relationfield.relation.TemporaryRelationValue",
    "ز_3_ك_ريلاتيونفيلد_ريلاتيون_تيمبوراري_ريلاتيون_قيمة_كونفيرت": "z3c.relationfield.relation.TemporaryRelationValue.convert",
    "ز_3_ك_ريلاتيونفيلد_ريلاتيون_ريلاتيون_قيمة": "z3c.relationfield.relation.RelationValue",
    "ز_3_ك_ريلاتيونفيلد_ريلاتيون_ريلاتيون_قيمة_بروكين": "z3c.relationfield.relation.RelationValue.broken",
    "ز_3_ك_ريلاتيونفيلد_ريلاتيون_ريلاتيون_قيمة_هل_بروكين": "z3c.relationfield.relation.RelationValue.isBroken",
    "ز_3_ك_ريلاتيونفيلد_ستشيما_ريلاتيون": "z3c.relationfield.schema.Relation",
    "ز_3_ك_ريلاتيونفيلد_ستشيما_ريلاتيون_تشويك": "z3c.relationfield.schema.RelationChoice",
    "ز_3_ك_ريلاتيونفيلد_ستشيما_ريلاتيون_قائمة": "z3c.relationfield.schema.RelationList",
    "ز_3_ك_ريلاتيونفيلد_فتيستس_تير_دون": "z3c.relationfield.ftests.tearDown",
    "ز_3_ك_ريلاتيونفيلد_فتيستس_تيست_سويت": "z3c.relationfield.ftests.test_suite",
    "ز_3_ك_ريلاتيونفيلد_فتيستس_ضبط_وب": "z3c.relationfield.ftests.setUp",
    "ز_3_ك_ريلاتيونفيلد_فتيستس_فاك_مودول": "z3c.relationfield.ftests.FakeModule",
    "ز_3_ك_ريلاتيونفيلد_فتيستس_نو_انسخ_قاموس": "z3c.relationfield.ftests.NoCopyDict",
    "ز_3_ك_ريلاتيونفيلد_فتيستس_نو_انسخ_قاموس_انسخ": "z3c.relationfield.ftests.NoCopyDict.copy",
    "ز_3_ك_ريلاتيونفيلد_فهرس_حمّل": "z3c.relationfield.index.load",
    "ز_3_ك_ريلاتيونفيلد_فهرس_ريلاتيون_كاتالوج": "z3c.relationfield.index.RelationCatalog",
    "ز_3_ك_ريلاتيونفيلد_فهرس_فرّغ": "z3c.relationfield.index.dump",
    "ز_3_ك_ريلاتيونفيلد_يفينت_أضف_ريلاتيونس": "z3c.relationfield.event.addRelations",
    "ز_3_ك_ريلاتيونفيلد_يفينت_أضف_ريلاتيونس_يفينت_فقط": "z3c.relationfield.event.addRelationsEventOnly",
    "ز_3_ك_ريلاتيونفيلد_يفينت_احذف_ريلاتيونس": "z3c.relationfield.event.removeRelations",
    "ز_3_ك_ريلاتيونفيلد_يفينت_بريك_ريلاتيونس": "z3c.relationfield.event.breakRelations",
    "ز_3_ك_ريلاتيونفيلد_يفينت_حدّث_ريلاتيونس": "z3c.relationfield.event.updateRelations",
    "ز_3_ك_ريلاتيونفيلد_يفينت_ريلاتيون_بروكين_يفينت": "z3c.relationfield.event.RelationBrokenEvent",
    "ز_3_ك_ريلاتيونفيلد_يفينت_ريليز_ريلاتيونس": "z3c.relationfield.event.realize_relations",
    "ز_3_ك_زكملهوك_زكمل_كوستوم_اكتيون": "z3c.zcmlhook.zcml.customAction",
}

Z3C_RELATIONFIELD_CONSTS = {
}

IMPORT_MODULES = ['z3c', 'z3c.objpath.path', 'z3c.pt.expressions', 'z3c.pt.loader', 'z3c.pt.namespaces', 'z3c.pt.pagetemplate', 'z3c.relationfield.event', 'z3c.relationfield.ftests', 'z3c.relationfield.index', 'z3c.relationfield.relation', 'z3c.relationfield.schema', 'z3c.zcmlhook.zcml']
IMPORT_CHECK = r"(?<![\w.])(?:z3c)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

Z3C_RELATIONFIELD_HELP = [
    "# z3c_relationfield - مكتبة z3c_relationfield للغة APL",
]

_Z3C_RELATIONFIELD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _z3c_relationfield_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in Z3C_RELATIONFIELD_CONSTS:
        return Z3C_RELATIONFIELD_CONSTS[word]
    if word in Z3C_RELATIONFIELD_FUNCS:
        return Z3C_RELATIONFIELD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def Z3C_RELATIONFIELD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _Z3C_RELATIONFIELD_TOKEN.sub(_z3c_relationfield_replace, text)
