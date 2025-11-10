from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('sayhello', views.sayHello, name='sayHello'),
]