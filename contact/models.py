from django.db import models
from wagtail.models import Page
from wagtail.admin.panels import FieldPanel, MultiFieldPanel, InlinePanel
from modelcluster.fields import ParentalKey
from wagtail.models import Page, Orderable

class ContactPage(Page):
    """Contact Us page with form and info."""
    # Contact Details
    section_subtitle = models.CharField(max_length=255, default="contact details")
    section_title = models.CharField(max_length=500, default="Happy to answer all your questions")

    # Location
    location_title = models.CharField(max_length=200, default="our location:")
    location_address = models.TextField(default="Islamabad, Pakistan")

    # Email
    email_title = models.CharField(max_length=200, default="emails:")
    email_primary = models.EmailField(default="info@residenteservices.com")
    email_secondary = models.EmailField(blank=True, default="")

    # Phone
    phone_title = models.CharField(max_length=200, default="phones:")
    phone_primary = models.CharField(max_length=50, blank=True, default="")
    phone_secondary = models.CharField(max_length=50, blank=True, default="")

    # Google Maps
    google_maps_embed = models.TextField(
        default='https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d212645.31528083466!2d72.92988869453122!3d33.61611555!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x38dfbfd07891722f%3A0x6059515c3b81b8f4!2sIslamabad%2C%20Islamabad%20Capital%20Territory%2C%20Pakistan!5e0!3m2!1sen!2s!4v1706008331370!5m2!1sen!2s',
        help_text="Google Maps embed URL"
    )

    # Contact Form Section
    form_subtitle = models.CharField(max_length=255, default="Contact now")
    form_title = models.CharField(max_length=500, default="Get in touch with us")
    header_bg_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    content_panels = Page.content_panels + [
        FieldPanel('header_bg_image'),
        MultiFieldPanel([
            FieldPanel('section_subtitle'),
            FieldPanel('section_title'),
        ], heading="Section Header"),
        MultiFieldPanel([
            FieldPanel('location_title'),
            FieldPanel('location_address'),
        ], heading="Location"),
        MultiFieldPanel([
            FieldPanel('email_title'),
            FieldPanel('email_primary'),
            FieldPanel('email_secondary'),
        ], heading="Email"),
        MultiFieldPanel([
            FieldPanel('phone_title'),
            FieldPanel('phone_primary'),
            FieldPanel('phone_secondary'),
        ], heading="Phone"),
        FieldPanel('google_maps_embed'),
        MultiFieldPanel([
            FieldPanel('form_subtitle'),
            FieldPanel('form_title'),
        ], heading="Contact Form Section"),
        InlinePanel('locations', label="Locations"),
    ]

    class Meta:
        verbose_name = "Contact Page"


class ContactFormSubmission(models.Model):
    """Stores contact form submissions."""
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    subject = models.CharField(max_length=500)
    message = models.TextField()
    attachment = models.FileField(upload_to='contact_attachments/', blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-submitted_at']
        verbose_name = "Contact Submission"
        verbose_name_plural = "Contact Submissions"

    def __str__(self):
        return f"{self.name} - {self.subject}"

class ContactLocation(Orderable):
    page = ParentalKey('ContactPage', on_delete=models.CASCADE, related_name='locations')
    title = models.CharField(max_length=200)
    icon_class = models.CharField(max_length=100, default="fa-solid fa-location-dot")
    description = models.TextField(help_text="Address or email. Can contain basic HTML like <br>.")
    sub_description = models.CharField(max_length=255, blank=True, help_text="e.g. 24/7 Online Assistance")

    panels = [
        FieldPanel('title'),
        FieldPanel('icon_class'),
        FieldPanel('description'),
        FieldPanel('sub_description'),
    ]
