import logging

from authx.serializer.user_change_password_serializer import UserChangePasswordSerializer
from config.response import HandleResponseMixin
from config.views import BaseApiView

logger = logging.getLogger('django')


class ChangePasswordApiView(BaseApiView, HandleResponseMixin):
    def put(self, request):
       try:
            serializer = UserChangePasswordSerializer(data=request.data, context={'user':request.user})     #send login user in serializer to change password
            if serializer.is_valid():
                serializer.save()
                return self.success_handler("Password changed successfully", None, 200)
            return self.error_handler("invalid", serializer.errors, 404)
       except Exception as exe:
           logger.error(str(exe), exc_info=True)
           return self.internal_server_error()
    

           
    
