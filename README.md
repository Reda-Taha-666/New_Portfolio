# 🚀 موقع وبورتفوليو رضا طه (Reda Taha) - Django Backend & Full Stack

موقع شخصي وبورتفوليو هندسي وبرمجي متكامل مبني باستخدام إطار العمل **Django**، مع لوحة تحكم إدارية حديثة لإدارة المشاريع، التدوينات، المهارات، والخدمات، ونظام تفاعلي للتعليقات والتواصل ومحركات البحث (SEO).

---

## 🛠️ المميزات التقنية الرئيسية

1. **إدارة المحتوى عبر لوحة الأدمن (Django Admin):**
   - **الملف الشخصي وإعدادات الموقع:** تعديل الاسم، الوصف، نصوص الترحيب، روابط التواصل، والصور الشخصية.
   - **المشاريع (Projects):** إضافة وتعديل المشاريع مع روابط المعاينة الحية وكود GitHub، معرض صور، التحديات الهندسية، والمميزات.
   - **مجالات الاهتمام والخدمات (Focus Areas):** إضافة وتعديل مجالات التخصص وأيقونات FontAwesome وترتيبها بسهولة.
   - **المهارات التقنية (Skills):** تصنيف المهارات (لغات، أطر عمل، عتاد) مع نسب الإتقان وإمكانية إبرازها في الواجهة.
   - **المدونة والمقالات (Blog):** كتابة وتنسيق المقالات بدعم كامل لكود HTML والأكواد البرمجية وصور الغلاف.
   - **نظام التعليقات (Comments):** تعليقات تفاعلية من الزوار مع إمكانية المراجعة والاعتماد أو الحذف من لوحة الأدمن.
   - **صندوق الرسائل (Contact Messages):** استلام رسائل الزوار وحفظها في قاعدة البيانات ومراجعتها كرسائل مقروءة/غير مقروءة.

2. **تحسين محركات البحث (SEO & Performance):**
   - خريطة موقع ديناميكية تلقائية عبر `/sitemap.xml`.
   - ملف توجيه الروبوتات عبر `/robots.txt`.
   - وسوم OpenGraph و Twitter Cards مخصصة لكل مشروع ومقال.

---

## 💻 طريقة التشغيل محلياً (Local Run)

1. **تثبيت المتطلبات:**
```bash
pip install -r requirements.txt
```

2. **تشغيل خادم التطوير:**
```bash
python manage.py runserver
```

3. **افتح المتصفح على:**
- الموقع الرئيسي: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- صفحة المشاريع: [http://127.0.0.1:8000/projects/](http://127.0.0.1:8000/projects/)
- صفحة المدونة: [http://127.0.0.1:8000/blog/](http://127.0.0.1:8000/blog/)
- لوحة تحكم الأدمن: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## 🔑 بيانات تسجيل الدخول للوحة الأدمن

- **اسم المستخدم (Username):** `admin`
- **كلمة المرور (Password):** `admin12345`
*(يمكنك تغيير كلمة المرور في أي وقت من خلال لوحة الأدمن أو بالأمر `python manage.py changepassword admin`)*

---

## 🌐 النشر على الاستضافة السحابية (PythonAnywhere)

1. ارفع ملفات المشروع أو اسحبها عبر `git clone`.
2. في تبويب **Web** على PythonAnywhere:
   - اضبط مسار الـ Source Code على مجلد المشروع.
   - في ملف `WSGI configuration file`، استدعِ تطبيق Django:
     ```python
     import os, sys
     path = '/home/username/your-project-folder'
     if path not in sys.path:
         sys.path.append(path)
     os.environ['DJANGO_SETTINGS_MODULE'] = 'portfolio_site.settings'
     from django.core.wsgi import get_wsgi_application
     application = get_wsgi_application()
     ```
   - اضبط الـ Static Files:
     - URL: `/static/` -> Directory: مسار مجلد `static` أو `staticfiles`
     - URL: `/media/` -> Directory: مسار مجلد `media`
3. نفذ أمر جمع الملفات الثابتة:
   ```bash
   python manage.py collectstatic
   ```
4. اضغط **Reload Web App**.
"# New_Portfolio" 
