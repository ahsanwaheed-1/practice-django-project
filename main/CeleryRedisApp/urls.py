from django.urls import path
from .views import *

urlpatterns = [
    path('feedback/', FeedbackFormView.as_view(), name='feedback'),
    path('success/', SuccessView, name='success'),
    path('count/', countView, name='count'),
]