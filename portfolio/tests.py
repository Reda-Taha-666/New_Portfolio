from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils.encoding import iri_to_uri

from .models import ContactMessage, Project, ProjectCategory
from blog.models import Post


class PortfolioSubmissionTests(TestCase):
    def test_project_generates_seo_and_renders_sanitized_html(self):
        category = ProjectCategory.objects.create(name='مشاريع هندسية')
        project = Project.objects.create(
            title='منصة هندسية',
            subtitle='وصف مختصر',
            category=category,
            description='<p>شرح <strong>مهم</strong><script>alert(1)</script><img src=x onerror=alert(2)></p>',
            features='ميزة أولى',
            tech_stack='Django, Python',
            challenges='<script>alert(3)</script>',
        )

        self.assertEqual(project.meta_title, project.title)
        self.assertEqual(project.meta_description, 'شرح مهم')
        self.assertEqual(project.meta_keywords, 'مشاريع هندسية, Django, Python')

        response = self.client.get(project.get_absolute_url())
        self.assertContains(response, '<strong>مهم</strong>')
        self.assertNotContains(response, 'alert(1)')
        self.assertNotContains(response, 'alert(2)')
        self.assertNotContains(response, '<script>alert(3)</script>')

    def test_project_preserves_custom_seo_fields(self):
        project = Project.objects.create(
            title='منصة هندسية',
            subtitle='وصف مختصر',
            description='شرح المشروع',
            features='ميزة أولى',
            tech_stack='Django',
            meta_title='عنوان مخصص',
            meta_description='وصف مخصص',
            meta_keywords='كلمات مخصصة',
        )

        self.assertEqual(project.meta_title, 'عنوان مخصص')
        self.assertEqual(project.meta_description, 'وصف مخصص')
        self.assertEqual(project.meta_keywords, 'كلمات مخصصة')

    def test_admin_requires_authentication(self):
        response = self.client.get(reverse('admin:index'))
        self.assertRedirects(response, f'{reverse("admin:login")}?next={reverse("admin:index")}')

    def test_contact_submission_is_saved_and_visible_in_admin(self):
        response = self.client.post(
            reverse('portfolio:contact_submit'),
            {
                'name': 'زائر',
                'email': 'visitor@example.com',
                'message': 'أرغب في التواصل.',
            },
        )

        self.assertRedirects(response, reverse('portfolio:home'))
        contact = ContactMessage.objects.get(email='visitor@example.com')
        self.assertEqual(contact.message, 'أرغب في التواصل.')

        admin_user = get_user_model().objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(admin_user)
        admin_response = self.client.get(reverse('admin:portfolio_contactmessage_changelist'))
        self.assertEqual(admin_response.status_code, 200)
        self.assertContains(admin_response, 'visitor@example.com')

    def test_contact_endpoint_rejects_non_post_requests(self):
        response = self.client.get(reverse('portfolio:contact_submit'))
        self.assertEqual(response.status_code, 405)

    def test_project_models_generate_arabic_slug_and_detail_url_resolves(self):
        category = ProjectCategory.objects.create(name='مشاريع هندسية')
        project = Project.objects.create(
            title='منصة هندسية',
            subtitle='وصف مختصر',
            category=category,
            description='شرح المشروع',
            features='ميزة أولى',
            tech_stack='Django',
        )

        self.assertEqual(category.slug, 'مشاريع-هندسية')
        self.assertEqual(project.slug, 'منصة-هندسية')
        self.assertEqual(self.client.get(project.get_absolute_url()).status_code, 200)


class SitemapTests(TestCase):
    def test_sitemap_includes_arabic_detail_urls_but_excludes_drafts(self):
        project_category = ProjectCategory.objects.create(name='مشاريع هندسية')
        project = Project.objects.create(
            title='منصة هندسية',
            subtitle='وصف مختصر',
            category=project_category,
            description='شرح المشروع',
            features='ميزة أولى',
            tech_stack='Django',
        )
        published_post = Post.objects.create(
            title='مقال منشور',
            slug='مقال-منشور',
            excerpt='مقدمة',
            content='المحتوى',
        )
        draft_post = Post.objects.create(
            title='مقال مسودة',
            slug='مقال-مسودة',
            excerpt='مقدمة',
            content='المحتوى',
            is_published=False,
        )

        response = self.client.get(reverse('sitemap'))
        content = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertIn(iri_to_uri(project.get_absolute_url()), content)
        self.assertIn(iri_to_uri(published_post.get_absolute_url()), content)
        self.assertNotIn(iri_to_uri(draft_post.get_absolute_url()), content)

    def test_robots_txt_points_to_the_dynamic_sitemap(self):
        response = self.client.get(reverse('robots_txt'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Disallow: /admin/')
        self.assertContains(response, 'Sitemap: http://testserver/sitemap.xml')
