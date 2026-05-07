from django.urls import path
from .views import test, test2, test3

urlpatterns = [
    path('', test),
    path('test2/', test2),
    path('test3/', test3),
]