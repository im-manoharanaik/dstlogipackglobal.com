from django.urls import path
from . import views
urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("services/", views.services, name="services"),
    path("services/<slug:slug>/", views.service_detail, name="service_detail"),
    path("quality-compliance/", views.quality, name="quality"),
    path("locations/", views.locations, name="locations"),
    path("contact/", views.contact, name="contact"),
]
