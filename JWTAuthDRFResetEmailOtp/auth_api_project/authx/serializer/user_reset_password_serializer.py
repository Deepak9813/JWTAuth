from rest_framework import serializers

from django.contrib.auth.tokens import PasswordResetTokenGenerator
# from django.utils.encoding import smart_str
from django.utils.encoding import force_str, DjangoUnicodeDecodeError
from django.utils.http import urlsafe_base64_decode

from authx.models.user import User

from django.utils import timezone

from authx.models.user_otp import UserOtp


class UserPasswordResetEmailSerializer(serializers.Serializer):
    #overriding email fields(models.py ko field)[#important:  remove unique check so users can reset their password]
    email = serializers.EmailField(              
        # required=True,      # (by default: required=True)
        # allow_null=False,   # (by default: required=True)
        allow_blank=False,
        error_messages={
            'required': 'Email is required.',
            'blank': 'Email cannot be blank.',
            'invalid': 'Please enter a valid email address.'
        }
        )
    

    #field-level validation
    def validate_email(self, email):
        """
        Check the email field.
        
        - Look for a user with this email
        - Save the user for later use
        """

        # Check if a user exists with this email [or # Fetch the user in a single database query]
        # user = User.objects.filter(email=email).first()
        user = User.objects.filter(email=email).only('id', 'email').first()  #[check if a user with this email exists. If so, fetch only the 'id' and 'email' fields and store in the user variable.]

        if not user:
            raise serializers.ValidationError('User not found with this email')
            # raise serializers.ValidationError('Invalid email')
                
        # Save the user in serializer context
        # so the view can access it later without another database query
        self.context['user'] = user
        
        # Return the email if it is valid
        return email
    



class VerifyOtpSerializer(serializers.Serializer):
    # otp = serializers.CharField(max_length=6)
    otp = serializers.CharField(
        required = True,        #by default
        allow_null = False,      #by default
        allow_blank = False,
        max_length = 6,          
        error_messages = {
            'required': 'OTP is required',
            # 'null': 'otp  cannot be null',          #optional[when we write: allow_null = True, then it only hits]
            'blank': 'Otp cannot be blank',
            'max_length': 'Otp cannot be more than 6 characters',
            # 'invalid': 'Please enter a valid otp only'       #wrong type[note:  invalid not needed for CharField (DRF converts input to string)]
        }  
    )

    def validate(self, data):
        # otp = data.get("otp")
        otp = data["otp"]

        # Find OTP record(row) from database using this otp
        # otp_record = UserOtp.objects.filter(otp=otp)
        otp_record = UserOtp.objects.filter(otp=otp).first()  #note filter(user , otp)

        if not otp_record:
            raise serializers.ValidationError("Invalid OTP")

        # Check otp expired or not
        current_time = timezone.now()
        if current_time > otp_record.expires_at:
            otp_record.delete()  # delete expired OTP stored in database
            raise serializers.ValidationError("OTP expired")

        user = otp_record.user

        #Delete OTP after successful verification from database
        otp_record.delete()

        # Attach(add) user to validated data
        data["user"] = user

        return data



class UserPasswordResetSerializer(serializers.Serializer):
    reference_id = serializers.UUIDField(
        required = True,          #by default
        error_messages = {
            'required': 'User  ID is required',     #Id==> reference ID
            'invalid': 'Invalid user ID'
            # 'invalid': 'Invalid user ID, please enter valid author ID'
        }
    )
    new_password = serializers.CharField(
        # required=True,      # (by default: required=True)
        # allow_null=False,   # (by default: required=True)
        write_only=True,      # Hide from Api Response
        style={'input_type': 'password'}      # Hide from Api Response
    )

    confirm_password = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}      # Hide from Api Response
    )

    # object-level validation
    def validate(self, data):
        """Check that new password and confirm password match."""
        # new_password = data['new_password']
        new_password = data.get('new_password')
        confirm_password = data.get('confirm_password')
    
        if new_password != confirm_password:
            # raise serializers.ValidationError('Password does not match')
            raise serializers.ValidationError('New password and confirm password do not match')
        
        #if we want password validation then write here
        # Strong password validation
        # from django.contrib.auth.password_validation import validate_password
        # validate_password(new_password)
        
        return data
    
    
    def save(self, **kwargs):
        reference_id = self.validated_data["reference_id"]
        new_password = self.validated_data['new_password']
        # new_password = self.validated_data.get('new_password')

        try:
           user = User.objects.get(reference_id=reference_id)
        except User.DoesNotExist:
            raise serializers.ValidationError('User not found')

        
        #update password [first set then save]
        user.set_password(new_password)
        # user.save()
        user.save(update_fields=['password'])   #Only updates password field, avoids touching other fields unnecessarily. [Faster DB update]
        return user
    

      

