from django.utils.html import format_html
from wagtail.admin.ui.tables import Column
from wagtail.snippets.models import register_snippet
from wagtail.snippets.views.snippets import SnippetViewSet

from .models import ContactFormSubmission


class AttachmentColumn(Column):
    def get_cell_context_data(self, instance, parent_context):
        context = super().get_cell_context_data(instance, parent_context)
        if instance.attachment:
            context["value"] = format_html(
                '<a href="{}" target="_blank" style="color:#38bdf8;font-weight:600;margin-right:10px;">View</a>'
                '<a href="{}" download style="color:#34d399;font-weight:600;">Download</a>',
                instance.attachment.url,
                instance.attachment.url,
            )
        else:
            context["value"] = "—"
        return context


class ContactFormSubmissionViewSet(SnippetViewSet):
    model = ContactFormSubmission
    icon = "mail"
    menu_label = "Contact Submissions"
    menu_name = "contact_submissions"
    add_to_admin_menu = True
    list_display = ("name", "email", "phone", "subject", AttachmentColumn("attachment", label="Attachment"), "submitted_at")
    search_fields = ("name", "email", "subject", "message")
    ordering = ("-submitted_at",)


register_snippet(ContactFormSubmissionViewSet)
