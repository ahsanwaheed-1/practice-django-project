from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.http import JsonResponse
from django_smart_ratelimit import rate_limit

# IP-based rate limiting
# @rate_limit(key='ip', rate='10/m')
def api_endpoint(request):
    return JsonResponse({'data': 'protected'})

# User-based rate limiting
@api_view(['GET'])
@authentication_classes([JWTAuthentication])
@permission_classes([IsAuthenticated])
def user_dashboard(request):
    return JsonResponse({'user_data': f'Hello {request.user.email}'})
# @rate_limit(key='user', rate='10/m')