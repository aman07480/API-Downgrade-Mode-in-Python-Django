from django.urls import path
from .views import SafeProductList

urlpatterns = [
    path("products/", SafeProductList.as_view()),
]
