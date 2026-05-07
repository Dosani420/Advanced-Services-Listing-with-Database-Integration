from django.urls import path

from . import views

urlpatterns = [
    path('', views.api_services, name='api-services-list'),
    path('<slug:slug>/', views.api_service_detail, name='api-service-detail'),
]
