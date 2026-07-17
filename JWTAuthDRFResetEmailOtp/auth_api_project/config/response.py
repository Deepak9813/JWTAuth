from rest_framework import status
from rest_framework.response import Response

from config import globalparameters as gp

class HandleResponseMixin:

    #for serializer.data/delete sucess[i.e.  for success]
    def success_handler(self:object, msg:str, data:list, code:int):
        response = {
            "success": True,
            "message": msg,
            "data": data,
            "error": None
        }
        return Response(response, status=code)
    

    #for serializer.errors[i.e. for errors]
    def error_handler(self:object, msg:str, error:list, code:int):
        response = {
            "success": False,
            "message": msg,
            "data": None,
            "error": error
        }
        return Response(response, status=code)
    

    #for internal server error
    def internal_server_error(self):
        # return Response(gp.INTERNAL_SERVER_ERROR_JSON, status=500)
        return Response(gp.INTERNAL_SERVER_ERROR_JSON, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    

    #for does not exist
    def not_found_handler(self:object, msg:str, code:int):
        response = {
            "success": False,
            "message": msg,
            "data": None,
            "error": None
        }
        # return Response(response, status=404)
        # return Response(response, status=status.HTTP_404_NOT_FOUND)
        return Response(response, status=code)
    

    # #for delete_success[We can do this same using success_handler]
    # def delete_success_handler(self:object, msg:str, code:int):
    #     response = {
    #         "success": True,
    #         "message": msg,
    #         "data": None,
    #         "error": None
    #     }
    #     return Response(response, status=code)





    #NOte:
        #We can also pass company response code in Response from here(these functions)