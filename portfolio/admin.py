from django.contrib import admin
from .models import (
    Profile, FocusArea, SkillCategory, Skill,
    ProjectCategory, Project, ProjectImage, ContactMessage
)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ('المعلومات الأساسية والشخصية', {
            'fields': ('name', 'name_en', 'title', 'tagline', 'eyebrow', 'profile_image', 'about_image', 'cv_file')
        }),
        ('نصوص الواجهة والتعريف', {
            'fields': ('bio_lead', 'about_text')
        }),
        ('بيانات التواصل وروابط الشبكات', {
            'fields': ('email', 'phone', 'location', 'github', 'linkedin', 'whatsapp', 'facebook')
        }),
        ('إعدادات محركات البحث (SEO)', {
            'classes': ('collapse',),
            'fields': ('meta_description', 'meta_keywords')
        }),
    )

    def has_add_permission(self, request):
        # منع إنشاء أكثر من ملف شخصي واحد
        if Profile.objects.exists():
            return False
        return True


@admin.register(FocusArea)
class FocusAreaAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon', 'order')
    list_editable = ('order',)
    search_fields = ('title', 'description')


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 2
    fields = ('name', 'icon', 'proficiency', 'is_highlighted', 'order')


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'skills_count')
    list_editable = ('order',)
    inlines = [SkillInline]

    def skills_count(self, obj):
        return obj.skills.count()
    skills_count.short_description = 'عدد المهارات'


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'proficiency', 'is_highlighted', 'order')
    list_filter = ('category', 'is_highlighted')
    list_editable = ('proficiency', 'is_highlighted', 'order')
    search_fields = ('name',)


@admin.register(ProjectCategory)
class ProjectCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'filter_key', 'badge_label')


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 2
    fields = ('image', 'caption', 'order')


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'is_featured', 'order', 'created_at')
    list_filter = ('category', 'status', 'is_featured')
    list_editable = ('status', 'is_featured', 'order')
    search_fields = ('title', 'subtitle', 'description', 'tech_stack')
    inlines = [ProjectImageInline]

    fieldsets = (
        ('المعلومات الأساسية', {
            'fields': ('title', 'slug', 'subtitle', 'category', 'image', 'is_featured', 'order')
        }),
        ('الروابط والمعاينة', {
            'fields': ('demo_url', 'github_url')
        }),
        ('المحتوى الهندسي والتقني', {
            'fields': ('description', 'features', 'challenges', 'role', 'timeline', 'status', 'tech_stack'),
            'description': 'يمكن إدخال HTML آمن؛ سيتم إزالة الوسوم والخصائص غير المسموح بها قبل العرض.'
        }),
        ('تهيئة محركات البحث (SEO)', {
            'classes': ('collapse',),
            'fields': ('meta_title', 'meta_description', 'meta_keywords')
        }),
    )


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    date_hierarchy = 'created_at'
    search_fields = ('name', 'email', 'message')
    readonly_fields = ('name', 'email', 'subject', 'message', 'created_at')
    actions = ['mark_as_read', 'mark_as_unread']

    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
    mark_as_read.short_description = "تعليم الرسائل المحددة كمقروءة"

    def mark_as_unread(self, request, queryset):
        queryset.update(is_read=False)
    mark_as_unread.short_description = "تعليم الرسائل المحددة كغير مقروءة"
