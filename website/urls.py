
from django.urls import path
from . import dashboard_views, views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),

    path('services/hvac/', views.hvac, name='hvac'),
    path('services/modular-construction/', views.modular_construction, name='modular_construction'),
    path('services/infection-control/', views.infection_control, name='infection_control'),
    path('services/medical-gas/', views.medical_gas, name='medical_gas'),
    path('services/hospital-electrical/', views.hospital_electrical, name='hospital_electrical'),

    path('solutions/', views.solutions, name='solutions'),
    path('clients/', views.clients, name='clients'),
    path('contact/', views.contact, name='contact'),

    # Custom Centerline Admin Dashboard
    path('dashboard/login/', dashboard_views.dashboard_login, name='dashboard_login'),
    path('dashboard/logout/', dashboard_views.dashboard_logout, name='dashboard_logout'),
    path('dashboard/', dashboard_views.dashboard_overview, name='dashboard_overview'),
    path('dashboard/enquiries/', dashboard_views.dashboard_enquiries, name='dashboard_enquiries'),
    path('dashboard/clients/', dashboard_views.dashboard_clients, name='dashboard_clients'),
    path('dashboard/certificates/', dashboard_views.dashboard_certificates, name='dashboard_certificates'),
    path('dashboard/gallery/', dashboard_views.dashboard_gallery, name='dashboard_gallery'),
    path('dashboard/services/', dashboard_views.dashboard_services, name='dashboard_services'),
    path('dashboard/settings/', dashboard_views.dashboard_settings, name='dashboard_settings'),
]

