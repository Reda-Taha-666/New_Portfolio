from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from .models import Category, Tag, Post, Comment
from .forms import CommentForm

def post_list(request):
    """صفحة استعراض المقالات مع البحث والفلترة"""
    categories = Category.objects.all()
    posts = Post.objects.filter(is_published=True)

    # فلترة بالتصنيف
    cat_slug = request.GET.get('category')
    if cat_slug and cat_slug != 'all':
        posts = posts.filter(category__slug=cat_slug)

    # بحث في المقالات
    query = request.GET.get('q')
    if query:
        posts = posts.filter(
            Q(title__icontains=query) |
            Q(excerpt__icontains=query) |
            Q(content__icontains=query)
        ).distinct()

    context = {
        'categories': categories,
        'posts': posts,
        'active_category': cat_slug or 'all',
        'search_query': query or '',
    }
    return render(request, 'blog/blog_list.html', context)


def post_detail(request, slug):
    """صفحة قراءة المقال الفردي مع التعليقات التفاعلية"""
    post = get_object_or_404(Post, slug=slug, is_published=True)
    
    # زيادة عداد المشاهدات
    Post.objects.filter(id=post.id).update(views_count=post.views_count + 1)
    post.refresh_from_db(fields=['views_count'])

    comments = post.get_approved_comments()
    
    # معالجة إضافة تعليق جديد
    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.post = post
            comment.save()
            messages.success(request, 'شكراً لك! تم إضافة تعليقك بنجاح.')
            return redirect(f"{post.get_absolute_url()}#commentsSection")
        else:
            messages.error(request, 'يرجى التأكد من ملء جميع الحقول المطلوبة بشكل صحيح.')
    else:
        comment_form = CommentForm()

    prev_post = post.get_previous_post()
    next_post = post.get_next_post()
    related_posts = Post.objects.filter(category=post.category, is_published=True).exclude(id=post.id)[:3]

    context = {
        'post': post,
        'comments': comments,
        'comment_form': comment_form,
        'prev_post': prev_post,
        'next_post': next_post,
        'related_posts': related_posts,
    }
    return render(request, 'blog/post_detail.html', context)
