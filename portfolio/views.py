from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from .models import Profile, FocusArea, SkillCategory, ProjectCategory, Project, ContactMessage
from .forms import ContactForm
from blog.models import Post

def home(request):
    """الصفحة الرئيسية للموقع"""
    profile = Profile.objects.first()
    focus_areas = FocusArea.objects.all()
    skill_categories = SkillCategory.objects.prefetch_related('skills').all()
    featured_projects = Project.objects.filter(is_featured=True)[:6]
    recent_posts = Post.objects.filter(is_published=True)[:3]
    
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'شكراً لتواصلك! تم استلام رسالتك بنجاح وسأقوم بالرد عليك في أقرب وقت.')
            return redirect('portfolio:home')
        else:
            messages.error(request, 'حدث خطأ في إرسال الرسالة، يرجى التأكد من صحة البيانات.')
    else:
        form = ContactForm()

    context = {
        'profile': profile,
        'focus_areas': focus_areas,
        'skill_categories': skill_categories,
        'featured_projects': featured_projects,
        'recent_posts': recent_posts,
        'contact_form': form,
    }
    return render(request, 'portfolio/index.html', context)


def project_list(request):
    """صفحة استعراض كافة المشاريع مع البحث والفلترة"""
    categories = ProjectCategory.objects.all()
    projects = Project.objects.all()

    # فلترة بالتصنيف
    cat_slug = request.GET.get('category')
    if cat_slug and cat_slug != 'all':
        projects = projects.filter(category__slug=cat_slug)

    # بحث بالاسم أو التقنية
    query = request.GET.get('q')
    if query:
        projects = projects.filter(
            Q(title__icontains=query) |
            Q(subtitle__icontains=query) |
            Q(tech_stack__icontains=query) |
            Q(description__icontains=query)
        ).distinct()

    context = {
        'categories': categories,
        'projects': projects,
        'active_category': cat_slug or 'all',
        'search_query': query or '',
    }
    return render(request, 'portfolio/project_list.html', context)


def project_detail(request, slug):
    """صفحة تفاصيل المشروع الفردي"""
    project = get_object_or_404(Project, slug=slug)
    gallery_images = project.gallery_images.all()
    other_projects = Project.objects.exclude(id=project.id).order_by('?')[:3]
    all_projects = Project.objects.all()

    context = {
        'project': project,
        'gallery_images': gallery_images,
        'other_projects': other_projects,
        'all_projects': all_projects,
    }
    return render(request, 'portfolio/project_detail.html', context)


def contact_submit(request):
    """معالجة نموذج الاتصال من أي صفحة"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم إرسال رسالتك بنجاح! شكراً لك.')
        else:
            messages.error(request, 'يرجى تصحيح الأخطاء في نموذج الإرسال.')
    return redirect(request.META.get('HTTP_REFERER', 'portfolio:home'))
