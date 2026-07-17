import logging
import threading

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from authx.serializer.user_reset_password_serializer import UserPasswordResetEmailSerializer, UserPasswordResetSerializer
from authx.services.email_service import send_password_reset_email
from config import globalparameters as gp
from config.response import HandleResponseMixin


logger = logging.getLogger('django')

#Note: ask sir to check classname method name, response correct or not
class UserPasswordResetEmailSendApiView(APIView, HandleResponseMixin):
    def post(self, request):
       try:
           serializer = UserPasswordResetEmailSerializer(data=request.data)
           if serializer.is_valid():
                user = serializer.context["user"]
                t1 = threading.Thread(
                    target=send_password_reset_email,
                    args=(request, user),
                    daemon=True
                )
                t1.start()
                # send_password_reset_email(request, user)
                return self.success_handler("Password reset email has been sent successfully.", None, 200)
           return self.error_handler("Invalid", serializer.errors, 400)
       except Exception as exe:
           logger.error(str(exe), exc_info=True)
           return self.internal_server_error()
       


class UserPasswordResetApiView(APIView, HandleResponseMixin):
    def put(self, request, uid, token):
        try:
            serializer = UserPasswordResetSerializer(data=request.data, context={'uid':uid, 'token':token})
            if serializer.is_valid():
                serializer.save()
                return self.success_handler("Password reset successfully", None, 200)
            return self.error_handler("invalid", serializer.errors, 400)
        except Exception as exe:
            logger.error(str(exe), exc_info=True)
            return self.internal_server_error()

           
    
# class UserPasswordResetApiView(APIView, HandleResponseMixin):
#     def put(self, request, uid, token):
#         serializer = UserPasswordResetSerializer(
#             data=request.data,
#             context={'uid': uid, 'token': token}
#         )

#         if serializer.is_valid():
#             serializer.save()
#             return self.success_handler("Password reset successfully", None, 200)
        
#         # Return validation errors like token expired or password mismatch
#         return self.error_handler("Invalid", serializer.errors, 400)
