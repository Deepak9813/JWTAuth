from django.db import models

from .user import User

class UserOtp(models.Model):
    user = models.ForeignKey(User, on_delete=models.PROTECT, related_name='user_otps')
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField()
    expires_at = models.DateTimeField()


    class Meta:
        db_table = 'user_otp'
    







#purpose = models.CharField(max_length=50)      # we also add this for common