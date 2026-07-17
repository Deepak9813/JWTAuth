import logging

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from authx.serializer.user_profile_serializer import UserProfileSerializer
from config import globalparameters as gp
from config.response import HandleResponseMixin
from config.views import BaseApiView

logger = logging.getLogger('django')


class UserProfileApiView(BaseApiView, HandleResponseMixin):
    def get(self, request):
       try:
            # user = request.user #login user
            # serializer = UserProfileSerializer(user)
            serializer = UserProfileSerializer(request.user)
            return self.success_handler("Ok", serializer.data, 200)
       except Exception as exe:
           logger.error(str(exe), exc_info=True)
           return self.internal_server_error()