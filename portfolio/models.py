from django.db import models
from django.urls import reverse
from django.utils.html import strip_tags
from django.utils.safestring import mark_safe
from django.utils.text import slugify

from portfolio_site.security import render_safe_html


def build_meta_description(value, fallback=''):
    text = ' '.join(strip_tags(render_safe_html(value or fallback)).split())
    if len(text) > 160:
        return f'{text[:157].rstrip()}...'
    return text


def build_unique_slug(instance, value):
    base_slug = slugify(value, allow_unicode=True) or str(instance.pk or 'item')
    slug = base_slug
    suffix = 2
    existing = type(instance).objects.all()
    if instance.pk:
        existing = existing.exclude(pk=instance.pk)
    while existing.filter(slug=slug).exists():
        slug = f'{base_slug}-{suffix}'
        suffix += 1
    return slug


class Profile(models.Model):
    name = models.CharField(max_length=150, default='رضا طه', verbose_name='الاسم الكامل')
    name_en = models.CharField(max_length=150, default='Reda Taha', verbose_name='الاسم بالإنجليزية')
    title = models.CharField(max_length=200, default='مهندس ميكاترونكس ومطور برمجيات', verbose_name='المسمى الوظيفي')
    tagline = models.CharField(max_length=200, default='Engineer · Developer · Builder', verbose_name='الشعار المختصر')
    eyebrow = models.CharField(max_length=150, default='MECHATRONICS × SOFTWARE', verbose_name='الشعار العلوي (Eyebrow)')
    bio_lead = models.TextField(default='مهندس ميكاترونكس مهتم بفهم وتصميم وبناء الأنظمة الهندسية والبرمجية، وربط عالم الإلكترونيات والأنظمة المدمجة بالحلول البرمجية الذكية.', verbose_name='المقدمة الترحيبية')
    about_text = models.TextField(verbose_name='نص من أنا بالتفصيل')
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True, verbose_name='الصورة الشخصية')
    about_image = models.ImageField(upload_to='profile/', blank=True, null=True, verbose_name='صورة قسم من أنا')
    cv_file = models.FileField(upload_to='documents/', blank=True, null=True, verbose_name='ملف السيرة الذاتية (CV)')
    
    # معلومات الاتصال
    email = models.EmailField(default='rt684906@gmail.com', verbose_name='البريد الإلكتروني')
    phone = models.CharField(max_length=50, default='+201067397686', verbose_name='رقم الهاتف')
    location = models.CharField(max_length=100, default='مصر (Egypt)', verbose_name='الموقع / الدولة')
    
    # حسابات التواصل
    github = models.URLField(default='https://github.com/Reda-Taha-666', verbose_name='رابط GitHub')
    linkedin = models.URLField(default='https://www.linkedin.com/in/reda-taha-797a64326', verbose_name='رابط LinkedIn')
    whatsapp = models.CharField(max_length=50, default='201067397686', verbose_name='رقم الواتساب')
    facebook = models.URLField(default='https://www.facebook.com/profile.php?id=100040839361980', verbose_name='رابط Facebook')

    # SEO العام
    meta_description = models.TextField(blank=True, verbose_name='الوصف العام للموقع (SEO Description)')
    meta_keywords = models.CharField(max_length=300, blank=True, verbose_name='الكلمات المفتاحية العامة')

    class Meta:
        verbose_name = 'الملف الشخصي وإعدادات الموقع'
        verbose_name_plural = 'الملف الشخصي وإعدادات الموقع'

    def __str__(self):
        return f"{self.name} ({self.name_en})"


class FocusArea(models.Model):
    """مجالات الاهتمام / الخدمات والتركيز"""
    title = models.CharField(max_length=150, verbose_name='عنوان المجال أو الخدمة')
    icon = models.CharField(max_length=80, default='fas fa-code', help_text='فئة أيقونة FontAwesome (مثال: fas fa-code, fas fa-microchip)', verbose_name='الأيقونة')
    description = models.TextField(verbose_name='الوصف والشرح')
    order = models.PositiveIntegerField(default=0, verbose_name='ترتيب الظهور')

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'مجال اهتمام / خدمة'
        verbose_name_plural = 'مجالات الاهتمام والخدمات'

    def __str__(self):
        return self.title


class SkillCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name='تصنيف المهارات')
    order = models.PositiveIntegerField(default=0, verbose_name='ترتيب التصنيف')

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'تصنيف المهارات'
        verbose_name_plural = 'تصنيفات المهارات'

    def __str__(self):
        return self.name


class Skill(models.Model):
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills', verbose_name='التصنيف')
    name = models.CharField(max_length=100, verbose_name='اسم المهارة أو الأداة')
    icon = models.CharField(max_length=80, blank=True, help_text='أيقونة FontAwesome (مثال: fab fa-python)', verbose_name='الأيقونة')
    proficiency = models.PositiveIntegerField(default=90, help_text='نسبة الإتقان من 100', verbose_name='نسبة الإتقان %')
    is_highlighted = models.BooleanField(default=True, verbose_name='إبراز في الواجهة الرئيسية')
    order = models.PositiveIntegerField(default=0, verbose_name='ترتيب الظهور')

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'مهارة'
        verbose_name_plural = 'المهارات التقنية'

    def __str__(self):
        return f"{self.name} ({self.category.name})"


class ProjectCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name='اسم التصنيف')
    slug = models.SlugField(unique=True, allow_unicode=True, blank=True, verbose_name='الاسم اللطيف (Slug)')
    badge_label = models.CharField(max_length=100, default='Web Platform', verbose_name='نص الشارة العلوية')
    filter_key = models.CharField(max_length=50, default='web', help_text='مفتاح الفلترة (مثال: web, embedded, frontend)', verbose_name='مفتاح الفلترة')

    class Meta:
        verbose_name = 'تصنيف المشاريع'
        verbose_name_plural = 'تصنيفات المشاريع'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = build_unique_slug(self, self.name)
        super().save(*args, **kwargs)


class Project(models.Model):
    title = models.CharField(max_length=200, verbose_name='عنوان المشروع')
    slug = models.SlugField(unique=True, allow_unicode=True, blank=True, verbose_name='الاسم اللطيف (Slug في الرابط)')
    subtitle = models.CharField(max_length=300, verbose_name='وصف فرعي مختصر')
    category = models.ForeignKey(ProjectCategory, on_delete=models.SET_NULL, null=True, related_name='projects', verbose_name='التصنيف')
    image = models.ImageField(upload_to='projects/', blank=True, null=True, verbose_name='صورة الغلاف')
    
    # الروابط
    demo_url = models.URLField(blank=True, verbose_name='رابط المعاينة الحية (Live Demo)')
    github_url = models.URLField(blank=True, verbose_name='رابط الكود على GitHub')
    
    # المحتوى التفصيلي للمشروع
    description = models.TextField(
        help_text='يدعم HTML آمن؛ تُنظف الوسوم والخصائص قبل العرض.',
        verbose_name='نبذة وشرح المشروع بالتفصيل',
    )
    features = models.TextField(help_text='اكتب كل ميزة في سطر منفصل', verbose_name='المميزات والخصائص')
    challenges = models.TextField(blank=True, help_text='التحديات الهندسية والحلول التي قمت بتطبيقها', verbose_name='التحديات والحلول')
    
    # البيانات الفنية الجانبية
    role = models.CharField(max_length=150, default='مطور رئيسي & مهندس النظام', verbose_name='الدور والمسؤولية')
    timeline = models.CharField(max_length=100, default='2026', verbose_name='الفترة الزمنية')
    status = models.CharField(max_length=100, default='مكتمل ومنشور', verbose_name='حالة المشروع')
    tech_stack = models.CharField(max_length=300, help_text='افصل بين التقنيات بفاصلة (مثال: Python, Django, Bootstrap, SQLite)', verbose_name='حزمة التقنيات المستخدمة')
    
    # تحكم العرض
    is_featured = models.BooleanField(default=True, verbose_name='عرض كمشروع مميز في الصفحة الرئيسية')
    order = models.PositiveIntegerField(default=0, verbose_name='ترتيب الظهور')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاريخ الإضافة')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='تاريخ التحديث')

    # SEO المخصص للمشروع
    meta_title = models.CharField(max_length=200, blank=True, verbose_name='عنوان الميتا (SEO Title)')
    meta_description = models.TextField(blank=True, verbose_name='وصف الميتا (SEO Description)')
    meta_keywords = models.CharField(max_length=300, blank=True, verbose_name='الكلمات المفتاحية')

    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = 'مشروع'
        verbose_name_plural = 'المشاريع'

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = build_unique_slug(self, self.title)
        if not self.meta_title:
            self.meta_title = self.title[:200]
        if not self.meta_description:
            self.meta_description = build_meta_description(self.description, self.subtitle)
        if not self.meta_keywords:
            keywords = [self.category.name] if self.category else []
            keywords.extend(part.strip() for part in self.tech_stack.split(',') if part.strip())
            self.meta_keywords = ', '.join(dict.fromkeys(keywords))[:300]
        super().save(*args, **kwargs)

    @property
    def description_html(self):
        return mark_safe(render_safe_html(self.description))

    def get_absolute_url(self):
        return reverse('portfolio:project_detail', kwargs={'slug': self.slug})

    def get_features_list(self):
        """إرجاع المميزات كمصفوفة أسطر"""
        if not self.features:
            return []
        return [f.strip() for f in self.features.split('\n') if f.strip()]

    def get_tech_list(self):
        """إرجاع التقنيات كمصفوفة بعد الفصل بالفاصلة"""
        if not self.tech_stack:
            return []
        return [t.strip() for t in self.tech_stack.split(',') if t.strip()]


class ProjectImage(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='gallery_images', verbose_name='المشروع')
    image = models.ImageField(upload_to='projects/gallery/', verbose_name='لقطة من المشروع')
    caption = models.CharField(max_length=200, blank=True, verbose_name='تعليق توضيحي')
    order = models.PositiveIntegerField(default=0, verbose_name='ترتيب الصورة')

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'لقطة لمعرض المشروع'
        verbose_name_plural = 'معرض صور المشروع'

    def __str__(self):
        return f"لقطة لـ {self.project.title}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=150, verbose_name='الاسم')
    email = models.EmailField(verbose_name='البريد الإلكتروني')
    subject = models.CharField(max_length=200, blank=True, default='رسالة جديدة من الموقع', verbose_name='الموضوع')
    message = models.TextField(verbose_name='الرسالة')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاريخ الإرسال')
    is_read = models.BooleanField(default=False, verbose_name='تمت القراءة')

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'رسالة تواصل'
        verbose_name_plural = 'رسائل تواصل الزوار'

    def __str__(self):
        return f"{self.name} - {self.email} ({self.created_at.strftime('%Y-%m-%d')})"
