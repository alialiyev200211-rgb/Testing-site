from django.urls import path
from . import views

urlpatterns = [
    path('', views.sahifa1, name='sahifa1'),
    path('sahifa2/', views.sahifa2, name='sahifa2'),
]
