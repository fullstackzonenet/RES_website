from django.conf import settings
from django.test import TestCase, Client
from home.models import HomePage
from wagtail.models import Page, Site
from wagtail.test.utils import WagtailPageTestCase


class HomeSetUpTests(WagtailPageTestCase):
    """
    Tests for basic page structure setup and HomePage creation.
    """

    def test_root_create(self):
        root_page = Page.objects.get(pk=1)
        self.assertIsNotNone(root_page)

    def test_homepage_create(self):
        root_page = Page.objects.get(pk=1)
        homepage = HomePage(title="Home")
        root_page.add_child(instance=homepage)
        self.assertTrue(HomePage.objects.filter(title="Home").exists())


class HomeTests(WagtailPageTestCase):
    """
    Tests for homepage functionality, rendering, and SEO tags.
    """

    def setUp(self):
        root_page = Page.get_first_root_node()
        Site.objects.create(hostname="testsite", root_page=root_page, is_default_site=True)
        self.homepage = HomePage(title="Home")
        root_page.add_child(instance=self.homepage)

    def test_homepage_is_renderable(self):
        self.assertPageIsRenderable(self.homepage)

    def test_homepage_template_used(self):
        response = self.client.get(self.homepage.url)
        self.assertTemplateUsed(response, "home/home_page.html")

    def test_homepage_seo_meta_tags(self):
        response = self.client.get(self.homepage.url)
        content = response.content.decode("utf-8")
        self.assertIn('<meta name="description"', content)
        self.assertIn('<meta property="og:site_name"', content)
        self.assertIn('<meta property="og:title"', content)
        self.assertIn('<meta name="theme-color" content="#0e2254"', content)
        self.assertIn('<link rel="canonical"', content)
        self.assertIn('application/ld+json', content)
        self.assertIn('preloader-done', content)


class SEOSecurityAndRedirectTests(TestCase):
    """
    Tests for robots.txt, sitemap.xml, redirects, and production security settings.
    """

    def setUp(self):
        self.client = Client()

    def test_robots_txt(self):
        response = self.client.get("/robots.txt")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/plain")
        content = response.content.decode("utf-8")
        self.assertIn("Sitemap: https://www.residenteservices.com/sitemap.xml", content)
        self.assertIn("Disallow: /admin/", content)
        self.assertIn("User-agent: GPTBot", content)
        self.assertIn("User-agent: ClaudeBot", content)

    def test_sitemap_xml(self):
        response = self.client.get("/sitemap.xml")
        self.assertEqual(response.status_code, 200)

    def test_modules_redirect(self):
        response = self.client.get("/modules/")
        self.assertEqual(response.status_code, 301)
        self.assertEqual(response["Location"], "/features/")

    def test_pricing_redirect(self):
        response = self.client.get("/pricing/")
        self.assertEqual(response.status_code, 301)
        self.assertEqual(response["Location"], "/contact/")

    def test_security_ssl_header_and_csrf_origins(self):
        self.assertEqual(settings.SECURE_PROXY_SSL_HEADER, ("HTTP_X_FORWARDED_PROTO", "https"))
        self.assertIn("https://www.residenteservices.com", settings.CSRF_TRUSTED_ORIGINS)
        self.assertIn("https://residenteservices.com", settings.CSRF_TRUSTED_ORIGINS)

    def test_whitenoise_configured(self):
        self.assertIn("whitenoise.middleware.WhiteNoiseMiddleware", settings.MIDDLEWARE)
        self.assertEqual(
            settings.STORAGES["staticfiles"]["BACKEND"],
            "whitenoise.storage.CompressedStaticFilesStorage",
        )

