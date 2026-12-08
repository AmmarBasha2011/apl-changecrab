# مكتبة changecrab للغة APL

مكتبة changecrab للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `changecrab`.

## التثبيت

```
عمار مكتبة تحميل changecrab
```

أو من داخل مشروعك:

```apl
استورد changecrab
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `changecrab`، فلازم تكون متسطبة:

```
pip install changecrab
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 28، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تشانجيكراب_كلينت_تشانج_كراب` | `changecrab.client.ChangeCrab` | دالة |
| `تشانجيكراب_كلينت_تشانج_كراب_إنشاء_بوست` | `changecrab.client.ChangeCrab.create_post` | دالة |
| `تشانجيكراب_كلينت_تشانج_كراب_إنشاء_تشانجيلوج` | `changecrab.client.ChangeCrab.create_changelog` | دالة |
| `تشانجيكراب_كلينت_تشانج_كراب_احذف_بوست` | `changecrab.client.ChangeCrab.delete_post` | دالة |
| `تشانجيكراب_كلينت_تشانج_كراب_احذف_تشانجيلوج` | `changecrab.client.ChangeCrab.delete_changelog` | دالة |
| `تشانجيكراب_كلينت_تشانج_كراب_جلب_تشانجيلوج` | `changecrab.client.ChangeCrab.get_changelog` | دالة |
| `تشانجيكراب_كلينت_تشانج_كراب_حدّث_بوست` | `changecrab.client.ChangeCrab.update_post` | دالة |
| `تشانجيكراب_كلينت_تشانج_كراب_حدّث_تشانجيلوج` | `changecrab.client.ChangeCrab.update_changelog` | دالة |
| `تشانجيكراب_كلينت_تشانج_كراب_قائمة_بوستس` | `changecrab.client.ChangeCrab.list_posts` | دالة |
| `تشانجيكراب_كلينت_تشانج_كراب_قائمة_تشانجيلوجس` | `changecrab.client.ChangeCrab.list_changelogs` | دالة |
| `تشانجيكراب_كلينت_تشانج_كراب_قائمة_كاتيجوريس` | `changecrab.client.ChangeCrab.list_categories` | دالة |
| `تشانجيكراب_موديلس_بوست` | `changecrab.models.Post` | دالة |
| `تشانجيكراب_موديلس_بوست_إلى_قاموس` | `changecrab.models.Post.to_dict` | دالة |
| `تشانجيكراب_موديلس_بوست_فروم_ابي` | `changecrab.models.Post.from_api` | دالة |
| `تشانجيكراب_موديلس_بوست_كاتيجوري` | `changecrab.models.PostCategory` | دالة |
| `تشانجيكراب_موديلس_بوست_كاتيجوري_فروم_ابي` | `changecrab.models.PostCategory.from_api` | دالة |
| `تشانجيكراب_موديلس_تشانجيلوج` | `changecrab.models.Changelog` | دالة |
| `تشانجيكراب_موديلس_تشانجيلوج_إلى_قاموس` | `changecrab.models.Changelog.to_dict` | دالة |
| `تشانجيكراب_موديلس_تشانجيلوج_فروم_ابي` | `changecrab.models.Changelog.from_api` | دالة |
| `تشانجيكراب_موديلس_كاتيجوري` | `changecrab.models.Category` | دالة |
| `تشانجيكراب_موديلس_كاتيجوري_إلى_قاموس` | `changecrab.models.Category.to_dict` | دالة |
| `تشانجيكراب_موديلس_كاتيجوري_فروم_ابي` | `changecrab.models.Category.from_api` | دالة |
| `تشانجيكراب_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `changecrab.exceptions.AuthenticationError` | دالة |
| `تشانجيكراب_يكسيبتيونس_تشانج_كراب_خطأ` | `changecrab.exceptions.ChangeCrabError` | دالة |
| `تشانجيكراب_يكسيبتيونس_سيرفير_خطأ` | `changecrab.exceptions.ServerError` | دالة |
| `تشانجيكراب_يكسيبتيونس_فاليداتيون_خطأ` | `changecrab.exceptions.ValidationError` | دالة |
| `تشانجيكراب_يكسيبتيونس_معدل_حد_خطأ` | `changecrab.exceptions.RateLimitError` | دالة |
| `تشانجيكراب_يكسيبتيونس_نوت_فاوند_خطأ` | `changecrab.exceptions.NotFoundError` | دالة |
| `تشانجيكراب_كلينت_تشانج_كراب_افتراضي_BASE_URL` | `changecrab.client.ChangeCrab.DEFAULT_BASE_URL` | ثابت |
| `تشانجيكراب_كلينت_تشانج_كراب_افتراضي_MAX_ريتريس` | `changecrab.client.ChangeCrab.DEFAULT_MAX_RETRIES` | ثابت |
| `تشانجيكراب_كلينت_تشانج_كراب_افتراضي_RETRY_DELAY` | `changecrab.client.ChangeCrab.DEFAULT_RETRY_DELAY` | ثابت |
| `تشانجيكراب_كلينت_تشانج_كراب_افتراضي_مهلة` | `changecrab.client.ChangeCrab.DEFAULT_TIMEOUT` | ثابت |
