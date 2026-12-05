"""مولّد تلقائياً — مكتبة imgtool لـ APL.

مكتبة imgtool للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية imgtool، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMGTOOL_FUNCS = {
    "يمجتول_بوت_ريكورد_إنشاء_سو_كومبونينت_بيانات": "imgtool.boot_record.create_sw_component_data",
    "يمجتول_بوت_ريكورد_سو_كومبونينت": "imgtool.boot_record.SwComponent",
    "يمجتول_دومبينفو_بارس_بوت_ماجيك": "imgtool.dumpinfo.parse_boot_magic",
    "يمجتول_دومبينفو_بارس_حجم": "imgtool.dumpinfo.parse_size",
    "يمجتول_دومبينفو_بارس_ستاتوس": "imgtool.dumpinfo.parse_status",
    "يمجتول_دومبينفو_بارس_ينك": "imgtool.dumpinfo.parse_enc",
    "يمجتول_دومبينفو_فرّغ_يمجينفو": "imgtool.dumpinfo.dump_imginfo",
    "يمجتول_فيرسيون_ديكود_فيرسيون": "imgtool.version.decode_version",
    "يمجتول_فيرسيون_سيمي_سيم_فيرسيون": "imgtool.version.SemiSemVersion",
    "يمجتول_مفاتيح_ايسكو_AESKW_مفتاح": "imgtool.keys.aeskw.AESKWKey",
    "يمجتول_مفاتيح_باسورد_ريكويريد": "imgtool.keys.PasswordRequired",
    "يمجتول_مفاتيح_بريفاتيبيتيس_بريفات_بايتات_ميكسين": "imgtool.keys.privatebytes.PrivateBytesMixin",
    "يمجتول_مفاتيح_جينيرال_بيلود_سيجنير": "imgtool.keys.general.PayloadSigner",
    "يمجتول_مفاتيح_جينيرال_بيلود_سيجنير_سيجن": "imgtool.keys.general.PayloadSigner.sign",
    "يمجتول_مفاتيح_جينيرال_ديجيست_سيجنير": "imgtool.keys.general.DigestSigner",
    "يمجتول_مفاتيح_جينيرال_ديجيست_سيجنير_سيجن_ديجيست": "imgtool.keys.general.DigestSigner.sign_digest",
    "يمجتول_مفاتيح_جينيرال_مفتاح_كلاس": "imgtool.keys.general.KeyClass",
    "يمجتول_مفاتيح_جينيرال_مفتاح_كلاس_يميت_بريفات": "imgtool.keys.general.KeyClass.emit_private",
    "يمجتول_مفاتيح_جينيرال_مفتاح_كلاس_يميت_بوبليك_بيم": "imgtool.keys.general.KeyClass.emit_public_pem",
    "يمجتول_مفاتيح_جينيرال_مفتاح_كلاس_يميت_راو_بوبليك": "imgtool.keys.general.KeyClass.emit_raw_public",
    "يمجتول_مفاتيح_جينيرال_مفتاح_كلاس_يميت_راو_بوبليك_هاش": "imgtool.keys.general.KeyClass.emit_raw_public_hash",
    "يمجتول_مفاتيح_جينيرال_مفتاح_كلاس_يميت_روست_بوبليك": "imgtool.keys.general.KeyClass.emit_rust_public",
    "يمجتول_مفاتيح_جينيرال_مفتاح_كلاس_يميت_ك_بوبليك": "imgtool.keys.general.KeyClass.emit_c_public",
    "يمجتول_مفاتيح_جينيرال_مفتاح_كلاس_يميت_ك_بوبليك_هاش": "imgtool.keys.general.KeyClass.emit_c_public_hash",
    "يمجتول_مفاتيح_جينيرال_ملف_هاندلير": "imgtool.keys.general.FileHandler",
    "يمجتول_مفاتيح_حمّل": "imgtool.keys.load",
    "يمجتول_مفاتيح_رسا_RSA": "imgtool.keys.rsa.RSA",
    "يمجتول_مفاتيح_رسا_RSA_بوبليك": "imgtool.keys.rsa.RSAPublic",
    "يمجتول_مفاتيح_رسا_RSA_بوبليك_جلب_بريفات_بايتات": "imgtool.keys.rsa.RSAPublic.get_private_bytes",
    "يمجتول_مفاتيح_رسا_RSA_بوبليك_جلب_بوبليك_بايتات": "imgtool.keys.rsa.RSAPublic.get_public_bytes",
    "يمجتول_مفاتيح_رسا_RSA_بوبليك_جلب_بوبليك_بيم": "imgtool.keys.rsa.RSAPublic.get_public_pem",
    "يمجتول_مفاتيح_رسا_RSA_بوبليك_سيج_تلف": "imgtool.keys.rsa.RSAPublic.sig_tlv",
    "يمجتول_مفاتيح_رسا_RSA_بوبليك_سيج_طول": "imgtool.keys.rsa.RSAPublic.sig_len",
    "يمجتول_مفاتيح_رسا_RSA_بوبليك_سيج_نوع": "imgtool.keys.rsa.RSAPublic.sig_type",
    "يمجتول_مفاتيح_رسا_RSA_بوبليك_شورتنام": "imgtool.keys.rsa.RSAPublic.shortname",
    "يمجتول_مفاتيح_رسا_RSA_بوبليك_فيريفي": "imgtool.keys.rsa.RSAPublic.verify",
    "يمجتول_مفاتيح_رسا_RSA_بوبليك_مفتاح_حجم": "imgtool.keys.rsa.RSAPublic.key_size",
    "يمجتول_مفاتيح_رسا_RSA_بوبليك_يكسبورت_بريفات": "imgtool.keys.rsa.RSAPublic.export_private",
    "يمجتول_مفاتيح_رسا_RSA_بوبليك_يكسبورت_بوبليك": "imgtool.keys.rsa.RSAPublic.export_public",
    "يمجتول_مفاتيح_رسا_RSA_جلب_بريفات_بايتات": "imgtool.keys.rsa.RSA.get_private_bytes",
    "يمجتول_مفاتيح_رسا_RSA_جينيرات": "imgtool.keys.rsa.RSA.generate",
    "يمجتول_مفاتيح_رسا_RSA_سيجن": "imgtool.keys.rsa.RSA.sign",
    "يمجتول_مفاتيح_رسا_RSA_وساج_خطأ": "imgtool.keys.rsa.RSAUsageError",
    "يمجتول_مفاتيح_رسا_RSA_يكسبورت_بريفات": "imgtool.keys.rsa.RSA.export_private",
    "يمجتول_مفاتيح_كس_25519_X_25519_بوبليك": "imgtool.keys.x25519.X25519Public",
    "يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_جلب_بريفات_بايتات": "imgtool.keys.x25519.X25519Public.get_private_bytes",
    "يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_جلب_بوبليك_بايتات": "imgtool.keys.x25519.X25519Public.get_public_bytes",
    "يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_جلب_بوبليك_بيم": "imgtool.keys.x25519.X25519Public.get_public_pem",
    "يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_سيج_تلف": "imgtool.keys.x25519.X25519Public.sig_tlv",
    "يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_سيج_طول": "imgtool.keys.x25519.X25519Public.sig_len",
    "يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_سيج_نوع": "imgtool.keys.x25519.X25519Public.sig_type",
    "يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_شورتنام": "imgtool.keys.x25519.X25519Public.shortname",
    "يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_يكسبورت_بريفات": "imgtool.keys.x25519.X25519Public.export_private",
    "يمجتول_مفاتيح_كس_25519_X_25519_بوبليك_يكسبورت_بوبليك": "imgtool.keys.x25519.X25519Public.export_public",
    "يمجتول_مفاتيح_كس_25519_X_25519_وساج_خطأ": "imgtool.keys.x25519.X25519UsageError",
    "يمجتول_مفاتيح_كس_25519_كس2519": "imgtool.keys.x25519.X25519",
    "يمجتول_مفاتيح_كس_25519_كس2519_جلب_بريفات_بايتات": "imgtool.keys.x25519.X25519.get_private_bytes",
    "يمجتول_مفاتيح_كس_25519_كس2519_جينيرات": "imgtool.keys.x25519.X25519.generate",
    "يمجتول_مفاتيح_كس_25519_كس2519_سيجن_ديجيست": "imgtool.keys.x25519.X25519.sign_digest",
    "يمجتول_مفاتيح_كس_25519_كس2519_فيريفي_ديجيست": "imgtool.keys.x25519.X25519.verify_digest",
    "يمجتول_مفاتيح_كس_25519_كس2519_يكسبورت_بريفات": "imgtool.keys.x25519.X25519.export_private",
    "يمجتول_مفاتيح_يد_25519_يد_25519": "imgtool.keys.ed25519.Ed25519",
    "يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك": "imgtool.keys.ed25519.Ed25519Public",
    "يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_جلب_بريفات_بايتات": "imgtool.keys.ed25519.Ed25519Public.get_private_bytes",
    "يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_جلب_بوبليك_بايتات": "imgtool.keys.ed25519.Ed25519Public.get_public_bytes",
    "يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_جلب_بوبليك_بيم": "imgtool.keys.ed25519.Ed25519Public.get_public_pem",
    "يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_سيج_تلف": "imgtool.keys.ed25519.Ed25519Public.sig_tlv",
    "يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_سيج_طول": "imgtool.keys.ed25519.Ed25519Public.sig_len",
    "يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_سيج_نوع": "imgtool.keys.ed25519.Ed25519Public.sig_type",
    "يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_شورتنام": "imgtool.keys.ed25519.Ed25519Public.shortname",
    "يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_فيريفي_ديجيست": "imgtool.keys.ed25519.Ed25519Public.verify_digest",
    "يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_يكسبورت_بريفات": "imgtool.keys.ed25519.Ed25519Public.export_private",
    "يمجتول_مفاتيح_يد_25519_يد_25519_بوبليك_يكسبورت_بوبليك": "imgtool.keys.ed25519.Ed25519Public.export_public",
    "يمجتول_مفاتيح_يد_25519_يد_25519_جلب_بريفات_بايتات": "imgtool.keys.ed25519.Ed25519.get_private_bytes",
    "يمجتول_مفاتيح_يد_25519_يد_25519_جينيرات": "imgtool.keys.ed25519.Ed25519.generate",
    "يمجتول_مفاتيح_يد_25519_يد_25519_سيجن_ديجيست": "imgtool.keys.ed25519.Ed25519.sign_digest",
    "يمجتول_مفاتيح_يد_25519_يد_25519_وساج_خطأ": "imgtool.keys.ed25519.Ed25519UsageError",
    "يمجتول_مفاتيح_يد_25519_يد_25519_يكسبورت_بريفات": "imgtool.keys.ed25519.Ed25519.export_private",
    "يمجتول_مفاتيح_يكدسا_ECDSA_256_P_1_بوبليك": "imgtool.keys.ecdsa.ECDSA256P1Public",
    "يمجتول_مفاتيح_يكدسا_ECDSA_256_P_1_بوبليك_سيج_تلف": "imgtool.keys.ecdsa.ECDSA256P1Public.sig_tlv",
    "يمجتول_مفاتيح_يكدسا_ECDSA_256_P_1_بوبليك_سيج_طول": "imgtool.keys.ecdsa.ECDSA256P1Public.sig_len",
    "يمجتول_مفاتيح_يكدسا_ECDSA_256_P_1_بوبليك_سيج_نوع": "imgtool.keys.ecdsa.ECDSA256P1Public.sig_type",
    "يمجتول_مفاتيح_يكدسا_ECDSA_256_P_1_بوبليك_شورتنام": "imgtool.keys.ecdsa.ECDSA256P1Public.shortname",
    "يمجتول_مفاتيح_يكدسا_ECDSA_256_P_1_بوبليك_فيريفي": "imgtool.keys.ecdsa.ECDSA256P1Public.verify",
    "يمجتول_مفاتيح_يكدسا_ECDSA_384_P_1_بوبليك": "imgtool.keys.ecdsa.ECDSA384P1Public",
    "يمجتول_مفاتيح_يكدسا_ECDSA_384_P_1_بوبليك_سيج_تلف": "imgtool.keys.ecdsa.ECDSA384P1Public.sig_tlv",
    "يمجتول_مفاتيح_يكدسا_ECDSA_384_P_1_بوبليك_سيج_طول": "imgtool.keys.ecdsa.ECDSA384P1Public.sig_len",
    "يمجتول_مفاتيح_يكدسا_ECDSA_384_P_1_بوبليك_سيج_نوع": "imgtool.keys.ecdsa.ECDSA384P1Public.sig_type",
    "يمجتول_مفاتيح_يكدسا_ECDSA_384_P_1_بوبليك_شورتنام": "imgtool.keys.ecdsa.ECDSA384P1Public.shortname",
    "يمجتول_مفاتيح_يكدسا_ECDSA_384_P_1_بوبليك_فيريفي": "imgtool.keys.ecdsa.ECDSA384P1Public.verify",
    "يمجتول_مفاتيح_يكدسا_ECDSA_بريفات_مفتاح": "imgtool.keys.ecdsa.ECDSAPrivateKey",
    "يمجتول_مفاتيح_يكدسا_ECDSA_بريفات_مفتاح_جلب_بريفات_بايتات": "imgtool.keys.ecdsa.ECDSAPrivateKey.get_private_bytes",
    "يمجتول_مفاتيح_يكدسا_ECDSA_بريفات_مفتاح_يكسبورت_بريفات": "imgtool.keys.ecdsa.ECDSAPrivateKey.export_private",
    "يمجتول_مفاتيح_يكدسا_ECDSA_بوبليك_مفتاح": "imgtool.keys.ecdsa.ECDSAPublicKey",
    "يمجتول_مفاتيح_يكدسا_ECDSA_بوبليك_مفتاح_جلب_بريفات_بايتات": "imgtool.keys.ecdsa.ECDSAPublicKey.get_private_bytes",
    "يمجتول_مفاتيح_يكدسا_ECDSA_بوبليك_مفتاح_جلب_بوبليك_بايتات": "imgtool.keys.ecdsa.ECDSAPublicKey.get_public_bytes",
    "يمجتول_مفاتيح_يكدسا_ECDSA_بوبليك_مفتاح_جلب_بوبليك_بيم": "imgtool.keys.ecdsa.ECDSAPublicKey.get_public_pem",
    "يمجتول_مفاتيح_يكدسا_ECDSA_بوبليك_مفتاح_يكسبورت_بريفات": "imgtool.keys.ecdsa.ECDSAPublicKey.export_private",
    "يمجتول_مفاتيح_يكدسا_ECDSA_بوبليك_مفتاح_يكسبورت_بوبليك": "imgtool.keys.ecdsa.ECDSAPublicKey.export_public",
    "يمجتول_مفاتيح_يكدسا_ECDSA_وساج_خطأ": "imgtool.keys.ecdsa.ECDSAUsageError",
    "يمجتول_مفاتيح_يكدسا_يكدسا256ب1": "imgtool.keys.ecdsa.ECDSA256P1",
    "يمجتول_مفاتيح_يكدسا_يكدسا256ب1_جينيرات": "imgtool.keys.ecdsa.ECDSA256P1.generate",
    "يمجتول_مفاتيح_يكدسا_يكدسا256ب1_راو_سيجن": "imgtool.keys.ecdsa.ECDSA256P1.raw_sign",
    "يمجتول_مفاتيح_يكدسا_يكدسا256ب1_سيجن": "imgtool.keys.ecdsa.ECDSA256P1.sign",
    "يمجتول_مفاتيح_يكدسا_يكدسا384ب1": "imgtool.keys.ecdsa.ECDSA384P1",
    "يمجتول_مفاتيح_يكدسا_يكدسا384ب1_جينيرات": "imgtool.keys.ecdsa.ECDSA384P1.generate",
    "يمجتول_مفاتيح_يكدسا_يكدسا384ب1_راو_سيجن": "imgtool.keys.ecdsa.ECDSA384P1.raw_sign",
    "يمجتول_مفاتيح_يكدسا_يكدسا384ب1_سيجن": "imgtool.keys.ecdsa.ECDSA384P1.sign",
    "يمجتول_مين_إنشاء_لزما_2_هيدير": "imgtool.main.create_lzma2_header",
    "يمجتول_مين_الياسيس_جمّع": "imgtool.main.AliasesGroup",
    "يمجتول_مين_الياسيس_جمّع_جلب_كوماند": "imgtool.main.AliasesGroup.get_command",
    "يمجتول_مين_الياسيس_جمّع_قائمة_كوماندس": "imgtool.main.AliasesGroup.list_commands",
    "يمجتول_مين_باسيد_صحيح_بارام_نوع": "imgtool.main.BasedIntParamType",
    "يمجتول_مين_باسيد_صحيح_بارام_نوع_كونفيرت": "imgtool.main.BasedIntParamType.convert",
    "يمجتول_مين_جلب_باسورد": "imgtool.main.get_password",
    "يمجتول_مين_جلب_ديبيندينسيس": "imgtool.main.get_dependencies",
    "يمجتول_مين_جين_رسا_2048": "imgtool.main.gen_rsa2048",
    "يمجتول_مين_جين_رسا_3072": "imgtool.main.gen_rsa3072",
    "يمجتول_مين_جين_كس_25519": "imgtool.main.gen_x25519",
    "يمجتول_مين_جين_يد_25519": "imgtool.main.gen_ed25519",
    "يمجتول_مين_جين_يكدسا_ب_256": "imgtool.main.gen_ecdsa_p256",
    "يمجتول_مين_جين_يكدسا_ب_384": "imgtool.main.gen_ecdsa_p384",
    "يمجتول_مين_حمّل_سيجناتور": "imgtool.main.load_signature",
    "يمجتول_مين_حمّل_مفتاح": "imgtool.main.load_key",
    "يمجتول_مين_ساف_سيجناتور": "imgtool.main.save_signature",
    "يمجتول_مين_فاليدات_سيكوريتي_كاونتير": "imgtool.main.validate_security_counter",
    "يمجتول_مين_فاليدات_فيرسيون": "imgtool.main.validate_version",
    "يمجتول_مين_فاليدات_هيدير_حجم": "imgtool.main.validate_header_size",
    "يمجتول_يماج_SHA_اند_الج_T": "imgtool.image.SHAAndAlgT",
    "يمجتول_يماج_TLV": "imgtool.image.TLV",
    "يمجتول_يماج_TLV_أضف": "imgtool.image.TLV.add",
    "يمجتول_يماج_TLV_جلب": "imgtool.image.TLV.get",
    "يمجتول_يماج_اليجن_وب": "imgtool.image.align_up",
    "يمجتول_يماج_بارس_ويد": "imgtool.image.parse_uuid",
    "يمجتول_يماج_تلف_شا_إلى_شا": "imgtool.image.tlv_sha_to_sha",
    "يمجتول_يماج_تلف_مطابقات_مفتاح_نوع": "imgtool.image.tlv_matches_key_type",
    "يمجتول_يماج_جلب_ديجيست": "imgtool.image.get_digest",
    "يمجتول_يماج_فيريفي_نتيجة": "imgtool.image.VerifyResult",
    "يمجتول_يماج_مفتاح_اند_وسير_شا_إلى_الج_اند_تلف": "imgtool.image.key_and_user_sha_to_alg_and_tlv",
    "يمجتول_يماج_هل_شا_تلف": "imgtool.image.is_sha_tlv",
    "يمجتول_يماج_يماج": "imgtool.image.Image",
    "يمجتول_يماج_يماج_أضف_هيدير": "imgtool.image.Image.add_header",
    "يمجتول_يماج_يماج_إنشاء": "imgtool.image.Image.create",
    "يمجتول_يماج_يماج_تشيك_تريلير": "imgtool.image.Image.check_trailer",
    "يمجتول_يماج_يماج_تشيك_هيدير": "imgtool.image.Image.check_header",
    "يمجتول_يماج_يماج_جلب_ستروكت_ينديان": "imgtool.image.Image.get_struct_endian",
    "يمجتول_يماج_يماج_جلب_سيجناتور": "imgtool.image.Image.get_signature",
    "يمجتول_يماج_يماج_جلب_ينفيل_بيانات": "imgtool.image.Image.get_infile_data",
    "يمجتول_يماج_يماج_حشو_إلى": "imgtool.image.Image.pad_to",
    "يمجتول_يماج_يماج_حمّل": "imgtool.image.Image.load",
    "يمجتول_يماج_يماج_حمّل_كومبريسيد": "imgtool.image.Image.load_compressed",
    "يمجتول_يماج_يماج_ساف": "imgtool.image.Image.save",
    "يمجتول_يماج_يماج_فيريفي": "imgtool.image.Image.verify",
    "يمجتول_يماج_يماج_يسيس_هكدف": "imgtool.image.Image.ecies_hkdf",
}

IMGTOOL_CONSTS = {
    "يمجتول_بوت_ريكورد_سو_كومبونينت_TYPE": "imgtool.boot_record.SwComponent.TYPE",
    "يمجتول_بوت_ريكورد_سو_كومبونينت_سيجنير_ID": "imgtool.boot_record.SwComponent.SIGNER_ID",
    "يمجتول_بوت_ريكورد_سو_كومبونينت_فيرسيون": "imgtool.boot_record.SwComponent.VERSION",
    "يمجتول_بوت_ريكورد_سو_كومبونينت_ميسوريمينت_VALUE": "imgtool.boot_record.SwComponent.MEASUREMENT_VALUE",
    "يمجتول_بوت_ريكورد_سو_كومبونينت_ميسوريمينت_ديسكريبتيون": "imgtool.boot_record.SwComponent.MEASUREMENT_DESCRIPTION",
    "يمجتول_دومبينفو_BOOT_MAGIC": "imgtool.dumpinfo.BOOT_MAGIC",
    "يمجتول_دومبينفو_BOOT_MAGIC_2": "imgtool.dumpinfo.BOOT_MAGIC_2",
    "يمجتول_دومبينفو_BOOT_MAGIC_SIZE": "imgtool.dumpinfo.BOOT_MAGIC_SIZE",
    "يمجتول_مفاتيح_جينيرال_اوتوجين_ميساج": "imgtool.keys.general.AUTOGEN_MESSAGE",
    "يمجتول_يماج_BIN_EXT": "imgtool.image.BIN_EXT",
    "يمجتول_يماج_DEP_فيرسيونس_KEY": "imgtool.image.DEP_VERSIONS_KEY",
    "يمجتول_يماج_DEP_يماجيس_KEY": "imgtool.image.DEP_IMAGES_KEY",
    "يمجتول_يماج_IMAGE_MAGIC": "imgtool.image.IMAGE_MAGIC",
    "يمجتول_يماج_IMAGE_هيدير_SIZE": "imgtool.image.IMAGE_HEADER_SIZE",
    "يمجتول_يماج_INTEL_HEX_EXT": "imgtool.image.INTEL_HEX_EXT",
    "يمجتول_يماج_MAX_SW_TYPE_طول": "imgtool.image.MAX_SW_TYPE_LENGTH",
    "يمجتول_يماج_TLV_INFO_MAGIC": "imgtool.image.TLV_INFO_MAGIC",
    "يمجتول_يماج_TLV_INFO_SIZE": "imgtool.image.TLV_INFO_SIZE",
    "يمجتول_يماج_TLV_PROT_INFO_MAGIC": "imgtool.image.TLV_PROT_INFO_MAGIC",
    "يمجتول_يماج_TLV_SIZE": "imgtool.image.TLV_SIZE",
    "يمجتول_يماج_TLV_فيندور_RES_MAX": "imgtool.image.TLV_VENDOR_RES_MAX",
    "يمجتول_يماج_TLV_فيندور_RES_MIN": "imgtool.image.TLV_VENDOR_RES_MIN",
    "يمجتول_يماج_افتراضي_MAX_ALIGN": "imgtool.image.DEFAULT_MAX_ALIGN",
    "يمجتول_يماج_افتراضي_MAX_سيكتورس": "imgtool.image.DEFAULT_MAX_SECTORS",
}

IMPORT_MODULES = ['imgtool', 'imgtool.boot_record', 'imgtool.dumpinfo', 'imgtool.image', 'imgtool.keys', 'imgtool.keys.aeskw', 'imgtool.keys.ecdsa', 'imgtool.keys.ed25519', 'imgtool.keys.general', 'imgtool.keys.privatebytes', 'imgtool.keys.rsa', 'imgtool.keys.x25519', 'imgtool.main', 'imgtool.version']
IMPORT_CHECK = r"(?<![\w.])(?:imgtool)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMGTOOL_HELP = [
    "# imgtool - مكتبة imgtool للغة APL",
]

_IMGTOOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _imgtool_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMGTOOL_CONSTS:
        return IMGTOOL_CONSTS[word]
    if word in IMGTOOL_FUNCS:
        return IMGTOOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMGTOOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMGTOOL_TOKEN.sub(_imgtool_replace, text)
