from django.conf import settings
from django.http import HttpResponse
from django.urls import include, path
from django.contrib import admin
from django.views.generic import RedirectView

from wagtail.admin import urls as wagtailadmin_urls
from wagtail import urls as wagtail_urls
from wagtail.contrib.sitemaps.views import sitemap
from wagtail.documents import urls as wagtaildocs_urls

from search import views as search_views
from contact import views as contact_views

ROBOTS_TXT = """User-agent: *
Disallow: /admin/
Disallow: /django-admin/
Disallow: /search/
Disallow: /submit-contact/
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

Sitemap: https://www.residenteservices.com/sitemap.xml
"""


def robots_txt(request):
    """Serve robots.txt as plain text for search and AI crawlers."""
    return HttpResponse(ROBOTS_TXT, content_type="text/plain")


LLMS_TXT = """# Resident E-Services

> Cloud-based Smart Housing Society, Gated Community & Apartment Management SaaS platform by Full Stack Zone (Pvt) Ltd.

- Website: https://residenteservices.com/
- Contact: info@residenteservices.com
- Locations: Pakistan, US & UAE
- Core Platform: 11 integrated modules for housing societies, gated communities, and residential towers.

## Key Modules
- [Complaint Management](https://residenteservices.com/features/complaint-management/): Automated complaint ticketing, tracking, routing, and resolution feedback.
- [E-Payments Integration](https://residenteservices.com/features/e-payments/): Installment, rental, and maintenance bill payments with digital receipts.
- [Medical Services](https://residenteservices.com/features/emergency-medical-services/): Emergency medical requests, control room alerts, and ambulance dispatch.
- [SOS Emergency (Panic Button)](https://residenteservices.com/features/sos-emergency/): One-tap emergency alert notifying security guards and family members.
- [Tenant Management](https://residenteservices.com/features/tenant-management/): Tenant registration, online rental agreements, payments, inspections, and insights.
- [Resource Management](https://residenteservices.com/features/resource-task-worker-management/): Field worker attendance, task tracking, supervision, and alerts.
- [Servant Management](https://residenteservices.com/features/servant-management/): Domestic staff registration, job duties, and admin verification badges.
- [Visitor Management](https://residenteservices.com/features/visitor-management/): Pre-registered QR visitor passes and gate verification.
- [Pet Registration](https://residenteservices.com/features/pet-registration/): Pet profiles, vaccination review, and society card issuance.
- [News & Announcements](https://residenteservices.com/features/news-announcements/): Community wall announcements and real-time push notifications.
- [Community Center](https://residenteservices.com/features/community-center/): Jummah prayer timings and Eid prayer timing & venue updates.

## Primary Pages
- [Home](https://residenteservices.com/)
- [Features](https://residenteservices.com/features/)
- [About Us](https://residenteservices.com/about/)
- [FAQs](https://residenteservices.com/faqs/)
- [Partners](https://residenteservices.com/partner/)
- [Blog](https://residenteservices.com/blog/)
- [Contact Us](https://residenteservices.com/contact/)
"""


def llms_txt(request):
    """Serve llms.txt summary for AI/GEO retrieval."""
    return HttpResponse(LLMS_TXT, content_type="text/plain; charset=utf-8")


urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("admin/", include(wagtailadmin_urls)),
    path("documents/", include(wagtaildocs_urls)),
    path("search/", search_views.search, name="search"),
    path("submit-contact/", contact_views.submit_contact_form, name="submit_contact"),
    path("sitemap.xml", sitemap, name="sitemap"),
    path("robots.txt", robots_txt, name="robots_txt"),
    path("llms.txt", llms_txt, name="llms_txt"),
    path("llms-full.txt", llms_txt, name="llms_full_txt"),
    path("favicon.ico", RedirectView.as_view(url="/static/images/favicon.ico", permanent=True), name="favicon"),
    path("modules/", RedirectView.as_view(url="/features/", permanent=True), name="modules_redirect"),
    path("pricing/", RedirectView.as_view(url="/contact/", permanent=True), name="pricing_redirect"),
]


if settings.DEBUG:
    from django.conf.urls.static import static
    from django.contrib.staticfiles.urls import staticfiles_urlpatterns

    # Serve static and media files from development server
    urlpatterns += staticfiles_urlpatterns()
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns = urlpatterns + [
    # For anything not caught by a more specific rule above, hand over to
    # Wagtail's page serving mechanism. This should be the last pattern in
    # the list:
    path("", include(wagtail_urls)),
    # Alternatively, if you want Wagtail pages to be served from a subpath
    # of your site, rather than the site root:
    #    path("pages/", include(wagtail_urls)),
]
