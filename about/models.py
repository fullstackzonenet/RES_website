from django.db import models
from wagtail.models import Page, Orderable
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from modelcluster.fields import ParentalKey


class AboutPage(Page):
    """About Us page."""
    # About Section
    about_subtitle = models.CharField(max_length=255, default="About Resident E-Services")
    about_title = models.CharField(max_length=500, default="Your #1 Premier Partner for Society Management.")
    header_bg_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    about_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+', help_text="Image shown in the About section card.")
    about_description = models.TextField(
        default="Established in 2016, our property management system, Resident Eservices, embodies years of expertise in the dynamic landscape of real estate. Evolving with the industry, our comprehensive solution integrates complaint management, resource coordination, digital bill processing, and safety management."
    )
    about_customer_percentage = models.IntegerField(default=70)

    # Mission
    mission_title = models.CharField(max_length=200, default="Our Mission")
    mission_description = models.TextField(
        default="Resident eServices stands out as the ultimate solution, offering societies and building owners a tailored platform to meet their diverse needs."
    )

    # Vision
    vision_title = models.CharField(max_length=200, default="Our Vision")
    vision_description = models.TextField(
        default="Embrace advanced technology, optimize your operations, and stand out in the digital era with Resident eServices."
    )

    # Why Choose Section
    why_subtitle = models.CharField(max_length=255, default="why work with us")
    why_title = models.CharField(max_length=500, default="Why Choose Resident eServices for Your Community")
    why_description = models.TextField(
        default="Partner with a company dedicated to excellence in community management, ensuring each project is handled with precision and care."
    )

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

    # Company Story
    story_eyebrow = models.CharField(max_length=255, default="Our Story")
    story_title = models.CharField(max_length=500, default="Resident eServices: The Ultimate Solution for Society & Building Management")
    story_body_1 = models.TextField(default="In today's dynamic world, managing residential societies and commercial buildings requires a blend of advanced technology and seamless operational integration. Resident eServices stands out as the ultimate solution, offering societies and building owners a tailored platform to meet their diverse needs.")
    story_body_2 = models.TextField(default="This Software as a Service (SaaS) not only streamlines processes but also enhances the brand presence of societies and builders across various digital platforms. With a rich history rooted in understanding the intricacies of property management, Resident eServices offers a complete package — ensuring efficiency, transparency, and peace of mind for property owners and managers.")
    story_established = models.CharField(max_length=255, default="Established 2016 — Trusted by Communities Nationwide")

    # Capabilities
    capabilities_subtitle = models.CharField(max_length=255, default="What We Offer")
    capabilities_title = models.CharField(max_length=500, default="A Paradigm Shift in Community Management")
    capabilities_description = models.TextField(default="Resident eServices leverages technology to enhance efficiency, convenience, and security — empowering societies and building owners to elevate service standards and foster community engagement.")

    # Ultimate Solution
    solution_eyebrow = models.CharField(max_length=255, default="Why Resident eServices")
    solution_title = models.CharField(max_length=500, default="Built for Societies. Designed for People.")
    solution_body = models.TextField(default="By embracing this innovative platform, societies and building owners can elevate service standards, foster community engagement, and establish themselves as leaders in the digital real estate space. Experience the evolution of property management — a product designed to anticipate and meet your every need.")
    solution_cta_text = models.CharField(max_length=100, default="Explore All Features")
    solution_cta_link = models.CharField(max_length=255, default="/features/")
    solution_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+', help_text="Optional image displayed in a card on the right side of the Built for Societies section.")

    # FAQ
    faq_subtitle = models.CharField(max_length=255, default="Learn More")
    faq_title = models.CharField(max_length=500, default="Frequently Asked Questions")
    faq_description = models.TextField(default="Everything you need to know about how Resident eServices works and how it transforms community living.")

    content_panels = Page.content_panels + [
        FieldPanel('header_bg_image'),
        MultiFieldPanel([
            FieldPanel('about_subtitle'),
            FieldPanel('about_title'),
            FieldPanel('about_image'),
            FieldPanel('about_description'),
            FieldPanel('about_customer_percentage'),
        ], heading="About Section"),
        MultiFieldPanel([
            FieldPanel('mission_title'),
            FieldPanel('mission_description'),
        ], heading="Mission"),
        MultiFieldPanel([
            FieldPanel('vision_title'),
            FieldPanel('vision_description'),
        ], heading="Vision"),
        InlinePanel('facility_items', label="Facility Items"),
        MultiFieldPanel([
            FieldPanel('why_subtitle'),
            FieldPanel('why_title'),
            FieldPanel('why_description'),
        ], heading="Why Choose Us"),
        InlinePanel('benefit_items', label="Benefits"),
        MultiFieldPanel([
            FieldPanel('counter1_value'),
            FieldPanel('counter1_suffix'),
            FieldPanel('counter1_label'),
            FieldPanel('counter2_value'),
            FieldPanel('counter2_suffix'),
            FieldPanel('counter2_label'),
            FieldPanel('counter3_value'),
            FieldPanel('counter3_suffix'),
            FieldPanel('counter3_label'),
        ], heading="Counter Stats"),
        MultiFieldPanel([
            FieldPanel('story_eyebrow'),
            FieldPanel('story_title'),
            FieldPanel('story_body_1'),
            FieldPanel('story_body_2'),
            FieldPanel('story_established'),
        ], heading="Company Story"),
        MultiFieldPanel([
            FieldPanel('capabilities_subtitle'),
            FieldPanel('capabilities_title'),
            FieldPanel('capabilities_description'),
        ], heading="Capabilities Header"),
        InlinePanel('capabilities', label="Capabilities"),
        MultiFieldPanel([
            FieldPanel('solution_eyebrow'),
            FieldPanel('solution_title'),
            FieldPanel('solution_body'),
            FieldPanel('solution_cta_text'),
            FieldPanel('solution_cta_link'),
            FieldPanel('solution_image'),
        ], heading="Ultimate Solution Block"),
        InlinePanel('solution_features', label="Solution Features"),
        MultiFieldPanel([
            FieldPanel('faq_subtitle'),
            FieldPanel('faq_title'),
            FieldPanel('faq_description'),
        ], heading="FAQ Section"),
        InlinePanel('faq_items', label="FAQ Items"),
        InlinePanel('testimonial_items', label="Testimonials"),
    ]

    class Meta:
        verbose_name = "About Page"


class AboutFacilityItem(Orderable):
    page = ParentalKey(AboutPage, on_delete=models.CASCADE, related_name='facility_items')
    title = models.CharField(max_length=200)
    icon_svg = models.CharField(max_length=200, blank=True)

    panels = [FieldPanel('title'), FieldPanel('icon_svg')]


class AboutBenefitItem(Orderable):
    page = ParentalKey(AboutPage, on_delete=models.CASCADE, related_name='benefit_items')
    title = models.CharField(max_length=200)

    panels = [FieldPanel('title')]


class AboutTestimonialItem(Orderable):
    page = ParentalKey(AboutPage, on_delete=models.CASCADE, related_name='testimonial_items')
    author_name = models.CharField(max_length=200)
    content = models.TextField()
    rating = models.IntegerField(default=5)

    panels = [
        FieldPanel('author_name'),
        FieldPanel('content'),
        FieldPanel('rating'),
    ]

class AboutCapabilityItem(Orderable):
    page = ParentalKey('AboutPage', on_delete=models.CASCADE, related_name='capabilities')
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon_class = models.CharField(max_length=100, default="fa-solid fa-ticket")

    panels = [FieldPanel('title'), FieldPanel('description'), FieldPanel('icon_class')]

class AboutSolutionFeatureItem(Orderable):
    page = ParentalKey('AboutPage', on_delete=models.CASCADE, related_name='solution_features')
    title = models.CharField(max_length=200)

    panels = [FieldPanel('title')]

class AboutFAQItem(Orderable):
    page = ParentalKey('AboutPage', on_delete=models.CASCADE, related_name='faq_items')
    question = models.CharField(max_length=500)
    answer = models.TextField()

    panels = [FieldPanel('question'), FieldPanel('answer')]
