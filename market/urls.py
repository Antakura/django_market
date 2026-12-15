from django.urls import path

from market.views import index

urlpatterns = [
    path("", index),
]
