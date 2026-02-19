from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('', views.index, name = 'index'),
    path('index_http', views.index_http, name = 'index_http'),
]
