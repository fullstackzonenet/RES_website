from django.db import models
from wagtail.models import Page, Orderable
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from modelcluster.fields import ParentalKey


class FAQPage(Page):
    """Frequently Asked Questions page."""
    faq_title = models.CharField(max_length=500, default="Frequently Asked Questions")
    faq_description = models.TextField(
        default="Find answers to common questions about Resident eServices, features, and pricing."
    )
    header_bg_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    
    # Sidebar Contact Info
    sidebar_address = models.CharField(max_length=500, default="Islamabad, Pakistan")
    sidebar_phone = models.CharField(max_length=50, blank=True, default="")
    sidebar_email = models.EmailField(default="info@residenteservices.com")

    content_panels = Page.content_panels + [
        FieldPanel('header_bg_image'),
        MultiFieldPanel([
            FieldPanel('faq_title'),
            FieldPanel('faq_description'),
        ], heading="Header"),
        MultiFieldPanel([
            FieldPanel('sidebar_address'),
            FieldPanel('sidebar_phone'),
            FieldPanel('sidebar_email'),
        ], heading="Sidebar Contact"),
        InlinePanel('faq_items', label="FAQ Items"),
    ]

    class Meta:
        verbose_name = "FAQ Page"

    def get_categorized_faqs(self):
        """Group FAQs by category for template rendering."""
        categories = {}
        for item in self.faq_items.all():
            cat = item.category or "General"
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(item)
        return categories


class FAQItem(Orderable):
    """Individual FAQ question/answer with category."""
    page = ParentalKey(FAQPage, on_delete=models.CASCADE, related_name='faq_items')
    category = models.CharField(max_length=200, default="General Information")
    category_slug = models.SlugField(max_length=200, default="general-information")
    question = models.CharField(max_length=500)
    answer = models.TextField()

    panels = [
        FieldPanel('category'),
        FieldPanel('category_slug'),
        FieldPanel('question'),
        FieldPanel('answer'),
    ]

    def __str__(self):
        return self.question
