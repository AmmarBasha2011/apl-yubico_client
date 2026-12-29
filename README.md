Last updated: 2026-12-12

# مكتبة yubico_client للغة APL

مكتبة yubico_client للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yubico_client`.

## التثبيت

```
عمار مكتبة تحميل yubico_client
```

أو من داخل مشروعك:

```apl
استورد yubico_client
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `yubico_client`، فلازم تكون متسطبة:

```
pip install yubico-client
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 19، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوبيكو_كلينت_بي_3_ب` | `yubico_client.py3.b` | دالة |
| `يوبيكو_كلينت_مودهيكس_ترانسلات` | `yubico_client.modhex.translate` | دالة |
| `يوبيكو_كلينت_وتب_OTP` | `yubico_client.otp.OTP` | دالة |
| `يوبيكو_كلينت_وتب_OTP_جلب_وتب_موديهيكس_ينتيربريتاتيون` | `yubico_client.otp.OTP.get_otp_modehex_interpretation` | دالة |
| `يوبيكو_كلينت_يوبيكو_URL_ثريد` | `yubico_client.yubico.URLThread` | دالة |
| `يوبيكو_كلينت_يوبيكو_URL_ثريد_شغّل` | `yubico_client.yubico.URLThread.run` | دالة |
| `يوبيكو_كلينت_يوبيكو_يكسيبتيونس_ستاتوس_كود_خطأ` | `yubico_client.yubico_exceptions.StatusCodeError` | دالة |
| `يوبيكو_كلينت_يوبيكو_يكسيبتيونس_سيجناتور_فيريفيكاتيون_خطأ` | `yubico_client.yubico_exceptions.SignatureVerificationError` | دالة |
| `يوبيكو_كلينت_يوبيكو_يكسيبتيونس_ينفاليد_فاليداتيون_ريسبونس` | `yubico_client.yubico_exceptions.InvalidValidationResponse` | دالة |
| `يوبيكو_كلينت_يوبيكو_يكسيبتيونس_ينفاليد_كلينت_يد_خطأ` | `yubico_client.yubico_exceptions.InvalidClientIdError` | دالة |
| `يوبيكو_كلينت_يوبيكو_يكسيبتيونس_يوبيكو_خطأ` | `yubico_client.yubico_exceptions.YubicoError` | دالة |
| `يوبيكو_كلينت_يوبيكو_يوبيكو` | `yubico_client.yubico.Yubico` | دالة |
| `يوبيكو_كلينت_يوبيكو_يوبيكو_بارس_باراميتيرس_فروم_ريسبونس` | `yubico_client.yubico.Yubico.parse_parameters_from_response` | دالة |
| `يوبيكو_كلينت_يوبيكو_يوبيكو_جلب_باراميتيرس_اس_ديكتيوناري` | `yubico_client.yubico.Yubico.get_parameters_as_dictionary` | دالة |
| `يوبيكو_كلينت_يوبيكو_يوبيكو_جينيرات_كويري_نص` | `yubico_client.yubico.Yubico.generate_query_string` | دالة |
| `يوبيكو_كلينت_يوبيكو_يوبيكو_جينيرات_ميساج_سيجناتور` | `yubico_client.yubico.Yubico.generate_message_signature` | دالة |
| `يوبيكو_كلينت_يوبيكو_يوبيكو_فيريفي` | `yubico_client.yubico.Yubico.verify` | دالة |
| `يوبيكو_كلينت_يوبيكو_يوبيكو_فيريفي_ريسبونس` | `yubico_client.yubico.Yubico.verify_response` | دالة |
| `يوبيكو_كلينت_يوبيكو_يوبيكو_فيريفي_مولتي` | `yubico_client.yubico.Yubico.verify_multi` | دالة |
| `يوبيكو_كلينت_بي_3_PY2` | `yubico_client.py3.PY2` | ثابت |
| `يوبيكو_كلينت_بي_3_PY25` | `yubico_client.py3.PY25` | ثابت |
| `يوبيكو_كلينت_بي_3_PY27` | `yubico_client.py3.PY27` | ثابت |
| `يوبيكو_كلينت_بي_3_PY3` | `yubico_client.py3.PY3` | ثابت |
| `يوبيكو_كلينت_بي_3_PY32` | `yubico_client.py3.PY32` | ثابت |
| `يوبيكو_كلينت_مودهيكس_HEX` | `yubico_client.modhex.HEX` | ثابت |
| `يوبيكو_كلينت_مودهيكس_PY3` | `yubico_client.modhex.PY3` | ثابت |
| `يوبيكو_كلينت_مودهيكس_مودهيكس` | `yubico_client.modhex.MODHEX` | ثابت |
| `يوبيكو_كلينت_يوبيكو_افتراضي_MAX_TIME_نافذة` | `yubico_client.yubico.DEFAULT_MAX_TIME_WINDOW` | ثابت |
| `يوبيكو_كلينت_يوبيكو_افتراضي_مهلة` | `yubico_client.yubico.DEFAULT_TIMEOUT` | ثابت |
| `يوبيكو_كلينت_يوبيكو_بيثون_فيرسيون` | `yubico_client.yubico.PYTHON_VERSION` | ثابت |
| `يوبيكو_كلينت_يوبيكو_كلينت_فيرسيون` | `yubico_client.yubico.CLIENT_VERSION` | ثابت |
