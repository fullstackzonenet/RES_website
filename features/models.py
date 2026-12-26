from django.db import models
from wagtail.models import Page, Orderable
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from modelcluster.fields import ParentalKey


class FeaturePage(Page):
    """Features index/listing page."""
    subtitle = models.CharField(max_length=255, default="Our Features")
    heading = models.CharField(max_length=500, default="Comprehensive Society Management Solutions")
    description = models.TextField(
        default="Manage operations like payment tracking, complaint resolution, visitor management, and more with Resident eServices. Streamline your community!"
    )
    header_bg_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    # CTA Section
    cta_title = models.CharField(max_length=500, default="Have Questions? Contact Us Today")
    cta_description = models.TextField(
        default="Ready to transform your community management? Reach out to our team and discover how Resident eServices can streamline your society operations."
    )
    cta_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+', help_text="Image shown on the left side of the CTA section.")

    subpage_types = ['features.FeatureDetailPage']

    content_panels = Page.content_panels + [
        FieldPanel('header_bg_image'),
        MultiFieldPanel([
            FieldPanel('subtitle'),
            FieldPanel('heading'),
            FieldPanel('description'),
        ], heading="Header Section"),
        MultiFieldPanel([
            FieldPanel('cta_title'),
            FieldPanel('cta_description'),
            FieldPanel('cta_image'),
        ], heading="CTA Section"),
    ]

    def get_context(self, request):
        context = super().get_context(request)
        context['features'] = self.get_children().live().specific()
        return context

    class Meta:
        verbose_name = "Features Index Page"


class FeatureDetailPage(Page):
    """Individual detailed Feature page with process flow steps, benefits, and rich content."""
    
    tagline = models.CharField(max_length=255, default="Smart Community Feature")
    short_description = models.TextField(
        help_text="Short summary displayed on the features index card and top of page"
    )
    icon_svg = models.CharField(
        max_length=100,
        default="icon-service-item-1.svg",
        help_text="SVG or icon filename in static/images/ (e.g. icon-service-item-1.svg)"
    )
    illustration_image = models.CharField(
        max_length=200,
        blank=True,
        default="",
        help_text="Feature illustration filename in static/images/ (e.g. 65fad240ab771355454434.jpg)"
    )
    header_bg_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    
    # Process Flow Section
    flow_heading = models.CharField(max_length=255, default="Process Flow & How It Works")
    flow_subheading = models.TextField(
        default="Step-by-step workflow of how this feature simplifies operations for residents and management.",
        blank=True
    )
    
    # Detailed Content
    body = RichTextField(blank=True, help_text="Additional detailed description or documentation")

    # Call To Action
    cta_title = models.CharField(max_length=500, default="Ready to implement this feature?")
    cta_description = models.TextField(
        default="Contact us to schedule a live demonstration for your society committee.",
        blank=True
    )

    parent_page_types = ['features.FeaturePage']
    subpage_types = []

    content_panels = Page.content_panels + [
        FieldPanel('header_bg_image'),
        MultiFieldPanel([
            FieldPanel('tagline'),
            FieldPanel('short_description'),
            FieldPanel('icon_svg'),
            FieldPanel('illustration_image'),
        ], heading="Overview & Summary"),
        MultiFieldPanel([
            FieldPanel('flow_heading'),
            FieldPanel('flow_subheading'),
        ], heading="Process Flow Section"),
        InlinePanel('flow_steps', label="Flow Steps (01, 02, 03...)"),
        InlinePanel('feature_benefits', label="Key Highlights & Benefits"),
        FieldPanel('body'),
        MultiFieldPanel([
            FieldPanel('cta_title'),
            FieldPanel('cta_description'),
        ], heading="CTA Section"),
    ]

    def get_context(self, request):
        context = super().get_context(request)
        # Fetch sibling features for the "Other Features" navigation
        context['sibling_features'] = FeatureDetailPage.objects.live().sibling_of(self, inclusive=False)
        return context

    class Meta:
        verbose_name = "Feature Detail Page"


class FeatureFlowStep(Orderable):
    """Step-by-step flow item in a feature process."""
    page = ParentalKey(FeatureDetailPage, on_delete=models.CASCADE, related_name='flow_steps')
    step_number = models.CharField(max_length=10, default="01", help_text="e.g. 01, 02, 03")
    title = models.CharField(max_length=255, help_text="e.g. Homepage, Initiate Registration")
    description = models.TextField(help_text="Detailed description of this step")
    step_image = models.CharField(max_length=200, blank=True, default="step_default.png", help_text="Step illustration image in static/images/")
    icon_name = models.CharField(max_length=100, blank=True, default="fa-solid fa-arrow-right", help_text="FontAwesome icon class")

    panels = [
        FieldPanel('step_number'),
        FieldPanel('title'),
        FieldPanel('description'),
        FieldPanel('step_image'),
        FieldPanel('icon_name'),
    ]

    def __str__(self):
        return f"{self.step_number} - {self.title}"


class FeatureBenefitItem(Orderable):
    """Key benefits and highlights for this feature."""
    page = ParentalKey(FeatureDetailPage, on_delete=models.CASCADE, related_name='feature_benefits')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    icon_class = models.CharField(max_length=100, default="fa-solid fa-circle-check")

    panels = [
        FieldPanel('title'),
        FieldPanel('description'),
        FieldPanel('icon_class'),
    ]

    def __str__(self):
        return self.title
