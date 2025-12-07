"""
URL configuration for webhook_system project.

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
from django.urls import path, include
from django.shortcuts import render

def events_page(request):
    return render(request, "events/list.html")

def event_detail_page(request, event_id):
    return render(request, "events/detail.html")

def integrations_page(request):
    return render(request, "integrations/list.html")

def integration_create_page(request):
    return render(request, "integrations/create.html")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include("accounts.urls")),
    path('events/', include("events.urls")),
    path('integrations/', include("integrations.urls")),

    # Frontend Pages (templates)
    path('events-page/', events_page),
    path('events-page/<event_id>/', event_detail_page),
    path('integrations-page/', integrations_page),
    path('integrations-page/create/', integration_create_page),
]
