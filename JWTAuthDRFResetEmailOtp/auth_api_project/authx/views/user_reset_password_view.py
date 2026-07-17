import logging
import threading

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from authx.serializer.user_reset_password_serializer import UserPasswordResetEmailSerializer, VerifyOtpSerializer, UserPasswordResetSerializer
from authx.services.email_service import send_password_reset_email
from config import globalparameters as gp
from config.response import HandleResponseMixin


logger = logging.getLogger('django')


class UserPasswordResetEmailSendApiView(APIView, HandleResponseMixin):
    def post(self, request):
       try:
           serializer = UserPasswordResetEmailSerializer(data=request.data)
           if serializer.is_valid():
                user = serializer.context["user"]
                t1 = threading.Thread(
                    target=send_password_reset_email,
                    args=(user,),
                    daemon=True
                )
                t1.start()
                # send_password_reset_email(user)
                return self.success_handler("Password reset email has been sent successfully.", None, 200)
           return self.error_handler("Invalid", serializer.errors, 400)
       except Exception as exe:
           logger.error(str(exe), exc_info=True)
           return self.internal_server_error()
       


class VerifyOtpApiView(APIView, HandleResponseMixin):

    def post(self, request):
        serializer = VerifyOtpSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.validated_data["user"]   #receive user from serializer
            # return self.success_handler("OTP verified successfully", ?, 200)
            return Response({
                "message": "OTP verified successfully",
                # "user_id": user.id  # optional, can be used by frontend to proceed
                "user_id": user.reference_id
            }, status=status.HTTP_200_OK)
        return self.error_handler("invalid", serializer.errors, 400)
        # return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)       


class UserPasswordResetApiView(APIView, HandleResponseMixin):
    def put(self, request):
        try:
            serializer = UserPasswordResetSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return self.success_handler("Password reset successfully", None, 200)
            return self.error_handler("invalid", serializer.errors, 400)
        except Exception as exe:
            logger.error(str(exe), exc_info=True)
            return self.internal_server_error()

           
    
# class UserPasswordResetApiView(APIView, HandleResponseMixin):
#     def put(self, request):
#         serializer = UserPasswordResetSerializer(
#             data=request.data
#         )

#         if serializer.is_valid():
#             serializer.save()
#             return self.success_handler("Password reset successfully", None, 200)
        
#         # Return validation errors like token expired or password mismatch
#         return self.error_handler("Invalid", serializer.errors, 400)
