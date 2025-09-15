from django.urls import path
from .views import RegisterView, UserView,TraineeListView
from rest_framework.authtoken.views import obtain_auth_token


urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', obtain_auth_token, name='api_token_auth'),
    path('user/', UserView.as_view(), name='user-detail'),
    path('trainees/', TraineeListView.as_view(), name='trainee-list'),
]