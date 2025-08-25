from rest_framework.authtoken.views import obtain_auth_token
from django.urls import path
from .views import *

urlpatterns = [
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('token/', obtain_auth_token, name='token'),
    path('my-account/', UserRetrieveAPIView.as_view(), name='my-account'),
]