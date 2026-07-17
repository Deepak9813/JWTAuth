from rest_framework import serializers

from authx.models.user import User


class UserChangePasswordSerializer(serializers.Serializer):
    # custom serializer field[not in models.py]
    old_password = serializers.CharField(
        # required=True,      # (by default: required=True)
        # allow_null=False,   # (by default: required=True)
        write_only=True,      # Hide from Api Response
        style={'input_type': 'password'}
    )

    new_password = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}      # Hide from Api Response
    )

    confirm_password = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'}      # Hide from Api Response
    )


    # give two space from serializer fields
    #field-level validation
    def validate_old_password(self, old_password):
       #get current user(login-user) which is send from view in context dictionary
        # user = self.context['user']
        user = self.context.get('user')             #self.context.get('key)
        #Now we have to check the old password of this user is correct or not
        if not user.check_password(old_password):
            raise serializers.ValidationError("Old password is incorrect")      ##check_password() function ==> returns True or False.

        return old_password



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
        #receive user from view
        user = self.context.get('user')             #self.context.get('key)
        user.set_password(new_password)
        user.save()
        # user.save(update_fields=['password'])
        return user
    
    