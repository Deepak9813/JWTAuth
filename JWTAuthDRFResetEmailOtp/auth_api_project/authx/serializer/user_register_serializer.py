from rest_framework import serializers
from authx.models.user import User

#we can also use serilaizer.Serializer
class UserRegistrationSerializer(serializers.ModelSerializer):
     #custom serializer field(not in models.py)
    confirm_password = serializers.CharField(
        style={'input_type':'password'},
        write_only=True
        )

    #overriding the fields[present in models.py], because boolean required is not worked from model, we should also do(write) here
    # tc = serializers.BooleanField(required=True)
    class Meta:
        model = User
        fields = ['username','full_name','email', 'password', 'confirm_password', 'tc']
        extra_kwargs = {
            'password': {'write_only': True},     #Hide password from Api Response
            # 'tc':'required',
            'tc': {'required': True},
           
        }

        #write_only ==> True le yo field lai api response ma dekhaudaina,
        #[i.e. We can write(sent) from fronted/postman, but we cannot see it in frontend/postman]
        #[i.e. Hide from Api Response]


    #field level validation
    def validate_tc(self, value):    #value ==> tc nai rakhda ni hunxa
        if not value:
            raise serializers.ValidationError("Please accept the terms and conditions.")
        return value


    # #field level validation
    # Check if email already exists
    def validate_email(self, email):
        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError('Email already exist')  #shows this validation but this message not shown
        return email
 
    #object level validation
    def validate(self, data):       #data==> attrs ni lekhda hunxa      #data is dictionary
        # password = data['password']
        password = data.get('password')
        confirm_psw = data.get('confirm_password')

        #Check password match        
        if password != confirm_psw:
            raise serializers.ValidationError('Password does not match')

        return data
    


     #override create() method
    def create(self, validated_data):
        # del validated_data['confirm_password']
        # validated_data.pop('confirm_password', None)     #Best(recommended)
        validated_data.pop('confirm_password')  # ✅ remove this field before saving

        return User.objects.create_user(**validated_data)