from django.core.mail import send_mail
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes

from django.conf import settings


def send_password_reset_email(request, user):          # send_password_reset_email(*,user):
    """
    Send a password reset email to the given user.

    A secure token is generated to verify the reset request,
    and the user ID is encoded so it can be safely included in the URL.
    """

    token = PasswordResetTokenGenerator().make_token(user)
    # uid = user.id    #but we need to encode this id[#uid = user.pk]
    uid = urlsafe_base64_encode(force_bytes(user.pk))      #user.id ==> uuid.pk
    #now, make reset link
    absolute_url = request.build_absolute_uri(f"/reset-password/{uid}/{token}")
    # reset_link = f"http://localhost:3000/api/user/reset-password/{uid}/{token}"
    # reset_link = "http://localhost:3000/api/user/reset-password/"+uid+"/"+token
    reset_link = f"{absolute_url}/{uid}/{token}"
    print("=============Testing ============")
    print(f"Password Rest Token = {token}")
    print(f"Encode UID = {uid}")
    print(f"Password Rest Link = {reset_link}")
   
    #==========send email code here===============
    subject = "Reset your password"
    # message = f""" 
    #                 Hi {user.full_name},
    #                 Click the link below to rest your password:
    #                 {reset_link}
    #                 If you did not request this, please ignore this email.
    #                 Thanks
    #                 The Support Team
    #           """


    message = (
        f"Hi {user.full_name},\n\n"
        f"We received a request to reset your password.\n\n"
        f"Click the link below:\n"
        f"{reset_link}\n\n"
        f"Thanks,\n"    
        f"The Support Team"
    )
    from_email =  "deepakbaij2055@gmail.com"        #company email
    # from_email =  settings.DEFAULT_FROM_EMAIL       #company email

    recipient_list = [user.email]
    # print(message)
    
    send_mail(
        subject=subject,
        message=message,
        from_email=from_email,
        recipient_list=recipient_list,
        fail_silently=False
    )
   
    # return "Hello"