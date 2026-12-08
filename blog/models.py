from django.db import models
from wagtail.models import Page
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel, MultiFieldPanel
from wagtail.search import index


class BlogIndexPage(Page):
    """Blog listing page."""
    intro = models.TextField(blank=True, default="Stay informed with professional advice, design trends, and practical solutions.")
    header_bg_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    content_panels = Page.content_panels + [
        FieldPanel('header_bg_image'),
        FieldPanel('intro'),
    ]

    def get_context(self, request):
        context = super().get_context(request)
        context['blog_posts'] = BlogPage.objects.live().order_by('-date')
        return context

    class Meta:
        verbose_name = "Blog Index Page"


class BlogPage(Page):
    """Individual blog post."""
    date = models.DateField("Post Date")
    intro = models.TextField(blank=True)
    body = RichTextField(blank=True)
    author = models.CharField(max_length=200, blank=True)
    header_bg_image = models.ForeignKey('wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

    search_fields = Page.search_fields + [
        index.SearchField('intro'),
        index.SearchField('body'),
    ]

    content_panels = Page.content_panels + [
        FieldPanel('header_bg_image'),
        FieldPanel('date'),
        FieldPanel('author'),
        FieldPanel('intro'),
        FieldPanel('body'),
    ]

    class Meta:
        verbose_name = "Blog Page"
