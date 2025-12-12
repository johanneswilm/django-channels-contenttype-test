from django.urls import path
from . import views

urlpatterns = [
    path('contenttype-test/', views.contenttype_test_view, name='contenttype-test'),
]