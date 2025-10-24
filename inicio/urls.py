from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r'^site/(?P<dominio>[\w-]+\.(com|org))/$', views.site, name='site'),
]