from django.db import models
from wagtail.models import Page, Orderable
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from modelcluster.fields import ParentalKey
from wagtail.contrib.settings.models import BaseSiteSetting, register_setting


class HomePage(Page):
    """Main homepage model with all section content."""

    # Hero Section
    hero_subtitle = models.CharField(max_length=255, default="Resident E-Services")
    hero_title = models.CharField(max_length=500, default="We create real solutions to real problems.")
    hero_description = models.TextField(
        default="Resident eServices represents a paradigm shift in community management, leveraging technology to enhance efficiency, convenience, and security."
    )
    hero_cta_text = models.CharField(max_length=100, default="More Features")
    hero_cta_link = models.CharField(max_length=255, default="#features")
    hero_cta2_text = models.CharField(max_length=100, default="Contact Us")
    hero_cta2_link = models.CharField(max_length=255, default="/contact/")
    hero_tagline = models.CharField(max_length=255, default="Empowering Communities with Smart Technology")
    
    hero_image_1 = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    hero_image_2 = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    hero_image_3 = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    hero_image_4 = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    hero_bg_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    # About Section
    about_subtitle = models.CharField(max_length=255, default="Empowering Communities")
    about_title = models.CharField(max_length=500, default="Smart Technology for Smart Societies")
    about_description = models.TextField(
        default="At Resident Eservices, we believe that technology should work for you. Our all-in-one solution brings efficiency, transparency, and convenience to community management."
    )
    about_customer_percentage = models.IntegerField(default=70)
    about_customer_label = models.CharField(max_length=100, default="happy customer")
    about_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    # About Items
    about_item1_title = models.CharField(max_length=200, default="Complaint Management")
    about_item1_desc = models.TextField(default="Simplify tracking and managing repair requests with our easy-to-use online system.")
    about_item1_icon = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    about_item2_title = models.CharField(max_length=200, default="E-Payments Integration")
    about_item2_desc = models.TextField(default="Process payments and manage budgets securely and effortlessly.")
    about_item2_icon = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    # Features Section
    features_subtitle = models.CharField(max_length=255, default="Our Features")
    features_title = models.CharField(max_length=500, default="Comprehensive Society Management")
    features_description = models.TextField(
        default="Reduce administrative tasks, automate processes, and focus on improving community engagement while driving growth and enhancing overall operational efficiency effectively."
    )
    features_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    # Why Choose Us Section
    benefits_subtitle = models.CharField(max_length=255, default="Benefits")
    benefits_title = models.CharField(max_length=500, default="Why Choose Resident eServices")
    benefits_description = models.TextField(
        default="By embracing this innovative platform, societies and building owners can elevate service standards, foster community engagement, and establish themselves as leaders."
    )
    benefits_image_1 = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    benefits_image_2 = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    # Counter Stats
    counter1_value = models.IntegerField(default=98)
    counter1_suffix = models.CharField(max_length=10, default="%")
    counter1_label = models.CharField(max_length=100, default="successful client")
    counter2_value = models.IntegerField(default=1500)
    counter2_suffix = models.CharField(max_length=10, default="+")
    counter2_label = models.CharField(max_length=100, default="solutions delivered")
    counter3_value = models.IntegerField(default=12)
    counter3_suffix = models.CharField(max_length=10, default="+")
    counter3_label = models.CharField(max_length=100, default="years of experience")

    # Testimonials Section
    testimonials_subtitle = models.CharField(max_length=255, default="client testimonials")
    testimonials_title = models.CharField(max_length=500, default="Client testimonials your satisfaction matters")
    testimonials_description = models.TextField(
        default="We strive for excellence in every project. Our clients share their satisfaction and experiences, showcasing our commitment to quality and service."
    )

    # FAQ Section
    faq_subtitle = models.CharField(max_length=255, default="frequently asked questions")
    faq_title = models.CharField(max_length=500, default="Answers to your most asked questions")
    faq_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    # Video Section
    video_url = models.URLField(default="https://www.youtube.com/watch?v=Y-x0efG1seA", blank=True)
    video_bg_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    # Footer CTA
    footer_cta_title = models.CharField(max_length=500, default="Empowering Communities with Smart Technology")
    footer_ticker_text = models.CharField(max_length=500, default="Schedule a Free Consultation for Society Management Solutions")

    # Contact Info (for topbar and footer)
    topbar_email = models.EmailField(default="info@residenteservices.com")
    topbar_address = models.CharField(max_length=500, default="Islamabad, Pakistan")
    footer_tagline = models.CharField(max_length=500, default="Transforming Your Lifestyle with Seamless Convenience")

    # Social Links
    facebook_url = models.URLField(blank=True, default="https://www.facebook.com/residenteservices")
    linkedin_url = models.URLField(blank=True, default="https://www.linkedin.com/pulse/resident-eservices-resident-eservices-3vylf/")
    instagram_url = models.URLField(blank=True, default="")
    twitter_url = models.URLField(blank=True, default="")

    content_panels = Page.content_panels + [
        MultiFieldPanel([
            FieldPanel('hero_subtitle'),
            FieldPanel('hero_title'),
            FieldPanel('hero_description'),
            FieldPanel('hero_cta_text'),
            FieldPanel('hero_cta_link'),
            FieldPanel('hero_cta2_text'),
            FieldPanel('hero_cta2_link'),
            FieldPanel('hero_tagline'),
            FieldPanel('hero_image_1'),
            FieldPanel('hero_image_2'),
            FieldPanel('hero_image_3'),
            FieldPanel('hero_image_4'),
            FieldPanel('hero_bg_image'),
        ], heading="Hero Section"),
        MultiFieldPanel([
            FieldPanel('about_subtitle'),
            FieldPanel('about_title'),
            FieldPanel('about_description'),
            FieldPanel('about_customer_percentage'),
            FieldPanel('about_customer_label'),
            FieldPanel('about_image'),
            FieldPanel('about_item1_title'),
            FieldPanel('about_item1_desc'),
            FieldPanel('about_item1_icon'),
            FieldPanel('about_item2_title'),
            FieldPanel('about_item2_desc'),
            FieldPanel('about_item2_icon'),
        ], heading="About Section"),
        MultiFieldPanel([
            FieldPanel('features_subtitle'),
            FieldPanel('features_title'),
            FieldPanel('features_description'),
            FieldPanel('features_image'),
        ], heading="Features Section"),
        InlinePanel('feature_items', label="Feature Items"),
        MultiFieldPanel([
            FieldPanel('benefits_subtitle'),
            FieldPanel('benefits_title'),
            FieldPanel('benefits_description'),
            FieldPanel('benefits_image_1'),
            FieldPanel('benefits_image_2'),
            FieldPanel('counter1_value'),
            FieldPanel('counter1_suffix'),
            FieldPanel('counter1_label'),
            FieldPanel('counter2_value'),
            FieldPanel('counter2_suffix'),
            FieldPanel('counter2_label'),
            FieldPanel('counter3_value'),
            FieldPanel('counter3_suffix'),
            FieldPanel('counter3_label'),
        ], heading="Benefits & Counters"),
        InlinePanel('benefit_items', label="Benefit Items"),
        InlinePanel('work_facility_items', label="Work Facility Items"),
        InlinePanel('facility_items', label="Facility Items"),
        MultiFieldPanel([
            FieldPanel('testimonials_subtitle'),
            FieldPanel('testimonials_title'),
            FieldPanel('testimonials_description'),
        ], heading="Testimonials Section"),
        InlinePanel('testimonial_items', label="Testimonials"),
        MultiFieldPanel([
            FieldPanel('faq_subtitle'),
            FieldPanel('faq_title'),
            FieldPanel('faq_image'),
        ], heading="FAQ Section"),
        InlinePanel('home_faq_items', label="FAQ Items"),
        MultiFieldPanel([
            FieldPanel('video_url'),
            FieldPanel('video_bg_image'),
            FieldPanel('footer_cta_title'),
            FieldPanel('footer_ticker_text'),
        ], heading="Video & Footer CTA"),
        MultiFieldPanel([
            FieldPanel('topbar_email'),
            FieldPanel('topbar_address'),
            FieldPanel('footer_tagline'),
            FieldPanel('facebook_url'),
            FieldPanel('linkedin_url'),
            FieldPanel('instagram_url'),
            FieldPanel('twitter_url'),
        ], heading="Contact & Social"),
    ]

    class Meta:
        verbose_name = "Home Page"

    def __str__(self):
        return self.title


class HomeFeatureItem(Orderable):
    """Feature items displayed on the homepage."""
    page = ParentalKey(HomePage, on_delete=models.CASCADE, related_name='feature_items')
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    panels = [
        FieldPanel('title'),
        FieldPanel('description'),
        FieldPanel('icon_image'),
    ]

    def __str__(self):
        return self.title


class HomeFacilityItem(Orderable):
    """Facility icons displayed below about section."""
    page = ParentalKey(HomePage, on_delete=models.CASCADE, related_name='facility_items')
    title = models.CharField(max_length=200)
    icon_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    panels = [
        FieldPanel('title'),
        FieldPanel('icon_image'),
    ]


class HomeBenefitItem(Orderable):
    """Benefit list items."""
    page = ParentalKey(HomePage, on_delete=models.CASCADE, related_name='benefit_items')
    title = models.CharField(max_length=200)

    panels = [
        FieldPanel('title'),
    ]


class HomeWorkFacilityItem(Orderable):
    """Work facility items below benefits."""
    page = ParentalKey(HomePage, on_delete=models.CASCADE, related_name='work_facility_items')
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    panels = [
        FieldPanel('title'),
        FieldPanel('description'),
        FieldPanel('icon_image'),
    ]


class HomeTestimonialItem(Orderable):
    """Testimonial slider items."""
    page = ParentalKey(HomePage, on_delete=models.CASCADE, related_name='testimonial_items')
    author_name = models.CharField(max_length=200)
    content = models.TextField()
    rating = models.IntegerField(default=5)
    author_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    panels = [
        FieldPanel('author_name'),
        FieldPanel('content'),
        FieldPanel('rating'),
        FieldPanel('author_image'),
    ]


class HomeFAQItem(Orderable):
    """FAQ accordion items on homepage."""
    page = ParentalKey(HomePage, on_delete=models.CASCADE, related_name='home_faq_items')
    question = models.CharField(max_length=500)
    answer = models.TextField()

    panels = [
        FieldPanel('question'),
        FieldPanel('answer'),
    ]

@register_setting
class GlobalSettings(BaseSiteSetting):
    """Global settings for footer, header, and social links."""
    footer_ticker_text = models.CharField(max_length=500, default="Schedule a Free Consultation for Society Management Solutions")
    footer_tagline = models.CharField(max_length=500, default="Transforming Your Lifestyle with Seamless Convenience")
    copyright_text = models.CharField(
        max_length=500,
        default="Resident eServices. All Rights Reserved. A subsidiary of Full Stack Zone (Pvt) Ltd.",
        help_text="Text displayed after 'Copyright <Year>' in the footer."
    )
    
    contact_email = models.EmailField(default="info@residenteservices.com")
    contact_address = models.CharField(max_length=500, default="Islamabad, Pakistan")
    
    facebook_url = models.URLField(blank=True, default="https://www.facebook.com/residenteservices")
    linkedin_url = models.URLField(blank=True, default="https://www.linkedin.com/pulse/resident-eservices-resident-eservices-3vylf/")
    instagram_url = models.URLField(blank=True, default="")
    twitter_url = models.URLField(blank=True, default="")
    site_favicon = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )

    panels = [
        MultiFieldPanel([
            FieldPanel('site_favicon'),
        ], heading="Branding"),
        MultiFieldPanel([
            FieldPanel('footer_ticker_text'),
            FieldPanel('footer_tagline'),
            FieldPanel('copyright_text'),
        ], heading="Footer Content"),
        MultiFieldPanel([
            FieldPanel('contact_email'),
            FieldPanel('contact_address'),
        ], heading="Global Contact Info"),
        MultiFieldPanel([
            FieldPanel('facebook_url'),
            FieldPanel('linkedin_url'),
            FieldPanel('instagram_url'),
            FieldPanel('twitter_url'),
        ], heading="Social Links"),
    ]

