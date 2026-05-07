from django.urls import path

from . import views

app_name = 'services'

urlpatterns = [
    path('', views.services_page, name='list'),
    path('<slug:slug>/', views.service_detail_page, name='detail'),
]
