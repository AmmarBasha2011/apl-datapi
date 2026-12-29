Last updated: 2026-12-20

# مكتبة datapi للغة APL

مكتبة datapi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `datapi`.

## التثبيت

```
عمار مكتبة تحميل datapi
```

أو من داخل مشروعك:

```apl
استورد datapi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `datapi`، فلازم تكون متسطبة:

```
pip install datapi
```

## الكلمات اللي بتضيفها

**102 عنصراً عربياً** (الدوال: 100، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داتا_بي_آي_إعداد_اقرأ_إعداد` | `datapi.config.read_config` | دالة |
| `داتا_بي_آي_إعداد_جلب_إعداد` | `datapi.config.get_config` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت` | `datapi.api_client.ApiClient` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_ابلي_كونسترينتس` | `datapi.api_client.ApiClient.apply_constraints` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_اكسيبت_ليسينك` | `datapi.api_client.ApiClient.accept_licence` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_تشيك_اوثينتيكاتيون` | `datapi.api_client.ApiClient.check_authentication` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_اكسيبتيد_ليسينسيس` | `datapi.api_client.ApiClient.get_accepted_licences` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_بروسيس` | `datapi.api_client.ApiClient.get_process` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_بروسيسيس` | `datapi.api_client.ApiClient.get_processes` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_جوبس` | `datapi.api_client.ApiClient.get_jobs` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_ريسولتس` | `datapi.api_client.ApiClient.get_results` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_ريموت` | `datapi.api_client.ApiClient.get_remote` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_كوليكتيون` | `datapi.api_client.ApiClient.get_collection` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_كوليكتيونس` | `datapi.api_client.ApiClient.get_collections` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_جلب_ليسينسيس` | `datapi.api_client.ApiClient.get_licences` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_دونلود_ريسولتس` | `datapi.api_client.ApiClient.download_results` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_ريتريف` | `datapi.api_client.ApiClient.retrieve` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_ستار_كوليكتيون` | `datapi.api_client.ApiClient.star_collection` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_سوبميت` | `datapi.api_client.ApiClient.submit` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_سوبميت_اند_انتظار_عند_ريسولتس` | `datapi.api_client.ApiClient.submit_and_wait_on_results` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_ونستار_كوليكتيون` | `datapi.api_client.ApiClient.unstar_collection` | دالة |
| `داتا_بي_آي_ابي_كلينت_ابي_كلينت_يستيمات_كوستس` | `datapi.api_client.ApiClient.estimate_costs` | دالة |
| `داتا_بي_آي_بروسيسينج_ابي_ريسبونس` | `datapi.processing.ApiResponse` | دالة |
| `داتا_بي_آي_بروسيسينج_ابي_ريسبونس_باجيناتيد` | `datapi.processing.ApiResponsePaginated` | دالة |
| `داتا_بي_آي_بروسيسينج_ابي_ريسبونس_خطأ` | `datapi.processing.ApiResponse.error` | دالة |
| `داتا_بي_آي_بروسيسينج_ابي_ريسبونس_ديبوج` | `datapi.processing.ApiResponse.debug` | دالة |
| `داتا_بي_آي_بروسيسينج_ابي_ريسبونس_سجل` | `datapi.processing.ApiResponse.log` | دالة |
| `داتا_بي_آي_بروسيسينج_ابي_ريسبونس_سجل_ميساجيس` | `datapi.processing.ApiResponse.log_messages` | دالة |
| `داتا_بي_آي_بروسيسينج_ابي_ريسبونس_فروم_ريكويست` | `datapi.processing.ApiResponse.from_request` | دالة |
| `داتا_بي_آي_بروسيسينج_ابي_ريسبونس_معلومات` | `datapi.processing.ApiResponse.info` | دالة |
| `داتا_بي_آي_بروسيسينج_ابي_ريسبونس_وارنينج` | `datapi.processing.ApiResponse.warning` | دالة |
| `داتا_بي_آي_بروسيسينج_بروسيس` | `datapi.processing.Process` | دالة |
| `داتا_بي_آي_بروسيسينج_بروسيس_ابلي_كونسترينتس` | `datapi.processing.Process.apply_constraints` | دالة |
| `داتا_بي_آي_بروسيسينج_بروسيس_سوبميت` | `datapi.processing.Process.submit` | دالة |
| `داتا_بي_آي_بروسيسينج_بروسيس_يستيمات_كوستس` | `datapi.processing.Process.estimate_costs` | دالة |
| `داتا_بي_آي_بروسيسينج_بروسيسيس` | `datapi.processing.Processes` | دالة |
| `داتا_بي_آي_بروسيسينج_بروسيسينج` | `datapi.processing.Processing` | دالة |
| `داتا_بي_آي_بروسيسينج_بروسيسينج_جلب_بروسيس` | `datapi.processing.Processing.get_process` | دالة |
| `داتا_بي_آي_بروسيسينج_بروسيسينج_جلب_بروسيسيس` | `datapi.processing.Processing.get_processes` | دالة |
| `داتا_بي_آي_بروسيسينج_بروسيسينج_جلب_جوب` | `datapi.processing.Processing.get_job` | دالة |
| `داتا_بي_آي_بروسيسينج_بروسيسينج_جلب_جوبس` | `datapi.processing.Processing.get_jobs` | دالة |
| `داتا_بي_آي_بروسيسينج_بروسيسينج_سوبميت` | `datapi.processing.Processing.submit` | دالة |
| `داتا_بي_آي_بروسيسينج_بروسيسينج_فيليد_خطأ` | `datapi.processing.ProcessingFailedError` | دالة |
| `داتا_بي_آي_بروسيسينج_جلب_ليفيل_اند_ميساج` | `datapi.processing.get_level_and_message` | دالة |
| `داتا_بي_آي_بروسيسينج_جوب` | `datapi.processing.Job` | دالة |
| `داتا_بي_آي_بروسيسينج_جوب_جلب_ريموت` | `datapi.processing.Job.get_remote` | دالة |
| `داتا_بي_آي_بروسيسينج_جوب_ماك_ريموت` | `datapi.processing.Job.make_remote` | دالة |
| `داتا_بي_آي_بروسيسينج_جوبس` | `datapi.processing.Jobs` | دالة |
| `داتا_بي_آي_بروسيسينج_خطأ_جسون_إلى_ميساج` | `datapi.processing.error_json_to_message` | دالة |
| `داتا_بي_آي_بروسيسينج_دونلود_خطأ` | `datapi.processing.DownloadError` | دالة |
| `داتا_بي_آي_بروسيسينج_ريسولتس` | `datapi.processing.Results` | دالة |
| `داتا_بي_آي_بروسيسينج_ريسولتس_دونلود` | `datapi.processing.Results.download` | دالة |
| `داتا_بي_آي_بروسيسينج_ريكويست_كوارجس` | `datapi.processing.RequestKwargs` | دالة |
| `داتا_بي_آي_بروسيسينج_ريموت` | `datapi.processing.Remote` | دالة |
| `داتا_بي_آي_بروسيسينج_ريموت_احذف` | `datapi.processing.Remote.delete` | دالة |
| `داتا_بي_آي_بروسيسينج_ريموت_جلب_ريسولتس` | `datapi.processing.Remote.get_results` | دالة |
| `داتا_بي_آي_بروسيسينج_ريموت_حدّث` | `datapi.processing.Remote.update` | دالة |
| `داتا_بي_آي_بروسيسينج_ريموت_خطأ` | `datapi.processing.Remote.error` | دالة |
| `داتا_بي_آي_بروسيسينج_ريموت_دونلود` | `datapi.processing.Remote.download` | دالة |
| `داتا_بي_آي_بروسيسينج_ريموت_ديبوج` | `datapi.processing.Remote.debug` | دالة |
| `داتا_بي_آي_بروسيسينج_ريموت_ريبلي` | `datapi.processing.Remote.reply` | دالة |
| `داتا_بي_آي_بروسيسينج_ريموت_سجل` | `datapi.processing.Remote.log` | دالة |
| `داتا_بي_آي_بروسيسينج_ريموت_ماك_ريسولتس` | `datapi.processing.Remote.make_results` | دالة |
| `داتا_بي_آي_بروسيسينج_ريموت_معلومات` | `datapi.processing.Remote.info` | دالة |
| `داتا_بي_آي_بروسيسينج_ريموت_وارنينج` | `datapi.processing.Remote.warning` | دالة |
| `داتا_بي_آي_بروسيسينج_سجل` | `datapi.processing.log` | دالة |
| `داتا_بي_آي_بروسيسينج_كادس_ريس_فور_ستاتوس` | `datapi.processing.cads_raise_for_status` | دالة |
| `داتا_بي_آي_بروسيسينج_لينك_خطأ` | `datapi.processing.LinkError` | دالة |
| `داتا_بي_آي_بروفيل_بروفيل` | `datapi.profile.Profile` | دالة |
| `داتا_بي_آي_بروفيل_بروفيل_اكسيبت_ليسينك` | `datapi.profile.Profile.accept_licence` | دالة |
| `داتا_بي_آي_بروفيل_بروفيل_اكسيبتيد_ليسينسيس` | `datapi.profile.Profile.accepted_licences` | دالة |
| `داتا_بي_آي_بروفيل_بروفيل_تشيك_اوثينتيكاتيون` | `datapi.profile.Profile.check_authentication` | دالة |
| `داتا_بي_آي_بروفيل_بروفيل_ستار_كوليكتيون` | `datapi.profile.Profile.star_collection` | دالة |
| `داتا_بي_آي_بروفيل_بروفيل_ونستار_كوليكتيون` | `datapi.profile.Profile.unstar_collection` | دالة |
| `داتا_بي_آي_كاتالوجوي_كاتالوجوي` | `datapi.catalogue.Catalogue` | دالة |
| `داتا_بي_آي_كاتالوجوي_كاتالوجوي_جلب_كوليكتيون` | `datapi.catalogue.Catalogue.get_collection` | دالة |
| `داتا_بي_آي_كاتالوجوي_كاتالوجوي_جلب_كوليكتيونس` | `datapi.catalogue.Catalogue.get_collections` | دالة |
| `داتا_بي_آي_كاتالوجوي_كاتالوجوي_جلب_ليسينسيس` | `datapi.catalogue.Catalogue.get_licenses` | دالة |
| `داتا_بي_آي_كاتالوجوي_كوليكتيون` | `datapi.catalogue.Collection` | دالة |
| `داتا_بي_آي_كاتالوجوي_كوليكتيون_ابلي_كونسترينتس` | `datapi.catalogue.Collection.apply_constraints` | دالة |
| `داتا_بي_آي_كاتالوجوي_كوليكتيون_سوبميت` | `datapi.catalogue.Collection.submit` | دالة |
| `داتا_بي_آي_كاتالوجوي_كوليكتيون_يستيمات_كوستس` | `datapi.catalogue.Collection.estimate_costs` | دالة |
| `داتا_بي_آي_كاتالوجوي_كوليكتيونس` | `datapi.catalogue.Collections` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_تسجيل_كونتيكست` | `datapi.legacy_api_client.LoggingContext` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت` | `datapi.legacy_api_client.LegacyApiClient` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_خطأ` | `datapi.legacy_api_client.LegacyApiClient.error` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_دونلود` | `datapi.legacy_api_client.LegacyApiClient.download` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_ديبوج` | `datapi.legacy_api_client.LegacyApiClient.debug` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_روبوست` | `datapi.legacy_api_client.LegacyApiClient.robust` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_ريتريف` | `datapi.legacy_api_client.LegacyApiClient.retrieve` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_ريس_تولبوكس_خطأ` | `datapi.legacy_api_client.LegacyApiClient.raise_toolbox_error` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_ريموت` | `datapi.legacy_api_client.LegacyApiClient.remote` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_ستاتوس` | `datapi.legacy_api_client.LegacyApiClient.status` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_سجل` | `datapi.legacy_api_client.LegacyApiClient.log` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_سيرفيك` | `datapi.legacy_api_client.LegacyApiClient.service` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_معلومات` | `datapi.legacy_api_client.LegacyApiClient.info` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_وارنينج` | `datapi.legacy_api_client.LegacyApiClient.warning` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_وركفلو` | `datapi.legacy_api_client.LegacyApiClient.workflow` | دالة |
| `داتا_بي_آي_ليجاسي_ابي_كلينت_ليجاسي_ابي_كلينت_يسوي_ديبريكاتيد_كوارجس_وارنينج` | `datapi.legacy_api_client.LegacyApiClient.issue_deprecated_kwargs_warning` | دالة |
| `داتا_بي_آي_وتيلس_نص_إلى_تاريخ_ووقت` | `datapi.utils.string_to_datetime` | دالة |
| `داتا_بي_آي_إعداد_إعداد_بريفيكس` | `datapi.config.CONFIG_PREFIX` | ثابت |
| `داتا_بي_آي_إعداد_سوبورتيد_API_فيرسيون` | `datapi.config.SUPPORTED_API_VERSION` | ثابت |
