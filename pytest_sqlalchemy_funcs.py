"""مولّد تلقائياً — مكتبة pytest_sqlalchemy لـ APL.

مكتبة pytest_sqlalchemy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_sqlalchemy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_SQLALCHEMY_FUNCS = {
    "بيتيست_سقلالتشيمي_اب_إعداد": "pytest_sqlalchemy.app_config",
    "بيتيست_سقلالتشيمي_بيتيست_ادوبتيون": "pytest_sqlalchemy.pytest_addoption",
    "بيتيست_سقلالتشيمي_ترانساكتيون": "pytest_sqlalchemy.transaction",
    "بيتيست_سقلالتشيمي_دب_ستشيما": "pytest_sqlalchemy.db_schema",
    "بيتيست_سقلالتشيمي_دبسيسيون": "pytest_sqlalchemy.dbsession",
    "بيتيست_سقلالتشيمي_سقلالتشيمي_كونيكت_ورل": "pytest_sqlalchemy.sqlalchemy_connect_url",
    "بيتيست_سقلالتشيمي_سقلالتشيمي_كيب_دب": "pytest_sqlalchemy.sqlalchemy_keep_db",
    "بيتيست_سقلالتشيمي_سقلالتشيمي_ماناج_دب": "pytest_sqlalchemy.sqlalchemy_manage_db",
    "بيتيست_سقلالتشيمي_كونيكت_وري": "pytest_sqlalchemy.connect_uri",
    "بيتيست_سقلالتشيمي_كونيكتيون": "pytest_sqlalchemy.connection",
    "بيتيست_سقلالتشيمي_ينجين": "pytest_sqlalchemy.engine",
}

PYTEST_SQLALCHEMY_CONSTS = {
}

IMPORT_MODULES = ['pytest_sqlalchemy']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_sqlalchemy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_SQLALCHEMY_HELP = [
    "# pytest_sqlalchemy - مكتبة pytest_sqlalchemy للغة APL",
]

_PYTEST_SQLALCHEMY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_sqlalchemy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_SQLALCHEMY_CONSTS:
        return PYTEST_SQLALCHEMY_CONSTS[word]
    if word in PYTEST_SQLALCHEMY_FUNCS:
        return PYTEST_SQLALCHEMY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_SQLALCHEMY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_SQLALCHEMY_TOKEN.sub(_pytest_sqlalchemy_replace, text)
