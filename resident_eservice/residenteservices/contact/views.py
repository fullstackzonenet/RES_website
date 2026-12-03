from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_protect
from .models import ContactFormSubmission


@csrf_protect
@require_POST
def submit_contact_form(request):
    """Handle contact form submissions with validation and optional file attachment."""
    try:
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()
        attachment = request.FILES.get('attachment')

        if not name or not email or not subject or not message:
            return JsonResponse(
                {'status': 'error', 'message': 'Please fill in all required fields (Name, Email, Subject, Message).'},
                status=400,
            )

        submission = ContactFormSubmission(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message,
            attachment=attachment,
        )
        submission.save()
        return JsonResponse({'status': 'success', 'message': 'Thank you! Your message has been sent successfully.'})
    except Exception:
        return JsonResponse({'status': 'error', 'message': 'An error occurred. Please try again.'}, status=400)
