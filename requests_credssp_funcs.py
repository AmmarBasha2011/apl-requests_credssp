"""مولّد تلقائياً — مكتبة requests_credssp لـ APL.

مكتبة requests_credssp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية requests_credssp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REQUESTS_CREDSSP_FUNCS = {
    "ريكويستس_كريدسب_كريدسب_كريد_SSP_كونتيكست": "requests_credssp.credssp.CredSSPContext",
    "ريكويستس_كريدسب_كريدسب_كريد_SSP_كونتيكست_كريدسب_جينيراتور": "requests_credssp.credssp.CredSSPContext.credssp_generator",
    "ريكويستس_كريدسب_كريدسب_كريد_SSP_كونتيكست_وراب": "requests_credssp.credssp.CredSSPContext.wrap",
    "ريكويستس_كريدسب_كريدسب_كريد_SSP_كونتيكست_وراب_وينرم": "requests_credssp.credssp.CredSSPContext.wrap_winrm",
    "ريكويستس_كريدسب_كريدسب_كريد_SSP_كونتيكست_ونوراب": "requests_credssp.credssp.CredSSPContext.unwrap",
    "ريكويستس_كريدسب_كريدسب_كريد_SSP_كونتيكست_ونوراب_وينرم": "requests_credssp.credssp.CredSSPContext.unwrap_winrm",
    "ريكويستس_كريدسب_كريدسب_هتب_كريد_SSP_اوث": "requests_credssp.credssp.HttpCredSSPAuth",
    "ريكويستس_كريدسب_كريدسب_هتب_كريد_SSP_اوث_ريسبونس_هوك": "requests_credssp.credssp.HttpCredSSPAuth.response_hook",
    "ريكويستس_كريدسب_كريدسب_هتب_كريد_SSP_اوث_هاندل_401": "requests_credssp.credssp.HttpCredSSPAuth.handle_401",
    "ريكويستس_كريدسب_يكسيبتيونس_NT_ستاتوس_استثناء": "requests_credssp.exceptions.NTStatusException",
    "ريكويستس_كريدسب_يكسيبتيونس_اوثينتيكاتيون_استثناء": "requests_credssp.exceptions.AuthenticationException",
    "ريكويستس_كريدسب_يكسيبتيونس_نت_ستاتوس_كوديس": "requests_credssp.exceptions.NtStatusCodes",
    "ريكويستس_كريدسب_يكسيبتيونس_ينفاليد_كونفيجوراتيون_استثناء": "requests_credssp.exceptions.InvalidConfigurationException",
}

REQUESTS_CREDSSP_CONSTS = {
    "ريكويستس_كريدسب_يكسيبتيونس_نت_ستاتوس_كوديس_SEC_E_ميساج_التيريد": "requests_credssp.exceptions.NtStatusCodes.SEC_E_MESSAGE_ALTERED",
    "ريكويستس_كريدسب_يكسيبتيونس_نت_ستاتوس_كوديس_SEC_E_ينفاليد_TOKEN": "requests_credssp.exceptions.NtStatusCodes.SEC_E_INVALID_TOKEN",
    "ريكويستس_كريدسب_يكسيبتيونس_نت_ستاتوس_كوديس_ستاتوس_LOGON_فيلور": "requests_credssp.exceptions.NtStatusCodes.STATUS_LOGON_FAILURE",
    "ريكويستس_كريدسب_يكسيبتيونس_نت_ستاتوس_كوديس_ستاتوس_NOT_سوبورتيد": "requests_credssp.exceptions.NtStatusCodes.STATUS_NOT_SUPPORTED",
    "ريكويستس_كريدسب_يكسيبتيونس_نت_ستاتوس_كوديس_ستاتوس_اكاونت_ديسابليد": "requests_credssp.exceptions.NtStatusCodes.STATUS_ACCOUNT_DISABLED",
    "ريكويستس_كريدسب_يكسيبتيونس_نت_ستاتوس_كوديس_ستاتوس_اكاونت_ريستريكتيون": "requests_credssp.exceptions.NtStatusCodes.STATUS_ACCOUNT_RESTRICTION",
    "ريكويستس_كريدسب_يكسيبتيونس_نت_ستاتوس_كوديس_ستاتوس_باسورد_منتهي": "requests_credssp.exceptions.NtStatusCodes.STATUS_PASSWORD_EXPIRED",
    "ريكويستس_كريدسب_يكسيبتيونس_نت_ستاتوس_كوديس_ستاتوس_سوكسيس": "requests_credssp.exceptions.NtStatusCodes.STATUS_SUCCESS",
    "ريكويستس_كريدسب_يكسيبتيونس_نت_ستاتوس_كوديس_ستاتوس_ينسوفيسينت_ريساورسيس": "requests_credssp.exceptions.NtStatusCodes.STATUS_INSUFFICIENT_RESOURCES",
    "ريكويستس_كريدسب_يكسيبتيونس_نت_ستاتوس_كوديس_ستاتوس_ينفاليد_LOGON_HOURS": "requests_credssp.exceptions.NtStatusCodes.STATUS_INVALID_LOGON_HOURS",
    "ريكويستس_كريدسب_يكسيبتيونس_نت_ستاتوس_كوديس_ستاتوس_ينفاليد_هاندل": "requests_credssp.exceptions.NtStatusCodes.STATUS_INVALID_HANDLE",
    "ريكويستس_كريدسب_يكسيبتيونس_نت_ستاتوس_كوديس_ستاتوس_ينفاليد_وركستاتيون": "requests_credssp.exceptions.NtStatusCodes.STATUS_INVALID_WORKSTATION",
}

IMPORT_MODULES = ['requests_credssp', 'requests_credssp.credssp', 'requests_credssp.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:requests_credssp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REQUESTS_CREDSSP_HELP = [
    "# requests_credssp - مكتبة requests_credssp للغة APL",
]

_REQUESTS_CREDSSP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _requests_credssp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REQUESTS_CREDSSP_CONSTS:
        return REQUESTS_CREDSSP_CONSTS[word]
    if word in REQUESTS_CREDSSP_FUNCS:
        return REQUESTS_CREDSSP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REQUESTS_CREDSSP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REQUESTS_CREDSSP_TOKEN.sub(_requests_credssp_replace, text)
