# AGENTS.md — Comprehensive AI Agent Context & Developer Runbook

> **Target Audience**: AI Agents (Antigravity, Cursor, Claude Code, GitHub Copilot, Codex, Roo/Cline) and Software Engineers working on this codebase.  
> **Project Name**: Resident E-Services (Resident-E)  
> **Repository Type**: Full-Stack Django + Wagtail CMS SaaS Application  
> **Primary Parent Company**: Full Stack Zone (Pvt) Ltd  

---

## 1. Executive Project Summary

**Resident E-Services** is a modern, enterprise-grade Community & Property Management SaaS platform built with **Django 6.1** and **Wagtail CMS 7.4.2**. It empowers housing societies, commercial complexes, and gated residential communities to automate administration, maintenance, safety, and financial operations.

### Key Capabilities Provided:
- **12 Comprehensive Feature Modules**: Including Complaint Management with SLA tracking, E-Payments Integration (Property installments, maintenance dues), 24/7 Medical Emergency response, SOS Panic Button alerting, Tenant & Lease administration, Resource & Field Worker GPS management, Servant domestic staff verification with gate logs, Touchless QR Visitor gate passes, Pet registration and vaccination compliance, Digital Community Noticeboard, Mosque timings & Community Center reservations, and Executive Data-Driven Insights.
- **Dynamic Wagtail CMS Backend**: Full content modeling with custom page hierarchies, orderable inlines, multi-field panels, and site-wide settings.
- **Responsive Frontend**: Modern, aesthetic UI with rich micro-animations (GSAP, Swiper, SlickNav, WOW.js, Magnific Popup) and clean typography.
- **Ready for Deployment**: Multi-stage Dockerized setup with Gunicorn and PostgreSQL.

---

## 2. Directory Layout & Architecture

```text
Resident-E/                                  <-- Workspace Root
├── .agents/
│   └── rules/
│       └── resident-e-project.md            <-- Antigravity Agent Rules
├── AGENTS.md                                <-- This definitive Agent Reference Guide
├── GEMINI.md                                <-- Gemini/Antigravity Context Mirror
├── README.md                                <-- Human-Friendly Master Documentation
├── PROJECT_STRUCTURE.md                     <-- Detailed Codebase File & Class Breakdown
└── resident_eservice/                       <-- Main Project Container
    ├── documentation/                       <-- Original Template Reference HTML Docs
    ├── html/                                <-- Original HTML/CSS/JS Prototype Template
    ├── Read-Me.txt                          <-- HTML Template Notes
    ├── requirements.txt                     <-- Auxiliary requirements (bs4, etc.)
    ├── update_contact.py                    <-- Script for updating prototype HTML files
    ├── venv/                                <-- Python 3.14 Virtual Environment
    └── residenteservices/                   <-- ACTIVE DJANGO + WAGTAIL PROJECT ROOT
        ├── manage.py                        <-- Django Management CLI
        ├── requirements.txt                 <-- Core Production Requirements (Django, Wagtail)
        ├── Dockerfile                       <-- Multi-stage Docker Build
        ├── .dockerignore                    <-- Docker Build Exclusions
        ├── media/                           <-- Wagtail Uploaded Media Files
        │   ├── images/
        │   └── original_images/
        ├── residenteservices/               <-- Project Configuration Package
        │   ├── settings/
        │   │   ├── __init__.py
        │   │   ├── base.py                  <-- Base Settings (Apps, DB, Wagtail config)
        │   │   ├── dev.py                   <-- Development Settings (DEBUG=True)
        │   │   └── production.py            <-- Production Settings (ManifestStaticFilesStorage)
        │   ├── static/                      <-- Global Static Assets (CSS, JS, Fonts, Images)
        │   ├── templates/                   <-- Global Templates (base.html, 404.html, 500.html)
        │   ├── urls.py                      <-- Master URL Routing
        │   ├── wsgi.py                      <-- WSGI Entrypoint
        │   └── __init__.py
        ├── home/                            <-- App: Home page & Global Settings
        │   ├── management/commands/
        │   │   └── populate_data.py         <-- Complete DB Seeder (All 12 feature detail pages)
        │   ├── migrations/
        │   ├── models.py                    <-- HomePage, Inlines, GlobalSettings
        │   ├── templates/home/              <-- home_page.html, welcome_page.html
        │   └── tests.py
        ├── features/                        <-- App: 12 Feature Modules & Flow Steps
        │   ├── migrations/
        │   ├── models.py                    <-- FeaturePage, FeatureDetailPage, FlowSteps, Benefits
        │   └── templates/features/          <-- feature_page.html, feature_detail_page.html
        ├── about/                           <-- App: About Us, Story, Mission, Capabilities
        │   ├── migrations/
        │   ├── models.py                    <-- AboutPage, Facility, Capability, Story
        │   └── templates/about/             <-- about_page.html
        ├── contact/                         <-- App: Contact page, Forms & Inquiries
        │   ├── migrations/
        │   ├── models.py                    <-- ContactPage, ContactLocation, ContactFormSubmission
        │   ├── views.py                     <-- submit_contact_form (AJAX POST handler)
        │   └── templates/contact/           <-- contact_page.html
        ├── faqs/                            <-- App: Categorized FAQs
        │   ├── migrations/
        │   ├── models.py                    <-- FAQPage, FAQItem (categorized accordion)
        │   └── templates/faqs/              <-- faq_page.html
        ├── partner/                         <-- App: Partner network & collaborations
        │   ├── migrations/
        │   ├── models.py                    <-- PartnerPage, PartnerItem
        │   └── templates/partner/           <-- partner_page.html
        ├── blog/                            <-- App: Blog & Knowledge Articles
        │   ├── migrations/
        │   ├── models.py                    <-- BlogIndexPage, BlogPage
        │   └── templates/blog/              <-- blog_index_page.html, blog_page.html
        └── search/                          <-- App: Wagtail Database Search
            ├── views.py                     <-- Search view with pagination
            └── templates/search/            <-- search.html
```

---

## 3. Technology Stack & Runtime Specifications

| Component | Technology | Version / Configuration |
| :--- | :--- | :--- |
| **Language** | Python | 3.12+ (local venv is Python 3.14.0) |
| **Web Framework** | Django | 6.1 (`Django>=6,<6.1`) |
| **CMS Platform** | Wagtail CMS | 7.4.2 (`wagtail>=7.4,<7.5`) |
| **Database** | PostgreSQL | `resident_db` (Host: `localhost`, Port: `5432`, User: `postgres`) |
| **ORM & Model Extensions** | `django-modelcluster`, `django-taggit`, `django-filter` | Managed Wagtail treebeard page models |
| **Search Engine** | Wagtail Database Backend | `wagtail.search.backends.database` |
| **Image Processing** | Pillow 12.3.0, Willow 1.12.0 | Wagtail dynamic image rendition pipeline |
| **Application Server** | Gunicorn | 25.1.0 |
| **Frontend Libraries** | Bootstrap 5, jQuery 3.7.1, GSAP, Swiper, FontAwesome 6 | Stored in `residenteservices/static/` |

---

## 4. Wagtail Information Architecture & Page Hierarchy

All public pages in the system inherit from `wagtail.models.Page` and are organized in a parent-child tree.

```text
Wagtail Root (depth=1)
 │
 └── Home [HomePage, slug='home']
      │
      ├── Features [FeaturePage, slug='features']
      │    ├── Complaint Management [FeatureDetailPage, slug='complaint-management']
      │    ├── E-Payments Integration [FeatureDetailPage, slug='e-payments']
      │    ├── Medical Services [FeatureDetailPage, slug='emergency-medical-services']
      │    ├── SOS Emergency (Panic Button) [FeatureDetailPage, slug='sos-emergency']
      │    ├── Tenant Management [FeatureDetailPage, slug='tenant-management']
      │    ├── Resource Management [FeatureDetailPage, slug='resource-task-worker-management']
      │    ├── Servant Management [FeatureDetailPage, slug='servant-management']
      │    ├── Visitor Management [FeatureDetailPage, slug='visitor-management']
      │    ├── Pet Registration [FeatureDetailPage, slug='pet-registration']
      │    ├── News & Announcements [FeatureDetailPage, slug='news-announcements']
      │    ├── Community Center [FeatureDetailPage, slug='community-center']
      │    └── Data-Driven Insights [FeatureDetailPage, slug='data-driven-insights']
      │
      ├── About Us [AboutPage, slug='about']
      │    (Includes Company Story, Mission/Vision, Capabilities, Facilities, Inlines)
      │
      ├── Contact Us [ContactPage, slug='contact']
      │    (Includes Location Cards, Google Maps Embed, AJAX Form Handler)
      │
      ├── FAQs [FAQPage, slug='faqs']
      │    (Categorized FAQ Items: General, Platform Setup, Billing, Features, Support)
      │
      ├── Partners [PartnerPage, slug='partner']
      │    (Network cards, collaboration statistics, technology partner details)
      │
      └── Blog [BlogIndexPage, slug='blog']
           ├── The Future of Smart Community Management [BlogPage]
           ├── 5 Benefits of Digital Payment Integration [BlogPage]
           └── How Visitor Management Systems Enhance Safety [BlogPage]
```

---

## 5. Comprehensive Model & Data Schema Reference

### `home` App (`resident_eservice/residenteservices/home/models.py`)
- **`HomePage` (`Page`)**:
  - Hero fields: `hero_subtitle`, `hero_title`, `hero_description`, `hero_cta_text`, `hero_cta_link`, `hero_cta2_text`, `hero_cta2_link`, `hero_tagline`, `hero_image_1`..`4`, `hero_bg_image`.
  - About fields: `about_subtitle`, `about_title`, `about_description`, `about_customer_percentage`, `about_customer_label`, `about_image`, `about_item1_title`, `about_item1_desc`, `about_item1_icon`, etc.
  - Counters: `counter1_value`, `counter1_suffix`, `counter1_label` (and counters 2 & 3).
  - Testimonials & FAQs: Section headers, `video_url`, `video_bg_image`, `footer_cta_title`, `footer_ticker_text`.
  - Contact & Socials: `topbar_email`, `topbar_address`, `footer_tagline`, `facebook_url`, `linkedin_url`, `instagram_url`, `twitter_url`.
  - Orderable Inlines: `HomeFeatureItem`, `HomeFacilityItem`, `HomeBenefitItem`, `HomeWorkFacilityItem`, `HomeTestimonialItem`, `HomeFAQItem`.
- **`GlobalSettings` (`BaseSiteSetting`)**:
  - Site-wide settings registered with `@register_setting` for footer ticker text, contact info, and social links.

### `features` App (`resident_eservice/residenteservices/features/models.py`)
- **`FeaturePage` (`Page`)**:
  - Listing page with `subtitle`, `heading`, `description`, `header_bg_image`, `cta_title`, `cta_description`.
  - `subpage_types = ['features.FeatureDetailPage']`.
  - Context provides `features = self.get_children().live().specific()`.
- **`FeatureDetailPage` (`Page`)**:
  - Header & Info: `tagline`, `short_description`, `icon_svg`, `illustration_image`, `header_bg_image`.
  - Process Flow: `flow_heading`, `flow_subheading`.
  - Rich Text Body: `body` (`RichTextField`).
  - CTA: `cta_title`, `cta_description`.
  - Inlines:
    - `FeatureFlowStep`: Step number (`01`, `02`...), `title`, `description`, `step_image`, `icon_name`.
    - `FeatureBenefitItem`: `title`, `description`, `icon_class`.
  - Context provides `sibling_features` for sidebar/navigation links.

### `about` App (`resident_eservice/residenteservices/about/models.py`)
- **`AboutPage` (`Page`)**:
  - Headers, mission, vision, why choose us, counter statistics.
  - Company story: `story_eyebrow`, `story_title`, `story_body_1`, `story_body_2`, `story_established`.
  - Capabilities & Solution: `capabilities_title`, `solution_title`, `solution_body`, `solution_cta_text`, `solution_cta_link`.
  - Inlines: `AboutFacilityItem`, `AboutBenefitItem`, `AboutTestimonialItem`, `AboutCapabilityItem`, `AboutSolutionFeatureItem`, `AboutFAQItem`.

### `contact` App (`resident_eservice/residenteservices/contact/models.py`)
- **`ContactPage` (`Page`)**:
  - Location, primary/secondary email, primary/secondary phone, `google_maps_embed`, `form_subtitle`, `form_title`, `header_bg_image`.
  - Inline: `ContactLocation` (`title`, `icon_class`, `description`, `sub_description`).
- **`ContactFormSubmission` (`models.Model`)**:
  - `name`, `email`, `phone`, `subject`, `message`, `submitted_at`.
  - Handled via `submit_contact_form` in `contact/views.py`.

### `faqs` App (`resident_eservice/residenteservices/faqs/models.py`)
- **`FAQPage` (`Page`)**:
  - `faq_title`, `faq_description`, `header_bg_image`, sidebar contact info.
  - Method: `get_categorized_faqs()` groups items by category name.
  - Inline: `FAQItem` (`category`, `category_slug`, `question`, `answer`).

### `partner` App (`resident_eservice/residenteservices/partner/models.py`)
- **`PartnerPage` (`Page`)**:
  - Hero title, subtitle, 4 statistics cards (`stat1_value`..`stat4_value`), section description, CTA.
  - Inline: `PartnerItem` (`name`, `category`, `description`, `location`, `established`, `website_url`).

### `blog` App (`resident_eservice/residenteservices/blog/models.py`)
- **`BlogIndexPage` (`Page`)**:
  - Blog post catalog, passes `blog_posts = BlogPage.objects.live().order_by('-date')` in context.
- **`BlogPage` (`Page`)**:
  - `date`, `intro`, `body` (`RichTextField`), `author`, `header_bg_image`, full Wagtail database search fields.

---

## 6. Development Workflow & Commands for Agents

Always run commands within the active project directory:

```bash
# Navigate to the active Django project directory
cd "resident_eservice/residenteservices"

# 1. Activate the Python virtual environment
source ../venv/bin/activate

# 2. Run Database Migrations
python manage.py migrate

# 3. Create or Update Migrations when models change
python manage.py makemigrations

# 4. Populate / Seed Sample Database with Full Catalog
python manage.py populate_data

# 5. Create Superuser for Wagtail Admin
python manage.py createsuperuser

# 6. Start the Local Development Server
python manage.py runserver 0.0.0.0:8000

# 7. Collect Static Files (Production/Testing)
python manage.py collectstatic --noinput
```

---

## 7. URL Routing & API Reference

| URL Path | Handler / App | Description |
| :--- | :--- | :--- |
| `/` | `wagtail.urls` | Dynamic Wagtail page serving mechanism (Homepage and all child pages) |
| `/admin/` | `wagtail.admin.urls` | Wagtail CMS administrative dashboard |
| `/django-admin/` | `django.contrib.admin` | Standard Django admin interface |
| `/documents/` | `wagtail.documents.urls` | Wagtail document serving and downloads |
| `/search/` | `search.views.search` | Full-text query search with pagination |
| `/submit-contact/` | `contact.views.submit_contact_form` | AJAX POST endpoint (CSRF protected, JSON response) |
| `/media/` | `django.conf.urls.static` | Dynamic media file serving in development |
| `/static/` | `django.contrib.staticfiles` | Static assets directory |

---

## 8. Critical Rules & Conventions for Agents

1. **Working Directory Integrity**: The Django project lives under `resident_eservice/residenteservices/`. Do not create extraneous django project directories.
2. **Virtual Environment**: Use the pre-existing virtual environment at `resident_eservice/venv/`. It has all required dependencies (`Django 6.1`, `wagtail 7.4.2`, `psycopg2-binary`, `pillow`, `django-filter`, `django-taggit`).
3. **Database Configuration**:
   - PostgreSQL settings are configured in `settings/base.py` (`resident_db` on `localhost:5432`).
   - If developing on a machine without a running PostgreSQL instance, SQLite can be used temporarily for testing by updating `DATABASES` in `settings/dev.py` or `settings/local.py`.
4. **Wagtail Page Inlines**:
   - Always use `ParentalKey` from `modelcluster.fields` instead of standard `ForeignKey` when declaring inlines for pages.
   - Always inherit from `wagtail.models.Orderable`.
5. **Template Guidelines**:
   - Extend `"base.html"`.
   - Use `{% load static wagtailcore_tags wagtailimages_tags wagtailsettings_tags %}`.
   - Never hardcode static asset URLs; use `{% static 'images/...' %}`.
   - For image renditions, use `{% image page.image fill-800x600 as img %}` and output `<img src="{{ img.url }}">`.
6. **Data Seeding**:
   - The management command `populate_data` in `home/management/commands/populate_data.py` seeds all 12 feature detail pages with flow steps, benefits, about page content, contact details, FAQs, and blog articles. Use this as a reference whenever updating content structures.
