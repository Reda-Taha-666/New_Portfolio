from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.html import strip_tags
from django.utils.safestring import mark_safe
from django.utils.text import slugify

from portfolio_site.security import render_safe_html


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

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name='اسم التصنيف')
    slug = models.SlugField(unique=True, allow_unicode=True, blank=True, verbose_name='الاسم اللطيف (Slug)')
    description = models.TextField(blank=True, verbose_name='وصف التصنيف')
    filter_key = models.CharField(max_length=50, default='all', help_text='مفتاح الفلترة (مثل: mechatronics, embedded, programming)', verbose_name='مفتاح الفلترة')

    class Meta:
        verbose_name = 'تصنيف المدونة'
        verbose_name_plural = 'تصنيفات المدونة'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = build_unique_slug(self, self.name)
        super().save(*args, **kwargs)


class Tag(models.Model):
    name = models.CharField(max_length=60, verbose_name='اسم الوسم')
    slug = models.SlugField(unique=True, allow_unicode=True, blank=True, verbose_name='الاسم اللطيف (Slug)')

    class Meta:
        verbose_name = 'وسم (Tag)'
        verbose_name_plural = 'الوسوم (Tags)'

    def __str__(self):
        return f"#{self.name}"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = build_unique_slug(self, self.name)
        super().save(*args, **kwargs)


class Post(models.Model):
    title = models.CharField(max_length=250, verbose_name='عنوان المقال')
    slug = models.SlugField(unique=True, allow_unicode=True, blank=True, verbose_name='الاسم اللطيف (Slug في الرابط)')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='posts', verbose_name='التصنيف')
    tags = models.ManyToManyField(Tag, blank=True, related_name='posts', verbose_name='الوسوم')
    
    excerpt = models.TextField(help_text='مقدمة مختصرة تظهر في بطاقات المعاينة', verbose_name='مقتطف المقال')
    content = models.TextField(
        help_text='يدعم HTML آمن والأكواد البرمجية؛ تُنظف الوسوم والخصائص غير المسموح بها قبل العرض.',
        verbose_name='نص المقال',
    )
    
    cover_image = models.ImageField(upload_to='blog/', blank=True, null=True, verbose_name='صورة غلاف المقال')
    cover_image_url = models.URLField(blank=True, verbose_name='رابط صورة الغلاف', help_text='استخدم هذا الحقل إذا لم ترفع ملف صورة.')
    author_name = models.CharField(max_length=100, default='رضا طه (Reda Taha)', verbose_name='اسم الكاتب')
    read_time = models.CharField(max_length=50, default='5 دقائق قراءة', verbose_name='مدة القراءة التقريبية')
    views_count = models.PositiveIntegerField(default=0, verbose_name='عدد المشاهدات')
    
    # تحكم النشر
    is_published = models.BooleanField(default=True, verbose_name='منشور ومعروض للزوار')
    published_at = models.DateTimeField(default=timezone.now, verbose_name='تاريخ النشر')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاريخ الإنشاء')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='تاريخ آخر تعديل')

    # SEO المخصص للمقال
    meta_title = models.CharField(max_length=200, blank=True, verbose_name='عنوان الميتا (SEO Title)')
    meta_description = models.TextField(blank=True, verbose_name='وصف الميتا (SEO Description)')
    meta_keywords = models.CharField(max_length=300, blank=True, verbose_name='الكلمات المفتاحية')

    class Meta:
        ordering = ['-published_at']
        verbose_name = 'مقال'
        verbose_name_plural = 'المقالات والتدوينات'

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = build_unique_slug(self, self.title)
        if not self.meta_title:
            self.meta_title = self.title[:200]
        if not self.meta_description:
            description = ' '.join(strip_tags(render_safe_html(self.excerpt or self.title)).split())
            self.meta_description = f'{description[:157].rstrip()}...' if len(description) > 160 else description
        if not self.meta_keywords:
            keywords = [self.category.name] if self.category else []
            keywords.append(self.title)
            self.meta_keywords = ', '.join(dict.fromkeys(keywords))[:300]
        super().save(*args, **kwargs)

    @property
    def content_html(self):
        return mark_safe(render_safe_html(self.content))

    @property
    def cover_image_display_url(self):
        if self.cover_image:
            return self.cover_image.url
        return self.cover_image_url

    def get_absolute_url(self):
        return reverse('blog:post_detail', kwargs={'slug': self.slug})

    def get_approved_comments(self):
        return self.comments.filter(is_approved=True)

    def get_previous_post(self):
        return Post.objects.filter(is_published=True, published_at__lt=self.published_at).order_by('-published_at').first()

    def get_next_post(self):
        return Post.objects.filter(is_published=True, published_at__gt=self.published_at).order_by('published_at').first()


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments', verbose_name='المقال')
    name = models.CharField(max_length=120, verbose_name='اسم المعلق')
    email = models.EmailField(verbose_name='البريد الإلكتروني (لا يظهر للعامة)')
    message = models.TextField(verbose_name='نص التعليق')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاريخ التعليق')
    is_approved = models.BooleanField(default=True, help_text='تفعيل ظهور التعليق في الصفحة', verbose_name='معتمد للنشر')

    class Meta:
        ordering = ['created_at']
        verbose_name = 'تعليق'
        verbose_name_plural = 'تعليقات الزوار'

    def __str__(self):
        return f"تعليق من {self.name} على: {self.post.title}"
