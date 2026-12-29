Last updated: 2026-12-05

# مكتبة imgtool للغة APL

مكتبة imgtool للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `imgtool`.

## التثبيت

```
عمار مكتبة تحميل imgtool
```

أو من داخل مشروعك:

```apl
استورد imgtool
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `imgtool`، فلازم تكون متسطبة:

```
pip install imgtool
```

## الكلمات اللي بتضيفها

**178 عنصراً عربياً** (الدوال: 154، الثوابت: 24).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يمجتول_بوت_ريكورد_إنشاء_سو_كومبونينت_بيانات` | `imgtool.boot_record.create_sw_component_data` | دالة |
| `يمجتول_بوت_ريكورد_سو_كومبونينت` | `imgtool.boot_record.SwComponent` | دالة |
| `يمجتول_دومبينفو_بارس_بوت_ماجيك` | `imgtool.dumpinfo.parse_boot_magic` | دالة |
| `يمجتول_دومبينفو_بارس_حجم` | `imgtool.dumpinfo.parse_size` | دالة |
| `يمجتول_دومبينفو_بارس_ستاتوس` | `imgtool.dumpinfo.parse_status` | دالة |
| `يمجتول_دومبينفو_بارس_ينك` | `imgtool.dumpinfo.parse_enc` | دالة |
| `يمجتول_دومبينفو_فرّغ_يمجينفو` | `imgtool.dumpinfo.dump_imginfo` | دالة |
| `يمجتول_فيرسيون_ديكود_فيرسيون` | `imgtool.version.decode_version` | دالة |
| `يمجتول_فيرسيون_سيمي_سيم_فيرسيون` | `imgtool.version.SemiSemVersion` | دالة |
| `يمجتول_مفاتيح_ايسكو_AESKW_مفتاح` | `imgtool.keys.aeskw.AESKWKey` | دالة |
| `يمجتول_مفاتيح_باسورد_ريكويريد` | `imgtool.keys.PasswordRequired` | دالة |
| `يمجتول_مفاتيح_بريفاتيبيتيس_بريفات_بايتات_ميكسين` | `imgtool.keys.privatebytes.PrivateBytesMixin` | دالة |
| `يمجتول_مفاتيح_جينيرال_بيلود_سيجنير` | `imgtool.keys.general.PayloadSigner` | دالة |
| `يمجتول_مفاتيح_جينيرال_بيلود_سيجنير_سيجن` | `imgtool.keys.general.PayloadSigner.sign` | دالة |
| `يمجتول_مفاتيح_جينيرال_ديجيست_سيجنير` | `imgtool.keys.general.DigestSigner` | دالة |
| `يمجتول_مفاتيح_جينيرال_ديجيست_سيجنير_سيجن_ديجيست` | `imgtool.keys.general.DigestSigner.sign_digest` | دالة |
| `يمجتول_مفاتيح_جينيرال_مفتاح_كلاس` | `imgtool.keys.general.KeyClass` | دالة |
| `يمجتول_مفاتيح_جينيرال_مفتاح_كلاس_يميت_بريفات` | `imgtool.keys.general.KeyClass.emit_private` | دالة |
| `يمجتول_مفاتيح_جينيرال_مفتاح_كلاس_يميت_بوبليك_بيم` | `imgtool.keys.general.KeyClass.emit_public_pem` | دالة |
| `يمجتول_مفاتيح_جينيرال_مفتاح_كلاس_يميت_راو_بوبليك` | `imgtool.keys.general.KeyClass.emit_raw_public` | دالة |
| `يمجتول_مفاتيح_جينيرال_مفتاح_كلاس_يميت_راو_بوبليك_هاش` | `imgtool.keys.general.KeyClass.emit_raw_public_hash` | دالة |
| `يمجتول_مفاتيح_جينيرال_مفتاح_كلاس_يميت_روست_بوبليك` | `imgtool.keys.general.KeyClass.emit_rust_public` | دالة |
| `يمجتول_مفاتيح_جينيرال_مفتاح_كلاس_يميت_ك_بوبليك` | `imgtool.keys.general.KeyClass.emit_c_public` | دالة |
| `يمجتول_مفاتيح_جينيرال_مفتاح_كلاس_يميت_ك_بوبليك_هاش` | `imgtool.keys.general.KeyClass.emit_c_public_hash` | دالة |
| `يمجتول_مفاتيح_جينيرال_ملف_هاندلير` | `imgtool.keys.general.FileHandler` | دالة |
| `يمجتول_مفاتيح_حمّل` | `imgtool.keys.load` | دالة |
| `يمجتول_مفاتيح_رسا_RSA` | `imgtool.keys.rsa.RSA` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_بوبليك` | `imgtool.keys.rsa.RSAPublic` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_بوبليك_جلب_بريفات_بايتات` | `imgtool.keys.rsa.RSAPublic.get_private_bytes` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_بوبليك_جلب_بوبليك_بايتات` | `imgtool.keys.rsa.RSAPublic.get_public_bytes` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_بوبليك_جلب_بوبليك_بيم` | `imgtool.keys.rsa.RSAPublic.get_public_pem` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_بوبليك_سيج_تلف` | `imgtool.keys.rsa.RSAPublic.sig_tlv` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_بوبليك_سيج_طول` | `imgtool.keys.rsa.RSAPublic.sig_len` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_بوبليك_سيج_نوع` | `imgtool.keys.rsa.RSAPublic.sig_type` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_بوبليك_شورتنام` | `imgtool.keys.rsa.RSAPublic.shortname` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_بوبليك_فيريفي` | `imgtool.keys.rsa.RSAPublic.verify` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_بوبليك_مفتاح_حجم` | `imgtool.keys.rsa.RSAPublic.key_size` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_بوبليك_يكسبورت_بريفات` | `imgtool.keys.rsa.RSAPublic.export_private` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_بوبليك_يكسبورت_بوبليك` | `imgtool.keys.rsa.RSAPublic.export_public` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_جلب_بريفات_بايتات` | `imgtool.keys.rsa.RSA.get_private_bytes` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_جينيرات` | `imgtool.keys.rsa.RSA.generate` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_سيجن` | `imgtool.keys.rsa.RSA.sign` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_وساج_خطأ` | `imgtool.keys.rsa.RSAUsageError` | دالة |
| `يمجتول_مفاتيح_رسا_RSA_يكسبورت_بريفات` | `imgtool.keys.rsa.RSA.export_private` | دالة |
| `يمجتول_مفاتيح_كس_25519_X_25519_بوبليك` | `imgtool.keys.x25519.X25519Public` | دالة |
| `يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_جلب_بريفات_بايتات` | `imgtool.keys.x25519.X25519Public.get_private_bytes` | دالة |
| `يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_جلب_بوبليك_بايتات` | `imgtool.keys.x25519.X25519Public.get_public_bytes` | دالة |
| `يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_جلب_بوبليك_بيم` | `imgtool.keys.x25519.X25519Public.get_public_pem` | دالة |
| `يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_سيج_تلف` | `imgtool.keys.x25519.X25519Public.sig_tlv` | دالة |
| `يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_سيج_طول` | `imgtool.keys.x25519.X25519Public.sig_len` | دالة |
| `يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_سيج_نوع` | `imgtool.keys.x25519.X25519Public.sig_type` | دالة |
| `يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_شورتنام` | `imgtool.keys.x25519.X25519Public.shortname` | دالة |
| `يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_يكسبورت_بريفات` | `imgtool.keys.x25519.X25519Public.export_private` | دالة |
| `يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_يكسبورت_بوبليك` | `imgtool.keys.x25519.X25519Public.export_public` | دالة |
| `يمجتول_مفاتيح_كس_25519_X_25519_وساج_خطأ` | `imgtool.keys.x25519.X25519UsageError` | دالة |
| `يمجتول_مفاتيح_كس_25519_كس2519` | `imgtool.keys.x25519.X25519` | دالة |
| `يمجتول_مفاتيح_كس_25519_كس2519_جلب_بريفات_بايتات` | `imgtool.keys.x25519.X25519.get_private_bytes` | دالة |
| `يمجتول_مفاتيح_كس_25519_كس2519_جينيرات` | `imgtool.keys.x25519.X25519.generate` | دالة |
| `يمجتول_مفاتيح_كس_25519_كس2519_سيجن_ديجيست` | `imgtool.keys.x25519.X25519.sign_digest` | دالة |
| `يمجتول_مفاتيح_كس_25519_كس2519_فيريفي_ديجيست` | `imgtool.keys.x25519.X25519.verify_digest` | دالة |
| `يمجتول_مفاتيح_كس_25519_كس2519_يكسبورت_بريفات` | `imgtool.keys.x25519.X25519.export_private` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519` | `imgtool.keys.ed25519.Ed25519` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك` | `imgtool.keys.ed25519.Ed25519Public` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_جلب_بريفات_بايتات` | `imgtool.keys.ed25519.Ed25519Public.get_private_bytes` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_جلب_بوبليك_بايتات` | `imgtool.keys.ed25519.Ed25519Public.get_public_bytes` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_جلب_بوبليك_بيم` | `imgtool.keys.ed25519.Ed25519Public.get_public_pem` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_سيج_تلف` | `imgtool.keys.ed25519.Ed25519Public.sig_tlv` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_سيج_طول` | `imgtool.keys.ed25519.Ed25519Public.sig_len` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_سيج_نوع` | `imgtool.keys.ed25519.Ed25519Public.sig_type` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_شورتنام` | `imgtool.keys.ed25519.Ed25519Public.shortname` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_فيريفي_ديجيست` | `imgtool.keys.ed25519.Ed25519Public.verify_digest` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_يكسبورت_بريفات` | `imgtool.keys.ed25519.Ed25519Public.export_private` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_يكسبورت_بوبليك` | `imgtool.keys.ed25519.Ed25519Public.export_public` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_جلب_بريفات_بايتات` | `imgtool.keys.ed25519.Ed25519.get_private_bytes` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_جينيرات` | `imgtool.keys.ed25519.Ed25519.generate` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_سيجن_ديجيست` | `imgtool.keys.ed25519.Ed25519.sign_digest` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_وساج_خطأ` | `imgtool.keys.ed25519.Ed25519UsageError` | دالة |
| `يمجتول_مفاتيح_يد_25519_يد_25519_يكسبورت_بريفات` | `imgtool.keys.ed25519.Ed25519.export_private` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_256_P_1_بوبليك` | `imgtool.keys.ecdsa.ECDSA256P1Public` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_256_P_1_بوبليك_سيج_تلف` | `imgtool.keys.ecdsa.ECDSA256P1Public.sig_tlv` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_256_P_1_بوبليك_سيج_طول` | `imgtool.keys.ecdsa.ECDSA256P1Public.sig_len` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_256_P_1_بوبليك_سيج_نوع` | `imgtool.keys.ecdsa.ECDSA256P1Public.sig_type` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_256_P_1_بوبليك_شورتنام` | `imgtool.keys.ecdsa.ECDSA256P1Public.shortname` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_256_P_1_بوبليك_فيريفي` | `imgtool.keys.ecdsa.ECDSA256P1Public.verify` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_384_P_1_بوبليك` | `imgtool.keys.ecdsa.ECDSA384P1Public` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_384_P_1_بوبليك_سيج_تلف` | `imgtool.keys.ecdsa.ECDSA384P1Public.sig_tlv` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_384_P_1_بوبليك_سيج_طول` | `imgtool.keys.ecdsa.ECDSA384P1Public.sig_len` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_384_P_1_بوبليك_سيج_نوع` | `imgtool.keys.ecdsa.ECDSA384P1Public.sig_type` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_384_P_1_بوبليك_شورتنام` | `imgtool.keys.ecdsa.ECDSA384P1Public.shortname` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_384_P_1_بوبليك_فيريفي` | `imgtool.keys.ecdsa.ECDSA384P1Public.verify` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_بريفات_مفتاح` | `imgtool.keys.ecdsa.ECDSAPrivateKey` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_بريفات_مفتاح_جلب_بريفات_بايتات` | `imgtool.keys.ecdsa.ECDSAPrivateKey.get_private_bytes` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_بريفات_مفتاح_يكسبورت_بريفات` | `imgtool.keys.ecdsa.ECDSAPrivateKey.export_private` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_بوبليك_مفتاح` | `imgtool.keys.ecdsa.ECDSAPublicKey` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_بوبليك_مفتاح_جلب_بريفات_بايتات` | `imgtool.keys.ecdsa.ECDSAPublicKey.get_private_bytes` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_بوبليك_مفتاح_جلب_بوبليك_بايتات` | `imgtool.keys.ecdsa.ECDSAPublicKey.get_public_bytes` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_بوبليك_مفتاح_جلب_بوبليك_بيم` | `imgtool.keys.ecdsa.ECDSAPublicKey.get_public_pem` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_بوبليك_مفتاح_يكسبورت_بريفات` | `imgtool.keys.ecdsa.ECDSAPublicKey.export_private` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_بوبليك_مفتاح_يكسبورت_بوبليك` | `imgtool.keys.ecdsa.ECDSAPublicKey.export_public` | دالة |
| `يمجتول_مفاتيح_يكدسا_ECDSA_وساج_خطأ` | `imgtool.keys.ecdsa.ECDSAUsageError` | دالة |
| `يمجتول_مفاتيح_يكدسا_يكدسا256ب1` | `imgtool.keys.ecdsa.ECDSA256P1` | دالة |
| `يمجتول_مفاتيح_يكدسا_يكدسا256ب1_جينيرات` | `imgtool.keys.ecdsa.ECDSA256P1.generate` | دالة |
| `يمجتول_مفاتيح_يكدسا_يكدسا256ب1_راو_سيجن` | `imgtool.keys.ecdsa.ECDSA256P1.raw_sign` | دالة |
| `يمجتول_مفاتيح_يكدسا_يكدسا256ب1_سيجن` | `imgtool.keys.ecdsa.ECDSA256P1.sign` | دالة |
| `يمجتول_مفاتيح_يكدسا_يكدسا384ب1` | `imgtool.keys.ecdsa.ECDSA384P1` | دالة |
| `يمجتول_مفاتيح_يكدسا_يكدسا384ب1_جينيرات` | `imgtool.keys.ecdsa.ECDSA384P1.generate` | دالة |
| `يمجتول_مفاتيح_يكدسا_يكدسا384ب1_راو_سيجن` | `imgtool.keys.ecdsa.ECDSA384P1.raw_sign` | دالة |
| `يمجتول_مفاتيح_يكدسا_يكدسا384ب1_سيجن` | `imgtool.keys.ecdsa.ECDSA384P1.sign` | دالة |
| `يمجتول_مين_إنشاء_لزما_2_هيدير` | `imgtool.main.create_lzma2_header` | دالة |
| `يمجتول_مين_الياسيس_جمّع` | `imgtool.main.AliasesGroup` | دالة |
| `يمجتول_مين_الياسيس_جمّع_جلب_كوماند` | `imgtool.main.AliasesGroup.get_command` | دالة |
| `يمجتول_مين_الياسيس_جمّع_قائمة_كوماندس` | `imgtool.main.AliasesGroup.list_commands` | دالة |
| `يمجتول_مين_باسيد_صحيح_بارام_نوع` | `imgtool.main.BasedIntParamType` | دالة |
| `يمجتول_مين_باسيد_صحيح_بارام_نوع_كونفيرت` | `imgtool.main.BasedIntParamType.convert` | دالة |
| `يمجتول_مين_جلب_باسورد` | `imgtool.main.get_password` | دالة |
| `يمجتول_مين_جلب_ديبيندينسيس` | `imgtool.main.get_dependencies` | دالة |
| `يمجتول_مين_جين_رسا_2048` | `imgtool.main.gen_rsa2048` | دالة |
| `يمجتول_مين_جين_رسا_3072` | `imgtool.main.gen_rsa3072` | دالة |
| `يمجتول_مين_جين_كس_25519` | `imgtool.main.gen_x25519` | دالة |
| `يمجتول_مين_جين_يد_25519` | `imgtool.main.gen_ed25519` | دالة |
| `يمجتول_مين_جين_يكدسا_ب_256` | `imgtool.main.gen_ecdsa_p256` | دالة |
| `يمجتول_مين_جين_يكدسا_ب_384` | `imgtool.main.gen_ecdsa_p384` | دالة |
| `يمجتول_مين_حمّل_سيجناتور` | `imgtool.main.load_signature` | دالة |
| `يمجتول_مين_حمّل_مفتاح` | `imgtool.main.load_key` | دالة |
| `يمجتول_مين_ساف_سيجناتور` | `imgtool.main.save_signature` | دالة |
| `يمجتول_مين_فاليدات_سيكوريتي_كاونتير` | `imgtool.main.validate_security_counter` | دالة |
| `يمجتول_مين_فاليدات_فيرسيون` | `imgtool.main.validate_version` | دالة |
| `يمجتول_مين_فاليدات_هيدير_حجم` | `imgtool.main.validate_header_size` | دالة |
| `يمجتول_يماج_SHA_اند_الج_T` | `imgtool.image.SHAAndAlgT` | دالة |
| `يمجتول_يماج_TLV` | `imgtool.image.TLV` | دالة |
| `يمجتول_يماج_TLV_أضف` | `imgtool.image.TLV.add` | دالة |
| `يمجتول_يماج_TLV_جلب` | `imgtool.image.TLV.get` | دالة |
| `يمجتول_يماج_اليجن_وب` | `imgtool.image.align_up` | دالة |
| `يمجتول_يماج_بارس_ويد` | `imgtool.image.parse_uuid` | دالة |
| `يمجتول_يماج_تلف_شا_إلى_شا` | `imgtool.image.tlv_sha_to_sha` | دالة |
| `يمجتول_يماج_تلف_مطابقات_مفتاح_نوع` | `imgtool.image.tlv_matches_key_type` | دالة |
| `يمجتول_يماج_جلب_ديجيست` | `imgtool.image.get_digest` | دالة |
| `يمجتول_يماج_فيريفي_نتيجة` | `imgtool.image.VerifyResult` | دالة |
| `يمجتول_يماج_مفتاح_اند_وسير_شا_إلى_الج_اند_تلف` | `imgtool.image.key_and_user_sha_to_alg_and_tlv` | دالة |
| `يمجتول_يماج_هل_شا_تلف` | `imgtool.image.is_sha_tlv` | دالة |
| `يمجتول_يماج_يماج` | `imgtool.image.Image` | دالة |
| `يمجتول_يماج_يماج_أضف_هيدير` | `imgtool.image.Image.add_header` | دالة |
| `يمجتول_يماج_يماج_إنشاء` | `imgtool.image.Image.create` | دالة |
| `يمجتول_يماج_يماج_تشيك_تريلير` | `imgtool.image.Image.check_trailer` | دالة |
| `يمجتول_يماج_يماج_تشيك_هيدير` | `imgtool.image.Image.check_header` | دالة |
| `يمجتول_يماج_يماج_جلب_ستروكت_ينديان` | `imgtool.image.Image.get_struct_endian` | دالة |
| `يمجتول_يماج_يماج_جلب_سيجناتور` | `imgtool.image.Image.get_signature` | دالة |
| `يمجتول_يماج_يماج_جلب_ينفيل_بيانات` | `imgtool.image.Image.get_infile_data` | دالة |
| `يمجتول_يماج_يماج_حشو_إلى` | `imgtool.image.Image.pad_to` | دالة |
| `يمجتول_يماج_يماج_حمّل` | `imgtool.image.Image.load` | دالة |
| `يمجتول_يماج_يماج_حمّل_كومبريسيد` | `imgtool.image.Image.load_compressed` | دالة |
| `يمجتول_يماج_يماج_ساف` | `imgtool.image.Image.save` | دالة |
| `يمجتول_يماج_يماج_فيريفي` | `imgtool.image.Image.verify` | دالة |
| `يمجتول_يماج_يماج_يسيس_هكدف` | `imgtool.image.Image.ecies_hkdf` | دالة |
| `يمجتول_بوت_ريكورد_سو_كومبونينت_TYPE` | `imgtool.boot_record.SwComponent.TYPE` | ثابت |
| `يمجتول_بوت_ريكورد_سو_كومبونينت_سيجنير_ID` | `imgtool.boot_record.SwComponent.SIGNER_ID` | ثابت |
| `يمجتول_بوت_ريكورد_سو_كومبونينت_فيرسيون` | `imgtool.boot_record.SwComponent.VERSION` | ثابت |
| `يمجتول_بوت_ريكورد_سو_كومبونينت_ميسوريمينت_VALUE` | `imgtool.boot_record.SwComponent.MEASUREMENT_VALUE` | ثابت |
| `يمجتول_بوت_ريكورد_سو_كومبونينت_ميسوريمينت_ديسكريبتيون` | `imgtool.boot_record.SwComponent.MEASUREMENT_DESCRIPTION` | ثابت |
| `يمجتول_دومبينفو_BOOT_MAGIC` | `imgtool.dumpinfo.BOOT_MAGIC` | ثابت |
| `يمجتول_دومبينفو_BOOT_MAGIC_2` | `imgtool.dumpinfo.BOOT_MAGIC_2` | ثابت |
| `يمجتول_دومبينفو_BOOT_MAGIC_SIZE` | `imgtool.dumpinfo.BOOT_MAGIC_SIZE` | ثابت |
| `يمجتول_مفاتيح_جينيرال_اوتوجين_ميساج` | `imgtool.keys.general.AUTOGEN_MESSAGE` | ثابت |
| `يمجتول_يماج_BIN_EXT` | `imgtool.image.BIN_EXT` | ثابت |
| `يمجتول_يماج_DEP_فيرسيونس_KEY` | `imgtool.image.DEP_VERSIONS_KEY` | ثابت |
| `يمجتول_يماج_DEP_يماجيس_KEY` | `imgtool.image.DEP_IMAGES_KEY` | ثابت |
| `يمجتول_يماج_IMAGE_MAGIC` | `imgtool.image.IMAGE_MAGIC` | ثابت |
| `يمجتول_يماج_IMAGE_هيدير_SIZE` | `imgtool.image.IMAGE_HEADER_SIZE` | ثابت |
| `يمجتول_يماج_INTEL_HEX_EXT` | `imgtool.image.INTEL_HEX_EXT` | ثابت |
| `يمجتول_يماج_MAX_SW_TYPE_طول` | `imgtool.image.MAX_SW_TYPE_LENGTH` | ثابت |
| `يمجتول_يماج_TLV_INFO_MAGIC` | `imgtool.image.TLV_INFO_MAGIC` | ثابت |
| `يمجتول_يماج_TLV_INFO_SIZE` | `imgtool.image.TLV_INFO_SIZE` | ثابت |
| `يمجتول_يماج_TLV_PROT_INFO_MAGIC` | `imgtool.image.TLV_PROT_INFO_MAGIC` | ثابت |
| `يمجتول_يماج_TLV_SIZE` | `imgtool.image.TLV_SIZE` | ثابت |
| `يمجتول_يماج_TLV_فيندور_RES_MAX` | `imgtool.image.TLV_VENDOR_RES_MAX` | ثابت |
| `يمجتول_يماج_TLV_فيندور_RES_MIN` | `imgtool.image.TLV_VENDOR_RES_MIN` | ثابت |
| `يمجتول_يماج_افتراضي_MAX_ALIGN` | `imgtool.image.DEFAULT_MAX_ALIGN` | ثابت |
| `يمجتول_يماج_افتراضي_MAX_سيكتورس` | `imgtool.image.DEFAULT_MAX_SECTORS` | ثابت |
