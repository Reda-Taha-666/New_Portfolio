import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_site.settings')
django.setup()

from django.contrib.auth.models import User
from django.utils import timezone
from portfolio.models import (
    Profile, FocusArea, SkillCategory, Skill,
    ProjectCategory, Project, ContactMessage
)
from blog.models import Category as BlogCategory, Tag, Post, Comment

def populate():
    print("🚀 بدء تهيئة وملء قاعدة البيانات...")

    # 1. إنشاء حساب مدير الموقع (Superuser)
    admin_user, created = User.objects.get_or_create(username='admin')
    if created:
        admin_user.set_password('admin12345')
        admin_user.is_superuser = True
        admin_user.is_staff = True
        admin_user.email = 'rt684906@gmail.com'
        admin_user.save()
        print("✅ تم إنشاء حساب الأدمن الافتراضي: admin / admin12345")
    else:
        print("ℹ️ حساب الأدمن موجود مسبقاً.")

    # 2. إنشاء / تحديث الملف الشخصي Profile
    profile, _ = Profile.objects.get_or_create(id=1)
    profile.name = 'رضا طه'
    profile.name_en = 'Reda Taha'
    profile.title = 'مهندس ميكاترونكس ومطور برمجيات'
    profile.tagline = 'Engineer · Developer · Builder'
    profile.eyebrow = 'MECHATRONICS × SOFTWARE'
    profile.bio_lead = 'مهندس ميكاترونكس مهتم بفهم وتصميم وبناء الأنظمة الهندسية والبرمجية، وربط عالم الإلكترونيات والأنظمة المدمجة بالحلول البرمجية الذكية.'
    profile.about_text = (
        "طالب هندسة ميكاترونكس، مهتم بفهم وتصميم الأنظمة الهندسية المتكاملة، وبالربط الفعّال بين الهندسة والبرمجيات لبناء حلول تقنية عملية.\n\n"
        "أستمتع باستكشاف كيفية عمل العتاد (Hardware) والبرمجيات (Software) معاً؛ من فهم الدوائر الإلكترونية ووحدات التحكم الدقيقة (Microcontrollers) مثل Arduino و STM32، إلى تطوير تطبيقات الويب والأنظمة البرمجية باستخدام Python و Django.\n\n"
        "أؤمن بأن التعلم الحقيقي يتحقق بتحويل النظريات الأكاديمية إلى نماذج عملية ومشاريع ملموسة، لذلك أحرص دائماً على توثيق رحلتي ومشاركة التجارب والخبرات مع مجتمع المطورين والمهندسين."
    )
    profile.email = 'rt684906@gmail.com'
    profile.phone = '+201067397686'
    profile.location = 'مصر (Egypt)'
    profile.github = 'https://github.com/Reda-Taha-666'
    profile.linkedin = 'https://www.linkedin.com/in/reda-taha-797a64326'
    profile.whatsapp = '201067397686'
    profile.facebook = 'https://www.facebook.com/profile.php?id=100040839361980'
    profile.meta_description = 'الموقع الشخصي لرضا طه - مهندس ميكاترونكس ومطور برمجيات مهتم بالأنظمة المدمجة، تطوير الويب، الأتمتة، والحلول الهندسية المبتكرة.'
    profile.meta_keywords = 'Reda Taha, رضا طه, Portfolio, برمجة, Python, Django, C++, ميكاترونكس, Embedded Systems, مشاريع'
    profile.save()
    print("✅ تم تجهيز الملف الشخصي (Profile).")

    # 3. مجالات الاهتمام FocusAreas
    FocusArea.objects.all().delete()
    focus_list = [
        {
            'title': 'تطوير البرمجيات',
            'icon': 'fas fa-code',
            'description': 'بناء وتطوير تطبيقات الويب وقواعد البيانات والسكربتات المؤتمتة باستخدام Python, Django, C/C++, JavaScript, HTML5, CSS3.',
            'order': 1
        },
        {
            'title': 'الأنظمة المدمجة',
            'icon': 'fas fa-microchip',
            'description': 'برمجة المتحكمات الدقيقة مثل Arduino و ESP32 وقراءة الحساسات وإدارة المنافذ GPIO وبرمجة Embedded C والبروتوكولات (UART, I2C, SPI).',
            'order': 2
        },
        {
            'title': 'الإلكترونيات والدوائر',
            'icon': 'fas fa-bolt',
            'description': 'تحليل وتصميم الدوائر الإلكترونية الرقمية والتناظرية، اختيار المكونات الإلكترونية، واستخدام أجهزة القياس والفحص.',
            'order': 3
        },
        {
            'title': 'الهندسة والأتمتة',
            'icon': 'fas fa-gears',
            'description': 'أنظمة التحكم والمحركات (Actuators, Stepper Motors, Servos)، الأتمتة الميكانيكية، وتحويل التصاميم إلى أنظمة متكاملة.',
            'order': 4
        },
    ]
    for item in focus_list:
        FocusArea.objects.create(**item)
    print("✅ تم إضافة مجالات الاهتمام والخدمات (Focus Areas).")

    # 4. المهارات التقنية Skills
    SkillCategory.objects.all().delete()
    cat_langs = SkillCategory.objects.create(name='لغات البرمجة', order=1)
    cat_frameworks = SkillCategory.objects.create(name='أطر العمل والويب', order=2)
    cat_hardware = SkillCategory.objects.create(name='الهندسة والعتاد', order=3)

    skills_data = [
        (cat_langs, 'Python', 'fab fa-python', 95, 1),
        (cat_langs, 'C / C++', 'fas fa-code', 85, 2),
        (cat_langs, 'JavaScript', 'fab fa-js-square', 80, 3),
        (cat_langs, 'HTML5 / CSS3', 'fab fa-html5', 95, 4),
        (cat_frameworks, 'Django', 'fas fa-cubes', 90, 1),
        (cat_frameworks, 'Bootstrap 5', 'fab fa-bootstrap', 95, 2),
        (cat_frameworks, 'REST APIs', 'fas fa-network-wired', 85, 3),
        (cat_hardware, 'Arduino & Microcontrollers', 'fas fa-microchip', 92, 1),
        (cat_hardware, 'Embedded C', 'fas fa-laptop-code', 85, 2),
        (cat_hardware, 'Motor Control & Actuators', 'fas fa-cogs', 88, 3),
    ]
    for cat, name, icon, prof, order in skills_data:
        Skill.objects.create(category=cat, name=name, icon=icon, proficiency=prof, order=order)
    print("✅ تم إضافة المهارات التقنية مصنفة (Skills).")

    # 5. تصنيفات المشاريع ProjectCategories
    ProjectCategory.objects.all().delete()
    pcat_web = ProjectCategory.objects.create(name='تطبيقات الويب & Django', slug='web', filter_key='web', badge_label='Django & Python')
    pcat_embed = ProjectCategory.objects.create(name='ميكاترونكس وأنظمة مدمجة', slug='embedded', filter_key='embedded', badge_label='Hardware & IoT')
    pcat_ui = ProjectCategory.objects.create(name='واجهات أمامية & UI', slug='frontend', filter_key='frontend', badge_label='Front-End & UI')

    # 6. المشاريع Projects
    Project.objects.all().delete()
    projects_list = [
        {
            'title': 'Personal Portfolio Website',
            'slug': 'portfolio',
            'subtitle': 'الموقع الشخصي التفاعلي لعرض الأعمال والخبرات الهندسية والبرمجية',
            'category': pcat_web,
            'demo_url': 'https://redataha66.pythonanywhere.com',
            'github_url': 'https://github.com/Reda-Taha-666',
            'role': 'مطور واجهات ومصمم تجربة المستخدم',
            'timeline': '2026',
            'status': 'مكتمل ومتاح أونلاين',
            'tech_stack': 'Python, Django, HTML5, CSS3, JavaScript, Bootstrap 5',
            'is_featured': True,
            'order': 1,
            'description': (
                "موقع شخصي وبورتفوليو رقمي شامل تم بناؤه بأحدث تقنيات الويب ليجسد شخصية تقنية تجمع بين هندسة الميكاترونكس والأنظمة المدمجة وتطوير البرمجيات.\n"
                "يحتوي الموقع على أقسام ديناميكية متكاملة تشمل عرض المشاريع مع الفلترة الذكية، مدونة تقنية مع صفحات قراءة مفصلة، ونظام مراسلة وتعليقات مباشر."
            ),
            'features': (
                "تصميم احترافي بلمسة هندسية حديثة وألوان متناسقة تجمع بين الكحلي والبنفسجي والسماوي.\n"
                "صفحات تفاصيل مخصصة لكل مشروع مع إمكانية معاينة الصور والتقنيات ورابط الكود والمعاينة.\n"
                "لوحة تحكم إدارية متطورة عبر Django Admin لإضافة المشاريع والمهارات والمقالات بسهولة.\n"
                "استجابة مثالية لجميع مقاسات الشاشات والهواتف الذكية مع قائمة جانبية Offcanvas.\n"
                "تهيئة شاملة لمحركات البحث (SEO Friendly) وبطاقات Open Graph للمشاركة على منصات التواصل."
            ),
            'challenges': (
                "<p><strong>التحدي:</strong> إيجاد توازن بصري وتقني بين مجالين مختلفين (الهندسة الميكانيكية والإلكترونية وتطوير البرمجيات الحديثة) وتقديمها للمشاهد في واجهة موحدة وسلسة.</p>"
                "<p><strong>الحل:</strong> تصميم لوحة ألوان دقيقة مستوحاة من الهويات الهندسية الراقية، وتنظيم الأقسام بحيث يبرز كل جانب عملي دور البرمجيات في تشغيل الأنظمة الفيزيائية.</p>"
            ),
        },
        {
            'title': 'Future Code Academy',
            'slug': 'future-code',
            'subtitle': 'منصة أكاديمية تعليمية متكاملة لتدريب المطورين على البرمجة الحديثة',
            'category': pcat_web,
            'demo_url': 'https://futurecode.pythonanywhere.com',
            'github_url': 'https://github.com/Reda-Taha-666/Future-Code',
            'role': 'مطور Full-Stack (Python & Django)',
            'timeline': '2025 - 2026',
            'status': 'مكتمل ويعمل أونلاين',
            'tech_stack': 'Python, Django 4, SQLite, PostgreSQL, Bootstrap 5, REST APIs',
            'is_featured': True,
            'order': 2,
            'description': (
                "Future Code هي أكاديمية ومنصة تعليمية عربية متخصصة تهدف لتأهيل الشباب في مجالات البرمجة وتطوير الويب.\n"
                "توفر المنصة مسارات تدريبية منظمة، اختبارات تقييمية، ولوحة تحكم متقدمة لإدارة الطلاب والمحتوى التعليمي تم بناؤها باستخدام إطار العمل Django."
            ),
            'features': (
                "نظام تسجيل دخول وإدارة حسابات الطلاب والمدربين بصلاحيات محددة.\n"
                "لوحة تحكم إدارية مرنة لإضافة الدورات، المقالات، والدروس البرمجية بسهولة.\n"
                "واجهة تصفح مريحة للدروس مقسمة حسب المستويات (مبتدئ، متوسط، متقدم).\n"
                "تصميم واجهات حديث يعتمد على تجربة المستخدم ويشجع على الاستمرارية في التعلم.\n"
                "ربط آمن مع قواعد البيانات مع معالجة سريعة لطلبات التصفح والاستعلامات."
            ),
            'challenges': (
                "<p><strong>التحدي:</strong> إدارة قواعد بيانات الدورات والدروس المرئية والتفاعلية بكفاءة مع الحفاظ على سرعة الاستجابة تحت الضغط.</p>"
                "<p><strong>الحل:</strong> تطبيق بنية Django MVC/MVT المعيارية، تحسين استعلامات ORM وتقليل استهلاك موارد السيرفر من خلال الـ Caching والتحميل الكسول للوسائط.</p>"
            ),
        },
        {
            'title': 'نظام ومنصة تدوين متكاملة',
            'slug': 'blog-system',
            'subtitle': 'منصة إدارة محتوى وتدوين لنشر ومشاركة المعرفة الهندسية',
            'category': pcat_ui,
            'demo_url': '',
            'github_url': 'https://github.com/Reda-Taha-666/Blog-2',
            'role': 'تصميم الواجهات وبناء هيكل البيانات',
            'timeline': '2025',
            'status': 'مكتمل ومتاح محلياً وعلى GitHub',
            'tech_stack': 'HTML5, CSS3, JavaScript, Responsive UI, Git',
            'is_featured': True,
            'order': 3,
            'description': (
                "منصة تدوين تفاعلية مصممة للمهندسين والمطورين لكتابة المقالات التقنية، الشروحات البرمجية، وتجارب المشاريع.\n"
                "تدعم المنصة التصنيفات المتعددة، عرض الأكواد البرمجية بتنسيق مميز، والتفاعل عبر التعليقات والمشاركات."
            ),
            'features': (
                "تنظيم ذكي للمقالات وتصنيفها حسب التخصصات.\n"
                "عرض جميل للأكواد البرمجية مع الحفاظ على التنسيق والمسافات.\n"
                "نظام قراءة مريح يدعم الوضع الليلي والنهاري ومراعاة راحة العين.\n"
                "قسم للتعليقات والمناقشات لتبادل الآراء حول المقالات المنشورة."
            ),
            'challenges': (
                "<p><strong>التحدي:</strong> جعل قراءة المقالات الطويلة وتصفح الأكواد البرمجية سلساً على الشاشات الصغيرة للهواتف دون تشوه النصوص.</p>"
                "<p><strong>الحل:</strong> تطبيق أسلوب Mobile-First في تنسيق عناصر الـ Typography وتخصيص مربعات تمرير أفقية للأكواد ذات الأسطر الطويلة.</p>"
            ),
        },
        {
            'title': 'موقع شركة حلول برمجية',
            'slug': 'company-site',
            'subtitle': 'موقع تعريفي متكامل لشركة خدمات وحلول برمجية وتقنية',
            'category': pcat_web,
            'demo_url': '',
            'github_url': 'https://github.com/Reda-Taha-666/Future-Code',
            'role': 'تطوير الويب وتصميم الواجهات',
            'timeline': '2025',
            'status': 'مكتمل ومتاح محلياً وعلى GitHub',
            'tech_stack': 'Django, Python, HTML5, CSS3, Bootstrap',
            'is_featured': False,
            'order': 4,
            'description': 'بوابة إلكترونية لشركة تقدم خدمات تطوير البرمجيات وتطبيقات الهاتف وتصميم النظم الهندسية مع تقديم الخدمات بأسلوب مقنع واحترافي.',
            'features': (
                "عرض متسلسل للخدمات والحلول مع أيقونات توضيحية ومواصفات دقيقة.\n"
                "نموذج طلب عروض أسعار واستشارات تقنية مع التحقق من صحة المدخلات.\n"
                "صفحة تفاعلية تضم معرض أعمال الشركة والعملاء والشركاء."
            ),
            'challenges': '<p>بناء موقع يجمع بين الرقي المؤسسي والبساطة في التصفح وسرعة الاستجابة.</p>',
        },
        {
            'title': 'نظام تحكم ميكاترونكس ومراقبة ذكي',
            'slug': 'embedded-controller',
            'subtitle': 'مشروع هندسي لدمج الإلكترونيات والمتحكمات الدقيقة مع الأتمتة البرمجية',
            'category': pcat_embed,
            'demo_url': '',
            'github_url': 'https://github.com/Reda-Taha-666',
            'role': 'مهندس ميكاترونكس ومبرمج Embedded C',
            'timeline': '2026',
            'status': 'قيد التطوير والتحديث المستمر',
            'tech_stack': 'Arduino, C/C++, Sensors, Actuators, Embedded C, Circuit Design',
            'is_featured': False,
            'order': 5,
            'description': 'نظام أتمتة ميكاتروني يقوم باستقبال الإشارات من حساسات فيزيائية متعددة ومعالجتها عبر متحكم دقيق لاتخاذ قرارات تحكم فورية في المحركات والمشغلات الآلية مع تسجيل القراءات.',
            'features': (
                "قراءة ومعالجة فورية لقراءات الحساسات عبر بروتوكولات الاتصال التسلسلي.\n"
                "حلقات تحكم مغلقة (Closed Loop Control) لتحقيق دقة عالية في الحركة والتموضع.\n"
                "تصميم دوائر حماية إلكترونية لعزل إشارات التحكم عن دوائر القدرة العالية.\n"
                "كود تحكم C/C++ معياري ومنظم يسهل تعديل خوارزميات التحكم ومعايرة الحساسات."
            ),
            'challenges': '<p>التغلب على الضوضاء الكهرومغناطيسية الناتجة عن محركات القدرة العالية على قراءات الحساسات الدقيقة.</p>',
        }
    ]

    for pdata in projects_list:
        Project.objects.create(**pdata)
    print("✅ تم إضافة المشاريع الكاملة (Projects).")

    # 7. تصنيفات المدونة والمقالات والتعليقات
    BlogCategory.objects.all().delete()
    bcat_m = BlogCategory.objects.create(name='ميكاترونكس وهندسة', slug='mechatronics', filter_key='mechatronics')
    bcat_p = BlogCategory.objects.create(name='بايثون وتطوير الويب', slug='programming', filter_key='programming')
    bcat_e = BlogCategory.objects.create(name='أنظمة مدمجة وإلكترونيات', slug='embedded', filter_key='embedded')

    Post.objects.all().delete()
    post1 = Post.objects.create(
        title='كيف تجمع بين هندسة الميكاترونكس والبرمجة الحديثة لبناء أنظمة ذكية؟',
        slug='mechatronics-and-modern-software',
        category=bcat_m,
        author_name='رضا طه (Reda Taha)',
        read_time='6 دقائق قراءة',
        views_count=1240,
        published_at=timezone.now(),
        is_published=True,
        excerpt='دليل عملي لفهم نقاط التلاقي بين العتاد الفيزيائي والبرمجيات وكيفية التفكير كمهندس نظم متكاملة.',
        content="""
          <p class="lead">
            في العصر الحالي، لم يعد هناك فصل صارم بين ما هو "ميكانيكي بحت" أو "كهربائي بحت" أو "برمجي بحت". إن الثورة التكنولوجية الحقيقية تحدث في نقطة التقاء هذه العوالم: <strong>هندسة الميكاترونكس والأنظمة الذكية</strong>.
          </p>

          <h2>1. ما هي الفجوة بين مهندسي العتاد والمبرمجين؟</h2>
          <p>
            غالباً ما يفكر مهندس الإلكترونيات بلغة الإشارات، الجهد (Voltage)، التردد (Frequency)، وحدود التيار الفيزيائي. في المقابل، يميل مبرمج البرمجيات إلى التفكير في التجريد (Abstraction)، هياكل البيانات (Data Structures)، وتصميم واجهات المستخدم أو الـ APIs.
          </p>
          <div class="article-callout tip">
            <i class="fas fa-lightbulb text-info me-2"></i>
            <strong>نصيحة ذهبية:</strong> لتصبح مهندس ميكاترونكس متميزاً، لا تكتفِ بتعلم كتابة الكود داخل بيئة Arduino IDE فقط، بل تعلم كيف تتصل تلك المتحكمات بالسيرفرات السحابية وقواعد البيانات عبر بروتوكولات مثل MQTT و HTTP REST APIs.
          </div>

          <h2>2. المعمارية النموذجية لنظام تحكم ذكي</h2>
          <p>
            أي نظام ميكاتروني متكامل ينقسم إلى أربع طبقات رئيسية تعمل بتناغم تام:
          </p>
          <ul>
            <li><strong>طبقة الإدراك والحس (Sensing Layer):</strong> الحساسات مثل حساسات الحرارة، المسافة بالموجات فوق الصوتية، أو الجيروسكوب.</li>
            <li><strong>طبقة المعالجة الفورية (Real-Time Control):</strong> المتحكمات الدقيقة مثل STM32 أو ESP32 أو Arduino للتحكم في الزمن الحقيقي.</li>
            <li><strong>طبقة المشغلات (Actuation Layer):</strong> المحركات الخطية، محركات السيرفو (Servos)، أو الريليهات لتنفيذ المهام الميكانيكية.</li>
            <li><strong>طبقة المراقبة والتحليل (Software & Cloud):</strong> لوحة تحكم برمجية مبنية بـ Python / Django أو تطبيق ويب لمراقبة البيانات والتحكم عن بعد.</li>
          </ul>

          <div class="code-block">
// مثال بسيط لقراءة قيمة حساس وإرسالها عبر Serial بروتوكول منظم
const int sensorPin = A0;
void setup() {
  Serial.begin(115200);
}
void loop() {
  int sensorValue = analogRead(sensorPin);
  float voltage = sensorValue * (5.0 / 1023.0);
  
  // طباعة بيانات بصيغة JSON خفيفة لسهولة قراءتها برمجياً
  Serial.print("{\\"voltage\\": ");
  Serial.print(voltage);
  Serial.println("}");
  delay(500);
}
          </div>

          <h2>3. كيف تفيدك لغة بايثون في الهندسة؟</h2>
          <p>
            تعد بايثون الأداة الأكثر تنوعاً للمهندس اليوم؛ فمن خلالها يمكنك:
          </p>
          <ol>
            <li>قراءة البيانات القادمة من المتحكم عبر منفذ الـ Serial باستخدام مكتبة <code>pyserial</code>.</li>
            <li>تحليل البيانات ورسم المخططات البيانية اللحظية باستخدام <code>matplotlib</code> أو <code>pandas</code>.</li>
            <li>بناء واجهة ويب تفاعلية كاملة باستخدام <code>Django</code> لمراقبة المصنع أو النموذج الأولي من أي متصفح في العالم.</li>
          </ol>

          <div class="article-callout quote">
            "المهندس الحقيقي ليس من يحفظ المعادلات، بل من يستطيع استخدام الأدوات البرمجية لتحويل تلك المعادلات إلى حركة وقرارات فيزيائية حقيقية."
          </div>
        """
    )

    post2 = Post.objects.create(
        title='رحلة بناء منصة Future Code باستخدام إطار العمل Django',
        slug='building-future-code-with-django',
        category=bcat_p,
        author_name='رضا طه (Reda Taha)',
        read_time='5 دقائق قراءة',
        views_count=850,
        published_at=timezone.now(),
        is_published=True,
        excerpt='كواليس تطوير منصة أكاديمية تعليمية مع لوحة تحكم متقدمة، التحديات التي واجهتها، وكيف تغلبت عليها.',
        content="""
          <p class="lead">
            عندما قررت إطلاق مشروع <strong>Future Code Academy</strong>، كان الهدف واضحاً: إنشاء بيئة تعليمية برمجية عربية تركز على التطبيق العملي والمشاريع الحقيقية بدلاً من الاقتصار على الشروحات النظرية.
          </p>

          <h2>لماذا اخترت Django بالتحديد؟</h2>
          <ul>
            <li><strong>مبدأ البطاريات المدمجة (Batteries-Included):</strong> يوفر نظام مصادقة مستخدمين جاهز، حماية أمنية، ولوحة تحكم للمدير (Admin Panel) فائقة القوة.</li>
            <li><strong>نظام الـ ORM المتميز:</strong> سهولة تصميم قواعد البيانات والتعامل مع الجداول ككائنات برمجية دون كتابة استعلامات SQL معقدة يدوياً.</li>
            <li><strong>بنية معمارية منظمة:</strong> نمط Model-Template-View (MVT) الذي يجعل فصل الواجهة عن منطق الأعمال سهلاً وواضحاً للغاية.</li>
          </ul>

          <div class="code-block">
from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان الدورة")
    slug = models.SlugField(unique=True)
    description = models.TextField(verbose_name="وصف الدورة")
    instructor = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=False)

    def __str__(self):
        return self.title
          </div>
        """
    )

    post3 = Post.objects.create(
        title='أساسيات التحكم في المحركات والمشغلات الآلية في الميكاترونكس',
        slug='motor-control-and-actuators-basics',
        category=bcat_e,
        author_name='رضا طه (Reda Taha)',
        read_time='7 دقائق قراءة',
        views_count=980,
        published_at=timezone.now(),
        is_published=True,
        excerpt='الفرق العملي بين محركات DC و Stepper Motors و Servo Motors، ومتى تختار كل نوع لمشروعك.',
        content="""
          <p class="lead">
            في كل نظام ميكاتروني، المحركات والمشغلات (Actuators) هي "العضلات" التي تنفذ الأوامر الصادرة من العقل الإلكتروني (المتحكم الدقيق).
          </p>
          <h2>أنواع المحركات الرئيسية:</h2>
          <ul>
            <li><strong>محرك تيار مستمر (DC Motor):</strong> سرعة دوران عالية، تكلفة اقتصادية، ممتاز للمراوح والمركبات.</li>
            <li><strong>محرك خطوي (Stepper Motor):</strong> دقة متناهية في التموضع بالخطوة، ممتاز لماكينات CNC وطابعات 3D.</li>
            <li><strong>محرك سيرفو (Servo Motor):</strong> عزم مرتفع، حلقة تحكم مغلقة بزاوية محددة، ممتاز للأذرع الروبوتية.</li>
          </ul>
        """
    )
    print("✅ تم إضافة المقالات والتدوينات (Posts).")

    # 8. تعليقات تجريبية معتمدة
    Comment.objects.create(
        post=post1,
        name='م. أحمد كمال',
        email='ahmed@example.com',
        message='مقال رائع جداً ومبسط، الربط بين فهم الـ Microcontrollers والـ Web API هو بالفعل ما تحتاجه مشاريع الـ IoT اليوم. شكراً لمشاركة هذه التجربة!',
        is_approved=True
    )
    Comment.objects.create(
        post=post1,
        name='محمد إبراهيم',
        email='mohamed@example.com',
        message='أعجبني جداً تنسيق الكود والشرح العملي لمكتبات Python في التحكم. بانتظار المقالات القادمة بالتأكيد!',
        is_approved=True
    )
    print("✅ تم إضافة التعليقات النموذجية المعتمدة (Comments).")
    print("\n🎉 تم اكتمال تجهيز قاعدة البيانات بنجاح 100%!")

if __name__ == '__main__':
    populate()
