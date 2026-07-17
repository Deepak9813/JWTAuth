import logging

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken, TokenError

from config import globalparameters as gp
from config.response import HandleResponseMixin
from config.views import BaseApiView

logger = logging.getLogger('django')


class UserLogoutApiView(BaseApiView, HandleResponseMixin):
    """
     Logs out the logged-in user (authenticated user) by:
    - Blacklisting the refresh token received from the HttpOnly cookie.
    - Deleting the refresh token from the cookie.

    """

    def post(self, request):
        try:
            #Get(receive) the refresh token from the cookie
            refresh_token = request.COOKIES.get("refresh_token")

            if not refresh_token:
                # return self.error_handler("Refresh token not found", None, 400)     #400=> bad request
                return self.error_handler("Refresh token is required.", None, 400)
            
            try:
                #create a RefreshToken object
                refresh = RefreshToken(refresh_token)
                refresh.blacklist()       #Blacklist the(this) refresh token(refresh) to invalidate it.
            except TokenError:
                return self.error_handler("Invalid or expired refresh token", None, 400)
            
            response_data = {
                "message": "Logout successful",
                "success": True
            }

            response = Response(response_data, status=status.HTTP_200_OK)
            
           #Delete Cookie safely [Note: do not include httponly , secure inside delete_cookie()]
            response.delete_cookie(
               key = "refresh_token",
               samesite='Lax',      # 'Strict' or 'Lax' ["Lax" is best for production]
            )
            
            return response

        except Exception as exe:
            logger.error(str(exe), exc_info=True)
            return self.internal_server_error()
