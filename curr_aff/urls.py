"""
URL configuration for curr_aff project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from news.views import news_list,mcq_practice,one_word_practice

urlpatterns = [
    path('admin/', admin.site.urls),
    path("",news_list,name="news_list"),
    path("practice/mcq/", mcq_practice),
    path("practice/one-word/", one_word_practice),

]
