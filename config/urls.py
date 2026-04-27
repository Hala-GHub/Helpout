from django.contrib import admin
from django.urls import path, include
from static_pages_templates import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Static pages
    path('', views.home, name='home'),
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),

    # Authentication (Django built-in)
    path('accounts/', include('django.contrib.auth.urls')),

    # Your accounts app
    path('accounts/', include('accounts.urls')),
]