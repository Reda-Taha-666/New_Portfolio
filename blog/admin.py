from django.contrib import admin
from .models import Category, Tag, Post, Comment

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'filter_key', 'posts_count')
    prepopulated_fields = {'slug': ('name',)}

    def posts_count(self, obj):
        return obj.posts.count()
    posts_count.short_description = 'عدد المقالات'


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    fields = ('name', 'email', 'message', 'is_approved', 'created_at')
    readonly_fields = ('created_at',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author_name', 'published_at', 'views_count', 'comments_count', 'is_published')
    list_filter = ('is_published', 'category', 'published_at')
    list_editable = ('is_published',)
    search_fields = ('title', 'excerpt', 'content')
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ('tags',)
    inlines = [CommentInline]

    fieldsets = (
        ('المعلومات الأساسية', {
            'fields': ('title', 'slug', 'category', 'tags', 'cover_image', 'is_published', 'published_at')
        }),
        ('بيانات القراءة والمؤلف', {
            'fields': ('author_name', 'read_time', 'views_count')
        }),
        ('نصوص المقال ومحتواه', {
            'fields': ('excerpt', 'content')
        }),
        ('تهيئة محركات البحث (SEO)', {
            'classes': ('collapse',),
            'fields': ('meta_title', 'meta_description', 'meta_keywords')
        }),
    )

    def comments_count(self, obj):
        return obj.comments.count()
    comments_count.short_description = 'التعليقات'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'post', 'email', 'created_at', 'is_approved')
    list_filter = ('is_approved', 'created_at')
    list_editable = ('is_approved',)
    search_fields = ('name', 'email', 'message', 'post__title')
    actions = ['approve_comments', 'reject_comments']

    def approve_comments(self, request, queryset):
        queryset.update(is_approved=True)
    approve_comments.short_description = "اعتماد ونشر التعليقات المحددة"

    def reject_comments(self, request, queryset):
        queryset.update(is_approved=False)
    reject_comments.short_description = "إلغاء اعتماد التعليقات المحددة"
