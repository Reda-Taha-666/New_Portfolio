from django.test import TestCase

from .models import Category, Post, Tag


class ArabicSlugTests(TestCase):
    def test_post_generates_seo_and_sanitizes_html_content(self):
        category = Category.objects.create(name='هندسة ميكاترونكس')
        post = Post.objects.create(
            title='مقال باللغة العربية',
            category=category,
            excerpt='مقدمة <strong>مختصرة</strong>',
            content='<p>محتوى <em>منسق</em><script>alert(1)</script></p>',
        )

        self.assertEqual(post.meta_title, post.title)
        self.assertEqual(post.meta_description, 'مقدمة مختصرة')
        self.assertEqual(post.meta_keywords, 'هندسة ميكاترونكس, مقال باللغة العربية')

        response = self.client.get(post.get_absolute_url())
        self.assertContains(response, '<em>منسق</em>')
        self.assertNotContains(response, 'alert(1)')

    def test_blog_models_generate_unique_arabic_slugs(self):
        category = Category.objects.create(name='هندسة ميكاترونكس')
        tag = Tag.objects.create(name='برمجة بايثون')
        first_post = Post.objects.create(
            title='مقال باللغة العربية',
            excerpt='مقدمة',
            content='المحتوى',
            category=category,
        )
        second_post = Post.objects.create(
            title='مقال باللغة العربية',
            excerpt='مقدمة أخرى',
            content='محتوى آخر',
        )

        self.assertEqual(category.slug, 'هندسة-ميكاترونكس')
        self.assertEqual(tag.slug, 'برمجة-بايثون')
        self.assertEqual(first_post.slug, 'مقال-باللغة-العربية')
        self.assertEqual(second_post.slug, 'مقال-باللغة-العربية-2')

    def test_arabic_post_slug_resolves_and_image_url_is_fallback(self):
        post = Post.objects.create(
            title='صورة من الإنترنت',
            excerpt='مقدمة',
            content='المحتوى',
            cover_image_url='https://example.com/image.jpg',
        )

        self.assertEqual(post.cover_image_display_url, 'https://example.com/image.jpg')
        response = self.client.get(post.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'https://example.com/image.jpg')
