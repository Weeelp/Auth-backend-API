from rest_framework.response import Response

def api_error(message, status_code=400):
    return Response({"error": message}, status=status_code)

def api_success(data=None, message="Success"):
    return Response({"data": data, "message": message}, status=200)
