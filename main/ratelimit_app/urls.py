from django.urls import path
from .views import *

urlpatterns = [
    path('test/', api_endpoint, name='test'),
    path('user/', user_dashboard, name='user'),
]
