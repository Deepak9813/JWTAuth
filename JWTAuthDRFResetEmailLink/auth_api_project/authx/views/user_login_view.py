import logging

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from django.contrib.auth import authenticate

from authx.serializer.user_login_serializer import UserLoginSerializer
from config import globalparameters as gp
from config.response import HandleResponseMixin



logger = logging.getLogger('django')

# Generate Token Manually
def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)

    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }



class UserLoginApiView(APIView, HandleResponseMixin):
    def post(self, request):
        try:
            serializer = UserLoginSerializer(data=request.data)
            if serializer.is_valid():
                email = serializer.validated_data['email']
                password = serializer.validated_data['password']

                # user = authenticate(email=email, password=password)
                user = authenticate(request, email=email, password=password)
                if user is not None:
                    #function call to generate token
                    refresh = RefreshToken.for_user(user)
                    response_data = {
                        'access_token': str(refresh.access_token),
                        #'response': 'Success',
                        'message': 'Login successful',
                        'success': True
                    }

                    response = Response(response_data, status=status.HTTP_200_OK)

                    #refresh token lai cookie ma send garne because javascript le teslai read gardaina
                    response.set_cookie(
                        key='refresh_token',
                        value=str(refresh),
                        httponly=True,          # # JS cannot access (XSS protection) 
                        secure=False,           # True in production (HTTPS)
                        samesite='Lax',      # 'Strict' or 'Lax' ["Lax" is best for production]
                        max_age=60 * 60 * 24 * 7  # 7 days
                    )

                    return response  

                return Response({"error": "Invalid username or password"}, status=status.HTTP_401_UNAUTHORIZED)    #unauthorized is best
                # return self.error_handler("incorrect email or password", None, status.HTTP_401_UNAUTHORIZED)
                     
            return self.error_handler("invalid", serializer.errors, 400)
        except Exception as exe:
            logger.error(str(exe), exc_info=True)
            return self.internal_server_error()
        



