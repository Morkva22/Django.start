from django.urls import path
from . import views

urlpatterns = [

    path('', views.home_page, name='home'),
    path('about/', views.about_page, name='about'),
    path ('contacts/', views.contacts_page, name='contacts'),
    path ('lerning/', views.lerning_page, name='lerning'),
    path('tarifs/', views.tarifs_page, name='tarifs'),
    path ('info/', views.info_page, name='info'),
    path('forums/', views.forums_page, name='forums'),
    path('licence/', views.licence_page, name='licence'),
    path('news/', views.news_page, name='news'),
    path('location/', views.location_page, name='location'),
]