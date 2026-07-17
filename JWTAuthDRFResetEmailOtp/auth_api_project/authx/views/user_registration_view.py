import logging

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from authx.serializer.user_register_serializer import UserRegistrationSerializer
from config import globalparameters as gp
from config.response import HandleResponseMixin

logger = logging.getLogger('django')

class UserRegistrationApiView(APIView, HandleResponseMixin):
    def get(self, request):
        return Response({"message":"Working success"})
    
    def post(self, request):
        try:
            serializer = UserRegistrationSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return self.success_handler("Register success", serializer.data, 201)
            return self.error_handler("invalid", serializer.errors, 400)
        except Exception as exe:
            logger.error(str(exe), exc_info=True)
            return self.internal_server_error()
            