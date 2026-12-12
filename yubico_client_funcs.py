"""مولّد تلقائياً — مكتبة yubico_client لـ APL.

مكتبة yubico_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yubico_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YUBICO_CLIENT_FUNCS = {
    "يوبيكو_كلينت_بي_3_ب": "yubico_client.py3.b",
    "يوبيكو_كلينت_مودهيكس_ترانسلات": "yubico_client.modhex.translate",
    "يوبيكو_كلينت_وتب_OTP": "yubico_client.otp.OTP",
    "يوبيكو_كلينت_وتب_OTP_جلب_وتب_موديهيكس_ينتيربريتاتيون": "yubico_client.otp.OTP.get_otp_modehex_interpretation",
    "يوبيكو_كلينت_يوبيكو_URL_ثريد": "yubico_client.yubico.URLThread",
    "يوبيكو_كلينت_يوبيكو_URL_ثريد_شغّل": "yubico_client.yubico.URLThread.run",
    "يوبيكو_كلينت_يوبيكو_يكسيبتيونس_ستاتوس_كود_خطأ": "yubico_client.yubico_exceptions.StatusCodeError",
    "يوبيكو_كلينت_يوبيكو_يكسيبتيونس_سيجناتور_فيريفيكاتيون_خطأ": "yubico_client.yubico_exceptions.SignatureVerificationError",
    "يوبيكو_كلينت_يوبيكو_يكسيبتيونس_ينفاليد_فاليداتيون_ريسبونس": "yubico_client.yubico_exceptions.InvalidValidationResponse",
    "يوبيكو_كلينت_يوبيكو_يكسيبتيونس_ينفاليد_كلينت_يد_خطأ": "yubico_client.yubico_exceptions.InvalidClientIdError",
    "يوبيكو_كلينت_يوبيكو_يكسيبتيونس_يوبيكو_خطأ": "yubico_client.yubico_exceptions.YubicoError",
    "يوبيكو_كلينت_يوبيكو_يوبيكو": "yubico_client.yubico.Yubico",
    "يوبيكو_كلينت_يوبيكو_يوبيكو_بارس_باراميتيرس_فروم_ريسبونس": "yubico_client.yubico.Yubico.parse_parameters_from_response",
    "يوبيكو_كلينت_يوبيكو_يوبيكو_جلب_باراميتيرس_اس_ديكتيوناري": "yubico_client.yubico.Yubico.get_parameters_as_dictionary",
    "يوبيكو_كلينت_يوبيكو_يوبيكو_جينيرات_كويري_نص": "yubico_client.yubico.Yubico.generate_query_string",
    "يوبيكو_كلينت_يوبيكو_يوبيكو_جينيرات_ميساج_سيجناتور": "yubico_client.yubico.Yubico.generate_message_signature",
    "يوبيكو_كلينت_يوبيكو_يوبيكو_فيريفي": "yubico_client.yubico.Yubico.verify",
    "يوبيكو_كلينت_يوبيكو_يوبيكو_فيريفي_ريسبونس": "yubico_client.yubico.Yubico.verify_response",
    "يوبيكو_كلينت_يوبيكو_يوبيكو_فيريفي_مولتي": "yubico_client.yubico.Yubico.verify_multi",
}

YUBICO_CLIENT_CONSTS = {
    "يوبيكو_كلينت_بي_3_PY2": "yubico_client.py3.PY2",
    "يوبيكو_كلينت_بي_3_PY25": "yubico_client.py3.PY25",
    "يوبيكو_كلينت_بي_3_PY27": "yubico_client.py3.PY27",
    "يوبيكو_كلينت_بي_3_PY3": "yubico_client.py3.PY3",
    "يوبيكو_كلينت_بي_3_PY32": "yubico_client.py3.PY32",
    "يوبيكو_كلينت_مودهيكس_HEX": "yubico_client.modhex.HEX",
    "يوبيكو_كلينت_مودهيكس_PY3": "yubico_client.modhex.PY3",
    "يوبيكو_كلينت_مودهيكس_مودهيكس": "yubico_client.modhex.MODHEX",
    "يوبيكو_كلينت_يوبيكو_افتراضي_MAX_TIME_نافذة": "yubico_client.yubico.DEFAULT_MAX_TIME_WINDOW",
    "يوبيكو_كلينت_يوبيكو_افتراضي_مهلة": "yubico_client.yubico.DEFAULT_TIMEOUT",
    "يوبيكو_كلينت_يوبيكو_بيثون_فيرسيون": "yubico_client.yubico.PYTHON_VERSION",
    "يوبيكو_كلينت_يوبيكو_كلينت_فيرسيون": "yubico_client.yubico.CLIENT_VERSION",
}

IMPORT_MODULES = ['yubico_client', 'yubico_client.modhex', 'yubico_client.otp', 'yubico_client.py3', 'yubico_client.yubico', 'yubico_client.yubico_exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:yubico_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YUBICO_CLIENT_HELP = [
    "# yubico_client - مكتبة yubico_client للغة APL",
]

_YUBICO_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yubico_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YUBICO_CLIENT_CONSTS:
        return YUBICO_CLIENT_CONSTS[word]
    if word in YUBICO_CLIENT_FUNCS:
        return YUBICO_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YUBICO_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YUBICO_CLIENT_TOKEN.sub(_yubico_client_replace, text)
