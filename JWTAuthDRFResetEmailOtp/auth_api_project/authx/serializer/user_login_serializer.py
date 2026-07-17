from rest_framework import serializers

from authx.models.user import User

class UserLoginSerializer(serializers.ModelSerializer):
    #overiding email & password fields which are present in Custom User model[models.py]
    #important , remove unique while login
    # email = serializers.EmailField()
    email = serializers.EmailField(
        required=True,   
        allow_blank=False,
        allow_null= False,
        trim_whitespace = True,
        error_messages={    
            'required': 'Email is required',
            'blank': 'Email cannot be blank',
            'invalid': 'Please enter a valid email address'
        }
    )

    # password = serializers.CharField(
    #     style={'input_type': 'password'},
    #     write_only=True                   #Hide password from API Response
    # )

    class Meta:
        model = User
        fields = ['email', 'password']
        extra_kwargs = {
            'password':{
                'style':{'input_type':'password'},
                'write_only': True
            }
        }