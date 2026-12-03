from django.db import models
from wagtail.models import Page, Orderable
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from modelcluster.fields import ParentalKey


class PartnerPage(Page):
    """Partner listing page."""
    hero_title = models.CharField(max_length=500, default="Our Partners & Collaborations")
    hero_subtitle = models.TextField(
        default="Building stronger communities through strategic partnerships and innovative collaborations."
    )

    # Stats
    stat1_value = models.CharField(max_length=50, default="50+")
    stat1_label = models.CharField(max_length=100, default="Active Partners")
    stat2_value = models.CharField(max_length=50, default="100+")
    stat2_label = models.CharField(max_length=100, default="Projects Completed")
    stat3_value = models.CharField(max_length=50, default="25+")
    stat3_label = models.CharField(max_length=100, default="Cities Covered")
    stat4_value = models.CharField(max_length=50, default="99%")
    stat4_label = models.CharField(max_length=100, default="Satisfaction Rate")

    # Section Header
    section_title = models.CharField(max_length=500, default="Our Trusted Partners")
    section_description = models.TextField(
        default="We collaborate with industry leaders to deliver comprehensive community management solutions."
    )

    # CTA Section
    cta_title = models.CharField(max_length=500, default="Become a Partner")
    cta_description = models.TextField(
        default="Join our growing network of partners and help transform community management together."
    )

    content_panels = Page.content_panels + [
        MultiFieldPanel([
            FieldPanel('hero_title'),
            FieldPanel('hero_subtitle'),
        ], heading="Hero Section"),
        MultiFieldPanel([
            FieldPanel('stat1_value'), FieldPanel('stat1_label'),
            FieldPanel('stat2_value'), FieldPanel('stat2_label'),
            FieldPanel('stat3_value'), FieldPanel('stat3_label'),
            FieldPanel('stat4_value'), FieldPanel('stat4_label'),
        ], heading="Statistics"),
        MultiFieldPanel([
            FieldPanel('section_title'),
            FieldPanel('section_description'),
        ], heading="Section Header"),
        InlinePanel('partner_items', label="Partners"),
        MultiFieldPanel([
            FieldPanel('cta_title'),
            FieldPanel('cta_description'),
        ], heading="CTA Section"),
    ]

    class Meta:
        verbose_name = "Partner Page"


class PartnerItem(Orderable):
    """Individual partner card."""
    page = ParentalKey(PartnerPage, on_delete=models.CASCADE, related_name='partner_items')
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=200, blank=True)
    established = models.CharField(max_length=50, blank=True)
    website_url = models.URLField(blank=True)

    panels = [
        FieldPanel('name'),
        FieldPanel('category'),
        FieldPanel('description'),
        FieldPanel('location'),
        FieldPanel('established'),
        FieldPanel('website_url'),
    ]

    def __str__(self):
        return self.name
