"""
URL configuration for my_2proj project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from polling2 import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # path("", views.home ),
    # path("<x>", views.dy),
    # path("user/<x>/", views.dy),


    # path("box/", views.box),
    # path("box1/", views.box1),
    # path("box2/", views.box2),
    # path("box3/", views.box3),



    path ("", views.home),
    path ("about/", views.about),
    path ("profile/<username>/", views.profile),
    path ("<mob>/profile/", views.mobile),
    path ("<name>/<age>/<city>/", views.info)


    

]
