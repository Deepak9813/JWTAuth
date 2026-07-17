from rest_framework import serializers

from django.contrib.auth.tokens import PasswordResetTokenGenerator
# from django.utils.encoding import smart_str
from django.utils.encoding import force_str, DjangoUnicodeDecodeError
from django.utils.http import urlsafe_base64_decode

from authx.models.user import User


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



class UserPasswordResetSerializer(serializers.Serializer):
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
        # new_password = self.validated_data['new_password']
        new_password = self.validated_data.get('new_password')
        #receive uid and token from view
        uid = self.context.get('uid')             #self.context.get('key)
        token = self.context.get('token')

        # #uid encoded hunxa so decode garne
        # uid = smart_str(urlsafe_base64_decode(uid))
        # user = User.objects.get(id=uid)     #get user using userid(uid)

        try:
            # #uid encoded hunxa so decode garne
            # uid = smart_str(urlsafe_base64_decode(uid))
            uid = force_str(urlsafe_base64_decode(uid)) #new technique and does not raise  DjangoUnicodeDecodeError
            user = User.objects.get(id=uid)     #get user using userid(uid)
            # user = User.objects.get(id=uid is_active=True, is_delete=False)
        except (User.DoesNotExist, TypeError, ValueError, OverflowError, DjangoUnicodeDecodeError):
            raise serializers.ValidationError('Token is not valid or expired')

        if not PasswordResetTokenGenerator().check_token(user, token):
            raise serializers.ValidationError('Token is not valid or expired')
        

        user.set_password(new_password)
        user.save()
        # user.save(update_fields=['password'])   #Only updates password field, avoids touching other fields unnecessarily.
        return user
    

      

