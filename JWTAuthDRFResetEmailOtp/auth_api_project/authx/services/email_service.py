import secrets

from datetime import timedelta

from django.core.mail import send_mail
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.conf import settings
from django.utils import timezone
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes

from authx.models.user_otp import UserOtp


def send_password_reset_email(user):      
    """
    Send a password reset email to the given user.

    A secure token is generated to verify the reset request,
    and the user ID is encoded so it can be safely included in the URL.
    """

    # Generates a cryptographically secure 6-digit OTP
    otp = ''.join(secrets.choice("0123456789") for _ in range(6))
    # print(f"Your otp = {otp}")

    #============= Store data in UserOtp table[Also We can manually update] =====================
    # user.user_otps.otp = otp
    # user.user_otps.created_at = timezone.now()
    # user.user_otps.expires_at = timezone.now() + timedelta(minutes=5)

    # Delete previous OTPs
    UserOtp.objects.filter(user=user).delete()

    # Create new OTP
    UserOtp.objects.create(
        user=user,
        otp=otp,
        created_at = timezone.now(),
        expires_at=timezone.now() + timedelta(minutes=5)
    )

    #==========send email code here===============
    subject = "Password Reset OTP"

    message = (
        f"Hi {user.full_name},\n\n"
        f"Your otp is {otp}. It expires in 5 minutes.\n\n"
        f"Do not share this with anyone.\n\n"
        f"Thanks,\n"    
        f"The Support Team"
    )
    from_email =  "deepakbaij2055@gmail.com"        #company email
    # from_email =  settings.DEFAULT_FROM_EMAIL       #company email

    recipient_list = [user.email]
    
    send_mail(
        subject=subject,
        message=message,
        from_email=from_email,
        recipient_list=recipient_list,
        fail_silently=False
    )
   
    # return "Hello"