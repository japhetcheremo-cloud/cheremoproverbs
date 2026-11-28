from django.urls import path
from . import views
urlpatterns = [
    path("", views.home, name="home"),
    path("proverbs/", views.proverb_list, name="proverb_list"),
    path("proverbs/<slug:slug>/", views.proverb_detail, name="proverb_detail"),
    path("submit/", views.submit_proverb, name="submit"),
    path("about/", views.about, name="about"),
]
