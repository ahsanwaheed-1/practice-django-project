from django.urls import path

from . import views

urlpatterns = [
    path('products/', views.product_detail, name='products'),
    path('room/<str:room_name>/', views.room, name='room'),
    path('', views.index, name='index'),
]