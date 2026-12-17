
from django.core.mail import send_mail
from django.urls import reverse
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode

from .tokens import email_verification_token


def send_verification_email(user, request):

    # Convert the user's ID into a URL-safe format
    uid = urlsafe_base64_encode(force_bytes(user.pk))

    # Generate the verification token
    token = email_verification_token.make_token(user)

    # Build the verification URL
    verification_path = reverse(
        'verify_email',
        kwargs={
            'uidb64': uid,
            'token': token
        }
    )

    verification_link = request.build_absolute_uri(
        verification_path
    )

    # Email content
    subject = 'Verify Your TeachMe Account'

    message = f"""
Hello {user.username},

Welcome to TeachMe!

Thank you for registering as a student.

Please click the link below to verify your email address:

{verification_link}

If you did not create this account, you can ignore this email.

Thank you,
The TeachMe Team
"""

    # Send the email
    send_mail(
        subject,
        message,
        None,
        [user.email],
        fail_silently=False
    )
