from django.urls import path
from .views import *

    
urlpatterns = [
    path('', index, name='home'),
    path('category_create/', category_create, name='category_create'),
    path('category_update/<int:pk>/', category_update, name='category_update'),
    path('category_delete/<int:pk>/', category_delete, name='category_delete'),
    path('car_create/', car_create, name='car_create'),
    path('car_update/<int:pk>/', car_update, name='car_update'),
    path('car_delete/<int:pk>/', car_delete, name='car_delete'),
]
