"""

import logging

from django.conf import settings

from rest_framework import status
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken, TokenError

from config.response import HandleResponseMixin
from config.views import BaseApiView
logger = logging.getLogger('django')

from rest_framework.permissions import AllowAny


class TokenRefreshApiView(BaseApiView, HandleResponseMixin):
   # permission_classes = [AllowAny]   # ✅ FIX 1
   
   def post(self, request):
      try:
        #Get(receive) the refresh token from the cookie
        refresh_token = request.COOKIES.get("refresh_token")

        if not refresh_token:
           #return self.error_handler("Refresh token is not found", None, 400) #400==> bad request
           return self.error_handler("Refresh token is required", None, 400) 

        try:
           #create a RefreshToken object
           refresh = RefreshToken(refresh_token)

        #    #create a new acess token
        #    access_token = str(refresh.access_token)

           response_data = {
              'access_token': str(refresh.access_token),
              #'response': 'Success',
              'message': 'Tokens refreshed successfully',     
              'success': True
              
           }

           response = Response(response_data, status=status.HTTP_200_OK)
           
           #Read JWT settings[i.e. receive value of 'ROTATE_REFRESH_TOKENS' and 'BLACKLIST_AFTER_ROTATION']
           jwt_settings = settings.SIMPLE_JWT
           rotate_refresh = jwt_settings.get('ROTATE_REFRESH_TOKENS', False)
           blacklist_after_rotation = jwt_settings.get('BLACKLIST_AFTER_ROTATION', False)

           if rotate_refresh:
              #Blacklist old refresh token if enabled
              if blacklist_after_rotation:
                 refresh.blacklist()

              #Create a new refresh token
              new_refresh = RefreshToken.for_user(request.user)
              #refresh token lai cookie ma send garne because JavaScript le teslai read garna sakdaina
              response.set_cookie(
                 key='refresh_token',
                 value=str(new_refresh),
                 httponly=True,     #JS cannot access(XSS protection)
                 secure=False,      #True in Production(HTTPS)
                 samesite='Lax',    #'Strict' or 'Lax' ["Lax" is best for production]
                 max_age=60*60*24*7    #7 days
              )
           #always outside if rotate_refresh
           return response

        except TokenError:
            #return self.error_handler("Invalid or expired refresh token", None, 400)      
            #return self.error_handler("Invalid or expired refresh token", None, 401) #401 ==> unauthorized 
           response_data = {
              'message': 'Invalid or expired token',
              'success': False
           }
           response = Response(response_data, status=status.HTTP_401_UNAUTHORIZED)     #0r 400 ==> bad request

           #Delete refresh_token from cookie
           response.delete_cookie(
              key='refresh_token',
              samesite='Lax'   
           )
           return response
          
      except Exception as exe:
         logger.error(str(exe), exc_info=True)
         return self.internal_server_error()





"""


## 🔥 Correct way to get user
            #   User = get_user_model()
            #   user_id = refresh["user_id"]
            #   user = User.objects.get(id=user_id) 
              















#======================================================================
import logging
from django.conf import settings
from django.contrib.auth import get_user_model

from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from rest_framework_simplejwt.tokens import RefreshToken, TokenError

from config.response import HandleResponseMixin
from config.views import BaseApiView

logger = logging.getLogger('django')
User = get_user_model()


class TokenRefreshApiView(BaseApiView, HandleResponseMixin):
    permission_classes = [AllowAny]   # ✅ MUST override (critical)

    def post(self, request):
        try:
            # ✅ Get refresh token from cookie
            refresh_token = request.COOKIES.get("refresh_token")

            if not refresh_token:
                return self.error_handler("Refresh token is required", None, 400)

            try:
                # ✅ Validate refresh token
                refresh = RefreshToken(refresh_token)

                # ✅ Generate new access token
                access_token = str(refresh.access_token)

                response_data = {
                    'access_token': access_token,
                    'message': 'Tokens refreshed successfully',
                    'success': True
                }

                response = Response(response_data, status=status.HTTP_200_OK)

                # ✅ JWT settings
                jwt_settings = settings.SIMPLE_JWT
                rotate_refresh = jwt_settings.get('ROTATE_REFRESH_TOKENS', False)
                blacklist_after_rotation = jwt_settings.get('BLACKLIST_AFTER_ROTATION', False)

                if rotate_refresh:
                    # ✅ Blacklist old refresh token
                    if blacklist_after_rotation:
                        try:
                            refresh.blacklist()
                        except AttributeError:
                            # blacklist app not installed
                            pass

                    # ✅ FIX: Get user from token (NOT request.user)
                    user_id = refresh.get('user_id')

                    try:
                        user = User.objects.get(id=user_id)
                    except User.DoesNotExist:
                        return self.error_handler("User not found", None, 404)

                    # ✅ Generate new refresh token
                    new_refresh = RefreshToken.for_user(user)

                    # ✅ Set new refresh token in cookie
                    response.set_cookie(
                        key='refresh_token',
                        value=str(new_refresh),
                        httponly=True,
                        secure=False,   # 🔒 True in production (HTTPS)
                        samesite='Lax',
                        max_age=60 * 60 * 24 * 7  # 7 days
                    )

                return response

            except TokenError:
                # ❌ Invalid or expired refresh token
                response = Response({
                    'message': 'Invalid or expired token',
                    'success': False
                }, status=status.HTTP_401_UNAUTHORIZED)

                # ✅ Delete cookie
                response.delete_cookie(
                    key='refresh_token',
                    samesite='Lax'
                )

                return response

        except Exception as exe:
            logger.error(str(exe), exc_info=True)
            return self.internal_server_error()