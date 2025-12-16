"""
URL configuration for articleproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views
from . views import Postdetail,Createpage,Updatepage,Deletepage
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.post, name='post'),
    path('detail/<int:pk>/', Postdetail.as_view(), name='detail'),
    path('post/new/', Createpage.as_view(), name='new'),
    path('update/<int:pk>/new/', Updatepage.as_view(), name='update'),
    path('delete/<int:pk>', Deletepage.as_view(), name='delete'),
]
